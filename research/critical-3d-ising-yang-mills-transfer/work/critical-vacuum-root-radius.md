# 精确临界的一枚零场双无源簇能否伸出宏观盒

在三维最近邻精确临界无限自由态中，令 $Y_R=\sum_{x\in Q_R}\sigma_x$、$V_R=\operatorname{Var}Y_R$、$d_R^\square=-\kappa_4(Y_R)/V_R^2$。做一次完全零场的取样。按 $F_x/V_R$ 选 $x\in Q_R$，其中 $F_x=G(x,Y_R)$。普通双无源电流中，从 $x$ 出发的完整分量记 $C_x$。给定 $x$，按删去整簇造成的磁方差损失 $Q_{C_x}=V_R-\operatorname{Var}_{H-C_x}Y_R$ 重新取权，归一为 $F_x^2$。以 $\mathbb P^\dagger_R$ 表此联合概率。只测根距 $\operatorname{rad}_x C=\max_{z\in C}|z-x|_\infty$。

有普适常数 $A$，对 $1\le s\le R$、足够大 $R$ 有
$$
 \begin{split}
  [\mathbb P^\dagger_R(\operatorname{rad}_x C\ge s)]^2
    &\le A\, d_R^\square\,\frac{q(\lfloor c s\rfloor)}{h_R},\\
  d_R^\square
    &\le A(s/R)^3+
          2\sqrt{2\,\mathbb P^\dagger_R(\operatorname{rad}_x C\ge s)} .
 \end{split}                                                         \tag{1}
$$
$h_R=u_R/R^3$、$q(n)=G(0,ne_1)$，$c>0$ 固定小，$q(0)=1$。特别，原非高斯子列存在，当且仅当在某列 $R\to\infty$、某个固定 $\epsilon>0$，这枚零场根以固定正概率达到 $\epsilon R$。从左至右用下文的盒窗及 Lee–Yang 判据。在原四点缺失的反设下，这枚根从自己的起点看，在每个大尺度都是 $o_{\mathbb P}(R)$。式 (1) 也区分了更小的实际格距。若 $q(r)\asymp r^{-3/2}(\log(2+r))^\alpha$、$\alpha\ge0$，该半径的任一固定正尾分位至多为 $C R(d_R^\square)^{2/3}$，在右端小于一个格步时按一格处理。整个结论无需选无序温度或转移谱型。

## 有限图中的方差损和实际占站

令 $Y=\sum f_y\sigma_y$ 是任意非零非负有限磁源，$V=\operatorname{Var}Y$、$g_{xy}=G(x,y)$、$F_x=G(x,Y)$。在连通有限图证明。以 $U_{xy}=-\kappa_4(\sigma_x,\sigma_y,Y,Y)$、$D_x=-\kappa_4(\sigma_x,Y,Y,Y)$、$D=-\kappa_4(Y)$ 表非负未归一磁量。$\mu_x=f_xF_x/V$。上述根的条件律正是[有限场零剂量的 $\nu_{x,0^+}$ (8)](finite-field-thermal-spectrum.md)，简写 $\nu_x$。

在 $C=C_x$ 上取 $\Delta_C D=D-[-\kappa_{4,H-C}(Y)]\ge0$。删站可先减去其关联键，再删掉孤立自旋上的源；负四阶的增键单调性及孤立点的正贡献给此号。在精确恒等式 $m_t(x)^2=E_{00}(1-e^{-2\Phi_C(t)})$ 取四阶系数，其中 $\Phi_C(t)$ 为给 $tY$ 时删簇前后的对数磁功差。有
$$
 E_{00}Q_C=F_x^2,\qquad
 F_xD_x=\tfrac32 E_{00} Q_C^2+\tfrac14 E_{00}\Delta_C D .            \tag{2}
