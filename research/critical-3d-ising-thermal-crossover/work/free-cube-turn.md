# 自由盒在真实转折区间内的零点计数

在任意有限铁磁 Ising 图上，令 $m_x(h)$ 为均匀无量纲正场中的磁化，$J_e$ 为 Gibbs 指数中一条物理边的耦合。则
$$
       h\longmapsto \frac{\partial_{J_e}m_x(h)}h
       \quad\text{在 }h>0\text{ 上非负且单调不增}.                     \tag{1}
$$
特别地，给图增边或增强物理耦合时，任意 $0<h_1<h_2$ 的真实差分 $m_x(h_1)/h_1-m_x(h_2)/h_2$ 都增加或保持原值。下面由分量的精确分解证明 (1)。

回到三维高温原模型。取边长 $L$ 的自由立方体 $\Lambda$，置 $f_{\Lambda,x}=m_{\Lambda,x}(h)/h$、$f_\Lambda=|\Lambda|^{-1}\sum_{x\in\Lambda}f_{\Lambda,x}$，$\chi_{\Lambda,x}=\sum_{y\in\Lambda}G_\Lambda(x,y)$。记 $d_x=\operatorname{dist}_\infty(x,\partial\Lambda)$ 为到内边界的距离。对全部 $h>0$ 有
$$
 0\le f(h)-f_{\Lambda,x}(h)\le\chi-\chi_{\Lambda,x}
 \le 7\sum_{|y-x|_\infty\ge d_x}G_\beta(x-y).                        \tag{2}
$$
设 $X$ 的分布为 $G_\beta(0,y)/\chi$，$b_1=E(1+|X|_\infty)$、$b_2=[E(1+|X|_\infty)^2]^{1/2}$。以 $\mathfrak n_\Lambda$ 数全盒均匀场的正虚零点，含重数与周期重复，并除以站数。取 $H=H_1$、$M=3\chi D_6/(10D^2)$、$I_H=[H/4,8H]$。则
$$
 L\ge C\min\{r\log(2M),\ b_2\sqrt M\}
 \quad\Longrightarrow\quad
 \mathfrak n_\Lambda(I_H)\asymp H^2D_f(H)\asymp\mathfrak n_\beta(I_H).
                                                                         \tag{3}
$$
这是指定自由盒在**体相首次转折场强附近**的双边计数。该密度至少为 $c/[r^3(1+\log_+(1/g))^3]$。前稿用四、六阶矩在放大的自由盒中给出了首零上界，并证明相应体相的密度下界。[体相转折计数式 (4)](finite-volume-zero.md)

## 删去未触幽灵的分量

取有限物理图 $G$、有别于物理站的幽灵 $o$。把各物理站以耦合 $h$ 连到 $o$ 后，零场增广图 $G^o$ 中的 $\langle\sigma_x\sigma_o\rangle$ 就是 $m_x(h)$。以 $Z_G(h)$ 表示增广图的无源流权和；等价地，这是物理自旋配分函数除以 $2^{|G|}$。对物理边 $e=ab$，
$$
 \partial_{J_e}m_x(h)
 =\langle\sigma_x\sigma_o\sigma_a\sigma_b\rangle
  -\langle\sigma_x\sigma_o\rangle\langle\sigma_a\sigma_b\rangle .
