# 分撒内胞的真实磁行和与必穿厚壳

三维最近邻零场精确临界自由态，设 $q(r)=G(0,re_1)\asymp(1+r)^{-3/2}\Lambda_r$，$\Lambda_r=[\log(2+r)]^\alpha$，$\alpha>0$ 固定。记 $u=u_R$、$J=u_R^2/R^3\asymp\Lambda_R^2$，$d$ 为覆盖下面固定几何的立方磁窗归一负四阶。取 $\eta_R$ 为原相邻源热核在指定远端区的分离上盖，$D_R$ 为 $[cR/(\log R)^K,C R]$ 的缺口上确界，$K$ 及固定倍数沿用原热估计。置
$$
 A=1+J\sqrt{\eta_R},\qquad I_0=1+J\eta_R,\qquad L_J=\log(e+J).
$$
可把 $\eta_R$ 截于一或调整固定常数，故 $I_0\le C A$。设 $\Xi$ 是本尺度的磁势平方跳上盖。下文证明
$$
                      \boxed{\quad\Xi A^3 I_0^3\ge c.\quad}             \tag{1}
$$
原端窗、全部分撒的小胞与出口站都用同一份实际清除余图。改善来自停在强钟区后只需一个有界正端的**一阶磁行和**，并在内胞给有限剂量使这一行和受匹配预解控制。[原出口的逐位移上盖及邻近热分离 (5)–(8)](reflected-source-escape-rate.md#同一出口核的两段费用)

## 工作盒和确定的站钟

工作盒 $\Omega$ 固定为足够大的 $Q_{CR}$。令 $F_x=\sum_{y\in\Omega}G(x,y)\asymp u$、$\pi_x=F_x/\sum_\Omega F$，$P(x,y)=G(x,y)/F_x$。因此在 $\ell^2(\pi)$ 中 $P$ 自伴正定且 $P\mathbf1=\mathbf1$。真实余核写 $T_s(x,y)=G_{D_s}(x,y)/F_x$，已删站补零。同格从属参照为 $P^*(x,y)=C_*(x,y)/F_x$，两算子初始差的范数为 $O(R^{-\zeta_0})$，$\zeta_0>0$。$C_*$ 为未改磁谱决定的全格 Markov Green。下文仅需 $T\ge1$ 为固定对数幂以内；所有 $\operatorname{poly}(T,\lambda^{-1})R^{-\zeta_0}$ 余项均可忽略。

按原分撒方案，取 $\ell$ 使 $\lambda=u_\ell/u\asymp\epsilon/I_0$，$\epsilon$ 足够小。将 $N\asymp\lambda(\ell/R)^{-3}$ 枚半宽 $\ell$ 的小立方均匀放于 $Q_{R/30}$，其并为 $I$。$I^+$ 为这些胞各扩大一个固定小倍数后的并。令 $f$ 在各胞中央平台均分 $R^3$ 的总权，$0\le f\le C/\lambda$。远项核支撑在 $|z|\ge R/10$，在 $I^+\times I^+$ 上消失；其余近项按稀网格求和，行列和都至多 $C I_0\lambda+o(1)<1/2$。对任一真实余图都可在 $I^+$ 迭代同一 Simon–Lieb 出口核。内历代的源逐站至多 $2\|f\|_\infty$，首次落出 $I^+$ 的确定源 $f_{\rm 出}$ 支撑在 $P_0=Q_{2R}\setminus I^+$ 且
$$
             0\le f_{\rm 出}\le C A,\qquad
                      \langle f,P f\rangle_\pi\le C.                  \tag{2}
$$
小胞扩大只改变固定覆盖常数，内径及网格预留余量使初末地址仍在上述两区。对于支撑在 $Q_{2R}^c$ 的非负 $g\le C$，同一余图有 $\langle f,T_s g\rangle_\pi\le C A\langle\mathbf1_{P_0},T_s\mathbf1\rangle_\pi$。[稀网、内核及首次落出 (7)–(9)](graded-separator-absorption.md#把内源铺在互相分离的自由小盒) · [实际近、远两段出口 (8)](reflected-source-escape-rate.md)

在每个小胞上令非负平滑格权 $\zeta_{\rm 内}=\lambda/C_1$，在扩大胞外为零，用同一份 $\ell$ 长度截断，故 $\|\mathcal L\zeta_{\rm 内}\|_\infty\le C\lambda/(C_1\ell^2)$。$C_1$ 是充分大的固定数。另取 $\zeta_{\rm 外}$ 在 $Q_{2R}$ 为零，在外测试的固定宏观球及靠工作盒边缘处为 $1/s_0$，过渡发生在距 $Q_{2R}$ 与外测试均留几何余量的宏观带，$s_0$ 充分大且固定。置
$$
       j_x=T^{-1}+\zeta_{\rm 内}(x)+\zeta_{\rm 外}(x),\qquad
       k_x=j_x^{-1},\qquad b_x=k_x/T .
$$
在物理时间 $[0,T]$ 各站发固定率 $b_x/F_x$ 的独立钟，移去被触及的普通双真空整簇。$b=1$ 在 $P_0$，$k\le C_1/\lambda$ 在 $I$，$k\le s_0$ 在外测试的正势球及工作盒边缘。

写 $S=(P^{-1}+\operatorname{diag}k)^{-1}$，$S^*$ 对应 $P^*$。对任意 $\|v\|_\infty\le C$，
$$
              \|(\operatorname{diag}k) S^*v\|_\infty\le C',\qquad
       E(v,v):=\langle v,(S-E T_T)v\rangle_\pi\le C'' T^2\Xi+o(R^{-\zeta_0/2}).
                                                                         \tag{3}
$$
说明前一项的常数为何与小胞的数目、$T,\lambda$ 无关。将 $j$ 在工作盒外延为 $T^{-1}+1/s_0$，可令这也是其最大值。对参照逆算子 $F_x(C_*|_\Omega)^{-1}$，真实谐和外延不高于这个最大值，故在盒内对 $j$ 的作用从下由平滑全格外延的 $F_x\Psi(\mathcal L)j$ 控制。Bernstein 表示给内截断项的绝对值至多 $C u(\lambda/C_1)\Psi(\ell^{-2})\le C'/C_1$，因为 $\Psi(\ell^{-2})\asymp1/u_\ell$。外截断项同理至多 $C/s_0$。因此 $[(P^*)^{-1}+\operatorname{diag}k]j\ge1/2$，正预解即得第一式。[格参照对平滑逆剂量的上盖 (7)](short-root-shell-return.md#必经过壳的短根可以有多薄)

对第二式，确定终端插值是 $v_s=v-(T-s)b S v$。比较两份共轭正预解的收缩，$v_s$ 与 $v-(1-s/T)(\operatorname{diag}k)S^*v$ 在二范数差 $O(\operatorname{poly}(T)R^{-\zeta_0})$；后一向量由第一式一致有界。原磁势平方跳对确定向量的上盖是 $C\Xi\|v_s\|_\pi^2$，输入钟及输出内积中的权 $b$ 均不超过一。对 $Z_s=(T_s-S_s)v_s$ 的 $b$ 范数求平方，漂移耗散非正；再用终端二次型误差等于 $\int_0^T E\|Z_s\|_{b,\pi}^2 ds$，给 (3)。也给出算子正性 $0\preceq S-E T_T\preceq S\preceq P$。[相同余图的终端插值 (2)](critical-short-magnetic-root.md) · [两近端与平方跳的平移上盖 (1)–(6)](magnetic-shell-noise.md)

## 第一处强钟地址的剩余一阶磁行和

用上述同一钟，也对向量 $\mathbf1$ 作 (3)。此时有
$$
 \begin{aligned}
 \langle b,S\mathbf1\rangle_\pi
   &=T^{-1}[1-\langle\mathbf1,S\mathbf1\rangle_\pi]\le T^{-1},\\
 E(b,b)&\le\langle b,Sb\rangle_\pi
       \le\langle b,(\operatorname{diag}k)^{-1}b\rangle_\pi
       \le T^{-1},\\
 \langle\mathbf1_{P_0},(E T_T)\mathbf1\rangle_\pi
   &\le\langle b,(E T_T)\mathbf1\rangle_\pi
       \le T^{-1}+C\sqrt{T\Xi}+o(R^{-\zeta_0/5}).
 \end{aligned}                                                          \tag{4}
$$
首式用 $S=P-P(\operatorname{diag}k)S$ 与 $P\mathbf1=\mathbf1$；第二式是正算子的逆序。最后只对误差双线性型用 $|E(b,\mathbf1)|^2\le E(b,b)E(\mathbf1,\mathbf1)$，并用 $E T_T$ 的逐项非负。故退出目的地之后的有界外正源至多付 $C A[T^{-1}+\sqrt{T\Xi}]$，所有首出都在同一份真实余域。

还须在饱和过的内胞保住实际磁量。对 $f$ 平台每个 $x$，在 $x+Q_{\theta\ell}$ 以 $G(x,y)$ 取近端。由六面镜像估计，固定小 $\theta$ 后至少一半端权的 $xy+\varnothing$ 完整根留在 $x$ 所在的小胞。对同一端权，其胞内站数均值至多 $C_\theta u_\ell$，因为一访的未归一和是 $\sum_{z\in\text{胞}}G(x,z)\sum_{y\in x+Q_{\theta\ell}}G(z,y)\le C u_\ell^2$，端权至少 $c_\theta u_\ell$。因而可同时保留固定正份额的端权使整根留胞且 $|K|\le C'_\theta u_\ell$。每个这样的实际端间根到终时避钟的权为 $\exp[-\sum_{z\in K}k_z/F_z]\ge c_{\theta,C_1}>0$。在 $x$ 上积分得
$$
                       \langle f,(E T_T)\mathbf1_I\rangle_\pi
                                 \ge c'\lambda.                       \tag{5}
$$
这里 $x,y$ 都是真有限磁端。开了有限内钟后不需要假设它们的中段重抽成另一枚自由根。

取外部非负平滑势 $\psi$ 的扫回有号源 $v^\#$。在共同 $Q_{7R}$ 内有 $P^*v^\#=(u/F)\psi$，而 $v^\#\le-c_2$ 于 $I$、在 $\operatorname{supp}\psi$ 外无正部，$\|v^\#\|_\infty\le C$。这使用正对数幂下参照的宏距跳率。将实际终端改为 $v=v^\#+(\operatorname{diag}k)P^*v^\#$，所以 $S^*v=P^*v^\#$。在强钟区及内胞，增加项为零。外测试有势或不在共同 $Q_{7R}$ 时，$k$ 一致有界，故 $\|v\|_\infty\le C$，仍有 $v\le-c_2$ 于 $I$、$v^+$ 只在 $Q_{2R}^c$。又 $\langle f,S^*v\rangle_\pi=0$。由 (2)、(3)，
$$
 |\langle f,(E T_T)v\rangle_\pi|
 \le |\langle f,(S-S^*)v\rangle_\pi|+\sqrt{E(f,f)E(v,v)}
 \le o(\lambda)+C T\sqrt\Xi ,
$$
其中 $E(f,f)\le\langle f,Pf\rangle_\pi\le C$，$\|f\|_\pi\le C/\sqrt\lambda$，所有初始核误差为负尺度幂。[有限扫回及其负部 (2)–(3)](graded-separator-absorption.md#让精度源在固定立方内实现)

结合 (2)、(4)、(5) 与 $v$ 的符号，
$$
         c\lambda\le C\{ A/T+A\sqrt{T\Xi}+T\sqrt\Xi\}+o(\lambda).    \tag{6}
$$
取 $T=C_3 A/\lambda$，$C_3$ 足够大。若第二项付款，则 $\Xi\gtrsim\lambda^3/A^3$；第三项付款则 $\Xi\gtrsim\lambda^4/A^2$。因 $\lambda\asymp1/I_0$（常数含已预定 $\epsilon$），且 $I_0\le C A$，两者均给 (1)。这一选择的 $T$ 为真实可用的对数幂。

## 同一邻近窗的指数

在 (1) 可对每个大 $R$ 取 $\Xi=C D_R L_J$。具体地，对 $|i-j|\le R d^2$ 用磁壳噪声的近端上盖 $C\sqrt d(d^2)^{3/4}\le C d$。其余直到 $R$ 的二幂壳各付 $C(J_r/J)\sqrt{d\,d_{Cr}}\le C\sqrt{dD_R}$，固定倍数外的末壳由全窗 $d$ 支付。原反泡下盖 $d\gtrsim1/\log R$ 使全部这些 $r$ 都在 $D_R$ 覆盖中，壳数 $O(\log(e/d))=O_\alpha(L_J)$。无需另外抽向后纪录。再用
$$
 \eta_R\le C L_J^8(D_R/J)^{1/4}.
$$
若 $A,I_0$ 两者的非平凡上盖都大于一，(1) 给 $1\lesssim L_J^{37}J^{39/8}D_R^{17/8}$。若内项有界、外项大，则 $1\lesssim L_J^{13}J^{21/8}D_R^{11/8}$，更强；外项有界则 $\Xi\gtrsim1$。由此对每个充分大 $R$，
$$
 D_R\gtrsim_\alpha J^{-39/17} [\log(e+J)]^{-296/17}.                \tag{7}
$$
在同一稳对数振幅支，已证明原窗 $d_r^\square\asymp J_r/B_r\asymp1/\log r$。故此处 $D_R\lesssim1/\log R$，与 (7) 比较排除 $0<\alpha<17/78$ 的全尾双侧两点包络。端值的对数费用仍在。$\alpha=0$ 已由原有的三维超对数平方泡排除。这个推论涉及包络在全部充分大半径同时成立；一般边际的非高斯子列仍未解决。[原热分离上盖 (4)–(6)](reflected-source-escape-rate.md) · [相邻幂尺度振幅稳定时的精确四点 (10)–(12)](localized-magnetic-root-projection.md#两点振幅在相邻幂尺度可比时容许振荡)

## 逐条短路的六镜首出门槛

在原齐次普通零源上抽反射环境，再测试预先给定的有序简单路。单靠这种对每一条路、每个删边宿主都一致的首出步骤，原阈 $r^{3/2}/\Lambda_r^3\asymp u_r/J_r^2$ 已有几何限制。令镜半宽 $m$ 为 $[r,2r]$ 中任意整数，近面厚 $h\asymp r/\Lambda_r^4$（取与原首出相同的固定小系数），$\alpha>0$。取 $1\le A_r=o(\Lambda_r^4)$，令 $D=\lceil\sqrt r\,\Lambda_r^3/A_r\rceil$。在格面 $z=0$ 上造一条法向为第一坐标的简单路。从原点进至 $x_1\simeq r/2$，随后每隔 $D$ 格沿 $x_2$ 方向在 $[-r/4,r/4]$ 两端交替横穿，以法向短段相接，直到 $x_1=2r$。可先到第一段的一端再开始交替。总长 $O(A_r r^{3/2}/\Lambda_r^3)$，离其余候选外面始终有固定比例的 $r$ 余量。

记 $V_m$ 为在 $m-3h\le x_1\le m-2h$ 的全部完整横段站，$|V_m|\asymp rh/D$，因为 $h/D\to\infty$。对原 $x_1=m$ 折叠零源，$Z$ 计 $V_m$ 中实际附到该镜的格站。一访恰为 $q(2|m-x_1|)\asymp q(h)$；二访的协方差从上为 $C G(y,z)G(y,\theta z)$。后一式可由两附镜事件的折叠换色将四源磁量以上盖的三个 Wick 配对展开，并扣掉各自一访的乘积；近岸未附镜的双分量项在这个上盖中非正。在 $V_m$ 上 $G(y,\theta z)\le Cq(h)$。沿一条横线的 $G$ 行和有界；对相隔 $jD$ 格的另一线，同行和至多 $C\Lambda_r(jD)^{-1/2}$，故
$$
    EZ\asymp A_r,\qquad
    \sup_{y\in V_m}\sum_{z\in V_m}G(y,z)
        \le C(1+\Lambda_r\sqrt h/D)
        \le C(1+A_r/\Lambda_r^4),\qquad
    \operatorname{Var} Z\le C A_r(1+A_r/\Lambda_r^4).                \tag{8}
$$
参见[折叠四源中附镜的两个分量及其连通式 (1)–(2)](../../critical-3d-ising-free-tangent/work/folded-shell-gain.md)与[同一折叠真空的两访](../../critical-3d-ising-lorentzian/work/folded-vacuum-dirichlet.md)。于是 $A_r$ 固定时 $P(Z>0)\ge c>0$（可用二矩），$A_r\to\infty$ 时 $P(Z=0)\le C/A_r+C/\Lambda_r^4$。这两个估计对每个允许镜位一致。路在到达其中任一站以前，每个坐标都离六张镜大于 $h$。故 $Z>0$ 时，首出发生在远出口或根自身已附面，正是原逐路删除步骤计作失败的报告。有限个预抽镜位无法让增长的 $A_r$ 恢复高成功率；即使各镜相关，并界仍成立。这条简单路也可成为只保留其链边的宿主上的唯一有序骨架。在未改临界源测度上该路的概率没有由此下盖。要把原 $J_r^2$ 换为任意小幂，必须引入典型磁路的权、或用超出这次逐路首出的联合信息。

## 在幂窗振幅可比时逐半径保留原泡

令 $W(r)=r^{3/2}q(r)$。若 $W$ 在每个充分大 $[\sqrt R,R^2]$ 上的最大最小比有一致上盖，令 $L=\log\log(10+R)$。在每个大半径，(1) 仍给
$$
 d_R\ \ge\ c J_R^{-39/17}L^{-296/17},\qquad
 J_R^{56}\ \ge\ c B_R^{17}L^{-296},\qquad
 W(R)\ \ge\ c(\log R)^{17/78} L^{-148/39}.                            \tag{9}
$$
这里的半径是一个预定的格尺度。说明上述同钟论证中所需的输入。由[同一几何内的真实热分离与谱带 (9)](reflected-source-escape-rate.md#两点振幅在幂尺度可比时的逐半径下盖)，近远两段的首出核仍分别由 $I_0,A$ 支付，$\Xi\le C L d_R$、$\eta_R\le C L^8(d_R/J_R)^{1/4}$，并且原磁谱在固定距工作盒的负势有正常数下界。$J_R$、$1/d_R$ 至多为固定对数幂。因 $I_0$ 所选全部胞宽在 $R/(\log R)^C$ 以上，$u_\ell$、$u_{\theta\ell}$ 及胞内所有短磁腿的规范与其原尺度的比在 (2)、(5) 使用处有统一常数。台阶导数 $\Psi(\ell^{-2})\asymp 1/u_\ell$ 和 $C_*$ 的幂误差均在同一真实谱上。这些已覆盖 (1)–(6) 的剂量、出口、剩余行和与负势端插值所需的全部单尺度界。因此在 (7) 的代数中以 $(d_R,L)$ 替 $(D_R,L_J)$，得到 (9) 首式；费用较小的一种括号选择给更强下盖。余两式分别由[原磁窗上盖 $d_R\le C J_R/B_R\le C/\log R$ (11)](localized-magnetic-root-projection.md#两点振幅在相邻幂尺度可比时容许振荡)和 $W(R)\asymp\sqrt{J_R}$ 得到。
