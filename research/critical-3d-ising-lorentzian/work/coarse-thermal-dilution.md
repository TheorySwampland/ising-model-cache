# 把一盒真实热损失完整保留的两层稀释

在有限自由最近邻铁磁图 $H$ 上取零场、$\beta\in[\beta_c/2,\beta_c]$，$g$ 为原磁二点。给非负格点磁源 $F$，记 $G_F=g(F,F)>0$，$g_F(z)=g(F,z)$，$U_F=-\kappa_4(F)/2$。对顶点集 $A$ 以
$$
 \Delta_A(F)=G_F-g_{H-A}(F,F)
$$
记真实删点导致的磁腿损失，删掉的端点补零。抽一份 $FF+0$ 原电流的完整有源分量 $T$，两个外端按 $F(a)F(b)g(a,b)/G_F$ 选取。原删域恒等式是 $U_F=G_F E_T\Delta_T(F)$。[原四端与完整源分量](first-order-current-diagonal.md#四端接通与原磁源的-hölder-不等式)

取有限组彼此相隔至少 $r+2$ 的顶点盒 $Q_i$，$r\ge1$。在各盒内独立以概率 $p\in[0,1]$ 标记每个格点，$A_i=T\cap Q_i\cap\{\text{标记点}\}$。定义
$$
  L_{r,F}(p)=G_F\sum_iE_{T,\mathrm{标记}}\Delta_{A_i}(F).
$$
每盒都在同一张未改母图上**单独**删除被标出的整批点。设 $Q=\bigcup_i Q_i$，用 $i(u)$ 记 $u\in Q$ 所在的盒。另以概率 $\theta\in[0,1]$ 独立选择整盒，则
$$
 U_F\ \ge\ \theta L_{r,F}(p)
 -C_\beta\theta^2p^2\!
   \sum_{\substack{u,v\in Q\\i(u)\ne i(v)}}
      g_F(u)^2g(u,v)^2g_F(v)^2 .                                    \tag{1}
$$
两层选择在给定同一份 $T$ 后独立于电流。每盒内部的所有热相互作用都留在 $L$；误差只含相隔至少 $r$ 的原平方磁腿。Aizenman–Fernández 在均匀正场用独立原键的两次热展开，并以同温度的全泡图支付第二次插入。(1) 在零场按整盒保留一次项，盒内可以取 $p=1$。[Aizenman–Fernández，(5.37)–(5.51)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf) · [已知单温的两侧估计](ghost-crossover-scale.md#实场响应的两侧)

## 不同盒之间的二次项

固定 $T$ 和盒内标记。删去 $A$ 的每条入射键会把各 $z\in A$ 留为孤立自旋。因此 $\Delta_A$ 等于删键的损失加 $\sum_{z\in A}F(z)^2$，后项在不交盒中可加。给一批已选择的盒依序删键，用微积分基本定理将实际边际损失与每盒的单独损失比较。两者之差只在两枚不同已选择盒中各取一条物理键 $e,e'$，乘 $J_eJ_{e'}$ 并在 $[0,1]^2$ 上积分 $\partial_{J_e}\partial_{J_{e'}}g(F,F)$；未涉及的已改键仍是原耦合的某个 $[0,1]$ 倍。只需对该混合导数作单侧上盖。

若 $e$ 入射 $u$、$e'$ 入射 $v$，零场三键能量累积量的磁链界对任意如此减弱的图均给
$$
       \partial_{J_e}\partial_{J_{e'}}g(F,F)
               \le C_\beta\,g_F(u)g(u,v)g_F(v).
$$
所有端点比较都在未削弱的母图进行，原邻键上的 GKS 比较可移过一格。这一估计对任意 $a,b$ 的 $g(a,b)$ 先用原链界，再按 $F(a)F(b)$ 求和。若一条被删键有两枚合格入射点，将两项都用于上盖即可。两盒均被选择给 $\theta^2$，其两个不同入射点均被标记再给 $p^2$。同一份 $T$ 的原两访给
$$
   G_F\Pr(u,v\in T)\le 2g_F(u)g(u,v)g_F(v).
$$
每点最多六条入射键，于是所有跨盒积分之和由 (1) 的误差控制。所删并集包含于 $T$，其完整磁损失不超过 $\Delta_T$，这就证明 (1)。[零场三能量链界，引理 2.7–2.8](https://arxiv.org/html/2510.23423v2#S2.SS1) · [同一有源分量的两访，命题 A.3](https://arxiv.org/html/1912.07973v4#A1.SS2)

在精确临界全格取固定宽非负概率源 $F_R(x)\le C R^{-3}$，支撑在 $O(R)$ 窗。记 $h_R=\chi_R/R^3$，$\chi_R=\sum_{Q_R}g(0,z)$，$B_R=\sum_{Q_R}g(0,z)^2$。所有盒限在固定 $O(R)$ 窗内，则 $g_{F_R}(u)\le C h_R$，由 MMS 和固定倍率比较得到。在有限自由图先用 (1)，再作耗尽。对于可能需要识别的局部 $T$ 律，可沿同一耗尽选取聚点；(1) 也逐个有限盒成立。以
$$
   \lambda_R=\frac{U_{F_R}}{R^3h_R^4},\qquad
   \Lambda_{r,R}(p)=\frac{L_{r,F_R}(p)}{R^3h_R^4}
$$
记同单位的两项，得到
$$
        \lambda_R\ge\theta\Lambda_{r,R}(p)
                   -C\theta^2p^2[B_{CR}-B_r].                       \tag{2}
$$
改变半宽或端点取整只需按实际距离略作固定倍率调整。此处 $\lambda_R\asymp d_R R^3/\chi_R^2$，其中 $d_R=-\kappa_4(F_R)/G_{F_R}^2$。只要 $p>0$ 且 $\Lambda_{r,R}(p)>0$，在 $[0,1]$ 内优化 $\theta$ 可得
$$
       \lambda_R\ge c\,
       \frac{\Lambda_{r,R}(p)}
                  {1+p^2[B_{CR}-B_r]/\Lambda_{r,R}(p)} .            \tag{3}
$$
例如若同一对原尺度允许 $p\le C\lambda_r$ 且 $\Lambda_{r,R}(p)\ge c\lambda_r$，则推出
$$
 \frac{d_R}{d_r}\ge
 c'\frac{(\chi_R/\chi_r)^2(r/R)^3}
                 {1+C'\lambda_r(B_{CR}-B_r)}.                       \tag{4}
$$
在两个严格平方记录上 $B_r\asymp\chi_r^2/r^3$，因此分母中可使用 $d_r$ 乘实际泡图比。相应 $\Lambda$ 下界尚未证明。

## 两个直接的原格校准

记 $D_z(F)=G_F-g_{H-\{z\}}(F,F)$。二层量的起点斜率准确为
$$
       L_{r,F}'(0)=\sum_{z\in Q}g_F(z)^2 D_z(F).                    \tag{5}
$$
因为一盒在 $p=0$ 的一导只标出一站，而 $G_F\Pr(z\in T)=g_F(z)^2$。在母图上有常数倍比较
$$
 D_z(F)\asymp_\beta F(z)^2+
          \sum_{e\ni z}\partial_{J_e}g(F,F).                         \tag{6}
$$
确实单条边 $e=\{v,w\}$ 的删除损失准确是 $\tanh J_e\,\partial_{J_e}g(F,F)/(1-\tanh J_e\,g(v,w))$。同时删一颗星的费用至少为其中任一单边，另付被删端点对角。在反向，对至多六条已削弱的键作热积分。每个一阶导数是两种配对的正分离电流权；减弱这有限组键只能降低各个分子中整数电流的单项权，未归一源和的公共分母改变有固定倍数上界。这给各积分不超过原导数乘统一常数。这里星内原耦合为 $\beta$。由此即使只研究 (5)，也需面对真实的原热响应。[热导数的原分离记录](local-thermal-bridge.md#仅对一条比较磁腿选择小试验域)

例如在边长足够大的均匀三维周期图，$F$ 取全图格点质量 $1/N$，并使 $|Q|/N$ 在固定正常数之间。单站校准 (5)–(6) 是有限图恒等或比较，单独适用于这张周期图。此时 $g_F(z)=\chi/N$，$G_F=\chi/N$，故 $L_{r,F}'(0)/(N G_F^4)\asymp_\beta (1+\partial_\beta\chi)/\chi^2$。固定亚临界温度后取热力学极限，再令温度趋临界，后者趋零。在 $p=0$ 简单取一导不能给 (4) 所需的统一单次效率。[同一物理热导数的消失](current-ergodic-intersection.md)

另有完整小源自身的强度校准。令 $F_r$ 支撑于 $Q_r$，将单盒取为 $Q_{Ar}$、$p=1$、$A\ge4$。则
$$
 0\le U_{F_r}-
      G_{F_r} E_T\Delta_{T\cap Q_{Ar}}(F_r)
  \le C\sum_{z\notin Q_{Ar}}g_{F_r}(z)^4
  \le C'\,\frac{r^3h_r^4}{A}.                                      \tag{7}
$$
给定 $T$，在已删近块的余图再删其外段。在任意零场铁磁图，一组删点所减的 $g(F,F)$ 至多为 $C_\beta\sum_{z\ {\rm 被删}}g(F,z)^2$：逐站可由在该站固定 $+$ 或 $-$ 的条件方差公式，以及 DSS 将条件外场的截断二点上盖于零场删点图得到；也可用删星及 Lebowitz 一阶链。按顺序删除，正源允许 GKS 将每次余图腿上盖到母图。对 $z\in T$ 的一访问再积分即得首个上界。对紧源和 $|z|\ge Ar$，滑动红外及 MMS 给 $g_{F_r}(z)\le C h_r r/|z|$。三维四次方尾和给末式。若有限母图已纳入这一单盒，(7) 首行的差直接等于零。对无限原图，(7) 是绝对截断误差；当 $\lambda_r$ 很小时，要用它保住相对质量仍须 $A$ 大于 $1/\lambda_r$ 的常数倍。

式 (2) 将裸的同盒泡图替成一个可在确定尺度和同一源分量上读取的非线性盒响应。式 (7) 识别了用 $r$ 源读取该响应的费用；(4) 还需要将它转给 $R$ 源，且在规定的盒内稀释强度保留足够份额。现有单温下界 $\lambda_\beta\gtrsim B(\beta)^{-3}$、起点斜率 (5) 及绝对误差 (7) 都没有给出这项相对跨尺度比较。

## 同一温度下热斜率的近根标定

现在取平移不变的亚临界无限格或先取均匀有限周期图，仍令 $g(x,y)=G_{\beta,0}(x,y)$、$\chi=\sum_x g(0,x)$。以下 $r$ 以最大范数格距计，$B_{>r}=\sum_{|x|>r}g(0,x)^2$，$\beta_c/2\le\beta<\beta_c$。用
$$
 A(a,u;v,b)=g(a,u)E_{T\sim Q_{au}}g_{H-T}(v,b)
$$
记两条指定有源电流的真分离权。原热导数将两个定向的 $A$ 恰好加为该键的能量协方差。记
$$
 \begin{aligned}
 s_\beta&=\frac{\partial_\beta\chi}{6\chi^2}
       =\frac1{6\chi^2}\sum_{u,v\sim u,b}A(0,u;v,b),\\
 s_\beta(r)&=\frac1{6\chi^2}\sum_{u,v\sim u,b}g(0,u)
             E_{T\sim Q_{0u}}g_{H-(T\cap Q_r(u))}(v,b).
 \end{aligned}                                                     \tag{8}
$$
两式都在相同温度和同一全图上。第二个量只在与物理近邻根 $u,v$ 相邻的 $r$ 盒内删除第一条真源分量。$r\ge1$ 时有
$$
 s_\beta \le s_\beta(r)\le
       [1+C B_{>r}]s_\beta+C B_{>r}/\chi .                         \tag{9}
$$
因此原 (5.31) 中以整个零场泡图付款的热响应还有一个从指定半径起算的版本，右边的近根标定量 $s_\beta(r)$ 保留了原电流与删图腿的联合权。

固定 $T,u,v$。写 $D=H-(T\cap Q_r(u))$、$D'=H-T$。若 $v\notin D'$，它已在 $D$ 被删；剩下可假设 $v\in D'$。若 $b\in T\setminus Q_r(u)$，用 $g(v,b)$ 支付 $g_D(v,b)$。若 $b\in D'$，对从 $b$ 出发的磁腿用 $D'$ 相对于 $D$ 的 Simon–Lieb 差分界。其边界键的外端 $k$ 必须在 $T\setminus Q_r(u)$。用原同一邻键的 GKS 比较，可将靠 $v$ 的那条腿移到 $k$；故
$$
 g_D(v,b)-g_{D'}(v,b)
 \le {\bf1}_{b\in T\setminus Q_r(u)}g(v,b)+
 C\sum_{\substack{k\in T,\ |k-u|>r\\l\sim k}}
                         g(v,k)g_{H-T}(l,b).                         \tag{10}
$$
第一项乘 $g(0,u)$ 并取 $T$ 均值，其一访准确给 $g(v,b)g(0,b)g(b,u)$。对 $|b-u|>r$ 的 $u,v\sim u$ 求和，由邻键比较至多 $C B_{>r}g(0,b)$，再对 $b$ 求和得 $C\chi B_{>r}$。第二项使用同一份真正分离记录的两种揭示次序，
$$
 \begin{aligned}
 g(0,u)E_T[{\bf1}_{k\in T}g_{H-T}(l,b)]
 &=g(l,b)E_{S\sim Q_{lb}}
                  [g_{H-S}(0,k)g_{H-S}(k,u)]\\
 &\le g(k,u)A(0,k;l,b).
 \end{aligned}
$$
因此对 $|k-u|>r$ 的 $u,v\sim u$ 求和，平方泡只出现于盒外；其余 $k,l\sim k,b$ 之和恰是同一个热导数 $\partial_\beta\chi$。用 (8) 的分母归一就得到 (9)。可先在有限自由盒使用点态 (10) 和揭示次序，再自由耗尽，固定亚临界后各全格总和有限。[原分离图的换序式 (3)](local-thermal-bridge.md#仅对一条比较磁腿选择小试验域) · [子图的 Simon–Lieb 差分，式 (2.17)](https://arxiv.org/html/2510.23423v2#S2.SS1)

还可让远泡保留第二条腿的真实删域费用。以 $k=0$ 为根，在它的六个邻点 $l$ 中均匀取一个，再以 $g(l,b)/\chi$ 抽终点 $b$、按 $Q_{lb}$ 取完整源分量 $S$。令 $\chi_S(0)=\sum_xg_{H-S}(0,x)$，其中已删根补零。在这份基准律中 $E[\chi_S(0)/\chi]=s_\beta$。再按 $\chi_S(0)/(\chi s_\beta)$ 重加权，记为 $\nu_\beta$。定义
$$
 \mathfrak B_{>r}^{\rm sep}=
         E_{\nu_\beta}\sum_{|u|>r}g(0,u)g_{H-S}(0,u)\le B_{>r}.
$$
则更有
$$
    s_\beta(r)\le s_\beta[1+C\mathfrak B_{>r}^{\rm sep}]
                         +C B_{>r}/\chi
                  \le C' s_\beta[1+\mathfrak B_{>r}^{\rm sep}].     \tag{11}
$$
确实在换序等式中保留 $g_{H-S}(k,u)$。由平移不变性把原固定根 $0$ 改成求和的出发点 $a$、求和的 $k$ 改成固定原点；第一条删域腿据此准确求成 $\chi_S(0)$。剩余外磁腿 $g(v,0)$ 仍以至多 $C g(u,0)$ 上盖，余下的量就是 (11) 首个右侧。最后用三维红外 $B^2\le C\chi$ 和原热导数下盖 $s_\beta\ge c/(1+B)$，使 $B_{>r}/\chi\le C s_\beta$，只用于吸收终点本身被删除的那一项。[三维红外与原热斜率](marginal-bubble-response.md)

式 (8)–(11) 控制的是原最近邻热响应的近、远差。单温的总泡本身分不出 $s_\beta(r)$ 和这份分离条件下的远泡。目前还没有以 $d_r$ 下盖 $s_\beta(r)^2$，或以 $B/B_r$ 上盖 $\mathfrak B_{>r}^{\rm sep}$；这些分别是短程归一和远程跨距需要的补充。

## 从亚临界的零场热响应回到临界紧源

记 $B=\sum_xg(0,x)^2$，$D=-\sum_{x,y,z}\kappa_4(\sigma_0,\sigma_x,\sigma_y,\sigma_z)$，均取同一亚临界温度。对每个 $r\ge1$ 置
$$
 K_\beta(r)=\max\left\{B^{-3},\
           \frac{s_\beta(r)^2}{B[1+\mathfrak B_{>r}^{\rm sep}]^2}\right\}.
$$
在原最近邻模型上
$$
                       \frac{D}{\chi^4}\ge c K_\beta(r).              \tag{12}
$$
先在边长为四的倍数的均匀周期图上令 $F=1/N$，以 $4\mathbb Z^3$ 的格点作互相分开的单点盒，且 $p=1$。这张图上的导数链界可直接用 (2.10) 第一行的任意有限铁磁图形式，最后以本周期图的邻键作 GKS 比较。由 (5)–(6) 或直接展开单点盒，$(N G_F^4)^{-1} L_{1,F}(1)\ge c\,\partial_\beta\chi/\chi^2$，而 (1) 中归一的二次费用不超过 $C\theta^2 B$。$U_F/(N G_F^4)=D/(2\chi^4)$，$s_\beta\le1$。取 $\theta=c_0s_\beta/B$ 得 $D/\chi^4\ge c s_\beta^2/B$。固定亚临界温度取周期热力学极限；同样可将结论从自由盒求内点空间平均传递。亚临界指数衰减保证各个导数和收敛。再代入 (11) 与已有 $s_\beta\ge c/(1+B)$ 即是 (12)。原三次泡图下盖也可以单独从正场结果取 $h\downarrow0$。[原热导数与单温正场下界](ghost-crossover-scale.md#实场响应的两侧) · [每一削弱耦合上使用的零场链界 (2.10)](https://arxiv.org/html/2510.23423v2#S2.SS1)

令 $\Psi_\beta(u)=\chi^{-1}\sum_{|x|>u}g(0,x)$。$D$ 中仅对至少一枚磁端距标记端 $0$ 超过 $\rho$ 的项求和，其和至多为
$$
                               C\chi^4\Psi_\beta(\rho/2).             \tag{13}
$$
事实上以原四端树图 $2\sum_z\prod_i g(x_i,z)$ 上盖负四阶。若 $x_1=0$、$|x_i|>\rho$，则 $|z|>\rho/2$ 或 $|x_i-z|>\rho/2$；涉及的四条位移在这一求和树图中各自按 $g/\chi$ 计。此处没有将真实四源端点假作独立。[原四端树上盖](ghost-crossover-scale.md#自由端点的加权共同访问)

取固定非负光滑探针 $f$，它在某个开立方体上有正下界，令 $d_R$ 为临界 $f(\cdot/R)$ 原磁和的负四阶除其方差平方。$\chi_{c,R}$ 是临界两点在 $Q_R$ 的质量。由 (12)–(13) 可得
$$
 d_R\ge \frac{c_f\chi^4}{R^3\chi_{c,R}^2}
          [K_\beta(r)-C_f\Psi_\beta(c_f'R)]_+ .                      \tag{14}
$$
将第一端取在上述正立方体的内部后，有 $\asymp_f R^3$ 个整数平移可容纳三端距它各至多 $2c_f'R$ 的所有形状。临界零场负四点逐点支配亚临界负四点，且临界方差至多 $C_f R^3\chi_{c,R}$；由此得到 (14)。[四阶的铁磁单调性与同一固定临界探针](ghost-crossover-scale.md#一个固定临界块的四点判据)

特别取实际亚临界锐长度 $L=L(\beta)$，在 $Q_L$ 中有一个含原点的有限集合，使其外向 Simon–Lieb 通量不超过统一 $\theta_0<1$，容许 $L$ 作固定倍数调整。把 Simon–Lieb 对 $|y|>n(L+1)$ 的所有终点 $y$ 求和：每一外向键的外端距原点至多 $L+1$，故 $\Psi_\beta(n(L+1))\le\theta_0\Psi_\beta((n-1)(L+1))$。于是任意
$$
 R\ge C_f(L+1)[1+\log B]
 \quad\Longrightarrow\quad
 d_R\ge \frac{c_f'\chi^4}{R^3\chi_{c,R}^2}\,K_\beta(r).            \tag{15}
$$
这一步只用零场，因为 $K_\beta(r)\ge B^{-3}$ 足以吸收 (14) 的磁尾。若有更好的近根读数，可直接用 $\Psi_\beta(c_f'R)\le K_\beta(r)/(2C_f)$，有时可在更小的实际半径使用 (14)。[原锐长度与 Simon–Lieb 通量定义](https://arxiv.org/html/2404.05700v2#S1.SS1)

例如在一个指定的尺度对，若另有 $s_\beta(r)^2\ge c\,d_r$、$1+\mathfrak B_{>r}^{\rm sep}\le C B/B_{c,r}$、$B\ge cB_{c,r}$，则 (12) 的第二项至少为 $c(d_r/B_{c,r})(B_{c,r}/B)^3$。若这对尺度还满足 (14) 的尾条件、$\chi_\beta\asymp\chi_{c,R}$ 及 $B_{c,r}\asymp\chi_{c,r}^2/r^3$，就得到
$$
 \frac{d_R}{d_r}\ \ge\
   c\,(\chi_{c,R}/\chi_{c,r})^2(r/R)^3(B_{c,r}/B)^3 .
$$
这个条件结论显示三次泡图比如何进入真正临界探针。对于任意指定的两枚记录，目前未得到所列短程标定、筛后远泡上盖和温度匹配。

## 两个尺度都在精确临界全格的版本

取 $H=\mathbb Z^3$ 的临界无限自由态。令 $\Omega=Q_R$、$\Gamma=Q_{MR}$，其中 $M$ 是预先固定的充分大常数。$F$ 为 $Q_{(M+2)R}$ 的均匀概率源；于是对 $\Gamma$ 及其一格邻域的所有 $k$ 都有 $g_F(k)\asymp_M h_R$，因为 $Q_R(k)$ 整个位于源内，而固定倍率盒的磁质量只差常数。以下实际的 $F$ 外端和电流均在全格，只把一条用于比较的磁腿限制于 $\Gamma$。写 $Q_{Fu}$ 表以 $F(a)g(a,u)/g_F(u)$ 抽 $a$ 后的 $au+0$ 真实源分量律，记
$$
\begin{aligned}
 A_F(k;l)&=g_F(l)E_{S\sim Q_{Fl}}g_{H-S}(k,F)
          =g_F(k)E_{T\sim Q_{Fk}}g_{H-T}(l,F),\\
 P_R&=\sum_{k,l\in\Gamma:\,k\sim l} A_F(k;l),\qquad
 s_R=\frac{P_R}{R^3h_R^2},\\
 S_{r,R}&=\frac{1}{R^3h_R^2}\sum_{u\in\Omega,v\sim u}
        g_F(u) E_{T\sim Q_{Fu}}
                  g_{\Gamma-(T\cap Q_r(u))}(v,F).
\end{aligned}                                                       \tag{16}
$$
全部键按两个方向分别求和。$S_{r,R}$ 的最后一条腿在自由图 $\Gamma$ 中计算，所以也只保留 $F$ 落在 $\Gamma$ 的部分。按 $P_R^{-1}g_F(l)Q_{Fl}(dS)g_{H-S}(k,F)$ 取一枚定向近邻键和一份真实删域记录，记其律为 $\nu_R$。对 $1\le r\le R$ 置
$$
 \mathfrak B_{r,R}=E_{\nu_R}
          \sum_{\substack{u\in\Omega\\|u-k|>r}}
                  g(k,u)g_{H-S}(k,u)\le B_{(M+1)R}-B_r .
$$
对于这两个指定的原临界尺度，有
$$
 \begin{aligned}
      S_{r,R}&\le C_M [1+\mathfrak B_{r,R}]s_R,\\
      d_R&\ge c_M\frac{\chi_R^2}{R^3B_{C_MR}}\,
                       \frac{S_{r,R}^2}{[1+\mathfrak B_{r,R}]^2}.
 \end{aligned}                                                       \tag{17}
$$
其中的 $d_R$ 可取题面任一固定非负非零光滑探针，常数另依该探针。这个版本可在任何两枚原记录上直接使用。

先在 (10) 改用 $\Gamma-(T\cap Q_r(u))$ 与 $\Gamma-T$。被 $T$ 删去的远端费用至多为
$$
 C\sum_{b\in\Gamma}F(b)g_F(b)
                 \sum_{\substack{u\in\Omega\\ |b-u|>r}}g(b,u)^2
       \le C_M h_R[B_{(M+1)R}-B_r].
$$
这里已用 $Fu$ 真源在 $b$ 的一访。其余边界键的粗腿由 $g_H$ 上盖，$g_{\Gamma-T}(l,b)\le g_{H-T}(l,b)$；比较的常数项 $g_{\Gamma-T}(v,F)$ 也可用全格删域腿上盖。所有付费的 $k,l$ 仍都在 $\Gamma$。在后一条全格腿上用 (10) 后的确切换序，保留 $g_{H-S}(k,u)$，即得
$$
 S_{r,R}\le [1+C\mathfrak B_{r,R}]s_R+
                C_M[B_{(M+1)R}-B_r]/\chi_R .                        \tag{18}
$$
对固定 $R$ 可先在较大的自由图做此有限和比较，再取全格。临界源分量的表示和同一完整分离记录使用原无限自由态。

$s_R$ 本身有足以吸收最后一项的下界。对[原近根热桥式 (2)](local-thermal-bridge.md#仅对一条比较磁腿选择小试验域)取小图 $\Gamma$，按 $F(a)F(b)$ 积分并对 $u\in\Omega$ 求和。下盖左侧只用 $b\in Q_R(u)$、$|b-u|>k_0$。在这里取 $k_0$ 为固定大数，红外界及紧源两点行和比较使 $g_F(u)-g_F(b)g(b,u)\ge c_M h_R$。另外 $\sum_{b\in Q_R(u),\,|b-u|>k_0}g_\Gamma(u,b)\ge c\chi_R$ 对所有 $u\in\Omega$ 成立：六面反射及滑动红外给离面距离至少 $(M-1)R$ 时原两点的损失至多 $C h_R/(M-2)$，先固定 $M$ 大，有限个近点只减 $O_{k_0}(1)$。$\chi_R\to\infty$ 允许略去有限小尺度。因此左侧至少 $c_M R^3h_R^2$。右侧的每枚定向键只有 $\sum_{u\in\Omega}g_\Gamma(u,k)g(k,u)\le B_{(M+1)R}$ 的系数，给出
$$
                        s_R\ge c_M/B_{C_MR}.                         \tag{19}
$$
局部红外还给 $B_{C_MR}^2\le C_M\chi_R$：在半径 $\sqrt{\chi_R}$ 内按逆距平方求和，外侧用 $g^2\le Cg/\sqrt{\chi_R}$ 及固定倍率磁质量比较。由 (19) 即可把 (18) 的端点费用吸收进 $C_Ms_R$。这里自由盒仅用于比较腿；它的物理边界没有进入 $A_F$ 的定义。[六面反射误差](free-cylinder-variance.md) · [滑动红外的固定倍率比较](https://arxiv.org/html/1912.07973v4#S5.SS3)

最后在 (1) 取 $\Gamma$ 内的互相分开单点箱。用 $4^3$ 个平移同余类中 $\sum_zD_z(F)$ 最大的一个，取 $p=1$。(6) 以及 $\Gamma$ 上 $g_F(z)\ge c_M h_R$，使一次项至少 $c_M h_R^2P_R$。归一于 $R^3h_R^4$ 的二次项至多 $C_M\theta^2B_{C_MR}$。$s_R\le C_M$，故取 $\theta=c_Ms_R/B_{C_MR}$，得到 $\lambda_R\ge c_Ms_R^2/B_{C_MR}$。原宽源的方差与 $h_R$ 可比；宽立方与题面尺度 $R$ 的探针通过固定个平移覆盖及原四槽 Hölder 作上下比较。这证明 (17)。[原四槽覆盖与题面探针](strict-record-volume-bound.md)

作为精确临界的一个充分条件，若同一对 $r,R$ 有 $S_{r,R}^2\ge c\,d_r$ 及 $1+\mathfrak B_{r,R}\le C B_{C_MR}/B_r$，且 $B_r\asymp\chi_r^2/r^3$，则 (17) 给
$$
 \frac{d_R}{d_r}\ge c'
       (\chi_R/\chi_r)^2(r/R)^3(B_r/B_{C_MR})^3 .
$$
两枚严格平方记录之间可直接使用这个条件。当前缺口都可在 (16) 的同一临界几何中测量：近根删域的实际剩余磁腿须足以标定小盒四点，远泡中真实删域的那一腿须留下所列的泡图比上盖。

### 一枚确定近根盒留下的磁腿

还可直接从原格为 $S_{r,R}$ 保住一份随 $r$ 可量化的质量。若 $R\ge C_M(1+r)^2$，则
$$
 S_{r,R}\ge c_M e^{-C_M(1+r)^2},\qquad
 1+\mathfrak B_{r,R}\ge
       c_M e^{-C_M(1+r)^2}
             \sqrt{\frac{\chi_R^2}{R^3B_{C_MR}d_R}} .                \tag{20}
$$
固定 $u\in\Omega$，令 $A=Q_r(u)$、$w=u+(r+1)e_1$，$\gamma$ 是 $u$ 到 $w$ 的直路。对 $Fu+0$ 两色指定以下有限个键：$\partial_E A$ 的全部跨界键、$\gamma$ 的全部键及 $\gamma\cap A$ 各点在 $A$ 内的全部侧键。第一色在整条直路每键一份，其余指定键为零；第二色在全部指定键为零。其余电流自由。这样在所有第一色外端位于 $A$ 外的记录中，完整源分量 $T$ 在 $A$ 内恰是 $\gamma\cap A$。指定键数至多 $C(1+r)^2$，包括整盒表面而未固定盒内真空。把此事件的概率乘回 $g_F(u)$，至少为 $e^{-C(1+r)^2}g_{H-A}(w,F)$：去掉所指定的键后，剩余第一色源为外端和 $w$，盒内其它分量与外域分开。直路权为 $\beta_c^{r+1}$，两份空源和的删键比各至少为 $e^{-\beta_c\,|\text{指定键}|}$，由能量绝对值至多一得到。

取 $K=\lceil C_M(1+r)^2\rceil$、$w'=w+Ke_1$，令 $R$ 大到这点在 $Q_{2R}$。在 $H$ 上仅切断 $A$ 的跨界键。由逐键 Lebowitz 上盖，$g_F(w')-g_{H-A}(w',F)$ 至多 $C_M(1+r)^2h_R/K$，因为所有端点到 $w'$ 至少 $K$、三维红外给每条这样的磁腿至多 $C/K$。令 $C_M$ 充分大得 $g_{H-A}(w',F)\ge c_Mh_R$，沿外侧直路以 GKS 返回 $w$ 只付 $(\tanh\beta_c)^K$。在指定事件上改用 $v=u-e_1$ 读第二条腿。$v'=v-\lceil C_M(1+r)\rceil e_1$ 在 $Q_{2R}$；上述自由盒反射给 $g_\Gamma(v',F)\ge c_Mh_R$。现在只需删 $\gamma\cap A$ 的 $O(1+r)$ 条入射键及其中的孤立端点；对 $v'$ 来说，与这些孤立自旋的磁二点已为零。相同的远点删键估计再沿未删直路返回 $v$，给 $g_{\Gamma-(\gamma\cap A)}(v,F)\ge e^{-C_M(1+r)}h_R$。对全部 $u\in\Omega$ 计这一方向，即得 (20) 首式，第二式来自 (17)。

因此沿 $d_R\to0$ 的严格平方记录，实际的 $\mathfrak B_{r,R}$ 对每个固定 $r$ 都趋于无穷。若 $r=r(R)$ 满足 $r^2=o(\log(1/d_R))$ 且 $R\ge C_M(1+r)^2$，同一结论仍成立。这里必须在 $\nu_R$ 的真实分离尺寸偏置下发散；普通无条件的远泡发散本身给不出这个读数。
