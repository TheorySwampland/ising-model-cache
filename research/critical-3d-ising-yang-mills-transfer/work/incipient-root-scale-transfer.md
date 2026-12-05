# 磁损选根在临界平方泡中的实际半径

在三维精确临界最近邻零场无限自由态取 $Y_R=\sum_{x\in Q_R}\sigma_x$、$F_y=G(y,Y_R)$，$G$ 为原两点。记 $u_r=\sum_{Q_r}G(0,x)$、$h_r=u_r/r^3$、$B_r=\sum_{Q_r}G(0,x)^2$。固定 $y\in Q_R$，令 $C_y$ 为普通双无源整数中 $y$ 的完整分量，$\Delta_C G(f,g)=G(f,g)-G_{H-C}(f,g)$，删域中的站权零延拓。以 $\Delta_C G(Y_R,Y_R)/F_y^2$ 重权得到 $\nu_{y,R}$。其归一准确为一。以下取半径时，两个远磁端仍在这个 $R$ 尺度；固定一枚 $y$ 即可。

若 $q(r)=G(0,\lfloor r\rfloor e_1)\asymp r^{-3/2}[\log(2+r)]^\alpha$，$\alpha\ge0$，每个固定 $0<\theta<1$ 均有 $c_\theta>0$，使每个充分大的 $R$、每个 $y\in Q_R$ 满足
$$
 \nu_{y,R}\!\left(\left|C_y\cap\{z:R^\theta\le|z-y|_\infty\le2R^\theta\}
                     \right|\ge c_\theta u_{\lfloor R^\theta\rfloor}\right)
       \ge c_\theta .                                                   \tag{1}
$$
在任意振荡的全高斯剩余分支，有一列共同的 $R$，对每个固定 $0<\theta<\theta'<1$，将 (1) 的壳改为 $R^\theta\le|z-y|_\infty\le R^{\theta'}$，下盖站数 $c_{\theta'}u_{\lfloor R^{\theta'}\rfloor}$，仍有正常数概率。以下给出实际平方泡、站数尾及一张几何可探测的站集。两种估计直接在磁损选根的原律上成立，允许邻边绕路及多个远磁端。把半径取成 $\epsilon R$ 时，中间平方泡的份额仍可趋零。[原磁损根的半径判据 (1)](critical-vacuum-root-radius.md)

## 在带磁损的同一枚分量上取多标

在有限零场铁磁图固定 $b,d,y,z_1,\ldots,z_k$，允许物理站重合。$d_j=|(\log\cosh)^{(2j)}(0)|$，$\mathcal H(b;z_0,\ldots,z_k;d)$ 为 $b$ 经这 $k+1$ 枚有标站各一次再到 $d$ 的磁二点链在所有次序上的**平均**，取 $z_0=y$。有
$$
 2^{k+1}E_{00}\!\left[\Delta_{C_y}G(b,d)
                     \prod_{i=1}^k\mathbf1_{z_i\in C_y}\right]
       \le d_{k+2}\,\mathcal H(b;y,z_1,\ldots,z_k;d).                  \tag{2}
$$
这一次各个指示都和同一删根磁损相乘。为证，给有限图任意非负站场 $h$，写 $\Phi_C(h)$ 为全图加场的对数配分增量减去删域加场的相同增量。真双无源删簇式和硬自旋给
$$
 E_{00}(1-e^{-2\Phi_{C_y}(h)})=m_y(h)^2=1-\partial_{h_y}^2\log Z(h).
