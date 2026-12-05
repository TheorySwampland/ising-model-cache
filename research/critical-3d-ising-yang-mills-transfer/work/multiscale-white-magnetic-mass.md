# 从一枚有限质量旧核选出两磁端的实占站尺度

取三维最近邻精确临界零场无限自由态，在全部磁化场子列高斯的反设下工作。记 $q(r)=G(0,\lfloor r\rfloor e_1)$、$u_r=\sum_{Q_r}G(0,z)$，因此 $q(r)=r^{-3/2+o(1)}$、$u_r=r^{3/2+o(1)}$。本页只要求原两点先给一枚旧尺度 $a_n\to\infty$ 及一个规范 $U_n$，满足
$$
        U_n^{-1}\sum_z G(0,z)\delta_{z/a_n}
                 \ \longrightarrow\ \nu,\qquad
             \nu(\mathbb R^3)=1,\qquad \nu(\{0\})=0 .               \tag{1}
$$
收敛指对紧支撑连续函数。假设旧极限对各立方边界无质量，可以只在其连续半径选取立方；纯 Yukawa 时自动成立。在 (1) 之外不规定宏观白原子的谱分解，不要求另一枚更长尺度的切核等于白项加 Coulomb。

只由 $u_r,q(r)$ 能选出 $R_n/a_n\to\infty$，使 $u_{\lfloor L R_n\rfloor}/U_n\to1$ 对每个固定 $L>0$ 成立，同时在 $R_n$ 的两枚固定分离端窗之间仍可按原磁权取端。设 $f,g$ 为 $Q_{R_n}$ 深部两个预定、非负非零的光滑体窗，彼此相隔 $\asymp R_n$。在实际 $fg+\varnothing$ 完整根 $K$ 上，不截断全格站数。有
$$
 \left(\frac a{R_n},\frac b{R_n},\frac1{U_n}\sum_{z\in K}\delta_{z/R_n}\right)
  \ \Rightarrow\ \left(X,Y,E_1\delta_X+E_2\delta_Y\right),\qquad
              |K|/U_n\Rightarrow {\rm Gamma}(2,1).                  \tag{2}
$$
对位置联合律可再取子列。$(X,Y)$ 是原端点磁权的一个极限，密度在 $f(x)g(y)\,dx\,dy$ 的规范下有正的上下常数界。$E_1,E_2$ 为均值一的独立指数变量，且与 $(X,Y)$ 独立。相应跨窗磁权只占盒磁量中趋零的一份。关键是用**相对于这份小磁权**的误差；没有要求旧尺度四阶缺口比该磁权先趋零。与[先预设两枚极限的端点质量 (1)–(10)](two-scale-magnetic-endpoint-mass.md)相比，(1) 已无需另付第二个已辨认的切核。

## 只用原两点选取传播没有骤降的壳

预先规定 $0<c<1<C$ 以覆盖端窗分离以及下文的两个中间步距。可选列满足
$$
    q(cR_n)\le C_1 q(CR_n),\qquad
    e_n=\frac{R_n^3 q(cR_n)}{U_n}\longrightarrow0,\qquad
    e_n=R_n^{-o(1)}.                                                 \tag{3}
$$
为证，置 $S_j=u_{2^j}$、$p_j=2^{3j}q(2^j)$。由 MMS 和真实立方壳计数，
$$
                   c_2p_j\le S_j-S_{j-1}\le C_2p_{j-1}.
$$
下盖只用壳内一份 $\ell^1$ 距至多 $2^j$ 的正体积角区。取固定 $m$ 使 $2^{-m}<c<C<2^m$，并固定小 $\epsilon>0$。令 $i,k$ 分别为 $S_j$ 首次达到 $(1+\epsilon^2)U_n,(1+\epsilon)U_n$ 的位置。由 (1)，$2^i/a_n\to\infty$，而 $S_{i-O(1)}\ge[1-o(1)]U_n$（先固定大倍 $a_n$ 再增大倍数）。于是 $p_{i-1}\le C(\epsilon^2+o(1))U_n$。$p_{j+1}\le 8p_j$，从 $i-1$ 起任何固定多个壳之和仍至多 $C_m(\epsilon^2+o(1))U_n$。

