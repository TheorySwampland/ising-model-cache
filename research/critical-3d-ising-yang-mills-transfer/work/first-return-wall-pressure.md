# 同一条真实首次返回的壁压强与真空接触

在三维精确临界，取 $0<\delta$ 固定、$R=\lceil w^{1+\delta}\rceil$，$w\to\infty$。在一张真自由半盒 $H=[-M,M]^2\times[1,M]$ 令 $u=(0,0,1)$、$v_z=(z,1)$，$M=\lceil w^{4+2\delta}\rceil$。把 $H$ 与其关于第零格面的镜像通过**真实的**中间自旋层连成全自由盒 $\Lambda=[-M,M]^3$，所有原键都是 $c=\beta_c$。在 $u,v_z$ 之间按原磁权选取一次均匀配对的有序路 $\gamma$，只留 $w\le |z|_\infty\le R$、仅在首末时刻触壁、确曾到达第 $w+1$ 层并一直留在 $u+Q_R$ 的报告。记总磁权为 $E_H(w,R)$，其归一后的路律为 $P_{\rm ret}$。三维全高斯反设给 $E_H(w,R)\ge w^{-1/2-o(1)}$。已有下盖是在真实半空间证明的。每条给定的受限步序都在上述有限盒中，把半盒外键接回半空间只会压低它的软硬配分比，因而同一下盖直接适用于 $H$。[同一磁路真正首次返回的磁权 (1)–(5)](nested-face-return.md) · [具体步序的软先验与两点规范 (2)](routed-magnetic-bridge.md)

## 平衡壁号的平均消去首触前缀的偏差

对任意 $D\subseteq H$，将两份 $D$ 同时接到第零格面，面内横键照常，原本接向删站的键丢弃。以 $\nu_\Pi^0$ 记第零面独自成图的普通零场自旋律。$M_D(c\eta)$ 表 $D$ 的受场配分除以零场配分，只在仍在图中的第 1 层站施相应的 $c\eta_x$。设
$$
 L(D)=E_{\nu_\Pi^0}M_D(c\eta)^2,\qquad
                 \mathcal D_\Pi(K)=\log[L(H)/L(H-K)] .
$$
先不限制 $\gamma$，在 $u v_z$ 源的整数图上另加一份独立普通真空，$K$ 是并图的完整两源分量。在同一端权同一富化的整数报告上有
$$
 G_\Lambda(u,v_z)-G_\Lambda(\vartheta u,v_z)
       =G_H(u,v_z)E^{u v_z,0}_{H}\exp[-\mathcal D_\Pi(K)],
                  \qquad \mathcal D_\Pi(K)\ge0 .                     \tag{1}
$$
给中面真实号后，两侧独立。号的真实边际相对 $\nu_\Pi^0$ 的密度正比于 $M_H(c\eta)^2$。固定这组号的单侧截断两点，又准确等于 $G_H(u,v_z)E[M_{H-K}(c\eta)^2/M_H(c\eta)^2]$。这条删簇式先在全正场由换源得出，在有限图两边对各场分量均为实解析，故延拓至每一具体混号场。两个配分因子抵消，得 (1)。$L$ 随域增大，可将接往壁上的两套竖键作双曲展开，所有留下项的偶磁相关均随域增大。[真实平衡面的镜像差 (2)](single-wall-magnetic-screening.md) · [完整磁根的真实删簇式 (5)](film-surface-field.md)

整格差 $\Delta(z)=G(0,(z,0))-G(0,(z,2))$ 是一对关于第零面反对称的局部自旋在横距 $z$ 的相关的一半。沿 $|z|_\infty$ 所在横轴用反射内积的 Cauchy–Schwarz 去掉另一横位移。轴向自相关用坐标与面对角的实际格二阶差估计，从而 $\Delta(z)\le C q(c_1|z|_\infty)/(1+|z|_\infty)^2$。在 $\Lambda$ 中的差至多再加 $C b_+(M/3)^2$（取整），因为两枚探针离外壁至少 $M-R-O(1)$；自由内域与外域两点差用正壁磁化平方上盖。三维反设时求环和给
$$
 \sum_{w\le|z|_\infty\le R}
       [G_\Lambda(u,v_z)-G_\Lambda(\vartheta u,v_z)]
          \le w^{-3/2+o(1)}+C R^2 M^{-3/2+o(1)}.
