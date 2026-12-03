# 两硬壁的热积分与自由出口磁化

记 $I_R=\log(Z_{++}/Z_{+-})$，两个配分函数的硬端、格域及实际最近邻键均相同，只有一端的符号不同。本页估计原格有限尺度的 $I_R$。立方环带的两个面半径与间距均为 $R$ 的固定正倍数；矩形柱取自由侧壁，两个横断面为硬端。环带可直接使用[同一半径的壳磁质量与无实开路判据 (6)](wired-crossing-mass.md)。

## 均匀热路径上保留每条单臂的最后一段

令 $b(r)$ 为三维临界全正边界立方盒的中心磁化，$b(0)=1$。令 $L(\lambda)$ 为齐次亚临界逆温 $\lambda$ 的锐长度，采用 Duminil-Copin–Panis 的固定收缩阈值。设 $A,B$ 为真实钉面。把全部边的共同耦合从零增加到 $\beta_c$。固定 $\lambda$ 时，$m^A_\lambda(x)$ 表只保留 $A$ 上正钉、$B$ 的符号约束撤去的单端磁化，可用删除 $B$ 原站得到的单端图，也可用补回物理图的较大上盖。已有双副本分歧域展开在每条物理键给

$$
 0\le \partial_{J_{xy}} I\le 2\big[m^A_\lambda(x)m^B_\lambda(y)
                              +m^A_\lambda(y)m^B_\lambda(x)\big].      \tag{1}
$$

其中两域各自的接触事件在给定重叠后独立，其概率随重叠方向相反，重叠律的 FKG 允许分开两边。每边的实际概率等于相应端号的磁化差的一半，Ding–Song–Sun 可撤去另一个端的背景场。对于终端内部只产生常数的边，导数为零。[逐键的原单端乘积上盖](../../critical-3d-ising-spde/work/wired-exterior.md) · [整条实温度路径上的两域接触](../../critical-3d-ising-free-tangent/work/perforated-wall-flow.md)

设 $d=\operatorname{dist}_\infty(x,A)$，在整格上把同一套 $A$ 钉为正，其余场为零，以 GKS 上盖单端图。若 $d$ 比 $L(\lambda)$ 大足够多，选直径 $O(L(\lambda))$、自由磁通量 $\varphi_\lambda(S)\le1/2$ 的锐长度见证集。以每个当前根为中心平移这套见证，对根至硬端的磁腿作 Simon–Lieb 切割，下一批根离原根至多 $C(1+L(\lambda))$，系数之和至多 $1/2$。只进行 $\lfloor c d/(1+L(\lambda))\rfloor$ 次。所得全部末根仍距 $A$ 至少 $d/2$，因而每处可由普通加边界小盒及温度单调性上盖为 $b(\lfloor d/3\rfloor)$。在其余小距离直接取此界。两端独立使用即得

$$
 m^A_\lambda(x)\le C b(\lfloor d/3\rfloor)
                 \exp[-c d/(1+L(\lambda))] .                        \tag{2}
$$