若 $i\le j\le k$ 全部有 $q(2^{j-m})>2^{8m}q(2^{j+m})$，每隔 $2m$ 即有 $p_{j+m}<2^{-2m}p_{j-m}$。从最初固定组站开始按等差列合计，$\sum_{j=i}^k(S_j-S_{j-1})\le C_m(\epsilon^2+o(1))U_n$。这与需要增至 $(1+\epsilon)U_n$ 矛盾。故可取一枚满足反向比较的 $j$，置 $R=2^j$。上端附近同理 $p_{k-1}\le C(\epsilon+o(1))U_n$，故对任意固定 $L$，$u_{LR}\le(1+C_L\epsilon+o(1))U_n$。下盖由旧核的全部概率质量给出；$R^3q(cR)\le C_m(\epsilon+o(1))U_n$ 亦由相应固定壳的增量取得。先送 $n$，再令 $\epsilon\downarrow0$ 并对角，得 (3) 和开头的各倍率平台。最后的次幂下盖来自 $u_R=R^{3/2+o(1)}$ 以及宏距轴值 $R^{-3/2+o(1)}$。

在单质量泡选出的旧尺度上，这个平台长度还有原格上盖。可同时取 $a_n$ 使过去的短距上包络指数严格小于二，故 $\sum_{j\le a_n}(j+2)q(j)\le C U_n/a_n$。当 $r\ge a_n,\ u_{4r}\le C_0 U_n$ 时，$a_n$ 以上的同一和至 $4r$ 也至多 $C U_n/a_n$，由三维壳磁量除以最小半径得到（固定倍数的 $u_{4r}$ 可由 MMS 控制）。Duminil-Copin–Panis 的临界点态下盖因此给 $q(r)\ge c a_n/(r U_n)$。和 $r^3q(r)\le C U_n$ 合并，
$$
                         r/a_n\le C U_n/a_n^{3/2}.                    \tag{4}