$$
对 (1) 左边按同环求和，右边只保留上述真实首返报告，再除 $E_H(w,R)$。记 $E_{\rm ret,0}$ 为保留源路的真实原整数并有一份独立真空的期望，则
$$
 E_{\rm ret,0} e^{-\mathcal D_\Pi(K)}\le w^{-1+o(1)},\qquad
 P_{\rm ret,0}\{\mathcal D_\Pi(K)\le(1-\epsilon)\log w\}
                         \le w^{-\epsilon+o(1)}\quad(0<\epsilon<1).    \tag{2}
$$
此式中首返的确发生在选出的有序路上；热费读同份报告的完整源分量。只对裸路比较两个宿主的磁权时，还有先触壁路径的镜像偏差。这里的平衡自旋公式直接在并有真空的测度上给出 (2)。[真实切向二阶差与原首返的镜像偏差 (6)–(8)](nested-face-return.md) · [切向轴、面对角的差分上盖 (6)](anisotropic-bond-channel.md)

## 只给出裸路以后可用一份普通双真空计价

设 $S$ 是 $\gamma$ 的站集，$\ell$ 是其实际局部时。对独立于该路的普通双无源电流，记 $C_x$ 为其含 $x$ 的完整分量，孤站也作为自己的分量。对任意 $x$ 有有限图比较
$$
    \Pr_H^{u v_z,0}(x\in K\mid\gamma)
        \le \Pr_H^{0,0}(C_x\cap S\ne\varnothing)
        \le \min\!\left(1,\sum_{y\in S}G_H(x,y)^2\right).           \tag{3}
$$
在右端的真空中，$S$ 是已给定的确定站表。若 $x\in S$，前两项均为一。否则，给定整条均配步序以后，拿走其所有已用的实体单位。余红流是单站先验 $\nu_{\ell_y}$ 的无源整数流，另一蓝流仍是普通无源。$K$ 是所有与 $S$ 相接的这些余并分量再并上 $S$。取一份使 $x$ 的余并分量恰为 $C$ 且 $C\cap S=\varnothing$ 的完整两色记录。内权与两份普通无源相同，所有出边均零。该记录相对双普通无源的权比为
$$
         \frac{Z_\ell(H-C)/Z_0(H-C)}{Z_\ell(H)/Z_0(H)}\ \ge\ 1 .
$$
确实分子、分母的先验改动只在 $S$。从 $H-C$ 恢复碰 $C$ 的键时，软图的无场键能逐键不超过硬图。归一单站配分下，先补孤点再接键不产生体积因子。将所有避开 $S$ 的完整记录求和证 (3) 第一界；第二界是逐站双真空连通概率 $G_H(x,y)^2$ 的并界。这里允许第一色先前反复访问 $S$；未用无源连通事件对一般降温的逐报告单调性。[取出整条路后余流的先验 (2)](routed-magnetic-bridge.md) · [真实路径与增广根的不同删域费用 (2)–(5)](routed-magnetic-intersection.md)

记 $h(j)=b_+(\lfloor(j-1)/4\rfloor)^2$ 于 $j\ge5$，近壁取一，$j=x_3-1$。定义只由裸路 $S$ 及宿主的独立真空给出的读数
$$
 \begin{aligned}
 \mathcal A_H(S)&=\sum_{x\in H} h(x_3-1)
                       \Pr_H^{0,0}(C_x\cap S\ne\varnothing),\\
 \mathcal B_H(S)&=\sum_{x\in H} h(x_3-1)
                       \min\!\left(1,\sum_{y\in S}G_H(x,y)^2\right).
 \end{aligned}
$$
对确定 $K$ 逐键恢复其邻接键，局部自由域与全正壁磁化平方比较给 $0\le\mathcal D_\Pi(K)\le C_2\sum_{x\in K}h(x_3-1)$。先同步恢复两半的原内部键，最后打开接到 $K$ 的中面键只花 $2c|K\cap\{x_3=1\}|$；第零层自身的横向键一直保留。这个上盖与 $M$ 无关。条件于原首返的具体步序，(3) 给 $E[\mathcal D_\Pi(K)\mid\gamma]\le C_2\mathcal A_H(S)\le C_2\mathcal B_H(S)$。Jensen 再用 (2) 遂有
$$
 E_{\rm ret}e^{-C_2\mathcal B_H(S)}
    \le E_{\rm ret}e^{-C_2\mathcal A_H(S)}
    \le w^{-1+o(1)} .                                                \tag{4}