原有限域侧边或被撤去的另一硬端若接近 $x$，上述扩域只用于单端上盖，故不会在切割中变成新的正壁。每次切割都在离 $A$ 有空隙的齐次区域。与从根一步付 $O(R^2)$ 个边界站不同，(2) 在最后仍读取真实单臂幅度。[锐长度及点态界](https://arxiv.org/html/2404.05700v2#S1) · [正边界的有限集切割](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/thermal-compensation.md)

写 $l$ 为环带厚度，$l\asymp R$，两个圆整误差吸入固定常数。距内壁或外壁的每一格层有 $O(R^2)$ 条始发物理键，两种距离的和至少 $l-O(1)$。柱中相同计数为横截面面积 $|\Gamma|$，$l$ 取柱高。将 (1) 沿完整路径积分，初始 $I(0)=0$，得到

$$
 \begin{split}
 I_R&\le C R^2 \mathcal T_l
          \sum_{j=0}^{l} b(\lfloor c j\rfloor)b(\lfloor c(l-j)\rfloor),\\
 \mathcal T_l&=\int_0^{\beta_c}\exp[-c l/(1+L(\lambda))],d\lambda .
 \end{split}                                                         \tag{3}
$$

柱的第一行以 $|\Gamma|$ 换 $R^2$。该上界包括了贴着硬壁的原键，那里其中一根臂可为一。对固定比的立方环带，它在[壳质量测量](wired-crossing-mass.md)所用的同一图和同一 $R$ 成立。

## 实际热宽度和边际幅度

沿用 $u_r=\chi_r, H_r=u_r/r^{3/2}, B_r=\sum_{Q_r}G_c^2,P_r=r^{-1/2}\sum_{k\le r}(k+2)G_c(ke_1)$，置 $K_r=1+H_r(1+P_r)$。在三维有

$$
                 \mathcal T_R\le C B_RK_R/u_R .                      \tag{4}
$$

若 $L(\lambda)\ge r$，则在 $\lfloor c r\rfloor$ 可用真实亚临界点态下界，其分母至多 $C[u_r+r^{3/2}P_r]$。由 MMS 将相应点态下盖在一个内盒求和，得 $V=\chi(\lambda)/u_r\ge c/K_r$。写 $t=(\beta_c-\lambda)u_r$，原热宽度界 $V\le C[B_r/t+(H_r^2/t)^2]$ 与 $H_r^2\le C B_r$ 给 $t\le C B_rK_r$。对于远离临界的有界 $r$，增大常数足够。接着用 $\int_z^\infty e^{-s}ds=e^{-z}$ 将 $\mathcal T_R$ 写为按 $e^{-s}ds$ 叠加的 $1+L\ge cR/s$ 温段宽度。对 $s\ge1$ 取 $r\asymp R/s$，$B_r\le B_R$、$K_r\le C(1+s)^2 K_R$ 与 $u_R/u_r\le C(1+s)^2$ 分别由定义、正性及滑动红外给出。指数权有全部多项式矩；$0<s<1$ 用 $r\asymp R$，$s\gtrsim R$ 用总宽度 $\beta_c$。这就得到 (4)。证明使用锐长度本身，纵向指数长度的反向可比性没有进入。[齐次真实热宽度与 DCP 应用 (3)–(4)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

在 $p_*=3/2$，已有全尺度 $b(r)\le C r^{-3/4} B_r^{9/4}$。将 $B_r\le B_R$ 代入，$\sum_{j=0}^{l}(1+j)^{-3/4}(1+l-j)^{-3/4}\le C l^{-1/2}$。同一热路径对每个充分大半径给

$$
          I_R\le C B_R^{11/2}K_R/H_R=R^{o(1)} .                     \tag{5}
$$

固定倍率的 $u,B,P$ 可在 (3)–(5) 中用 $C R$ 作统一上截止；MMS 与固定倍率质量比较使这些数量在 $R,CR$ 间相差至多固定倍数（平方泡的外壳由内层同数目的点上盖）。实际三维临界模型有 $B_R/\log R\to\infty$；若 $q(r)=r^{-3/2}\ell(r)$ 正则变化，则 $\ell(r)\to\infty$。在此实际正则分支，对任意 $\epsilon>0$ 有

$$
   \mathcal T_R\le C_\epsilon R^{-3/2}B_R\ell(R)^{1/2+\epsilon},
       \qquad I_R\le C_\epsilon B_R^5\ell(R)^{1+\epsilon}.           \tag{6}
$$

先取 $s$ 使 $u_s\asymp v=\chi(\lambda)$。用原锐长度的点态下界，可在 $r\asymp L(\lambda)$ 读 $v\ge c r^3G_\lambda(re_1)$。该点态界分母中的轴向加权和在 $s$ 内受 $C\sqrt s P_s$ 上盖，在 $s$ 外受 $Cv/s$ 上盖；前一种截断仅在 $r\gtrsim s$ 时需要。因 $P_s,H_s\asymp\ell(s)$，得到 $r^3\le C v[v+r(\sqrt s P_s+v/s)]$，即 $L(\lambda)\le C s\ell(s)$。若 $L(\lambda)\ge R$ 且 $s\le R$，则 $R/s\le C\ell(s)$；Potter 比较给每个 $\epsilon'>0$ 均有 $\ell(s)\le C_{\epsilon'}\ell(R)^{1+\epsilon'}$。又 $v\gtrsim s^{3/2}\ell(s)\gtrsim R^{3/2}/\sqrt{\ell(s)}$；若 $s>R$，$v\gtrsim u_R$ 已够。因此 $v/u_R\ge c_{\epsilon'}\ell(R)^{-3/2-\epsilon'}$。如 (4) 使用 $V\le C[B_R/t+(H_R^2/t)^2]$，得到所需温宽上盖；$H_R^2\le C B_R$ 使第二项可吸收。在 $R/s'$ 代替 $R$ 时，$\ell(R/s')$ 的 Potter 放大仅为 $s'$ 的固定幂，故同样可对指数壳积分，得到 (6) 首式。

最后 $B_r$ 在正则边际也是慢变，$b(r)\le C_{\epsilon'}r^{-3/4}B_r^2\ell(r)^{1/4+\epsilon'}$ 来自已有的正则单臂界。对 (3) 中两个因子用 Potter；$3/4<1$ 保证两端的卷积可积，所得和至多 $C_{\epsilon'}R^{-1/2}B_R^4\ell(R)^{1/2+3\epsilon'}$。取足够小的 $\epsilon'$ 得 (6) 次式。上述原硬端上盖均容许发散。若在同尺度正壳质量增长子列上 (3) 用实际单臂与热积分算出的右侧有界，则可直接应用既有计数结论。[实际边际振幅必须增长](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md) · [边际单臂上盖 (1)–(2)](boundary-marginal.md) · [固定壳质量的非高斯判据 (6)](wired-crossing-mass.md)

## 反射柱的硬端只付一枚自由出口单臂

取任意有限自由横截面 $\Gamma$，原格柱为 $\Gamma\times\{-n,\ldots,n\}$，两端整层钉为 $+$ 或 $-$。设 $\Pi=\Gamma\times\{0\}$。写 $K_+(\eta)$、$K_-(\eta)$ 为从固定左端传到中面符号 $\eta$ 的半柱实际权，包含中面水平相互作用的半份。反射对称给 $K_- (\eta)=K_+(-\eta)$，完整 $+-$、$++$ 两种中面概率分别正比于 $K_+K_-$ 和 $K_+^2$。定义

$$
 F(\eta)=\log [K_+(\eta)/K_-(\eta)],\quad
 b_i^*=\tfrac12\sup_{\eta_{\Pi\setminus i}}[F(\eta^{i,+})-F(\eta^{i,-})].
$$

$F$ 奇且递增，后者由铁磁半柱端点与中面一起的边际格条件得到。令 $M_i$ 为真正 $++$ 整柱中面磁化，$G^{\rm f}_\Pi$ 为撤去两硬端施场后整柱的零场自由中面磁协方差（亦可在完整自由柱上再用域单调性上盖）。有

$$
  I_{2n,\Gamma}\le\min\left\{\sum_i b_i^* M_i,
                       \tfrac12 (b^*)^{\mathsf T}G^{\rm f}_\Pi b^*\right\},
  \qquad b_i^*\le 2\operatorname{atanh}(\tanh\beta_c\;s_i).         \tag{7}
$$

这里 $s_i$ 是从 $-n$ 的整层正钉出发，在 $-1$ 层横坐标 $i$ 处的磁化，**整个中面都删去**，其余侧壁和 $-1$ 层物理出口均为自由。这是只含一个硬端的半柱测量。

确实，令 $\mu$ 为真实 $+-$ 中面律，$L(\eta)=\sum_i b_i^*\eta_i$。$\mu$ 翻号对称且 FKG，$L-F$ 奇且递增。$I=\log E_\mu e^F$。对 $(1-t)L+tF$ 插值，$E_\mu[(L-F)e^{(1-t)L+tF}]\ge0$，由 FKG 和 $E_\mu(L-F)=0$。故 $I\le\log E_\mu e^L$；沿正向中面场用 Ding–Song–Sun 的任意场截断二点比较，$L$ 系数非负且起始均值零，得到 (7) 中的二次型。又 $e^{F-I}$ 为 $++$ 相对于 $+-$ 中面律的密度，由相对熵非负有 $I\le E_{++}F$。$++$ 中面随机支配 $+-$ 中面，故 $E_{++}(L-F)\ge0$，得另一上盖。两步都保留中面原有的全部水平键。[任意场截断磁响应](https://arxiv.org/abs/2107.09243)

为证 $b_i^*$ 的上盖，固定其它中面站，放开末站 $i$ 及整张左端的共同符号 $a$。其二自旋有效权写作 $\exp(J a\sigma_i+h_a a+h_i\sigma_i)$，$J\ge0$。对固定的其余中面符号，$F$ 随 $i$ 翻号的差为 $4J$。在 $i$ 加补偿外场使它的有效单体场归零，$a=+,-$ 时 $i$ 的均值相差 $2\tanh J$。Ding–Song–Sun 对共同背景场的比较，把它上盖为撤去其余已固定中面站及全部补偿、背景场后的 $2G(a,i)$。这一图中 $i$ 与内半柱之间只有一条原法向键，其中面水平邻站全部已经删去，故 $G(a,i)=\tanh\beta_c\,s_i$。中面原水平边若直接作用于 $i$ 只给旧条件场，亦随之撤去。[二端赔率的真实删点比较](../../critical-3d-ising-free-tangent/work/perforated-wall-flow.md)

在 (6) 的实际正则振幅分支，截面边长 $W$ 与 $n$ 固定可比，MMS 及慢变幂和给中面自由零场每行和至多 $C W^{1/2}\ell(W)$。因而只要同一真实半柱有 $\sum_i s_i^2\le C/[W^{1/2}\ell(W)]$，则同一固定比例的柱上 $I$ 有界。不作正则假设时，可直接以该零场截面上实测最大行和的倒数为门槛。单端自由出口的这个平方和上盖仍待证明。若用柱形替代闭合环带，应用多源计数还需在该物理柱中保证选定两磁窗的归一交叉质量；环带 (5)–(6) 本身无需这种几何更换。

## 同一立方环带上的两张自由出口

在原硬壁 $A,B$ 之间按顺序放两张完整物理分隔面 $\Sigma_A,\Sigma_B$，可重合，也可彼此及距硬端均有 $cR$ 间距。分别隔开的两个端侧组件只经各自分隔面和中部相接。将 $A$ 一侧积分，写 $K_{A,+}(\eta),K_{A,-}(\eta)$ 为给定该侧出口符号 $\eta$ 后，硬壁固定为两种符号的真实权；定义 $F_A=\log(K_{A,+}/K_{A,-})$。$F_B$ 类推。中间带的权在以下各比值中共同保留。定义

$$
 b_i^A=\tfrac12\sup_{\eta_{\ne i}}[F_A(\eta^{i,+})-F_A(\eta^{i,-})],
 \qquad L_A=\sum_{i\in\Sigma_A} b_i^A \sigma_i,
$$

另一面记 $b^B,L_B$。以 $G^{\rm f}$ 表撤去两硬端施场后的原自由域二点，两腿间的全部真实物理键保留。有

$$
 2I_R\le \sum_{i\in\Sigma_A,j\in\Sigma_B} b_i^A G^{\rm f}(i,j)b_j^B,
 \qquad b_i^A\le2\operatorname{atanh}s_i^A,\quad
                 b_j^B\le2\operatorname{atanh}s_j^B .                \tag{8}
$$

这里 $s_i^A$ 在 $A$ 侧子图将 $\Sigma_A$ 上除 $i$ 以外的所有站都真实删掉，仅在 $A$ 给正边界后测量 $\sigma_i$。$s_j^B$ 同样只用 $B$ 侧。它们均至多 $\tanh(6\beta_c)<1$。平直面时，(7) 的 $s_i$ 是法向相邻内站，(8) 的 $s_i^A$ 则已经含最后一根只通内站的法向键。在立方棱角，无需把最后一段化为单键。

为证，令 $\mu$ 为两个硬端都钉负时的真实中部边际。在此同一概率下，精确有

$$
 e^{2I_R}=\frac{E_\mu e^{F_A+F_B}}{E_\mu e^{F_A}E_\mu e^{F_B}} .
$$

在一个端侧图同时保留其释放壁符号和出口，边际的铁磁格条件使 $F_A,F_B$ 均递增，$L_A-F_A,L_B-F_B$ 由定义递增。将 $\mu$ 乘 $e^{F_A}$ 并归一，所得就是 $+-$ 硬端的中部边际，仍为 FKG。再乘递增权 $e^{L_A-F_A}$ 并归一会增大 $e^{F_B}$ 的期望。因此该交叉比将 $F_A$ 换为 $L_A$ 后只增大。第二步换 $F_B$ 用的是原 $-+$ 边际的 FKG，此时被比较的递增观测是 $e^{L_A}$。最终上盖为两线性源在 $\mu$ 上的交叉比。取对数，对两源从零到一分别积分，得到完整 $--$ 原图在实际所加两中面场下的跨面截断协方差。Ding–Song–Sun 逐项用物理零场二点上盖，因 $b_i^A,b_j^B\ge0$ 得 (8) 的第一式。其余两式在各端侧重复 (7) 的二端赔率与背景场比较。

也可只在线性化一侧后积分该侧的场强。当另一硬端从负变正时，任意共同中面场下的影响受只在另一端取正钉时的单端磁化的两倍上盖，由同一任意背景场比较得到。譬如记 $m^B(i)$ 为撤去 $A$ 背景、在整张物理域由 $B$ 单独诱导的磁化，则 $I_R\le\sum_i b_i^A m^B(i)$；交换 $A,B$ 也成立。

分隔面若有 $cR$ 间距，由 MMS 得 $G^{\rm f}(i,j)\le q(\lfloor cR\rfloor)$，$q(n)=G_c(ne_1)$。两张立方壳的面积均 $\asymp R^2$。令 $\bar s_A,\bar s_B$ 为上述真实自由出口磁化各自的面平均，得到同一固定比环带的直接输入

$$
                      I_R\le C R^4 q(\lfloor cR\rfloor)\bar s_A\bar s_B.     \tag{9}
$$

取处于[壳磁质量 (4)、(6)](wired-crossing-mass.md)原环带内部的两张这样的壳即可。若正壳质量增长子列上有 $\bar s_A\bar s_B\le C/[R^4q(\lfloor cR\rfloor)]$，两壁即有有界代价；正则 $q(r)=r^{-3/2}\ell(r)$ 分支只需两个面平均的乘积为 $O(R^{-5/2}/\ell(R))$。此处仅计两个不同的完全自由出口，在它们之间只用普通零场二点。与[逐站恢复孔洞的双壁接触](../../critical-3d-ising-free-tangent/work/perforated-wall-flow.md)相比，(8) 一次删尽各端侧的其它出口站，中央磁传播则在未穿孔图上支付。这个单端表面磁量仍无达到 (9) 所列强度的原格定理。

现有定理也给出这条传递的反向几何后果。在任何仅要求当前 $P_R\le A<\infty$ 的无界半径列上，原磁场沿该列为归一的无质量 GFF，故原宽窗的 $d_R\to0$。归一普通二点趋库仑核，排除了原点接触质量，因而 $u_{2R}/u_R\to4$。同尺度有 $R^{3/2}q(\lfloor cR\rfloor)\le C_A$。于是 (9) 与真实环带的无穿越下界共同迫使

$$
        R^{5/2}\bar s_A\bar s_B
                \ge c_A/d_R-C_A\longrightarrow\infty .              \tag{9a}
$$

这是在允许出现的单尺度有界费用列上的原单端表面约束，不假定整个轴向尾部有常数振幅。这样的列在对数时间中稀少，其存在没有在这里预设；已知的高斯结论在该列本身排除了有界 $I_R$。[单尺度有界费用的库仑场、无接触和轴向幅度](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)

在自由侧壁窄柱，两张分隔面距 $d$ 时，(8) 的自由二点亦受无限长同截面自由柱的零场二点上盖。令 $\Delta_\Gamma$ 为其奇自旋转移隙，对正权 $b^A,b^B$ 有

$$
 2I\le e^{-d\Delta_\Gamma}
   \sqrt{\operatorname{Var}^{\rm cyl}_0(L_A)\operatorname{Var}^{\rm cyl}_0(L_B)} .   \tag{10}
$$

这是在真实柱的平稳奇扇区上对左右面磁向量作 Cauchy–Schwarz。另一个完全原格的窄柱界可将两硬端的有限场直接在整条自由柱上作交叉压力的两重积分，用 DSS 上盖全部端面边对的零场传播。柱宽为 $W$、长为 $L$ 时有 $I\le C W^4 q(\lfloor L/2\rfloor-2) e^{-cL\Delta_\Gamma}$：对每对相对的端内邻位留半数格步用于奇隙，左右其余四分之一格步的平方范数至多为对应的全格临界自旋两点。令 $M_W=2+\max_{j\le W^C}j^{3/2}q(j)$，固定 $C$ 足够大。在 $p_*=3/2$，自由柱热迹的隙界给 $\Delta_\Gamma\ge c/[WM_W^2\sqrt{\log(2+W)}]$（对较大多项式截断取 $M_W$ 只会放宽上盖）。因此在 $L\ge C_0 WM_W^2[\log(2+W)]^{3/2}$ 时硬端真实费用有界，$C_0$ 取足够大。在固定宽高比上，这个窄柱结论仍须由 (7)–(9) 类型的端面振幅读数补强。[真实自由柱的隙及端点振幅依赖](../../critical-3d-ising-lorentzian/work/endpoint-cylinder-pressure.md)
## 两枚普通正盒单臂相乘所需的最低费用

在 $u_{2R}-u_R\ge\eta u_R$ 的实际尺度，令 $\beta_R$ 保留半数临界壳质量、$d_R^{(L)}$ 为相应固定大窗的临界归一缺口。壳增长只需在该尺度成立。用厚度 $l\asymp R$ 的固定比例环带，取几何使 (3) 中两枚末段单臂的半径都不超过 $R$。即使在 (2) 对最后一段用当时的 $b_\lambda$，仍有如下**对这一上盖表达式的下界**：
$$
 R^2\!\int_0^{\beta_c}\!\!
 e^{-C l/(1+L(\lambda))}
 \sum_{j=0}^l b_\lambda(\lfloor c j\rfloor)
                b_\lambda(\lfloor c(l-j)\rfloor)\,d\lambda
 \ \ge\ c_\eta
     \frac{(\beta_c-\beta_R)u_R}{d_R^{(L)}} .                        \tag{11}
$$
取 $\lambda\in[\beta_R,\beta_c]$。该温段保住固定份额的壳质量，原轴向指数长度 $\xi_{\rm ax}(\lambda)\ge c_\eta R$，故锐长度 $L(\lambda)\ge c'_\eta R$；在临界端按无穷取值。中央正比例的 $j$ 中，两枚普通正盒单臂都至少是 $b_{\beta_R}(R)$。单截断给 $b_{\beta_R}(R)^2\ge c_\eta u_R/[R^3d_R^{(L)}]$。只积这些半径和温度就得 (11)。在仓内热窗刚性所覆盖的 $p_*\ge6/5$ 分支，$(\beta_c-\beta_R)u_R\to\infty$。因此无论能把普通正盒单臂本身算得多准，(3) 中这样相乘的预算都无法在这些增长步给出常数上盖。原两壁相邻的真实分歧事件、只由一侧硬壁激发的自由出口，以及两温辅助图中的共同中继仍可远小于这个乘积。这是对 (3) 这一处配平的限制。[半壳温度、普通单臂及无对数长度下盖](arm-scale-return.md#新高区段中保留一半壳质量的温度) · [原有限宽热窗刚性](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md) · [相同环带的联合接触费用](annular-wall-budget.md#两个磁均值的乘积在新高步上的实际大小)
