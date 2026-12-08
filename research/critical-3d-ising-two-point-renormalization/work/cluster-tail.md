# 用临界根簇的体积尾检验严格指数

记 $F(m)=\Pr_{\rm FK,\beta_c}(|C(0)|>m)$，$M(H)=\langle\sigma_0\rangle_{\beta_c,H}$，其中 $H>0$ 是无量纲齐次磁场。两个下指数为
$$
 a_F=\liminf_{m\to\infty}\frac{-\log F(m)}{\log m},\qquad
 a_M=\liminf_{H\downarrow0}\frac{\log M(H)}{\log H}.
$$
在精确三维最近邻原模型上，有
$$
 a_M\le a_F\le \frac{p_*}{6-p_*},\qquad
 a_M\ge\frac{7p_*-9}{9p_*-9}\quad(p_*>9/7).                          \tag{1}
$$
因此 $p_*<3/2$、$a_F<1/3$、$a_M<1/3$ 三者等价。只要得到根簇尾或实际临界磁化沿一列半径或场强的严格幂增益，就能完成本单元的阶段目标。此处没有证明哪一支发生。

## 从原格空间二点到两种磁指数

给定有限零场 FK 构形，用有场 Ising 权积分各簇的磁号，得到倾斜因子 $\prod_C\cosh(H|C|)$。合并两个簇使它非减，FK 正关联遂给
$$
 M(H)\ge E_{0}\tanh(H|C(0)|)\ge\tanh(1)F(H^{-1}).
$$
先在有限自由体积证明，再耗尽即可。若 $a<a_F$ 且 $0<a<1$，$F(m)\le C_a m^{-a}$。由[原球磁化四矩与截尾估计 (3)](cluster-distance.md)，$V_R\le C_a R^{6/(1+a)}$。在球内取固定比例半径的两点对，使其 $\ell^1$ 距离至多 $R$，MMS 给 $q(\lfloor R\rfloor)\le C V_R/R^6$（整数半径即可）。故 $p_*\ge6a/(1+a)$。结合已知 $p_*\le3/2$ 后取上确界，即得 (1) 的两条上界；$a_F=0$ 的情况直接成立。

反向取 $9/7<b<p_*$，$b<3/2$。对温差 $u=\beta_c-\beta>0$，令 $\mathcal X_\beta=\sum G_\beta$、$\mathcal B_\beta=\sum G_\beta^2$。GKS、MMS 与 $q_c(n)\le C_b(1+n)^{-b}$ 给
$$
 \mathcal B_\beta\le C_b\{L^{3-2b}+L^{-b}\mathcal X_\beta\}
           \le C'_b\mathcal X_\beta^{(3-2b)/(3-b)} .
$$
末步取 $L\asymp\mathcal X_\beta^{1/(3-b)}$。由[亚临界易感率的热微分不等式及积分](decorated-response.md)，$\mathcal X_{\beta_c-u}\le C_b u^{-(3-b)/b}$，进而 $\mathcal B_{\beta_c-u}\le C_b u^{-\zeta}$，$\zeta=(3-2b)/b<1/3$。Aizenman–Fernández 的临界等温线界在这一前提下给 $M(H)\le C_b H^{(1-3\zeta)/(3-3\zeta)}$。其约化温度在临界附近与 $u$ 相差有界正倍率。令 $b\uparrow p_*$ 即得 (1)。这一步使用已发表的磁化定理；将其用在三维靠的是上述从 $p_*$ 得到的泡幂界。[Aizenman–Fernández，式 (1.8)–(1.10)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=4)

## 端点时，原磁点对实际看见多大的簇

设 $p_*=3/2$。Duminil-Copin–Panis 的折叠下界 $q(n)\ge c/[nJ(n)]$ 及 $q(n)\le C_\xi n^{-3/2+\xi}$ 给出 $q(n)=n^{-3/2+o(1)}$，因而 $V_R=R^{9/2+o(1)}$，这里 $V_R$ 为半径 $R$ 的格球磁化方差。由 (1)，$F(m)\le C_\xi m^{-1/3+\xi}$ 对任意小 $\xi>0$ 成立。[折叠下界与 $J$ 的定义](cylinder-resolvent.md)

对原 FK 构形及其标记簇取概率律 $\mathbb Q_R$，按 $s_C^2/V_R$ 计价，其中 $s_C=|C\cap D_R|$。等价地，取球内一对有序站点并以实际二点权抽取，给定两站同簇。对每个 $\delta>0$，存在 $c_\delta>0$ 使
$$
 \mathbb Q_R\{R^{9/4-\delta}\le s_C\le |C|\le R^{9/4+\delta}\}
               \ge 1-O_\delta(R^{-c_\delta}).                         \tag{2}
