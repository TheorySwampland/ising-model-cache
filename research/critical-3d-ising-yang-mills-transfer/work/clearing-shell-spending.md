# 双无源簇清除的距离壳支出

设 $q(r)\asymp r^{-3/2}\ell(r)$，$\ell>0$ 慢变，$u_r=\sum_{Q_r}G$、$u=u_R$、$n=R^3$、$h=u/n$、$H_r=u_r/r^{3/2}$、$J_R=H_R^2$。$d_R$ 是一枚固定正宽窗的方差归一负四阶。先在有限自由宿主作同一张双真空的整簇清除。任意确定 $P\subset Q_{CR}$ 上各站以 $a=1/u$ 独立开钟，当前图 $D_s$ 中的磁协方差零延拓到原站点。正源 $w$ 取磁权 $b w_x$，$b=(nu)^{-1/2}$，这里 $0\le w_x\le C$，支撑于固定倍数盒；$d_R$ 的正包络及其固定放大覆盖这些源。每个 $R$ 先耗尽宿主。

## 真实平方跳的全程上盖

令 $F_s(y)=G_{D_s}(bw,e_y)$，$f_s=\sqrt a\,F_s|_P$，$K_s=a G_{D_s}|_{P,P}$、$v_s=G_{D_s}(bw,bw)$，记 $Q_T^w=\sum_{0<s\le T}\|\Delta f_s\|_2^2$。在每个 $T\ge1$ 有
$$
 E Q_T^w\le C_\epsilon\sqrt{d_R}\,(1+T)^{1/4+\epsilon},\qquad
 E Q_\infty^w\le C_\epsilon d_R^{\,2/5-\epsilon}.                    \tag{1}
$$
若 $\sup_{r\le CR}H_r/H_R$ 有统一上盖，两式均可去掉 $\epsilon$。这包括固定非负对数幂，以及双侧慢变平方边际的振幅前缀新高列。两式对有号 $w$ 的平方跳也成立，因对给定簇的磁势减量逐元受非负 $|w|$ 的减量支配。

给定 $D_s$ 后，响在 $z$ 的未删整簇 $C$ 按该域的真实双真空抽取。写 $D_s^{(4)}=-\kappa_{4,D_s}$、$U_s(y,z)=D_s^{(4)}(bw,bw,e_y,e_z)$。根平方恒等式将一次查询的条件平方减量上盖为 $G_{D_s}(y,z)U_s(y,z)$，其精确左侧还包括非负的 $\Delta v_s\mathbf1_{\{y\in C\}}$。DSS 的同一删域正型给
$$
 U_s(y,z)^2\le2D_s^{(4)}(bw,bw,bw,e_z)\,F_s(y)\,G_{D_s}(y,z).
