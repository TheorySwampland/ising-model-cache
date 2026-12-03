# 折叠源在多层磁容量上的供应与单侧切断费用

令 $q(l)=G(le_1)$，$p_*=\liminf(-\log q(l))/\log l$。在 $p_*<3/2$ 的三维原模型中，存在无界外尺度 $R$，使得以 Duminil-Copin–Panis 的裸反射和抽边及真折叠源后，有固定正概率出现如下情形：同一份避面源分量在 $c\log R$ 个不同的二幂环上都有与该环同阶的磁容量。一份独立的镜端有源加真空磁分量有固定正概率在其中 $c'\log R$ 个环里遇到它。第二节把真正需要的**切断**费用写在逐层穿孔的 FK 半图内。这一费用还有多尺度上盖；从相遇供应到切断仍有缺口。

## 原折叠源的局部二矩

采用关于 $z_1=R$ 的对称自由耗尽，反射记为 $\theta$。取原键 $x\sim y$，$x,y$ 在近侧，$a=0$。写 $g_{uv}=G(u,v)$，$k_{uv}=G(u,\theta v)$，$d_z=g_{az}-k_{az}$。原试验先以 $\beta_c d_x k_{yy}$ 选定向键，再取一份 $ax$ 有源整数电流，条件于其折叠源分量避面。$S^-$ 表示这个分量在近侧的顶点，$S=S^-\cup\theta S^-$。各有限图用同图二点作权，固定 $R$ 后自由耗尽。全格裸权总和记为 $D_R$。已有原式给 $D_R\,E[G_{\Lambda-S}(y,\theta y)/g_{y,\theta y}]\ge c$，并有 $\limsup\log D_R/\log R=3-2p_*$。[原通量与指数，式 (4)、(6)](../../critical-3d-ising-lorentzian/work/endpoint-axial-window.md) · [Duminil-Copin–Panis，式 (2.23)–(2.28)](https://arxiv.org/html/2404.05700v2#S2.SS2)

对 $d_x>0$ 的键，$P_x$ 为上述条件源律。任意三个近侧点 $x,z,w$ 满足
$$
 \begin{split}
 g_{zx}d_z-g_{az}k_{zx}
     &\le d_x P_x(z\in S^-)\le g_{zx}d_z,\\
 d_xP_x(z,w\in S^-)
     &\le g_{zw}(d_z g_{wx}+d_w g_{zx}).                         \tag{1}
 \end{split}
$$
在无源电流中折叠，先揭出全部附面点，剩余近半图为 $L$，记 $g_L$ 在孔上补零。改成避面 $ax$ 源使揭示权乘 $g_L(a,x)/d_x$。给定揭示，两张余图上的电流分别为 $ax$ 源和真空。于是 $d_xP_x(z\in S^-)=E[g_L(a,z)g_L(z,x)]$。用 $E g_L(u,v)=g_{uv}-k_{uv}$ 及 $0\le g_L\le g$ 得首行。给定 $L$ 的两访上盖为 $g_L(z,w)[g_L(a,z)g_L(w,x)+g_L(a,w)g_L(z,x)]/g_L(a,x)$。乘回偏置后仅对每项中含 $a$ 的腿取精确期望即得第二行。[揭面后源、真空的分解](../../critical-3d-ising-lorentzian/work/folded-vacuum-dirichlet.md) · [同分量一访及两访](../../critical-3d-ising-lorentzian/work/interior-point-correlation.md)

取 $p_*<a_0<3/2$，选 $r_0=2^n$ 为 $2^{ja_0}q(2^j)$ 的前缀纪录。可有无界的这类 $n$，使在 $j\le n-O(1)$ 的纪录层组成的集合 $\mathcal G_n$ 满足 $|\mathcal G_n|\ge c n$。实则对数序列的单步增长至多 $a_0\log2$；它的平均增长率的上极限为 $(a_0-p_*)\log 2>0$。在达到此上极限的前缀内取最高点，再数创造新最高点的正增量即得。由轴向单调，二幂与整数定义的 $p_*$ 相同。各纪录 $r=2^j$ 满足
$$
  \chi_{4r}\le C r^3q(r),\qquad B_{4r}:=\sum_{z\in Q_{4r}}G(z)^2\le C r^3q(r)^2 .
                                                                  \tag{2}
$$
内侧二幂壳由 $q(2^{-i}r)\le 2^{a_0 i}q(r)$ 及 MMS 支付；半径 $r$ 至 $4r$ 的壳由单调性支付。

固定充分大的整数 $K$，置 $R=Kr_0$。滑动红外及 (2) 给 $q(Kr_0)\le C q(r_0)/K$，其中 $C$ 与 $K$ 无关。每个**固定** $A\ge1$ 又有 $q(\lceil A r_0\rceil)\ge c_{a_0,A}q(r_0)$：时间转移使轴向序列对数凸，$q(r_0)/q(r_0/2)\ge 2^{-a_0}$，后续每一段 $r_0/2$ 的衰减均不超过这段。取标记 $x\in[r_0/4,r_0/3]\times[-r_0/32,r_0/32]^2$，只需保留 $y=x+e_2$。对 $|z-x|_1\le r_0/16$，MMS 及以上两界给 $g_{az}\asymp q(r_0)$、$d_z\asymp q(r_0)$、$k_{zx}\le C q(r_0)/K$，而 $g_{zx}\ge q(r_0)$。令 $K$ 预先大到 (1) 的扣除至多为其主项的一半。又 $k_{yy}\asymp_K q(r_0)$。所以这些键合计裸权至少 $c_K r_0^3q(r_0)^2$。原反射和的上盖为 $C q(\lfloor R/4\rfloor)[\chi_R+R\sum_{l\le R}(l+2)q(l)]$；由纪录及 $a_0<2$，整个 $D_R\le C_Kr_0^3q(r_0)^2$。上述几何在原抽边律中占固定正份额。[滑动红外，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6) · [反射和原上盖](https://arxiv.org/html/2404.05700v2#S1.SS1)

对 $j\in\mathcal G_n$，令 $r=2^j$、$A_j=\{r/4<|z-x|_\infty\le r/2\}$；丢弃固定个靠近外端的层及最小几层。留足 $|z-x|_1\le r_0/16$。$g_{zx}\asymp q(r)$，由 (1) 得一访 $\asymp q(r)$、两访至多 $Cq(r)G(z,w)$。令 $U_j=S^-\cap A_j$，对非空集定义 $\operatorname{cap}_G(U)^{-1}=\min_{\lambda\in\mathcal P(U)}\sum\lambda_z\lambda_wG(z,w)$。有
$$
 P_x\{\,|U_j|\ge c r^3q(r),\quad q(r)\operatorname{cap}_G(U_j)\ge c\,\}\ge c.       \tag{3}
$$
的确，$E|U_j|\gtrsim r^3 q(r)$，$E|U_j|^2\lesssim r^3q(r)\chi_{4r}$。Paley–Zygmund 给第一项。对未归一的均匀荷，能量的期望至多 $C r^3q(r) B_{4r}$。Markov 选足够大的固定截断，和第一事件相交，再把荷归一，用 (2) 得第二项。因判据数有界于 $|\mathcal G_n|$，对 (3) 求和可得同一个 $S^-$ 以固定正概率在 $c|\mathcal G_n|$ 层同时满足它。

还可在同一个原图中，独立于 $S^-$，抽一份 $y,\theta y$ 源加真空的完整磁分量 $C$。对每个满足 (3) 的集合取其平衡荷 $\lambda$。上述位置比较使 $G(z,y)\asymp q(r)$、$G(z,\theta y)\asymp_K k_{yy}$。由同一访、两访公式，$Z=\sum_{z\in U_j}\lambda_z\mathbf1_{z\in C}$ 满足 $EZ\ge c q(r)$、$EZ^2\le C q(r)/\operatorname{cap}_G(U_j)$。因此 $P(C\cap U_j\ne\varnothing\mid S^-)\ge c$。再计一次层数即得同一 $C,S^-$ 在 $c'\log R$ 层相遇的联合正概率。这里的 $C$ 包含独立真空。临界四维自由标度的 $B_r/[r^4q(r)^2]$ 可以按对数发散，(2) 支付的正常数涉及严格的三维平方可积余量。

## 在平方临界端点计数不同的相遇环

即使 $p_*=3/2$，同一裸抽边与源记录及独立镜腿的联合律也有一个发散的环数下界。改取 $3/2<a_0<2$ 的纪录，$r_0=2^n$、$R=K r_0$ 以及占裸权固定份额的标记盒如上。$B_{4r}\lesssim r^3q(r)^2$ 此时可失效，但 (1)、纪录上的 $\chi_{4r}\lesssim r^3q(r)$、跨镜腿的控制及原标记盒的定价都继续成立。沿无界外纪录，存在常数 $c>0$，使
$$
   P\left(\#\{j\le n-O(1): S^-\cap C\cap A_j\ne\varnothing\}
                          \ge c\log(1+B_R)\right)\ge c .          \tag{3a}
$$
该陈述只用 $p_*\le3/2$ 以保证 $r^{a_0}q(r)$ 有无界纪录，且 $B_R\to\infty$ 由原模型临界泡图发散给出。原文定量下界 $B_{16r}^2\ge c\log r$ 使 (3a) 的环数至少按 $\log\log R$ 发散。[临界泡图，式 (1.42)](https://arxiv.org/html/2404.05700v2#S1.SS2)

置 $b_j=2^{3j}q(2^j)^2$、$T_j=1+\sum_{i\le j}b_i$。MMS 二幂壳比较给 $B_{2^j}\asymp T_j$，且 $b_{j+1}\le8b_j$。从纪录 $j$ 起至下一纪录以前，$b_i\le b_j2^{-(2a_0-3)(i-j)}$，这整个区间给 $\log T$ 的增量最多为 $C b_j/T_j$；此处用 $T_j\le9T_{j-1}$。求和及舍去首尾固定层给
$$
        \sum_{j\in\mathcal G_n}\frac{b_j}{B_{2^j}}
                        \ge c_{a_0}\log(1+B_R)-C_{K,a_0}.
$$
取偶、奇层中此和较大的一类 $\mathcal J$。条件于标记盒中的任一键，写 $I_j=|S^-\cap C\cap A_j|$。两份图独立，前节的一访和两访式给
$$
   E I_j\asymp b_j,\qquad E I_j^2\le C b_j B_{2^j},\qquad
   E I_j I_k\le C b_j b_k\quad (j<k,\ j,k\in\mathcal J).
$$
具体地，同环时逐对上盖为 $Cq(2^j)^2G(z,w)^2$。不同同奇偶环的间距至少 $2^k/8$，纪录使 $G(z,w)\le Cq(2^k)$，每份图的跨环两访上盖至多 $Cq(2^j)q(2^k)$。令 $Y_j=I_j/B_{2^j}$、$Z_j=\min(Y_j,1)$；由 Cauchy–Schwarz，
$$
 E Z_j\ge E\frac{Y_j}{1+Y_j}
        \ge \frac{(E Y_j)^2}{E Y_j+E Y_j^2}
        \ge c\frac{b_j}{B_{2^j}}.
$$
另一方面 $E Z_j^2\le E Y_j$，各异层用 $Z_jZ_k\le Y_jY_k$。所以 $E(\sum_{\mathcal J}Z_j)^2\le C[L+L^2]$，其中 $L=\sum_{\mathcal J}b_j/B_{2^j}$。Paley–Zygmund 及每个 $Z_j\le\mathbf1_{I_j>0}$ 证明 (3a)。截断一步很重要，否则一个壳的许多重复访问足以支付总量。所得仍然是裸抽样中的实际相遇；穿孔后的所有 FK 路都被切断的概率在下节单独计算。

## 逐层只检验一侧的真实切断

以下部分适用于不规则的磁二点。令 $1<p_*\le3/2$，选择
$$
 0<\kappa<\frac{p_*-1}{2-p_*}.
$$
原 $D_R\,EH_R\ge c$ 通量只保留 $|x|_\infty\ge R^\kappa$、$R-y_1\ge R^\kappa$ 的标记仍有正常数，$H_R=G_{\Lambda-S}(y,\theta y)/g_{y,\theta y}$。确实固定充分靠近 $p_*$ 的 $p<p_*$，用全格 $q(l)\le C(1+l)^{-p}$。根领圈裸权至多 $C R^{-p+\kappa(3-p)}$；镜领圈由 $G(a,x)-G(a,\theta x)\le C (1+R-y_1)q(\lfloor R/4\rfloor)/R$ 给出 $C R^{1-p+\kappa(2-p)}$，两者都趋零。令 $D_R^I$ 为保留的裸权，$\nu_R$ 为它所定的边及源记录概率。于是
$$
               c\le D_R^I E_{\nu_R}H_R,\qquad
               \limsup \log D_R^I/\log R\le3-2p_* .                \tag{4}
$$

固定一份记录。把 $S^-$ 的任意子集按预定或依赖该记录的方式分组为 $S^-_j$，例如以 $x$ 为中心向外的环。$J_{j-1}$ 是先前各组连同其镜像都已删除的对称图。只在有 $G_{J_{j-1}}(y,\theta y)>0$ 时计算本步。在 $J_{j-1}$ 的零场自由 FK 中条件于 $y\leftrightarrow\theta y$。保留镜面内的物理边。两半各自的边只用来确定镜面顶点及本方磁端的连通划分，分别记为 $\pi^-,\pi^+$。给定这两张划分及面内边后，两半内部独立。事实上完整簇数是两半不碰标记的内部簇数之和，加上两张划分与面内边的共同连接块数。最后一项只由揭示数据决定；条件中的磁端连通也由数据决定。对近半定义
$$
 b_j(\pi^-)=P\{\,y\text{ 在近侧 FK 边中避开 }S^-_j
                      \text{ 仍可抵达镜面}\mid\pi^-\,\},\qquad
 \ell_j=-\tfrac12\log E_{J_{j-1}}[b_j(\pi^-)^2\mid y\leftrightarrow\theta y].
$$
$y\in S^-_j$ 时 $b_j=0$。单侧条件内的 FK 律等价于在近半按内部簇数加权后指定该划分，因给定划分后其余拼接权为常数。

删除两侧同组顶点后，删图的自由 FK 在保留边上受原图随机支配。因此磁二点的比至多是原图条件连接后，仍有路径回避这对删除集的概率。每条成功路径在首次和最后一次抵达镜面处分别给出一侧的避让。给定划分后其概率至多两个单侧避让概率之积，再用镜面对称及 Cauchy–Schwarz。逐图得到
$$
 \frac{G_{J_j}(y,\theta y)}{G_{J_{j-1}}(y,\theta y)}
     \le E_{J_{j-1}}[b_j(\pi^-)^2\mid y\leftrightarrow\theta y],
 \qquad H_R\le \exp[-2\sum_j\ell_j].                              \tag{5}
$$
若某一步前后磁腿变为零则后续 $H_R=0$，直接适用乘积上盖（以后因子取一）。(4)–(5) 导出两个预算
$$
 c\le D_R^I E_{\nu_R}e^{-2\sum_j\ell_j},\qquad
 \limsup_R\frac{E_{\nu_R^*}\sum_j\ell_j}{\log R}\le\tfrac32-p_*,
 \qquad d\nu_R^*=\frac{H_R\,d\nu_R}{E_{\nu_R}H_R}.                \tag{6}
$$
后一式用 $D(\nu_R^*\Vert\nu_R)\ge0$。取有限对称外盒的公式后，可固定 $R$ 选耗尽序列使 (4) 的常数和裸权逼近其全格值，再取 $R$ 极限。涉及内部 FK 的判据可在每个充分大外盒建立。结论从 (4) 的有限体积版本同样推出，毋需先识别所有无限镜面划分。

第一层已有不依赖 $R$ 的实际损耗。将 $x$ 放入首个删除组，$|x-y|_1=1$，$y$ 的固定小立方盒完全在近侧原图内。固定盒外边后，若全磁端仍可能连接，可将 $y$ 的唯一开边指定为 $yx$，盒内其它所有不碰 $y$ 的边指定开通。盒去掉 $y$ 后仍连通，所以此修改保住磁端连接，同时迫使 $y$ 到镜面的每条路径都经过 $x$。由 FK 有限能，给定 $y\leftrightarrow\theta y$ 后该事件的概率至少 $c_{\beta_c}>0$；无须先指定镜面划分。于是 $E b_1^2\le E b_1\le1-c_{\beta_c}$，而 (6) 要求的是在越来越多环上的总费用。对端点 $p_*=3/2$，若 $\ell_j$ 是半径至多 $R^\kappa/4$ 的二幂环费用，(6) 使任一固定正比例对数区间中，随机均匀抽一层的费用在 $\nu_R^*$ 下趋零。采用既有的 $p_*<6/5$ 推论时，只要在反设下沿一列证明 $E_{\nu_R^*}\sum_j\ell_j/\log R$ 的下极限严格超过 $3/10$，即可结束原目标。[两个标量充分条件](../../critical-3d-ising-lorentzian/output/status.md)

(3) 在裸记录上支付了严格分支的容量与同一增广磁分量的反复相遇；(5) 读取的是先前各环已经删去的真实余图上，所有一侧磁路能否同时绕过下一环。证明仍需下盖这种切断，或在裸律中直接上盖 (6) 的指数平均。裸律下固定正概率出现很多好环，容许剩余记录主导该平均。

## 反射和相对历史泡图的小量窗口

(5) 的指数矩无需在所有尺度取得固定的 $R$ 负幂。在一倍率条件失败的分支，只要在下述历史泡图平坦的窗口中支付逆泡图的量级，便有矛盾。

简记 $D_n'=D_{2^n}$、$B_n'=B_{2^n}$。以 (3a) 的 $b_i$ 记各二幂平方质量，有
$$
 D_n'\le C\sum_{i=0}^n 2^{-(n-i)/2}b_i,\qquad
 \sum_{n=1}^N\frac{D_n'}{B_n'}\le C\log(2+B_N').                  \tag{7}
$$
确实，原 DCP 上盖中的 $\chi_{2^n}$ 至多 $C\sum_{i\le n}2^{3i/2}\sqrt{b_i}$，$J_{2^n}=\sum_{l\le2^n}(l+2)q(l)$ 至多 $C\sum_{i\le n}2^{i/2}\sqrt{b_i}$；原点与首个尺度并入常数。乘 $q(2^{n-2})\lesssim2^{-3n/2}\sqrt{b_{n-2}}$，对每项用 $2uv\le u^2+v^2$，即得第一式。第二式交换求和时以 $B_n'\ge B_i'$ 支付，再用 $\sum_i b_i/T_i\le C+\log T_N$。这是对未放松的原反射和与真实历史泡图的比较。[已有平方壳历史及尺度分数](../../critical-3d-ising-lorentzian/work/recurrent-bubble-window.md)

若 $p_*=3/2$，有 $B_N'=2^{o(N)}$。所以在密度一的一组二幂指标上 $D_n'/B_n'\to0$。由 (4)，在这组尺度上 $B_n'E_{\nu_R}H_R\to\infty$。反过来，在一组正上密度的尺度上证明 $E_{\nu_R}e^{-2\sum_j\ell_j}\le C/B_R$ 已足以排除这个端点；(6) 与 (7) 对任意截止的求和排除了正上密度。这个上盖是相对泡图的要求，端点时 $B_R=R^{o(1)}$。

其余不满足一倍率条件的分支也必有很长的定量窗口。首先，若对某个固定 $m$ 有 $\liminf_s B'_{s+m}/B'_s>1$，则原易感率满足一倍率条件。设尾部增量至少 $\delta B_s'$。MMS 给 $B_{s+m}'-B_s'\le C_m b_s$，故 $B_s'\asymp b_s$。Cauchy–Schwarz 给 $\chi_{2^s}^2\le C2^{3s}B_s'$，而内立方盒给反向比较。于是对固定大 $km$，
$$
 \frac{\chi_{2^{s+km}}}{\chi_{2^s}}
       \ge c\,2^{3km/2}(1+\delta)^{k/2}.
$$
以相邻二幂夹住任意半径，只损一个固定倍率比较常数，故选固定大 $k$ 即得严格一倍率增长。

因此若一倍率失败，则对每个 $m$ 均有 $\liminf_s B_{s+m}'/B_s'=1$。可取 $m\to\infty$、$s\to\infty$ 使 $B_{s+m}'-B_s'\le 2^{-m}B_s'$。对 $s+3\le i\le s+m$，在 $Q_{2^i}\setminus Q_{2^s}$ 中保留一枚体积 $c2^{3i}$ 的小盒，所有位移的 $\ell^1$ 长度都至多 $2^i$。故 $b_i\le C (B_{s+m}'-B_s')$。较早的 $\sum_{i\le s+2}b_i\le C B_s'$，由 $b_{i+1}\le8b_i$。代回 (7)，整段 $s+\lceil m/2\rceil\le n\le s+m$ 都有
$$
 \frac{D_n'}{B_n'}\le C2^{-m/4},\qquad
 B_n' E_{\nu_R} e^{-2\sum_j\ell_j}
      \ge B_n' E_{\nu_R}H_R\ge c2^{m/4},\qquad R=2^n.             \tag{8}
$$
第二不等式组使用 $p_*>1$ 的内窗 (4)；若全高斯，现有 $p_*\ge6/5$ 已保证这一点。用不截去边缘的原 DCP 抽样时无需这项附加假设。

由此得到一个足以返回原题的有限窗口任务：在全高斯假设以及上述 $2^{-m}$ 平坦窗口的存在性下，找出任意一列这样的窗口与各自上半段的一层，在原标记律证明 $B_R E_{\nu_R}e^{-2\sum_j\ell_j}\le 2^{o(m)}$。特别地，在假设下若能于所有大尺度给出统一的 $C/B_R$ 上盖，就已推出非高斯子列。所需估计只针对历史泡图相对当前磁层显著集中的分支。式 (3a) 提供的许多相遇位于有适当外纪录的裸样本；还要控制几乎不切断的记录对指数平均的主导，并使这些估计落入 (8) 的同一批窗口。

## 端点上同一批平坦窗口确实有反复相遇

$p_*=3/2$ 时，上述几何供应还可与 (8) 对齐。首先对**所有**充分大的外尺度 $R$，只对内窗 $|x|_\infty,R-y_1\ge R^{9/10}$ 使用 $\nu_R$。在裸权中再舍去 $d_x<R^{-17/10}$ 的键，仅丢掉 $O(R^{-1/20+o(1)})$ 的未归一质量，因为键数 $O(R^3)$，其 $k_{yy}\le R^{-27/20+o(1)}$。而 $(4)$ 使全部保留裸权至少为正常数；由于 $H_R\le1$，这批坏标记在真实通量律中也可略去。这里采用端点上全半径的 $q(l)=l^{-3/2+o(1)}$ 及原二点的一格梯度界 $C q(\lfloor |v|/8\rfloor)/|v|$。[轴向端点及镜领圈](../../critical-3d-ising-lorentzian/work/endpoint-axial-window.md) · [原格梯度](https://arxiv.org/html/1912.07973v4#S5.SS5)

对留下的任何一条键和 $|z-x|_1\le R^{1/4}$，有 $d_z=d_x+O(R^{-2+o(1)})$，$g_{az}k_{zx}\le R^{-27/10+o(1)}$，而 $g_{zx}\ge R^{-3/8-o(1)}$。因此 (1) 实际给出 $P_x(z\in S^-)=(1+o(1))g_{zx}$，对上述点一致。再对远镜腿使用同一梯度有 $g_{z,\theta y}/k_{yy}=1+o(1)$，因为 $k_{yy}\ge R^{-3/2-o(1)}$。故两个分量的一访、两访在 $r\le c R^{1/4}$ 的所有内纪录上具有 (3a) 所用的一致常数。非纪录泡图份额的几何求和也适用于以任意整数时标为末端的前缀，末个纪录以后的残段照前式上盖。于是 (3a) 可在每个外 $R$ 取 $c\log(1+B_{\lfloor R^{1/4}\rfloor})$ 个不同环，所用外标记占 $\nu_R$ 的概率趋一；条件于每个这样的标记，仍是在其裸 $P_x$ 及独立镜端磁分量的联合律给正概率。

最后令 $F(n)=\log(2+B'_{n})=o(n)$。在 $N=8^k$ 中有无穷多个满足 $F(N/8)\ge F(N)/8$，否则逐步迭代与 $F(N)/N\to0$ 矛盾。于是对 $N/2\le n\le N$，$F(\lfloor n/4\rfloor)\ge F(n)/8$。每个固定足够大的 $m$，都可在这类任意晚的区间内选 $[s,s+m]$ 满足 (8) 的泡图平坦条件：把半区分成长度 $m$ 的不交块，若每块的 $B'$ 相对增益都大于 $2^{-m}$，则 $\log B'_N$ 至少对 $N$ 线性增长。逐个取 $m\to\infty$，得到同一批窗口，其上半段每个 $R=2^n$ 既满足 (8)，又有正概率在至少 $c\log(1+B_R)$ 个环上出现上述真实相遇。这个对齐留住了同一物理尺度，尚未将裸源样本改成以 $H_R$ 倾斜的源样本，也未将增广分量的相遇改成 (5) 的单侧切断。