$$
在零场按 $b,d,z_1,z_1,\ldots,z_k,z_k$ 的不同形式槽求导；非负站场的恒等式已决定这些 Taylor 系数。删域前后的每个 $2j$ 阶累积量差带符号 $(-1)^{j-1}$ 后逐项非负。所有偶块划分贡献在同一个符号下相加。保留把 $b,d$ 配在一块、每枚 $z_i$ 的两份形式槽自配的那一项，其余二导正是 $\mathbf1_{z_i\in C_y}$。所以左侧由 $\left|\kappa_{2k+4}(b,d,y,y,z_1,z_1,\ldots,z_k,z_k)\right|$ 上盖。对后一有符号累积量用两锚的磁链界即得 (2)。具体将每对重复标签用形式线相接，在从 $b$ 到 $d$ 的 Euler 迹上选两锚分拆高阶因子，使分拆后仍连通。递归至二阶时留下单条经过所有标签的链；全部系数在单个硬自旋处求值即 $d_{k+2}$。此步只用原累积量的逐键单调，容许相同物理站。[磁链与重复槽的分拆 (2)](../../critical-3d-ising-lorentzian/work/conditional-arc-scale.md) · [Ursell 的耦合单调定理](https://arxiv.org/abs/2207.12247) · [定理证明的勘误](https://arxiv.org/abs/2611.09151)

给 $b,d$ 各原窗站权并求和。两长端腿换成相应的 $F_v$；在 $y+Q_{2r}$ 内均至多 $Cu_R$，而 $F_y\asymp u_R$，$r\le cR$。从固定的中标 $y$ 向链两端分别加总其余 $k$ 枚标，每次只付全格 $Cu_{4r}$。用 MMS 时 $u_{4r}\le C u_r$，系数由 $\log\cosh$ 的固定解析圆给出。故对 $N=|C_y\cap(y+Q_{2r})|$ 有
$$
 E_{\nu_{y,R}} N^k\le (Ck)^{2k+4}u_r^k,\qquad
 \nu_{y,R}(N>t u_r)\le C e^{-c\sqrt{t}}\quad(t\ge1).                 \tag{3}
$$
这给一访撤去占站偏置所需的二阶矩及高尾，常数与 $r/R$ 无关。可直接耗尽到无限自由态，(2) 的左侧非负，普通根有限且磁损有有限宽窗上界。

## 把两条远磁腿保留在同一份近源试验

令 $U(y,z,b,d)=-\kappa_4(\sigma_y,\sigma_z,\sigma_b,\sigma_d)$，$p_R(y,z)=U(y,z,Y_R,Y_R)/(2F_yF_z)$。它是两套实际源 $yb,zd$ 按各自磁腿取端后的四标同通率。对全部 $|z-y|_\infty\le2r$，取试探地址集 $A$ 为以 $y$ 为顶点、朝盒内的八分环 $C_1r\le|v-y|_\infty\le c_1R$。$C_1$ 大、$c_1$ 小，使各地址均留在原窗内。设 $L(v)=G(y,v)$、$M(v)=G(z,v)$，则有
$$
 p_R(y,z)\ \ge\
 c\frac{\big(\sum_{v\in A}L(v)M(v)\big)^2}
          {B_{C R}\sum_{v\in A}(L(v)^2+M(v)^2)} .                    \tag{4}
$$
若环为空，右侧取零。这里的两种外配对都将每个近端连到一个远端。为证，固定 $b,d$，在定端共站换色式中取 $yb|zd$ 和 $yd|zb$ 两种配对，探测权 $\mathbf1_A$。记它的四腿和为 $T_{bd}$、两种二访上盖为 $D_{1,bd},D_{2,bd}$。则 $T_{bd}\le\sqrt{U(y,z,b,d)}(\sqrt{D_{1,bd}}+\sqrt{D_{2,bd}})$。先在 $b,d$ 上求和再用 Cauchy–Schwarz。左边是 $\sum_A L(v)M(v)F_v^2\ge c u_R^2\sum_A L M$。右边每个 $D$ 对 $b,d$ 求和后，两长腿最多支付 $C u_R^2$，所余为
$$
 \sum_{v,w\in A}G(v,w)^2 [L(v)+L(w)][M(v)+M(w)] .
$$
对两项括号用平方和，$G(v,w)^2$ 的每行、每列之和至多 $B_{CR}$，即得 (4)。在正对数包络下也可以只留下与整个 $A$ 相隔 $c'R$、且彼此相隔 $c'R$ 的两个远体窗，$F_v$ 的受限总量仍与 $u_R$ 可比。固定宿主先使全部有限磁端收敛，再令 $R$ 增长。[定端首碰换色与二访 (14)](marked-arm-recoloring.md)

只用 MMS 对轴向值的上、下比较，(4) 的分子内和至少为 $c(B_{c'R}-B_{C'r})_+$。确实每个完整二幂壳有 $\asymp m^3$ 枚真地址，两近腿在该壳均至少 $q(Cm)$，这笔费用下盖尺度固定倍放大后的一个平方泡壳；在两端略收缩所计半径即可逐壳相加。分母的末和不超过 $C B_{CR}$。若有正对数包络，则环上 $L(v)\asymp M(v)$，故下盖可直接保留一次泡份额。具体写为
$$
 p_R(y,z)\ge c\left(\frac{(B_{c'R}-B_{C'r})_+}{B_{CR}}\right)^2,
 \qquad
 p_R(y,z)\ge c\frac{(B_{c'R}-B_{C'r})_+}{B_{CR}}
           \quad\text{在正对数包络下}.                                 \tag{5}
$$
有限场撤至零时，根的一访给
$\nu_{y,R}(z\in C_y)\ge G(y,z)F_z p_R(y,z)/F_y$。先取所测壳内朝 $Q_R$ 的八分站。记其原磁量是 $u_r$ 的固定份额，(5) 的相应下盖为 $p\in(0,1]$。则同一根在该壳的真实站数 $N_A$ 有 $E_\nu N_A\ge c p u_r$。由 (3)，$N_A>C\log^2(e/p)u_r$ 时对一阶矩的贡献至多 $cp u_r/4$，而 $N_A<c'pu_r$ 的贡献也可控制到同一大小。因此
$$
 \nu_{y,R}(N_A\ge c' p u_r)
           \ge \frac{c' p}{[\log(e/p)]^2}.                            \tag{6}
$$
[删根一访与真实两源同通率 (7a)](magnetic-contact-width-flow.md#在同一份近根上将一端换到较大母胞)

正对数包络给 $B_R\asymp(\log R)^{2\alpha+1}$；逐壳下盖相加又使 $B_{c'R}-B_{C'R^\theta}\ge c_\theta B_R$。$[r,2r]$ 的八分环有至少 $c u_r$ 的磁量，故得 (1)。对于一般全高斯分支，$B_R$ 慢变，且 $B_R/\log R\to\infty$。在后一个比值的二幂前缀纪录上选 $R$，对任一 $\theta'<1$ 有 $B_{C' R^{\theta'}}/B_R\le\theta'+o(1)$，$B_{c'R}/B_{CR}\to1$。取 $r=\lfloor R^{\theta'}\rfloor$。由于 $u_j=j^{3/2+o(1)}$，内盒 $Q_{R^\theta}$ 磁量是 $o(u_r)$，剩余八分环即证开头的共同列结论。若独立得知 $B_{c'R}-B_{C'\epsilon R}\ge cB_R$，(6) 可到宏观固定比例；这与原已闭合的平方泡分支相容。对于正对数历史和固定 $\epsilon$，(5) 留下的供给只有 $O_\epsilon(1/\log R)$。

## 幂尺度的站集能被独立游走击中

在 (1) 的正对数情形，记 $I=\{r\le|z-y|_\infty\le2r\}$、$S=C_y\cap I$，$r=\lfloor R^\theta\rfloor$。对简单随机游走 Green $G_{\rm rw}$ 及原 Ising 两点核，可在同一批报告上要求
$$
 \nu_{y,R}\!\left(
 |S|\ge c_\theta u_r,\quad
 \operatorname{cap}_{\rm rw}(S)\ge c_\theta r,\quad
 \operatorname{cap}_{G}(S)\ge c_\theta u_r/B_{Cr}
             \right)\ge c_\theta .                                    \tag{7}
$$
容量取概率荷能量的最小值之倒数，任取 $S$ 上均匀试探荷就给下盖。(2) 在两站 $z,w\in I$ 时的链，去掉两个有界端因子后，分别至多为常数乘 $G(y,z)G(z,w)$、$G(y,w)G(w,z)$ 或 $G(y,z)G(y,w)$。对每项乘 $G_{\rm rw}(z,w)\le C/(1+|z-w|_\infty)$ 求和。正对数上盖给 $\sum_{|t|\le4r}G(t)/(1+|t|)\le C u_r/r$；最后那项用 $G(y,z),G(y,w)\le C h_r$，也只付 $C u_r^2/r$。把游走核换为 $G$，前两项不超过 $C u_r B_{4r}$，最后一项最多 $C r^3h_r^2 u_r\le C u_r B_{4r}$。Markov 不等式在 (1) 留下的同一批报告上同时控制这两个能量，即得 (7)。特别，从离 $y$ 距固定倍 $r$ 的站出发，一枚独立三维简单游走命中 $S$ 的概率有固定下盖，由最后离开公式及其 $c/r$ 的 Green 下界得到。这里承担容量的是原亏损所选根上的真实站。

另有一项逐尺度的低温度灵敏度比较，在 $q(r)=r^{-3/2+o(1)}$ 分支也适用。记 $\epsilon_R=\sup_{ij\text{ 近邻}}\operatorname{Cov}(\sigma_i\sigma_j,Y_R^2)/u_R^2$，在远磁量保住的壳中用 DSS 单位向量写 $p_R(y,z)=\langle v_y,v_z\rangle$。逐近邻格步有 $\|v_i-v_j\|^2=\operatorname{Cov}(\sigma_i\sigma_j,Y_R^2)/(F_iF_j)\le C\epsilon_R$。从 $y$ 朝窗内走，故到 $L=c\epsilon_R^{-1/2}$ 格内各点有 $p_R\ge1/2$，取固定 $c$ 小且 $L$ 不超过一小倍 $R$。以 (3) 直接恢复同一根，得到固定正概率达到 $cL$（正对数包络）或 $L^{1-\delta}$（任意固定 $\delta>0$ 的振荡情形），在所用厚壳同时有 $c u_L$ 真站。它补充已有的 $\epsilon_R^{-\gamma}$、$\gamma<1/3$ 范围的趋一结论，此处的大半径下盖是正常数。[有号 Gram 与近邻磁热协方差 (5)](magnetic-contact-width-flow.md) · [小根的逐锚上盖 (10)–(11)](vacuum-root-boundary-response.md#对普通根先平均查键费再恢复孔内的磁端)

## 在同一普通簇上改变磁窗的尺度

下面固定 $y=0$。上述宏幂下盖也迫使一个有号磁窗在真删图上变得更易涨落。写 $r=\lfloor R^\theta\rfloor$、$A=Y_R/G(0,Y_R)$、$B=Y_r/G(0,Y_r)$。在普通双无源的同一 $C=C_0$ 上记
$$
 X=\Delta_C G(A,A),\qquad Y=\Delta_C G(B,B),\qquad Z=\Delta_C G(A,B).
$$
三者逐项非负，准确的一访给 $EX=EY=EZ=1$。若原场所有子列高斯，设 $R$ 取 (1) 的逐尺度或其后的共同纪录列，则对固定 $\theta<1$ 有
$$
 E\sqrt{X Y}\le1-c_\theta,\qquad
 E(Z-\sqrt{X Y})_+\ge c_\theta .                                     \tag{8}
$$
事实上在同一普通簇报告上分别乘 $X,Y$ 就是 $\nu_{0,R},\nu_{0,r}$。前者使 $\operatorname{rad}_0 C\ge r$ 的概率有正下盖，振荡情形以 $\theta<\theta'<1$ 留余量；后者对此事件的概率趋零。为核对起点固定，逐锚有 $E Y^2\le C d^\square_{Cr}/h_r$。这由单根平方损上盖，以及 $\sigma_0$ 和其余三枚 $Q_r$ 磁端同时平移到 $Q_{Cr}$ 的四槽和取得；非负四点先平移 $c r^3$ 次，再除去该次数。所以 $E[Y\mathbf1_{\operatorname{rad}\ge r}]\le C\sqrt{d^\square_{Cr}q(cr)/h_r}\to0$。在大半径事件的指示上分别用 Cauchy–Schwarz 即使两份密度的亲和量与一相隔固定份额，证得 (8)。[单根平方磁损 (2)–(3)](critical-vacuum-root-radius.md#有限图中的方差损和实际占站)

可以在事先固定的有限组磁源上读到这个差额。有仅依 $\theta$ 的有限集 $\mathcal T_\theta\subset(0,\infty)$ 和常数 $c'_\theta>0$ 使
$$
 \max_{t\in\mathcal T_\theta}
 E_{00}\!\left[
  \{\operatorname{Var}_{H-C}(\sqrt{t}A-B/\sqrt{t})
       -\operatorname{Var}_H(\sqrt{t}A-B/\sqrt{t})\}_+
                           \right]\ge c'_\theta .                      \tag{9}
$$
先把 $\inf_{t>0}(t X+t^{-1}Y)/2=\sqrt{X Y}$ 的 $t$ 截至 $[\delta,\delta^{-1}]$。当本来最小点在左端外时，$Y\le\delta^2 X$，截断所添至多 $\delta X$；另一端同理，故平均损失至多 $2\delta$。再在此紧区间取相邻倍率 $1+\eta$ 的有限网，最小值至多放大 $1+\eta$。先选 $\delta$、再选 $\eta$，使两笔费用小于 (8) 的一半。网中每个候选的 $2Z-tX-t^{-1}Y$ 恰为 (9) 中的实际方差增加。将其正部在有限网上相加即可。这项测量保留同一份普通无源原点簇、同一锚规范和真正的删域方差；它需要分别测正、负两种站权。尽管两个正窗各自的磁量随删根而减，在一个固定有号组合上，方差增加的正部不能消失。

## 同一批二站中的两臂与磁损

在同一有限图、同一正磁源 $Y$ 中，从 $y$ 分别按 $f_b G(y,b)/F_y$ 抽两外端 $b,d$，再抽两份独立有源整数 $yb,yd$。记它们的并根访问 $w$ 的概率为 $A_y(w)$，磁损所选 $C_y$ 的访问概率记为 $V_y(w)$。对任意确定、非负且对称的二站权 $h_{yw}=h_{wy}$，有
$$
 \sum_{y,w}h_{yw}F_y^2[A_y(w)-V_y(w)]
   =\sum_{y,w}h_{yw}G(y,w)
                  \operatorname{Cov}(\sigma_y\sigma_w,Y^2)\ge0 .       \tag{10}
$$
这是同温、同窗、有限远端的比较。令 $L_{y,w}=F_w-G_{H-C_y}(w,Y)$。先揭另一张普通双无源的 $C_w$，两份远腿在余图各有一条磁量，故
$F_y^2 A_y(w)=2F_y F_w G(y,w)-E L_{w,y}^2$。对磁损根，固定钟的两访恒等式给 $F_y^2 V_y(w)=G(y,w)U(y,w,Y,Y)-E L_{y,w}^2$。两个平方项在对称求和时精确抵销。这里不把两者逐报告相减，有限窗下也没有逐锚逐站的抵销。[单根二访及删域平方损 (2)](fixed-clock-magnetic-root.md#把两访的差额精确读成普通真空根的平方损)

对于支持在相距至多 $r$ 格、各站均在原盒内的对称权，上述 Gram 邻步界使 (10) 的右侧至多为 $C\epsilon_R r^2\sum h_{yw}G(y,w)F_yF_w$。$A_y(w)$ 至少为 $G(y,w)F_w/F_y$，因为揭出 $C_w$ 后剩余比 $0\le q\le1$ 满足 $1-q^2\ge1-q$。所以若 $\epsilon_R r^2\to0$，两份原律对此类一访读数的相对差趋零。此式把局部 IIC 之前的有限磁端保留在原图，不需将增长盒上的局部函数用所有减键的指数代价展开。至于固定比例半径，(10) 所余的是同一原模型中的远磁热协方差。

(1) 允许亏损选根的半径是 $R^{1-o(1)}$ 而仍为 $o(R)$。在正对数支取 $r=\epsilon R$ 时，(6) 所给的概率仍可降到 $1/[\log R(\log\log R)^2]$ 量级。独立提高这批实际根在固定比例处的到达率，或将 (9) 的正部平均在同列压到零，才会排除这一高斯分支。