$$
小端 $s_C\le m$ 的分子至多 $|D_R|E(N\wedge m)\le C_\xi R^3m^{2/3+\xi}$，代 $m=R^{9/4-\delta}$ 后除以 $V_R$。大端 $|C|>m$ 的概率至多 $3V_R/k^2+k|D_R| F(m)/V_R$，取 $m=R^{9/4+\delta}$、$k=R^{9/4+\delta/6}$。两处均先固定 $\delta$ 再选小 $\xi$，就有负幂余量。大 $\delta$ 的情形随小 $\delta$ 的包含关系得到。故对球内磁点对，集中结论同时适用于**球中的体积和完整簇体积**。

对 (2) 的事件，用 $s_C^2\le R^{9/4+\delta}s_C$ 并按站点求和，有
$$
 F(\lfloor R^{9/4-\delta}\rfloor-1)\ge
          (1-o(1))\frac{V_R}{R^{9/4+\delta}|D_R|}
          = R^{-3/4-\delta+o(1)} .
$$
取实半径或用邻近整数和尾的单调性，让 $\delta\downarrow0$，即得**全尺度** $F(m)=m^{-1/3+o(1)}$，$M(H)=H^{1/3+o(1)}$。因此若上述球内原磁点对抽样在无穷多半径以正的固定概率落到某个固定 $\delta$ 的窗口外，也排除端点。

## 平滑的边际体积尾必须有发散修正

接用仓内[有界折叠量的轴向轮廓，式 (1)](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)，可以进一步得到
$$
 \limsup_{m\to\infty}m^{1/3}F(m)=\infty,\qquad
 F(m)=m^{-1/3}\ell(m),\ \ell\text{ 慢变}\quad\Longrightarrow\quad\ell(m)\to\infty .       \tag{3}
$$
第一条也给 $\limsup_{H\downarrow0}H^{-1/3}M(H)=\infty$。若第一条不成立，[根簇内部距离的球方差上界 (3)](cluster-distance.md)给 $q(n)\le C n^{-3/2}$，已被折叠壳排除。

第二条需要处理慢变尾的低谷。假设 $m_j\to\infty$ 且 $\ell(m_j)\le C_0$。对任意固定 $t>0$，令 $S=t m_j^{4/9}$、$m=S^{9/4}$。则 $\limsup_j\ell(m)\le C_0$，上界与 $t$ 无关。取固定充分小的 $\eta>0$，Karamata 求和与 Potter 界给
$$
 E(N\wedge k)\le C k^{2/3}\max\{(k/m)^\eta,(k/m)^{-\eta}\}
 \qquad(k\ge1).
$$
常数与 $j,t$ 无关，充分大的 $j$ 可依 $t$；有限 $k$ 用常数吸收。对每个 $1\le s\le S$，写 $k=\sqrt{6V_s}$。将前式代入球方差的截尾不等式，若 $k\le m$ 得 $k/m\le C(s/S)^{3/(4/3+\eta)}$；若 $k>m$ 得分母为 $4/3-\eta$ 的同类更强界。这里用 $S^3=m^{4/3}$。MMS 因而给
$$
 q(\lfloor s\rfloor)\le C V_s/s^6
 \le C S^{-3/2}(s/S)^{-v},\qquad
 v=6-6/(4/3+\eta)<2 .
$$
于是 $J(\lfloor S\rfloor)/\sqrt S\le C'$，且 $S^{3/2}q(\lfloor S\rfloor)\le C'$，在每个固定 $t$ 的上极限中常数相同。先取 $t=1$，在 $R_j=\lfloor m_j^{4/9}\rfloor$ 的子列上折叠壳给 $R_j^{3/2}q(\lfloor tR_j\rfloor)\to\lambda/t$，$\lambda>0$。同一子列对每个固定 $t$ 的上盖却为 $C't^{-3/2}$（取整可用单调性稍动 $t$）。令固定的 $t$ 遍取大整数得到矛盾，证明 (3)。同一论证只需要尾的上包络：若 $M(H)=H^{1/3}\ell_M(1/H)$，$\ell_M$ 慢变，则 $F(m)\le C m^{-1/3}\ell_M(m)$。将上面 Potter 估计用于 $\ell_M$（对其上包络求和即可），也得 $\ell_M(m)\to\infty$。

严格指数尚未选出。(1)–(2) 把它落实为原根簇尾、齐次外场及磁点对的三个实际检验，(3) 排掉其中最简单的边际尾分布。与 (1)–(2) 不同，(3) 的强化继承所引仓内折叠壳原稿的证明状态。