$$
非负磁窗有 $D_s^{(4)}(bw,bw,bw,e_z)\le C d_R\sqrt h$：先以原图上扩大的正磁窗支配，再将同一正四槽同时平移 $O(n)$ 个格距以平摊最后一站。$F_s(y)\le C\sqrt h$ 由未删图行和。下文保留实际的 $F_s(y)$ 及根平方里的 $G_{D_s}(y,z)$，只在上式的最后一个平方根用未删图二点上盖。[原一次查询 (1)–(4)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-2/msg/plane-clearing-covariance-flow.md#finite-rooted-coefficient) · [定站四点的真实平移费用](separator-dose-rate.md#终端系数只付空间平方平均)

对二幂 $r\le C'R$，取相对距离在 $[r,2r)$ 的站；$r=1$ 的项亦计重复站。置
$$
 \lambda_r=u_r/u,\qquad
 p_y=F_s(y)/\sqrt h,\qquad
 g_r(y)=u_r^{-1}\sum_{z\in P:\,|y-z|\sim r}G_{D_s}(y,z).
$$
各量都在当前同一余图读取。对 $P$ 内站求和除以 $n$，再按实际余图取期望，简写为 $\mathcal M_s$。有对 $P$ 形状一致的界
$$
 0\le p_y,g_r(y)\le C,\qquad
 \mathcal M_s(p_y^2)\le C/(1+s),\qquad
 \mathcal M_s(g_r)\le C/(1+s\lambda_r).                             \tag{2}
$$
第一种时间衰减来自 $-(E v_s)'=E\|f_s\|_2^2=\mathcal M_s(p_y^2)$。该量随 $s$ 下降，并且整段积分至多原方差。对第二种，把 $Q_{CR}$ 按边长 $r$ 的盒平铺，以其固定扩大盒盖住所有对应近对。在每个扩大盒取确定向量 $c=\mathbf1_{P\cap\text{扩大盒}}$，设 $y_c(s)=E[c^\top K_s c]$。原二点漂移给 $-y_c'=E\|K_s c\|_2^2\ge y_c^2/\|c\|_2^2$，而起始 $y_c(0)\le C\lambda_r\|c\|_2^2$。故 $y_c(s)\le C\lambda_r\|c\|_2^2/(1+s\lambda_r)$。扩大盒有有界重叠，$\sum\|c\|_2^2\le Cn$。同一次实际清除的每个距离壳只在其自己的尺度求和，得到 (2)。[确定方向的真方差耗散、式 (66)–(67)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-2/msg/plane-clearing-covariance-flow.md#plane-source-tail-and-vanishing-ridge-2026-10-08)

结合两项 (2)，Hölder 给
$$
 \mathcal M_s(g_r\sqrt{p_y})
        \le C(1+s\lambda_r)^{-3/4}(1+s)^{-1/4}.
$$
其中 $g_r^{4/3}\le C g_r$。距离壳内原二点至多 $C u_r/r^3$。由响钟率及 $f_s$ 的规范，真实平方跳的补偿率至多 $a^2\sum_{y,z} E[G_{D_s}(y,z)U_s(y,z)]$，代上式即得
$$
 \frac{d}{ds} E Q_s^w\le C\sqrt{d_R}\,(1+s)^{-1/4}
       \sum_{r\ \mathrm{dyadic}}
           \frac{H_r}{H_R}\frac{\sqrt{\lambda_r}}{(1+s\lambda_r)^{3/4}} .
                                                                         \tag{3}
$$
确切的空间因子由 $\lambda_r\sqrt{(u_r/r^3)/h}=(H_r/H_R)\sqrt{\lambda_r}$ 给出。慢变包络与 Potter 界使 $H_r/H_R\le C_\epsilon\lambda_r^{-\epsilon}$ 于 $r\le R$；固定倍数外段只改常数。又存在固定间隔 $k$ 使 $u_{2^k r}\ge2u_r$ 于全部大 $r$，有限前段同样可吸收。将 (3) 的壳按 $\lambda_r$ 在 $1/s$ 两侧求几何和，得到 $C_\epsilon(1+s)^{-1/2+\epsilon}$ 的和式上盖。若相对振幅有界，直接得 $C(1+s)^{-1/2}$。这证明 (1) 首式。正源的每一坐标单调，故路径上 $\sum_{s>T}\|\Delta f_s\|_2^2\le\|f_T\|_2^2$；其均值由 (2) 至多 $C/(1+T)$。在两项之间优化 $T$，并重选任小的 $\epsilon$，得 (1) 次式。

## 同一钟能延伸到的剂量

对固定的有号宽源 $w$，若在钟集上其起始归一磁势为 $O(R^{-\zeta})$ 于格平均 $L^2$，则同一格点 Gaussian ridge 与实际平均余图间的方差误差 $E_T(w,w)$ 满足
$$
  0\le E_T(w,w)
  \le C_\epsilon T^{5/4+\epsilon}\sqrt{d_R}+O(T^3R^{-2\zeta}\sqrt{d_R}),
       \qquad T\ge1.                                                   \tag{4}
$$
这里采用已证的有限终端漂移恒等式，新增的 (1) 积分了同一条真实路径的大、小距离行和。具体地，原终端向量 $h_T=(I+T K_0)^{-1}f_0$ 的计数 $\ell^2$ 范数为 $O(R^{-\zeta})$。其噪声项沿用已有平移平方预算，上界为 $C T^3\sqrt{d_R}\|h_T\|_2^2$；首项直接是 $2T E Q_T^w$。可进一步以 $2T E Q_\infty^w$ 截住首项。若终端校正恰为零，则 $E_T(w,w)=\int_0^T E\|f_s\|^2ds$；此时只余 (1) 的真实势噪声。[终端回归平方恒等式 (1)–(2)](../../critical-3d-ising-free-tangent/work/bulk-mask-increment.md#冻结终端线性系数的正误差) · [两枚零壳势及截断源的抵消 (3)–(5)](graded-separator-absorption.md#删域噪声及两源抵消)

在同一三维临界自由态，令 $m_R=\beta_c\sum_{i\in Q_R,z\notin Q_R,i\sim z}G_{Q_R}^{\rm f}(0,i)$。此前标定的每对零壳势和同一平均 Simon–Lieb 出口给
$$
 m_R\ge c_\epsilon d_R^{-1/5+\epsilon},\qquad
 d_R\ge c_\epsilon (1+J_R)^{-14-\epsilon}.                           \tag{5}
$$
在上述相对振幅有界的半径，两项可同时取 $\epsilon=0$。第一项用固定比例内外窗，原交叉信号至少是常数，物理壳端至多 $C(1+m_R)/\sqrt T$；以 (4) 的平方根替换原 $T d_R^{1/4}$，取 $T=c d_R^{-2/5+O(\epsilon)}$。第二项在同一次 $P$ 上使用原多小盒证明的 $A\asymp1+J_R$、$\lambda\asymp A^{-1}$。其必要不等式变成
$$
  c\lambda\le C A/\sqrt T+C_\epsilon T^{5/8+\epsilon}d_R^{1/4}
             +C(1+T)\lambda^{-1/2}R^{-\zeta}.
$$
取 $T=C_1 A^2/\lambda^2\asymp A^4$ 并吸收第一项，得所列幂。各步所需 $T,\lambda^{-1},d_R^{-1}$ 均为 $R^{o(1)}$，故格比较误差消失。平台内多盒与单盒的独立正信号、终端源以及几何出口沿用原图的结论。[同一余图的多小盒检验 (6)–(10)](graded-separator-absorption.md#把内源铺在互相分离的自由小盒)

## 每次重选全部预测系数时所付的站点

在有限自由铁磁图 $D$ 中选目标站 $B$，把所有 $D\setminus B$ 自旋用作零场线性预测，剩余协方差记为 $S_D^B=[(G_D^{-1})_{B,B}]^{-1}$。预测站中可以有永不开钟的站；真正的钟只设在 $P\subset B^c$。删除完整双无源簇 $K$，写 $L=K\cap B$，在已删行列补零，有逐个实际输出的上盖
$$
 S_D^B-S_{D-K}^{B-L}
 \preceq S_D^B[:,L]\bigl(S_D^B[L,L]\bigr)^{-1}S_D^B[L,:].                    \tag{6}
$$
右侧在 $L=\varnothing$ 时为零。由真实割键逆序，$G_{D-K}^{-1}\preceq (G_D^{-1})_{D-K,D-K}$。取两边的 $B-L$ 主块再反演，右边所得恰是从 $S_D^B$ 中继续线性预测 $L$ 后的剩余，故有 (6)。只删预测站时，重新选择全部系数不会造成正损失。[真实恢复键的逆序 (4a)](irreducible-magnetic-response.md#真实自由胞位于两个方差读数的哪一侧)

对响钟 $z\in P$ 的条件平均则有 $E_z S_{D-K}^{B-L}\preceq S_D^B$。确实，$E_z G_{D-K}=G_D-G_D[:,z]G_D[z,:]$，即线性预测一枚归一自旋后的准确协方差。对 $B$ 的每枚测试，在各份删域内重选 $D\setminus B$ 系数所得的平均剩余，至多为先固定系数、再平均和优化所得的剩余。对原图先预测 $z$ 再给全部 $D\setminus B$，结果仍为 $S_D^B$。故该剩余是矩阵上鞅。令 $H$ 为初图、$L_T=B\setminus D_T$，把同一割键序只在初图和终图间用一次，得
$$
 0\preceq S_H^B-E S_{D_T}^{B-L_T}
 \preceq E[S_H^B[:,L_T]\bigl(S_H^B[L_T,L_T]\bigr)^{-1}S_H^B[L_T,:]].         \tag{7}
$$
$L_T$ 每个站只由它自己的原双真空分量的首枚时钟纳入。上盖不含查询数或 $T$ 的乘子。先前有限终端的逐次重选已能写成后跳逆矩阵的非负创新和；(7) 则直接计价实际终端的目标站集。[原即时 ridge 的逐跳完成平方及有限终端式 (51)–(58)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-2/msg/plane-clearing-covariance-flow.md)

## 一枚深部双真空簇何时能经另一份原真空通到钟壳

取两枚相隔固定正宏距的格胞 $B_1,B_2$，置 $B=B_1\cup B_2$。确定的有限钟集 $P$ 完整分隔两胞，且距两枚所取深部紧窗及其固定比例缓冲至少 $cR$。例如在各胞外分别留出无钟缓冲并安放厚闭壳。线性预测仍用整个 $B^c$。本节在有实际分离逆跳的一列上使用：两枚固定光滑势 $v_i=\sqrt h\,\phi_i(\cdot/R)$ 分别深支撑于 $B_i$，满足
$$
       |\langle v_1,G^{-1} v_2\rangle|\ge c,\qquad
       \sup_{x\in B}|(G^{-1}v_i)_x|\le C/\sqrt{nu}.
$$
这里 $G$ 是原全格核。正则平方边际的非仿射逆切核给第一项，原格逆核空间上盖及光滑势差分给第二项。[分离的真实格逆响应及势的空间界 (4)](irreducible-magnetic-response.md#两个分离磁势的非局部响应)

严格定义如下。在原无限自由态抽两份零源整数，用它们的正支撑并图分量 $C_x$ 定义
$$
  L=\{x\in B:C_x\cap P\ne\varnothing\},\qquad
  W=\operatorname{supp}v_1\cup\operatorname{supp}v_2 .
$$
这就是全剂量的 $L_\infty$。放大 $W$ 为预定 $U$，使 $|U|\asymp n$、每枚 $x\in W$ 的 $c'R$ 邻域均在 $U$ 中，并且 $U$ 仍距 $P$ 有宏观间隔。**只从 $U$ 按格点体积均匀抽一个起点 $y$**。再抽与第一组独立的两份原零源整数，$C'_y$ 为它们的 $y$ 簇。令
$$
 N=|C'_y\cap L\cap W|,\qquad q_2=\Pr(N>0).
$$
第一组计算的是全部 $P$ 站相接的完整分量之并，在 $P$ 上不另抽磁端、也不按遇到的 $P$ 站数重复计。$N$ 数中转站，第一段只能在 $C'_y$ 上走，第二段从该中转站沿第一组走到 $P$。原模型在同列满足
$$
       q_2\ge c B_R/u_R,\qquad EN\le C B_R h,\qquad
                         E[N\mid N>0]\le C J_R.                       \tag{8}
$$

令 $S=S_H^B$、$w_i=S^{-1}v_i$，即在 $B$ 上限制原全格逆作用于零延拓的 $v_i$。$S w_i=v_i$；两枚 $w_i$ 及其 $B_1$ 截断的 $S$ 方差都有统一上界，由上述系数估计及原磁行和。记 $S_\infty=S_{D_\infty}^{B-L}$。全部时钟过后两胞已物理分开，$S_\infty$ 在它们之间块对角。故
$$
 |\langle (w_2)_{B_1},(S-E S_\infty)w_1\rangle
  -\langle (w_1)_{B_1},(S-E S_\infty)w_2\rangle|
                  =|\langle v_1,G^{-1}v_2\rangle|\ge c .
$$
终图两项在同一块内因对称性抵消。对混合型在 $0\preceq S-E S_\infty\preceq S$ 上作 Cauchy–Schwarz，再用 (7) 右端，得到
$$
              c'\le\sum_{i=1}^2 E[v_i[L]^\top S[L,L]^{-1}v_i[L]].   \tag{9}
$$
原无限格上，比较一个有限删簇只需恢复它与补图间有限多键。先在含所有改键端的一组有限观测坐标应用逆演化，逐步加入其余坐标后，线性预测的闭包给所需 Schur 型。固定 $R$ 时钟数有限，全格双真空簇因镜面逃逸几乎必然有限。条件上鞅不等式亦可用一列确定的有限预测系数逼近原最优值；各固定目标的方差有未删图正包络上盖。

(9) 的相对能量是所有支撑在 $B$、在 $L$ 上等于 $v_i[L]$ 的延拓的最小全格逆磁能。写 $\operatorname{Cap}_G(T)=\sup_{\mu\ge0,\ {\rm supp}\mu\subset T}\mu(1)^2/\langle\mu,G\mu\rangle$。令 $p_T$ 为同格从属 Green 核 $C$ 的正平衡势，$T=L\cap\operatorname{supp}v_i$；空集费用取零。试样 $v_i p_T$ 保留 $L$ 上的全部指定值，且
$$
               \langle v_i p_T,G^{-1}v_i p_T\rangle
                             \le C h\,\operatorname{Cap}_G(T).       \tag{10}
$$
确实，$C$ 与 $G$ 在 $|k|\asymp1/s$ 的原 Fourier 壳上都与 $u_s$ 可比，故用 $C$ 的 Dirichlet 能量作上盖，其正荷容量亦与 $\operatorname{Cap}_G$ 可比。在从属能量中对乘积作差分，落在 $p_T$ 的项只付其原能。落在 $\phi_i(\cdot/R)$ 的逐站跳率平方差和，在 $Q_{CR}$ 内至多 $C/u_R$，由 Bernstein 热核表示的 $\min(1,t/R^2)$ 上盖；距离 $s\ge CR$ 的壳上只会跳进紧窗，费用至多 $C R^3/(s^3u_s)$，用同格从属跳核的空间上盖。$\sum_{Q_s}p_T^2\le C u_s\mathcal E_C(p_T)$ 则由 $C$ 的盒内行和与能量对偶得到。按二幂远壳求和只费 $\sum_s(R/s)^3$，证得 (10)。[原核与从属核的磁能比较及平衡荷](root-magnetic-linear-prediction.md#对任意有号观测比较两个格磁核) · [逆核的空间衰减](../../critical-3d-ising-lorentzian/work/gradient-cubic-self-energy.md#全截肢原顶点的三对一区域)

对固定 $T\subset W$，原双真空三站估计及二矩给 $B_R\operatorname{Cap}_G(T)\le C\sum_{y\in U}\Pr^{00}(C'_y\cap T\ne\varnothing)$。可在完全固定第一组的 $L$ 后使用。结合 (9)–(10)、$|U|\asymp n$ 得 $q_2$ 下盖。又 $x\in W$ 时原第一组 $C_x$ 触 $P$ 必先出 $x+Q_{cR}$，故该事件概率至多 $Cq(2cR)\le Ch$。第二组的一访为 $G(y,x)^2$。两组独立，对所有 $x,y$ 求和即有 $EN\le C B_R h$ 及 (8) 的条件均值。[三站式与确定靶集容量 (2)–(3)](reflected-root-contact.md) · [全格镜面定站费用 (8)](annular-contact-density.md#全格双真空的镜面费用与本色根的足迹)

若 $J_R/B_R\to0$，任取 $r(R)$ 满足 $B_{Cr}=o(B_R/J_R)$，则条件于 $N>0$，以趋一概率没有中转站在距 $y$ 的 $r$ 邻域，也没有中转站距 $y$ 超过任一固定 $\epsilon R$。前一事件的未条件费用至多 $ChB_{Cr}$，后一事件至多 $C_\epsilon h$，因为第二组须穿出 $y+\partial Q_{\epsilon R}$。均除以 (8) 的下盖即可。若能独立证明这项两组换一次的真空命中率为 $o(B_R/u_R)$，或证得按 $N$ 加权的同份报告上 $E_*[1/N]=o(1/J_R)$，就与分离逆跳矛盾。后一式使用 $E_*[1/N]=q_2/EN$。单组镜面概率只约束一程。

## 把中转站两侧的真空换成磁源

在 (8) 的同一份报告任选共同站 $x\in C'_y\cap L\cap W$ 时，记 $M_x=|C_x\cap P|\ge1$。在首次命中计数中用 $1/N$ 消去全部可选中转站；再在第一组用 $1/M_x$ 消去同一簇全部可选的壳站 $p$。对固定 $x,y,p$，分别沿第二组的 $yx$ 总路和第一组的 $xp$ 总路换源，四个整数总和按两组各自保持。精确有
$$
 \begin{split}
 q_2&=|U|^{-1}\sum_{\substack{y\in U,\ x\in W\\p\in P}}
  G(y,x)^2G(x,p)^2\,
     E^{yx,yx;\,xp,xp}\!\left[\frac1{N M_x}\right],\\
 E N&=|U|^{-1}\sum_{\substack{y\in U,\ x\in W\\p\in P}}
  G(y,x)^2G(x,p)^2\,
     E^{yx,yx;\,xp,xp}\!\left[\frac1{M_x}\right].
 \end{split}                                                          \tag{11}
$$
在换源律中仍按两套总图读取 $N,M_x$，包括第一组中其他碰 $P$ 的分量；标记 $x$ 使两分母正。固定端后，四份整数确实独立，每对的两份源有相同奇端。零距用重复标签。式中没有在换源后按宽窗独立重抽四个远端。

将另一对也送到宏距有一个直接的原概率损失。对固定 $\epsilon>0$，
$$
   \Pr\!\left(\operatorname{rad}_y C'_y\ge\epsilon R\mid N>0\right)
             \le C_\epsilon\,\frac{h}{q_2}
             \le C'_\epsilon\,\frac{J_R}{B_R}.                       \tag{12}
$$
分子可直接去掉 $N>0$ 再用全格双真空六面界。因此即使允许在看到第二组整图后再选两枚相隔 $\epsilon R$ 的站，任一要求这两枚磁端都处于同一枚 $C'_y$ 的选择仍有此原上盖（半径阈值可减半）。若该筛检在命中条件下的实际比例为 $b_R'>0$，则现有均值对筛后只能直接给 $E[N\mid\mathrm{命中且筛过}]\le CJ_R/b_R'$。即使比例达到 $J_R/B_R$ 的量级，这个换算也只付至 $O(B_R)$，尚未得到筛后 $O(J_R)$。未归一两访本身可看见同一差额：深胞缓冲内的 $\sum_{y\in U}G(x,y)^2$ 为 $B_R$ 量级，而只取 $|x-y|\ge\epsilon R$ 的和至多 $C_\epsilon n h^2=C_\epsilon J_R$。

还有独立的奇端约束。从两份零源出发仅改变各枚整数单位的颜色，两色源边界的对称差始终为空。因此把它们换成各有两源的电流时，两种颜色的奇端集必相同，正如 (11) 中两枚 $yx$ 或两枚 $xp$。在两组内联合作任意守总整数的重染，全部奇端总和仍为空。四个各出现一次的指定宏观外标另需从物理边界取相应的奇端配分，或再接真实独立磁腿后对所新增的共同站计费。式 (12) 已在任何这样的新增取样以前给出了用现有短簇承载一对宏端的确切概率门槛。

若 $P$ 取上述有厚度的两道闭壳，$|P|\asymp n$，可将 (11) 的偏置直接与一个无逆重数的四源试验比较。令 $\mu$ 先按正权 $|U|^{-1}G(y,x)^2G(x,p)^2$ 归一抽三站，再抽所列四条独立的实际源电流。其未归一总质量 $Z$ 满足 $Z\asymp B_R J_R$：深窗内每个 $x$ 的 $U$ 行平方和为 $B_R$ 量级，而 $P$ 行平方和为 $n h^2$ 量级。此时还可取每个深胞外的实壳各自封闭，使从 $x\in W$ 抵达距离 $C R$ 的一枚坐标平面必先触 $P$。原全格双真空抵面率亦至少为其像点二点，故 $\Pr(x\in L)\asymp h$，于是 $EN\asymp B_R h$。这样
$$
 E_\mu[1/M_x]\asymp1/u_R,\qquad
 \frac{E_\mu[1/(NM_x)]}{E_\mu[1/M_x]}\ \ge\ c/J_R .                \tag{13}
$$
另只保留 $|x-y|\ge\epsilon R$ 时，$\sum_yG(y,x)^2$ 从 $B_R$ 至多降至 $C_\epsilon J_R$。式 (12) 还对选端后的实际条件概率给出同阶损失，容许看过整簇才选。这两种费用分别发生在原磁去偏及端点位置权中，不应把二者相乘宣称为额外的独立折扣。[镜面命中率的像点下界 (3)](../../critical-3d-ising-lorentzian/work/folded-brownian-barrier.md#真不触面的完整记录)

在正对数幂 $\ell(s)=(\log s)^a$、$0<a\le1/2$ 的情形，(8) 对原目标胞还有一项局部余量。取 $B_r[1+\log_+(B_r/J_r)]^4\asymp J_R$ 的调整胞；对每个固定 $K>0$ 均有 $B_{r^K}=o(B_R/J_R)$。当 $a<1/2$，这是 $(\log R)^{2a}=o(\log R)$；在 $a=1/2$，胞定义中的四次对数仍提供严格小量。因而条件于 $N>0$、再在真共同站中均匀选 $x$ 及其壳站 $p$，在 (11) 的**去偏**四源律下，以趋一概率 $y,p$ 都在 $x+Q_{r^K}$ 外。这保证四条实际 $x$ 臂均跨出该胞。它既没有撤掉 $(N M_x)^{-1}$，也没有从格胞外的局部穿越辨认四个独立宏端的首个本色共站。[调整胞与真实四外端的首碰条件 (9)–(10)](interior-cell-contact.md#四条独立磁腿上的直接试验)