$$
进而每个固定 $0<\epsilon<1$，有 $P_{\rm ret}\{C_2\mathcal A_H(S)\le(1-\epsilon)\log w\}\le w^{-\epsilon+o(1)}$。$\mathcal A_H$ 对同一份真空中碰到裸路的站逐站只数一次。$\mathcal B_H$ 只用原自由两点。本色首返自身恰有两个壁站，其它壁站可以由普通真空连上；尚须控制这个真实真空接触，才能把 (4) 的对数费用单独归给裸路的深部或证出它不足。[真实接缝逐深度恢复与全正壁上盖 (5)](film-interface-occupation.md)

## 用同一份独立真空读实际占站

(3) 的比较可以同时保留所有站。给一份独立于 $\gamma$ 的零场普通双真空，将它所有碰 $S$ 的完整分量并记为 $\mathscr C(S)$，包括 $S$ 自身。给定 $\gamma$ 后，对任何确定站表 $T$ 都有
$$
 \Pr_H^{u v_z,0}(K\cap T=\varnothing\mid\gamma)
                    \ge \Pr_H^{0,0}(\mathscr C(S)\cap T=\varnothing).
                                                                         \tag{5}
$$
当 $T$ 遇 $S$ 时两边均零。其余情形从 $T$ 探出余红、蓝流中碰到 $T$ 的所有完整分量，而非逐个重复计算一个站。对于避 $S$ 的每份完整报告，在全部探出站之并 $C$ 内两色的权与双普通真空一样，向外的边全关。域外仍是二份无源，故其整个权比正是 (3) 证明中那个至少为一的配分比，只将 $C$ 换成这批站之并。所有不交报告求和即证。这里用到的是避开任意确定站表的比较。

对每个 $x$ 独立以概率 $1-\exp[-C_2 h(x_3-1)]$ 抽进 $T$。先给这份站表用 (5)，再给实际分量积掉抽站，即得到原根与独立双真空各自加权总量的负指数矩比较。由 (2)，在首返路与这**同一份独立双真空**的乘积律上，
$$
 E_{{\rm ret}\otimes00}
   \exp\!\left[-C_2\sum_{x\in\mathscr C(S)}h(x_3-1)\right]
      \le E_{{\rm ret},0} e^{-\mathcal D_\Pi(K)}
      \le w^{-1+o(1)}.                                                 \tag{6}
$$
因此读到的实际重量小于 $(1-\epsilon)\log w/C_2$ 的概率至多为 $w^{-\epsilon+o(1)}$。这比 (4) 的条件均值多保住了独立真空本身的一次实现。

还可从 (6) 的典型下盖中擦掉所有碰原两壁端的真空分量。对任何固定 $y\in H$，
$$
 E_{00}\sum_{x\in C_y}h(x_3-1)=\sum_{x\in H}h(x_3-1)G_H(x,y)^2
                  \le C .
$$
在三维平方边际，$\sum_{j\ge0}h(j)<\infty$，而每一横层的两点平方行和都由 $\sum_{z\in\mathbb Z^2}q(|z|_\infty)^2<\infty$ 上盖，两常数与 $y,M$ 无关。因而只看已给定的 $\gamma$，任意选其上 $o(\log w)$ 枚站 $B=B(\gamma)$，其所碰到的全部真空分量在上述实际样本上合计只重 $o_P(\log w)$。特别取 $B=\{u,v_z\}$，或将两端列入 $B$，对每个固定 $\epsilon>0$ 有
$$
 \Pr_{{\rm ret}\otimes00}\!\left\{
   \sum_{x\in\mathscr C(S)\setminus\mathscr C(B)}h(x_3-1)
                    \ge(1-\epsilon)\log w/C_2\right\}\longrightarrow1 .
                                                                         \tag{7}
$$
所留的普通真空分量实际碰到本色首返的内站，且整分量避开它的两枚壁端。如果本色路径自身的带权内站在正份额报告上低于这一门槛，差额须由同一份独立真空接向内站的附加格站负担。反过来，若在这一乘积律上，所有这些实体分量的重量以固定正概率为 $o(\log w)$，(7) 就排除全高斯。