$$
确实 $2\Phi_C=t^2Q_C-t^4\Delta_C D/12+O(t^6)$，而 $m_t(x)=tF_x-t^3D_x/6+O(t^5)$。这些系数先在有限图取。四阶等式只用于控制一枚普通真簇上的平方损失。[负四阶的增键比较](warm-magnetic-field-scale.md#同一枚暖磁窗的两个上盖)

对任意随根报告而定的事件 $E_x$ 用 (2) 和两次 Cauchy 即得
$$
 \left[\sum_x\mu_x\nu_x(E_x)\right]^2
 \le \frac{2D}{3V^2}\sum_x\frac{f_x}{F_x}P_{00}(E_x).              \tag{3}
$$
具体地，联合概率等于 $V^{-1}\sum_x(f_x/F_x)E_{00}[Q_C\mathbf1_{E_x}]$。先以 (2) 估每个 $x$ 的平方损失，再用 $\sum f_xD_x=D$。因此普通真空根中的一个稀有事件，在删域方差选根以后的概率也受到原四点的限制。

反向要排除极少数超大根支付全部磁量。设
$$
 L_x(C)=\frac{F_x}{V}\sum_{y\in C}\frac{f_y}{g_{xy}},
 \qquad \tfrac12 D/V^2\le E_{\mu,\nu} L_x(C)\le D/V^2,\qquad
 E_{\nu_x}L_x(C)^2\le2 .                                              \tag{4}
$$
中间的双侧界来自[逐点有限场占站 (10)](finite-field-thermal-spectrum.md)在 $t\downarrow0$ 的极限，此时 $\nu_x(y\in C)$ 介于 $g_{xy}U_{xy}/(2F_x^2)$ 与其两倍之间。将这个界乘 $\mu_x F_x f_y/(Vg_{xy})$ 求和即得。二阶上盖只用 $Q_C\le V$ 和普通双真空的三访
$$
 P_{00}(x,y,z\text{ 同簇})\le 2g_{xy}g_{xz}g_{yz}.
$$
先揭 $C_z$，从 $g_{xy}^2$ 扣除 $E_{00}G_{H-C_z}(x,y)^2$ 就是三访。又 $g_{xy}-E_{00}G_{H-C_z}(x,y)=g_{xz}g_{zy}$，即单源加真空过 $z$ 的准确一访。平方差即给上盖，重合站也成立。展开 $L_x^2$，用 $d\nu_x\le(V/F_x^2)dP_{00}$，两条 $g_{x\cdot}$ 完全抵销，剩下 $2\sum_{y,z}f_yf_z g_{yz}/V=2$。这一步容许宏距磁腿在不同半径间强烈振荡。

## 在原格只留半径

现取 $f=\mathbf1_{Q_R}$。对所有 $x\in Q_R$，$F_x\asymp u_R$、$V\asymp R^3u_R$，由立方的一份轴对称八分盒及 MMS 得到。在临界无限自由态有
$$
 P_{00}(\operatorname{rad}_x C\ge s)\le Cq(\lfloor cs\rfloor).
$$
确实达到 $s$ 必碰六张固定坐标面之一。在双真空以同址 $x,x$ 作两个标签，单面反射给该面命中率至多相应镜像磁腿的四倍。[普通双无源根的六面上盖 (2)](microscopic-plane-cluster.md#区分四枚面标的直径和整簇的直径) 代 (3) 即为 (1) 上式。先在固定 $R,s$ 的有限图得 (2)–(4)，临界零场双真空分量几乎必然有限也由上述六面界和 $q(n)\to0$ 得到。自由耗尽、固定小盒中的簇报告收敛以及 $Q_C\le V_R$ 遂给无限自由态的式子。

反向把 (4) 的实际站分成 $|x-y|_\infty<s$ 和其余两部。前一部对 $\mu,\nu$ 的均值至多 $\sum_{|x-y|_\infty<s} f_xf_y U_{xy}/V^2$，由两有源相遇率至多一，$U_{xy}\le2F_xF_y$。此项至多 $C(s/R)^3$。后一部须根自身实际达到该半径，故由 (4) 的二矩至多为 $\sqrt{2\mathbb P_R^\dagger(\operatorname{rad}_x C\ge s)}$。结合 (4) 的一阶下盖证得 (1) 下式。取 $s=\lceil\epsilon R\rceil$，MMS 给 $q(\lfloor cs\rfloor)\le C_\epsilon h_R$。若 $d_R^\square$ 保住正常数，先取足够小的固定 $\epsilon$ 以吸收近对；若根的宏观达到率保住正常数，只用 (1) 上式。

盒的指示源与光滑平台源的检验可双向覆盖。在充足固定倍的另一枚平台内包住当前源，未归一负四槽逐项同号，两个规范的方差只差常数。任一磁场子列若非高斯，则某个非负平台在固定倍尺度上有非零归一负四阶：若所有这些量趋零，四槽正性和极化控制每个紧支撑有号源的四阶，混合 Lee–Yang 的高阶界及原场紧性给所有极限高斯。反向一枚平台的正常数即用紧性和四阶一致可积性。[原宽窗与场极限](bubble-four-point-bound.md)

因此新的待证量可以只用一枚普通双无源簇的半径，以及删它前后的两份零场磁两点测取。固定比例半径的原真空概率至多 $C_\epsilon h_R$，但原根只被自己的实际方差损取权一次。在三维还需证明这批稀有的大根承担 $F_x^2$ 中的固定份额；单知其未取权一臂幂尚不能给这一份额。

## 在振幅纪录上直接抽普通的长根

取满足 $q(C_0R)\ge c_0 h_R$ 的尺度，其中 $C_0$ 固定，足以覆盖所用的一张宽 $\asymp R$ 的壳；也可直接用这张壳的实测平方磁量。给定 $x\in Q_R$，在锚周围的壳 $A=\{s\le |y-x|_\infty\le 2s\}$ 取 $s=\lceil\epsilon R\rceil$，$\epsilon>0$ 固定足够小。普通根占站数 $N_A$ 满足
$$
 P_{00}(\operatorname{rad}_x C\ge s)\asymp_\epsilon h_R,\qquad
 P_{00}(N_A\ge c_\epsilon u_R\mid\operatorname{rad}_x C\ge s)
       \ge c_\epsilon .                                               \tag{5}
$$
事实上 $E N_A=\sum_A g_{xy}^2\asymp_\epsilon R^3 h_R^2$，三访给 $E N_A^2\lesssim_\epsilon h_R^2 R^3 u_R$。二矩比较给第一式的下盖，其上盖已有六面界。在条件律再用这两个矩得到第二式。$\epsilon$ 固定时不需这些量在所有半径同时正则。

在这些半径上，另有一个无需按磁损偏置的实验。仍按 $\mu$ 选锚，仅条件普通双无源簇真的达到 $s$，再测删这一枚长根使原盒损失的方差份额。由 $d\nu_x=Q_C\,dP_{00}/F_x^2$ 可得
$$
 \mathbb P_R^\dagger(\operatorname{rad}_x C\ge s)
 \asymp_\epsilon E_{x\sim\mu,\ 00}\!
 \left[\frac{Q_C}{V_R}\ \middle|\ \operatorname{rad}_x C\ge s\right].
                                                                         \tag{6}
$$
确实 $V_R/F_x^2\asymp 1/h_R$，而 (5) 的长根概率与 $x$ 无关。故在振幅纪录，全高斯要求：即使这枚普通长根以固定概率在一张宏观壳占 $c_\epsilon u_R$ 个真实站，删除它造成的平均远近合计方差损也只能是 $o(V_R)$。独立证明左述条件实验有常数份额的方差损即可闭合。这里的原磁损仍在整格自由态与删除该根的自由态之间测。普通长根的出现率与壳站数在 (5) 已有供应。

也可从一族确定的零场两点启动。以 $A_j(x)=Q_{2^j}(x)$、$L_j(x)=V_R-\operatorname{Var}_{H-A_j(x)}Y_R$ 记只在确定立方挖洞造成的磁损。令 $P_j=P_{00}(\operatorname{rad}_x C>2^j)$。逐个固定 $x$，若 $\operatorname{rad}_x C\le2^k$，则由删域单调
$$
 E_{00}\!\left[Q_C\mathbf1_{\{\operatorname{rad}_x C\le2^k\}}\right]
 \le L_0(x)+\sum_{j=0}^{k-1}P_j[\,L_{j+1}(x)-L_j(x)\,].            \tag{7}
$$
给同一半径用最小的覆盖立方，再逐级展开其磁损即可。若 $2^k\asymp\epsilon R$ 时，右侧除 $F_x^2$ 后对 $\mu$ 的均值在一列低于 $1-\delta$，则未被小根支付的 $\delta$ 由 (1) 给原非高斯子列；(7) 中的 $P_j$ 也能用普通镜像上盖。此处的新任务是实际立方洞在不同大小上的两点增量是否足够小。整个洞比实际真簇删去更多站，估计可能过粗。