$$
特别，在这种旧尺度上，$r/a_n\to\infty$ 但至多等于实际旧振幅的固定倍数。给定一个抽象稀疏质量谱，违反 (4) 的稀疏程度不能由此处的原近邻模型实现。[真临界点态不等式 (1.13)](https://arxiv.org/html/2404.05700v2#S1.SS1) · [实际泡权的短距上盖 (2)](bubble-sampled-shell.md#一份泡权同时控制所有较小尺度的磁腿)

## 两个分离终端的误差只用一份远磁腿

在选定的 $Q=Q_{R_n}$ 写 $F_x=\sum_{y\in Q}G(x,y)$、$\pi_x=F_x/\sum_Q F$、$P(x,y)=G(x,y)/F_x$。$F_x\asymp U_n$，且在任一固定正比例的深部 $F_x/U_n\to1$ 一致成立。对每枚固定光滑权 $v(x/R_n)$ 有 $\|(P-I)v\|_\infty=o(1)$：近区用连续模，远区用 $[u_{C R_n}-u_{\lambda R_n}]/U_n=o(1)$，最后让 $\lambda$ 减小。端窗的真实磁规范 $\langle f,Pg\rangle_\pi\asymp e_n$，由 (3)、MMS 与两端各自的正平台给出。

在任一已生成的余图 $D$，以 $T_D(x,y)=G_D(x,y)/F_x$ 及原 $1/F_y$ 钟率作[终端平方跳](two-scale-magnetic-endpoint-mass.md#在旧长度支付白噪声部分的平方涨落)。对 $\|v\|_\infty\le1$，
$$
                      \sup_D\mathcal N_D(v)=o(1).                     \tag{5}
$$
说明旧尺度在此使用的精度。固定 $K_0$，令 $l=K_0a_n$。$|x-y|>l$ 时，用两条正腿的四阶交叉上盖以及 $u_{3R_n}-u_l$。在 $|x-y|\le l$ 时，先将真删域磁腿的源拆在 $x+Q_{2l}$ 内外，然后才平方。外部对 $x,y$ 的各自磁势均至多 $u_{3R_n}-u_l$。内部在 $|x-y|\le\delta a_n$ 的总行费至多 $C u_{\delta a_n}/U_n$，其余用 $G(x,y)\le C_{\delta,K_0} U_n/a_n^3$，配合实际四阶的增域、增键及对所有站的共同平移，费用为 $o_{\delta,K_0}(1)$，来自固定倍 $a_n$ 盒的归一负四阶趋零；该盒的方差至多 $C_{K_0}a_n^3 U_n$。依次令 $n\to\infty,\delta\downarrow0,K_0\to\infty$，(1) 的无原子及总质量一给 (5)。这个步骤不须把 (5) 的右侧压到 $o(e_n)$。

给一枚固定严格正的光滑剂量 $h(x/R_n)$，记 $A=\operatorname{diag}(h)$、$X=A^{1/2}P A^{1/2}$、$X_t=A^{1/2}T_{D_t}A^{1/2}$，钟率为 $h_x/F_x$。令 $R_t=X(I+tX)^{-1}$。以 $v=A^{-1/2}f$ 或 $w=A^{-1/2}g$ 为终端，$b_t(v)=(I+tX)(I+X)^{-1}v$、$z_t(v)=(X_t-R_t)b_t(v)$。以下常数可依剂量和端窗形状。原格 Stieltjes 从属 Markov 参照 $C$ 与 $G$ 的归一绝对行和差是 $O(R_n^{-\zeta})=o(e_n)$。$X^C=A^{1/2}D_F^{-1}C_Q A^{1/2}$，$D_F=\operatorname{diag}(F_x)$。它的正预解 $R_t^C$ 逐项介于零与 $X^C$，因为中间的对称核正是 $[C_Q^{-1}+t A D_F^{-1}]^{-1}$。故 $(I+tX^C)^{-1}=I-tR_t^C$ 的绝对行和一致有界。用预解恒等式可在 $0\le t\le1$ 将这些上盖传给真 $X$，加一个 $O(R_n^{-\zeta})$ 的绝对行和误差。[原格磁核及固定幂参照误差](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md)

因此 $\|b_t(v)\|_\infty\le C$，而 $R_tb_t(v)=R_1v$。又 $b_t(v)=v-(1-t)R_1v$，$X_t$ 逐项非负且由 $X$ 上盖。若站 $x$ 离 $f$ 的支撑为固定宏距，则对 $P|v|$ 和 $P^2|v|$ 在该站均有 $C e_n$ 的上盖。在两步中，给定中转站，至少有一步是固定宏距；远离终端的部分用 $R_n^3q(cR_n)/U_n$，其余部分用另一条磁行和至多常数。因此有
$$
 \sup_{D_t,t}|z_t(v)(x)|\le C e_n
       \quad (\operatorname{dist}(x,\operatorname{supp}f)\ge c_3 R_n),
 \qquad
 \sup_{0\le t\le1} E\|z_t(v)\|_\pi^2=o(1).                         \tag{6}
$$
第二式由 (5) 对有界终端 $b_t$ 的平方跳积分给出，负半定耗散可舍去。$w$ 同理。对每站，至少有一个终端是远端。分区后用 (6) 的逐站远界和另一端的 $L^1$ 小量，终端恒等式极化为
$$
 \big|\langle v,[R_1-E X_1]w\rangle_\pi\big|
     =\left|\int_0^1E\langle z_t(v),z_t(w)\rangle_\pi\,dt\right|
     =o(e_n).                                                         \tag{7}
$$
这比用全盒两个终端的均方误差直接作 Cauchy–Schwarz 强。它允许实际端点选择率远小于早尺度四阶误差。

确定参照的一阶展开也保持这一精度。置 $\widetilde v=(I+A)^{-1}v,\ D_v=(X-A)\widetilde v$，$w$ 同理。$D_v$ 的上确界为 $o(1)$，由 $P-I$ 对固定光滑测试的估计；其在支撑外固定宏距处又是 $O(e_n)$。$(I+X)^{-1}D_w$ 同时具有这两项界：用 $I-R_1$，在靠近 $g$ 的区付一步远磁腿，在其余区付 $D_w$ 的远界。分区与 (7) 相同，故二次余项 $\langle D_v,(I+X)^{-1} D_w\rangle_\pi=o(e_n)$。常数对无穷远处的源未作统一要求。对角项在不交端间为零，线性项给出
$$
 \langle f,E T_{D_1}g\rangle_\pi
  =\left\langle\frac f{1+h},P\frac g{1+h}\right\rangle_\pi+o(e_n).
                                                                         \tag{8}
$$
这两项都按真实大小为 $\asymp e_n$ 的磁腿归一。给两端再乘任意固定光滑非负测试，用相同分区仍有绝对误差 $o(e_n)$。

可以把占站的 $1/F_z$ 统一换成 $1/U_n$。准确一访的归一乘积为 $\sum_z G(f,z)G(z,g)/(U_n G(f,g))$。靠近任一端时至少有一条远腿，故总均值为 $O(1)$；母盒边缘离两端均远，两腿各有 $C e_n U_n$ 上盖，边缘整体只费 $O(e_n)$。距边一段固定正比例的内部则有 $F_z/U_n\to1$ 一致。也可由此将 $h$ 先加任意小常数后撤回。于是 (8) 恰好把占站 Laplace 变换写成两个端点处 $(1+h)^{-1}$ 的乘积，给出 (2) 在母盒内的全部联合分布。

对每个固定大 $L$，扩大到 $Q_{LR_n}$ 仍有同一真实平台和上述相对证明（常数可依 $L$；端窗仍在原 $R_n$ 的单位）。未改完整根出此盒的磁权由六个镜像端点腿上盖。$G$ 与同一正 Yukawa 混合在大距离有相对小幂误差，故 $q(t)/q(s)\le C s/t$ 于 $t\ge s$；再用 (3) 的端窗磁规范，便有
$$
                    \limsup_n P(K\not\subset Q_{LR_n})\le C/L.        \tag{9}
$$
先送 $n$ 再送 $L$，给全格总质量及 (2)，无需假定整根的均量一致可积。[原磁根的镜面逃逸](../../critical-3d-ising-lorentzian/work/folded-brownian-barrier.md#真不触面的完整记录)

## 一般边际所余的两个原几何分支

若全高斯，抽取原平方泡半径的任何子极限。若有正份额的非单质量核，则在一列截止的正泡份额上，[两固定端、全母盒和必经中壳的幂次短尾 (1)–(3)](bubble-short-magnetic-root.md)成立。否则典型核是纯正质量 Yukawa，质量在紧正区间占有正份额且无白接触，可取一列 $a_n$，用该切核的有限全质量重新定标，得到 (1) 以及 (4) 的早期包络。由此总能找到上述真实更远端距 $R_n$，不要求在 $u_r$ 首次增加固定比例时就观察到宏观传播。

在后一支，任选同一对固定形状端窗的支撑欧氏间距 $d_0>0$。将旧核写为 $\widehat\nu(k)=m^2/(m^2+|k|^2)$ 后，对角可选 $k_n\to\infty$，$s_n=\lfloor k_n a_n\rfloor=o(R_n)$。设 $K_s$ 为在端距尺度 $s$ 抽取的普通全格根。则
$$
  \frac{|K_{s_n}|}{k_n U_n}\ \xrightarrow{\ P\ }\ \frac{m d_0}{2},
  \qquad \frac{|K_{R_n}|}{U_n}\ \Rightarrow\ {\rm Gamma}(2,1).
                                                                        \tag{10}
$$
第一项只用旧尺度的真实占站定理。对固定 $k,t$ 全格加 $t/U_n$ 钟得到 Yukawa 质量从 $m$ 变为 $m\sqrt{1+t}$ 的两端 Green 比；代 $t/k$ 后，端点距离聚到 $d_0$，再送 $k\to\infty$。可令 $k_n$ 任意慢地增加以满足较远尺度的所有要求。[旧核上两端的全格变换 (9)–(10)](two-scale-magnetic-endpoint-mass.md#在同一原格把两端放远整根的中位数须大幅下降)

也可保留较远根两端附近以旧尺度计的实格壳读数。固定 $j,M_0$，旧端附近 $j a_n\le |w-a|_2<(j+1)a_n$ 所占的 $N_j(a)$ 满足
$$
 \limsup_n E\!\left[N_j(a)/U_n;\ |K_{R_n}|\le M_0 U_n\right]
                  \le C_{m,M_0}(j+1)e^{-m^2j^2/(4M_0)} .            \tag{11}
$$
另一端同理。(3) 保证把左端光滑磁窗平移 $O_j(a_n)$ 时，所得跨端磁权的相对改变量为 $O_j(a_n/R_n)$：平移差支撑仍与另端分离，远距磁腿的同一上盖和下盖相差常数。故可直接在实际一访的同一余域中放回外侧全磁腿，其余旧腿使用 (10) 所用常杀 Green。随后在 $|K|\le M_0U_n$ 上按 $t$ 优化，得到 (11)。对任何 $\lambda<m^2/(4M_0)$ 还能慢选 $J_n\to\infty,\ J_n a_n=o(R_n)$，使两端合计的 $\sum_{j\le J_n}e^{\lambda j^2}N_j/U_n$ 在同一事件的均值有界。[旧格壳的一访、加权优化与对角 (11)–(13)](two-scale-magnetic-endpoint-mass.md#在那批更远的根上连续量旧长度的格壳)

因此，纯单质量泡这一整个分支要求：在同一未改三维临界格上，增大端距无界倍数以后，完整磁根的中位数相对较近端距的中位数趋于零。实际较远根仍须经最近邻格路穿过每一枚旧壳。在原模型中独立禁止 (10) 的分位下降，或将 (11) 的慢对角与实际必访站数配到相冲突的速率，仍是开放的几何步骤。