$$
在增广图上取两份整数流，第一份奇源是四个标号 $x,o,a,b$ 的奇偶集合，第二份无源。用换源引理把第二项化为第一项的两流权乘以 $x$ 连到 $o$ 的指示。因此导数等于两流总图中 $x$ **未连通** $o$ 的权和，除以 $Z_G(h)^2$。若源站重合仍保留对应标号。[两流换源引理，式 (21)–(22)](https://arxiv.org/pdf/2011.02814#page=6)

在此事件中揭示 $x$ 的完整连通分量 $K$ 的顶点集。它不含 $o$，按每个分量必须含偶数个源标号，恰含 $a,b$ 之一，记作 $i$，另一站记为 $j$。若 $x=a$，则 $i=a=x$ 且 $j=b$，允许 $K=\{x\}$；$x=b$ 同理。连通分量与其补集间的所有物理边以及 $K$ 至幽灵的全部边，在两流中整数均为零。于是切口外的权精确因子化：
$$
 \frac{\partial_{J_e}m_x(h)}h
 =\sum_{(i,j)=(a,b),(b,a)}
   \ \sum_{\substack{K\subseteq V(G):\ x,i\in K,\ j\notin K}}
       c(K;x,i)\,
       \left[\frac{Z_{G-K}(h)}{Z_G(h)}\right]^2
       \frac{m_{G-K,j}(h)}h .                                         \tag{4}
$$
这里 $c(K;x,i)$ 为 $G[K]$ 上两份物理流的未归一权和，源分别为 $\{x\}\triangle\{i\}$ 与空集，且并图连通 $K$ 的全部顶点。它非负且与场无关。补图的第一流有源 $j,o$，第二流无源，故其权是 $Z_{G-K}(h)^2m_{G-K,j}(h)$。$K$ 由完整连通分量唯一确定，(4) 没有树路重计。

分母与分子的对数导数均为各自图的总磁化。由 GKS，补图的每个磁化受原图同站磁化上盖，且被删站的磁化非负，故
$$
 \partial_h\log\frac{Z_{G-K}(h)}{Z_G(h)}
 =\sum_{v\notin K}m_{G-K,v}(h)-\sum_{v\in G}m_{G,v}(h)\le0.
$$
由 GHS，$m_{G-K,j}(h)$ 自零起凹且非负，故除以 $h$ 单调不增。这样 (4) 每项的两份随场因子均单调不增，得到 (1)。同一证明也适用于固定非负场形 $h w_v$，此时配分比的对数导数按 $w_v$ 加权，补图单站磁化仍沿 $h$ 凹。

保持体场不动，将较大自由图中脱开 $\Lambda$ 与外部的物理边逐一恢复。积分 (1) 说明较大图与小盒同站的 $m(h)/h$ 之差非负，且随 $h$ 单调不增；它在 $0+$ 的值就是两份零场磁化率之差。固定高温耗尽外图，得 (2) 的前两步以及 $D_{f_{\Lambda,x}}(h)\le D_f(h)$。在 $\chi-\chi_{\Lambda,x}$ 中，盒外位移直接由 (2) 的尾支付。盒内每个 $y$ 的误差由自由盒六面镜像界上盖为六个 $G_\beta(x-y^{(i)})$，每种反射的求和为单射且像点距 $x$ 至少 $d_x$。原论文在式 (58) 后明确该界对所有温度成立。[Camia–Jiang–Newman，式 (58)](https://arxiv.org/pdf/2011.02814#page=11)

在根站上平均，利用边界厚度 $k$ 内的站占比至多 $C\min(1,(1+k)/L)$ 并交换求和，可得
$$
        0\le f(h)-f_\Lambda(h)\le C\chi\min(1,b_1/L)
        \qquad (h>0).                                                  \tag{5}
$$

## 在同一实场区间内计数

记 $d=D_f(H)>0$。前稿给 $d\ge c\chi/M$、$D_f(H/2)<d=D_f(2H)$。若某个归一化磁读数 $F(h)$ 在 $H/2,H,2H,4H$ 四处均满足 $0\le f-F\le d/16$，则 $D_F(v)=F(v)-F(2v)$ 在相关三处与 $D_f(v)$ 相差至多 $d/16$。特别有
$$
 D_F(H)\asymp d,\qquad
 \frac{D_F(H/2)+D_F(2H)}{D_F(H)}\le\frac{2+2/16}{1-1/16}<5/2.       \tag{6}
$$
若 $F(h)=2\int(h^2+y^2)^{-1}d\mathfrak n(y)$、$\mathfrak n\ge0$，则 (6) 使 $I_H$ 中的测度至少为 $c H^2d$，也至多为 $C H^2d$。具体地，把 $t=H^2/y^2$、$k(t)=3t/[(1+t)(1+4t)]$ 代入倍增差分，按 $2y^{-2}k(t)\,d\mathfrak n$ 归一后的概率下，(6) 左端为 $(1+4t)/(4+t)+4(1+t)/(1+16t)$ 的期望。它在 $I_H$ 外至少为 3，故至少六分之一的概率留在 $I_H$。在 $I_H$ 内每单位测度对 $D_F(H)$ 的贡献夹在 $c/H^2$ 与 $C/H^2$ 之间。[体相的同一核计算](finite-volume-zero.md)

对于全盒上界，(1) 已给 $D_{f_\Lambda}(H)\le D_f(H)=d$。$I_H$ 中每单位计数对全盒差分的贡献至少 $c/H^2$，故 $\mathfrak n_\Lambda(I_H)\le C H^2d$ 对任何尺寸的盒都成立。

为证下界，取 $F_x(h)=m_{\Lambda,x}(h)/h$。多元 Lee–Yang 定理保证 $m_{\Lambda,x}(w)$ 在右半平面解析且实部非负：单列 $x$ 的场 $v$ 后，配分函数为 $e^v a(w)+e^{-v}b(w)$，其中 $a$ 是钉正 $x$ 后的配分因子，在 $\Re w>0$ 无零，且 $|b/a|\le1$。取 $v=w$，磁化即 $(1-e^{-2w}b/a)/(1+e^{-2w}b/a)$。正实部函数的 Herglotz 表示结合实轴取实值与自旋翻转，给 $F_x(h)=2\int(h^2+y^2)^{-1}d\mathfrak n_x(y)$，测度为正。零场解析排除原点原子，实磁化有界排除线性项。[单站表示及多元 Lee–Yang 来源](exterior-source.md)

每站测度的平均经 Stieltjes 变换就是 $f_{\Lambda}$，因此由唯一性有 $|\Lambda|^{-1}\sum_x\mathfrak n_x=\mathfrak n_{\Lambda}$。对距边界至少 $L/4$ 的中心根，(2) 与指数加权和、二阶矩 Markov 上界分别给
$$
 0\le f(h)-F_x(h)\le C\chi\min\{e^{-c L/r},\ b_2^2/L^2\}
 \qquad(h>0).
$$
(3) 选取的 $L$ 足以使右侧小于 $d/16$（长度取整数，常数覆盖取整损失）。每个中心根由 (6) 提供至少 $c H^2d$ 的区间测度；中心根占固定份额，其他根的测度皆非负。平均即得 (3) 的计数下界。这样使用的是同一个全盒磁场的真正配分函数，单站的谱权只在取平均以前出现。

(1) 中先取较小场趋零，还给出 $\chi-f(h)\ge\chi_\Lambda-f_\Lambda(h)$，其中 $\chi_\Lambda=f_\Lambda(0+)$。这对任意大小的自由盒、任意正场均成立；若某个自由盒自身的绝对损失达到 $\epsilon\chi$，便无须边层补偿。若只使用全格零场磁化率作为测量基准，(5) 也给出匹配场的检验。给定 $\epsilon>0$，若沿一列 $L\ge C_\epsilon b_1$ 的自由盒测得 $f_{\Lambda}(h_0)\le(1-\epsilon)\chi$，则全格也有 $f(h_0)\le(1-\epsilon/2)\chi$。因为 $1-f(h_0)/\chi\le A/6$，可将这个定量测量送回原临界分离四点。式 (3) 保证的是转折发生处的计数；匹配场上的这一固定损失仍待证明。

## 有限盒自身的首次下降

对 $f_\Lambda$ 用与全格相同的定义记 $H_{1,\Lambda}$。沿给定近临界温度列，$H_1/h_0$ 一致有界，当且仅当存在固定有限的 $K$ 使边长 $L=\lceil Kr\rceil$ 的自由盒满足 $H_{1,\Lambda}/h_0$ 一致有界。正向结论对所有充分大的固定 $K$ 成立。

事实上，若全格比值有界，由原判据 $A\ge a>0$，继而 $g\ge c_a$、$M\le C_a$。$d=D_f(H)\ge c_a\chi$。取固定 $K$ 充分大，用 $b_1\le C r$ 及 (5) 使 $D_{f_\Lambda}(H)\ge d/2$。若盒中首降尚未发生，则从 $H$ 开始每个二幂步的差分均至少为 $d/2$，而其总预算不超过 $f_\Lambda(0+)\le\chi$。故 $H_{1,\Lambda}\le 2^{1+2\chi/d}H$。反向，有限盒在 $h<\alpha_1(\Lambda)/2$ 时每个零点都有 $t=h^2/y^2<1/4$，其相邻差分比 $4(1+t)/(1+16t)>1$。因此 $H_{1,\Lambda}\ge\alpha_1(\Lambda)/2$。固定宽度比的 $H_{1,\Lambda}\le C h_0$ 即给 $\alpha_1(\Lambda)\le2C h_0$；由[自由盒首零到全格四阶振幅](finite-volume-zero.md)推回 $A\ge a'>0$ 及全格 $H_1/h_0$ 有界。一般平方边际分支仍缺一列满足这项有限盒场强上盖的证明。

## 耦合对零点热迹的单调性

令 $u=h^2$，$F_{G,x}(u)=m_{G,x}(\sqrt u)/\sqrt u$。式 (4) 还给出一个任意阶的符号。对任意有限铁磁图、物理边 $e$、整数 $k\ge0$ 及 $u>0$，
$$
        (-1)^k\partial_u^k\partial_{J_e}F_{G,x}(u)\ge0.               \tag{7}
$$
给 $G$ 的所有站加相同的场。定义未按站数归一的总响应差及配分比
$$
 B_K(u)=\sum_{v\in G}F_{G,v}(u)-\sum_{v\notin K}F_{G-K,v}(u),
 \qquad
 R_K(u)=\left[Z_{G-K}(\sqrt u)/Z_G(\sqrt u)\right]^2.
$$
微分得到 $-R_K'=R_K B_K$。由上述单站 Stieltjes 表示，每个 $F_{G,v}$ 本身完全单调。以下归纳针对**所有有限图和各图所有物理耦合**同时进行。$k=0$ 由 (4) 的各项非负得到。若 (7) 对 $0,\ldots,k$ 已成立，先在同一顶点集上把 $K$ 的所有关联边（包括其内部边）删去，再沿非负耦合逐条恢复。两个系统的每站响应之差在 $0,\ldots,k$ 阶具有完全单调的符号，由对相应耦合导数积分得到。求和并加回 $K$ 上各独立自旋的 $\tanh(\sqrt u)/\sqrt u$，即得 $B_K$ 的 $0,\ldots,k$ 阶也具有这些符号。图有限，实参数处可交换所用微分与有限耦合积分。

由 $R_K>0$ 以及 $-R_K'=R_KB_K$ 的 Leibniz 公式，依次对阶数 $1,\ldots,k+1$ 得 $(-1)^j R_K^{(j)}\ge0$。代回 (4)，每一项是 $c(K;x,i)R_K(u)F_{G-K,j}(u)$；最后一个因子完全单调，故 $\partial_{J_e} F_{G,x}$ 也具有第 $k+1$ 阶的所需符号。由此完成归纳。

对任一固定非负场形 $w$，同一归纳给 $F_{G,x}(u)=m_{G,x}(\sqrt u\,w)/\sqrt u$ 的 (7)。此时 $B_K$ 中每个站项乘 $w_v$，被孤立的站贡献 $w_v\tanh(w_v\sqrt u)/\sqrt u$。当所有 $w_v>0$ 时，单站的正实部证明中改取 $v=w_x h$，其余场取 $w_j h$，仍得单站 Stieltjes 表示。一般非负形状可先给各权重加 $\epsilon$ 再令其降至零；有限图的实场配分函数严格为正，在 $u>0$ 所用各阶导数都收敛。

对单站零点测度定义 $K_{G,x}(s)=\int_0^\infty e^{-s y^2}d\mathfrak n_x(y)$，$s>0$。全盒平均 $K_G(s)$ 就是其每站零点计数的热迹，即对每个正虚零点 $iy$ 以 $e^{-s y^2}$ 加权。由正测度和核的积分表示，
$$
 F_{G,x}(u)=2\int_0^\infty e^{-us}K_{G,x}(s)\,ds .
$$
在相同顶点集上增加物理耦合，(7) 表明两系统 $F_{G,x}$ 的差完全单调。由 Bernstein 定理，它是一个非负测度的 Laplace 变换。原两份非负变换在每个 $u>0$ 均有限，故 Laplace 变换唯一性说明 $2[K_{G',x}(s)-K_{G,x}(s)]ds$ 正是该非负测度。热迹在 $s>0$ 连续（在各紧区间用 $C/(1+y^2)$ 支配），从而所增加的热迹在每一个 $s>0$ 上都非负。这一顺序作用于全部零点的热迹；单个零点的位置及未平滑的累计计数仍须另行控制。

特别地，在大自由立方体中平铺相同的自由盒 $\Lambda$，先断开盒间物理边再恢复。断开时每站热迹正是 $K_\Lambda$；恢复后每站热迹只会增加。沿边长为 $L$ 的整数倍耗尽，按每个 $\pi$ 周期有单位质量，$e^{-s y^2}$ 的无穷远积分尾一致可忽略。由[体相测度的局部弱收敛](finite-volume-zero.md)得到
$$
 K_\beta(s):=\int_0^\infty e^{-s y^2}\,d\mathfrak n_\beta(y)
 \ \ge\ K_\Lambda(s)\qquad(s>0).                                      \tag{8}
$$

按磁化率归一，$p_G(s)=2K_G(s)/\chi_G$ 是 $(0,\infty)$ 上的概率密度；它也可由磁化率加权的零点 $y$ 作速率为 $y^2$ 的指数混合得到。式 (8) 逐点给 $p_\beta(s)\ge(\chi_\Lambda/\chi)p_\Lambda(s)$。故两个完整概率律的总变差距离至多 $1-\chi_\Lambda/\chi\le C b_1/L$，末步是 (5) 的零场极限。这一误差估计允许不同温度的首次转折发生在不同场强。

## 一个自由盒零点迫使多少体相零点出现

若已在任意边长的自由盒 $\Lambda$ 中证明 $\alpha_1(\Lambda)\le a$，则 (8) 在 $s=a^{-2}$ 给 $K_\beta(a^{-2})\ge e^{-1}/|\Lambda|$。对 $T\ge1$，利用 $\int y^{-2}d\mathfrak n_\beta(y)=\chi/2$ 有
$$
 \int_{y>Ta}e^{-y^2/a^2}d\mathfrak n_\beta(y)
 \le \frac{\chi a^2}{2}\sup_{v\ge T}v^2e^{-v^2}
 \le C\chi a^2 e^{-T^2/2}.
$$
故取 $T=C\sqrt{1+\log_+(|\Lambda|\chi a^2)}$ 可得
$\mathfrak n_\beta((0,Ta])\ge c/|\Lambda|$。这把有限盒中的一粒零点直接传为相应空间体积中的体相计数下界。

在边长为充分大固定倍数 $r$ 的自由盒中，前稿已证 $\alpha_1\le a_*=C\sqrt{\mathcal B}/\chi^{3/2}$，其中 $\mathcal B=1+\sum G_\beta^2$。又 $\mathfrak n_\beta((0,v])\le Dv^4/12$，可由有限盒四阶零点和取极限，或由体相 Stieltjes 公式在零场取一次差商并用单调收敛。因此存在不随温度变的 $c,C>0$ 使
$$
 r^3\mathfrak n_\beta\left(\left[
 \frac{c}{(r^3D)^{1/4}},\quad
 \frac{C\sqrt{\mathcal B}}{\chi^{3/2}}
     \sqrt{1+\log_+(\mathcal B r^3/\chi^2)}
 \right]\right)\ge c .                                               \tag{9}
$$
这里上端来自上一段并用 $|\Lambda|\asymp r^3$，下端选择充分小的固定前因子使去掉的密度少于前一步保证的一半。相应地，正则对数分支上**完整的每相关体积正常数计数**已经落在上端至多为
$C h_0(\log r)^{3a+1/2}\sqrt{1+\log\log r}$ 的区间内。用的是 $a_*/h_0\lesssim(\log r)^{3a+1/2}$、$\mathcal B r^3/\chi^2\lesssim (\log r)/z^2$ 及 $z\gtrsim(\log r)^{-3a/2}$。[定宽自由盒的反泡下界与首零估计](finite-volume-zero.md) · [磁化率比](first-turn.md)

式 (9) 下端除以 $h_0$ 为 $c/(Az^2)^{1/4}$。即使每个相关体积都有这份计数，若 $A\to0$，该区间也会向较大场强移动。要达到入口的振幅目标，仍须在 $h_0$ 的两个固定正倍数之间取得每相关体积正常数计数。
