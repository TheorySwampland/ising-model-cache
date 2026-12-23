# 真实磁场中的两标分量与普通本色磁根

在有限自由零场铁磁图 $H$ 取非负磁窗 $f$，令 $M=\sum_x f_x\sigma_x$、$V=E M^2>0$、$D=-\kappa_4(M)$、$d=D/V^2$、$p=d/2$。先按 $f_x f_y G_H(x,y)/V$ 抽两个有序磁端，再抽一份 $xy$ 电流；$P$ 是其含这两个标记的完整本色分量，记录可含全部内部整数。两个端点同站时该站所在的真空分量也算一枚根。另补独立普通真空，称增广后的磁根为 $K$，两者可取 $P\subset K$。[普通根的直接相交与两洞配分比](marginal-cell-fusion.md#两枚原本色根的直接相交与近接代价)

在原图施真实场 $t f$。磁场电流的每一枚场单位视为所在物理站的一枚标记。删去场端和场键以后，每个物理分量内有偶数枚标记。只在恰含两个标记的分量上读取一个预定事件 $A$，可测它的整枚分量、整数和两个端点，对换两个槽后事件相同。令 $N_A$ 为符合的不同分量数，$a=\Pr(P\in A)$，$\lambda=t^2V/2$。在任意 $t>0$，有
$$
 \begin{aligned}
  a-\delta_t\ \le\ E_{tf}N_A/\lambda &\le a,\\
  E_{tf}(N_A/\lambda-a)^2
       &\le a/\lambda+p/3+2a\,\delta_t,\qquad
  \delta_t=1-\operatorname{Var}_{tf}(M)/V\le\min(1,\lambda d).
 \end{aligned}                                                       \tag{1}
$$
只要 $d_R\to0$，可在 $1\ll\lambda_R\ll 1/d_R$ 的整个范围从一张真实正场整数图读取普通临界本色根的形状频率。$A$ 可随尺度变，源端全在一片区域时，$A$ 仍可读取它以外的磁路。对于固定正份额的 $A$，也可取 $\lambda=c/d_R$ 且 $c>0$ 充分小，得到正概率的 $c_A/d_R$ 枚互不交的如此分量。此前多源的穿孔计数对特定连通条件有指数尾；(1) 读的是任意整个原本色根事件。[同孔的多路数](aperture-magnetic-packing.md)

## 一次与两次在有场图中标出完整分量

写 $\mathcal Z_J(t)=E_{J,0}\exp(tM)$，删点处的 $f$ 置零。对站集 $S$ 记 $W(t;S)=\log[\mathcal Z_H(t)/\mathcal Z_{H-S}(t)]\ge0$，它随 $S$ 包含而增加。场的指数展开按各站整数标记 $m_x$ 取权 $(tf_x)^{m_x}/m_x!$，普通物理电流的源集合是这些标记的奇偶。固定一个两标分量并保留内部全部重数，外围的有场配分恰为 $Z_{H-P}(0)\mathcal Z_{H-P}(t)$。磁端的两种顺序与标记重合时的阶乘给同一系数 $1/2$。用 $(n)_2=n(n-1)$，得
$$
 \frac{E_{tf}N_A}{\lambda}=E[\mathbf1_A(P)e^{-W(t;P)}],\qquad
 \frac{E_{tf}(N_A)_2}{\lambda^2}
  =E[\mathbf1_{P\cap Q=\varnothing}\mathbf1_A(P)\mathbf1_A(Q)
                         \Theta(P,Q)e^{-W(t;P\cup Q)}].                \tag{2}
$$
这里 $P,Q$ 是独立普通源根，$\Theta=Z_H(0)Z_{H-P-Q}(0)/(Z_{H-P}(0)Z_{H-Q}(0))$。删孔权全用完整零场配分函数。两次所选分量在同一实际场图中共享补图。式 (2) 的第二项至多为 $a^2+p/3$，因为在不交记录上 $E[(\Theta-1)\mathbf1_{\rm disj}]\le p/3$。

有场换源还给 $\operatorname{Var}_{tf}(M)/V=E_K e^{-2W(t;K)}$。具体地，给两个外端的有源色补一份同场真空，截断二点只收两端所在分量未接到场端的记录。该完整分量内两色均无场单位，外部两份配分比各付一次 $e^{-W}$。于是 $P\subset K$ 给 $1-E e^{-W(t;P)}\le\delta_t$。在标量 Lee–Yang 乘积中写 $b_j=\alpha_j^{-2}$，$\pm i\alpha_j$ 是各对虚零点。由 $D=12\sum b_j^2$ 及 $1-(1-x)/(1+x)^2\le3x$，
$$
 V-\operatorname{Var}_{tf}(M)
   =2\sum_j b_j\left[1-\frac{1-t^2b_j}{(1+t^2b_j)^2}\right]
   \le t^2D/2 .
$$
代入 (2) 即得 (1)。若在实际场图上按场标总数作大小偏置、再取一枚均匀场标，其所在分量恰有两标的次概率律，在普通本色根上的密度为 $(tV/E_{tf}M)e^{-W(t;P)}$。在 $\lambda d\to0$ 的窗口，这份根律与原根的总变差趋零，因为 $\operatorname{Var}_{tf}(M)\le E_{tf}M/t\le V$。其中的场标数可以发散。[真实场的两标恒等式与原分量配分权](field-plate-cluster.md#两枚鬼标的精确磁权) · [标量 Lee–Yang 的实轴公式](field-scale-matching.md)

## 任意正场下，全部带标分量的命中只用一枚普通本色根定价

给定任意有限确定障碍 $S$。在原单色有场图中读出是否有某个**携任意正标数**的物理分量碰到 $S$。写 $b_S=\Pr(P\cap S\ne\varnothing)$。则对全部 $t\ge0$ 有
$$
 \boxed{\quad
 \Pr_{tf}\{\text{所有带标物理分量均避 }S\}
   \ \ge\ e^{-\lambda b_S},\qquad
 W(t;S)\ \le\ \tfrac12t^2[V_H(f)-V_{H-S}(f)]\ \le\lambda b_S .
 \quad}                                                              \tag{2a}
$$
指数 $e^{-\lambda b_S}$ 是取 $\operatorname{Poisson}(\lambda)$ 枚独立普通本色根后全部避开同一 $S$ 的准确概率。此处比较所有确定集的命中率；$S$ 若独立预抽，可以先冻结整份记录。式 (2a) 同时计入有四枚、六枚或更多标的分量，允许 $\lambda d$ 很大。

先在同一宿主固定近邻耦合 $J_{uv}$。对各站的非负场 $tf$ 及任一站 $a$，有
$$
 0\le\partial_{J_{uv}}m_{H,tf}(a)
               \le t\,\partial_{J_{uv}}(G_H f)_a .                     \tag{2b}
$$
取一项交叉热配对 $au\mid vg$，$g$ 为场端。揭出 $au$ 的完整有源加真空分量 $K$。其未归一物理权是 $G_H(a,u)$ 乘原零场磁根律、乘 $e^{-2W(t;K)}$，余端的因子恰为 $m_{H-K,tf}(v)$。由 GHS 将它上盖为 $t(G_{H-K}f)_v$，删到 $v$ 时按零计。两种交叉配对相加，把指数因子上盖为一，得到的和正好是零场键导数乘 $t$，这也由同一换源在 $t\downarrow0$ 时取得。在任何一套非负耦合下均成立，故可从删空 $S$ 的关联键开始，沿它们恢复至本来耦合。初始图的 $S$ 为孤立自旋，在其上 $f_x\tanh(t f_x)\le t f_x^2$。乘 $f_a$ 求和并在场强上积分，即得 (2a) 中的压力上盖。[逐热键的真实分离权 (1)–(2)、(4b)](field-work-flow.md#从一对相邻磁根读取场费用)

为证命中式，在一份普通单色零源电流中揭示所有碰 $S$ 的完整分量，记其并为 $C(S)$。有场试验若没有带标分量碰 $S$，这些分量全部无标，内部和零边界权与真空相同。于是该事件的准确概率为 $E_0 e^{-W(t;C(S))}$。同理只放两个端标，可得 $E_0 V_{H-C(S)}(f)/V=1-b_S$。压力上盖和 Jensen 给出 (2a) 的概率式。由于 $C(S)\supset S$ 及删域单调，$[V_H(f)-V_{H-S}(f)]/V\le b_S$。全部结论在每个固定物理尺度可先自由耗尽。

例如在另两个宏观窗 $u,v$ 取一枚独立零场增广根 $K$。若给定它，$tf$ 的物理场气以概率 $1-\varepsilon(K)$ 命中，则一枚普通 $ff$ 本色根的条件命中概率至少为 $\lambda^{-1}\log(1/\varepsilon(K))$。在泡权上有穿壳跳跃的分支，(2a) 进一步将两头的远处真实场磁功同时传给各自的一枚普通本色根，详见[穿壳根的远端输运](marginal-jump-transport.md)。本色两端的源位置及剂量必须保留；在匹配场 $\lambda$ 自身发散时，该下盖还可以趋零。

两份**彼此独立**的真实正场也能直接读出原混合四点。令 $X_f(t)$ 为第一份场图中所有带标物理分量的站集之并，另一份为 $X_g(s)$，$\lambda_f=t^2V_f/2$、$\lambda_g=s^2V_g/2$。记 $a_{fg}=\Pr(P_f\cap P_g\ne\varnothing)$，两根只用各自的普通有源色。先在给定 $X_g(s)$ 下用 (2a)，再对指数用 Jensen。对独立的 $P_f$ 再在第二份场中用 (2a) 及 $1-e^{-x}\le x$，得
$$
 \Pr(X_f(t)\cap X_g(s)=\varnothing)
       \ge e^{-\lambda_f\lambda_g a_{fg}},\qquad
 -\kappa(M_f,M_f,M_g,M_g)
    \ge \frac{8}{t^2s^2}
        \log\frac{1}{\Pr(X_f(t)\cap X_g(s)=\varnothing)} .             \tag{2c}
$$
末式用普通 $ff$、$gg$ 两根的直接相交蕴含两份源电流并图中的四端同通，其概率乘 $2V_fV_g$ 恰为该负累积量。两窗可分离，端点重复仍按原槽计。这样的有限正场下界只要求识别真实物理边和场标。每一侧的无标扇区自身概率为 $1/\mathcal Z_H(tf)\ge e^{-\lambda_f}$ 或 $1/\mathcal Z_H(sg)\ge e^{-\lambda_g}$，因而该不交对数至多为 $\min(\lambda_f,\lambda_g)$。从 (2c) 取得归一化正常数时，两侧剂量都必须有界。单独对一枚独立障碍使用 (2a) 时，仍能一直利用大剂量。

在每一份场图中只保留全图总标数恰为二的扇区，可求另一侧。该扇区的概率为 $\lambda_f/\mathcal Z_H(tf)\ge\lambda_f e^{-\lambda_f}$，其物理根恰按原 $ff$ 本色律抽取。因此两窗相同，且两份真实场都取 $\lambda_f=1$ 时，
$$
 \frac{e^{-2}}3 d\ \le\
      \Pr(X_f(\sqrt{2/V})\cap X_f'(\sqrt{2/V})\ne\varnothing)
                         \ \le\ d/2 .                                 \tag{2d}
$$
上盖用 (2c)，下盖用两个独立两标扇区和本色根比较。在同一个固定宽窗的尺度上，这个仅需两份独立正场整数图的二值事件与四点缺口具有相同的正常数判据。

对任意非负确定站权 $w$，在各站用概率 $1-e^{-w_x}$ 独立放置障碍。将 (2a) 在这份独立障碍上积分，再用 Jensen，得
$$
 E_{tf}\exp[-\sum_{x\in X_f(t)}w_x]
      \ \ge\ \exp\{-\lambda_f E_{P_f}[1-\exp(-\sum_{x\in P_f}w_x)]\}. \tag{2e}
$$
有场侧按已占站计一次。右端可由一枚普通磁根在同一空间势上的真实占据计算。

## 在一份无场单电流中读出普通磁根是否避开障碍

给确定站集 $S$，只抽一份普通无场无源电流，令 $C(S)$ 为其中碰到 $S$ 的所有完整分量之并，含孤点。取
$$
 r_S=V_{H-C(S)}/V,\qquad a_S=\Pr(P\cap S=\varnothing).
$$
在这一份真实真空上有
$$
             E_0 r_S=a_S,\qquad \operatorname{Var}_0 r_S\le p.        \tag{3}
$$
因此，若在任一列尺度能使删去这些真实分量后的零场磁方差有正常数的归一化涨落，原场有非高斯子列。$S$ 可以稀疏、包含整张分隔面，或在每个尺度独立预抽。

在一份 $2k$ 源电流中限定所有带标分量避开 $S$，触 $S$ 的分量便都无源。先冻结这些分量的内部和零边界。相对于原普通真空，外围的磁权为 $E_{H-C(S)}M^{2k}$，因此避开事件的未归一质量是 $E_0 E_{H-C(S)}M^{2k}$；$k=1$ 给首式。$k=2$ 时将未归一质量除以 $3V^2$。在四端的 $2+2$ 扇区得到 (2) 的两个独立零场根、两根都避 $S$、权为 $\Theta\mathbf1_{\rm disj}$；其余同一四端分量的质量至多 $(1-2p/3)t_0$，$t_0$ 为四源单色全连率。所以
$$
 \frac{E_0 E_{H-C(S)} M^4}{3V^2}
   \le a_S^2+E[(\Theta-1)\mathbf1_{\rm disj}]+(1-2p/3)t_0
   =a_S^2+\Pr(P\cap Q\ne\varnothing)-2p/3\le a_S^2+p/3 .
$$
在每份余图中，未归一负四阶量 $D_{H-C(S)}\le D$，由有限四态钟的四阶耦合单调性。将余图四矩写成 $3V^2r_S^2-D_{H-C(S)}$ 即得 (3)。[两根配分恒等式 (1b)](marginal-cell-fusion.md#两枚原本色根的直接相交与近接代价) · [负四点的有限图增域证明](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-3/work/local-magnetic-response.md#the-fourth-only-coupling-sign-and-its-source-boundary)

可对任意预置嵌套障碍 $S_1\subset\cdots\subset S_n$ 用同一份零源电流扫描。$a_{S_j}$、$r_{S_j}$ 都非增，将均值按宽 $\epsilon$ 的区间分组，每组只保留首尾两个指标。若这两处误差都至多 $\epsilon$，组内误差都至多 $2\epsilon$。Chebyshev 及 (3) 给
$$
 \Pr_0\{\max_j|r_{S_j}-a_{S_j}|>2\epsilon\}
                 \le C p/\epsilon^3,\qquad
 E_0\max_j|r_{S_j}-a_{S_j}|^2\le C p^{2/3}.                         \tag{4}
$$
后一式将前一尾界与一取小后积分。该界独立于扫描层数，允许按同一份扫描中的表现停车。若用候选扫描之间的自适应选择，需要再控制选择费用。

式 (1) 和 (3) 分别在有场的一色图与零场的一色图中检验同一枚原根。对剩余平方边际，这给出了可以改动的物理读数。一个方向是在实际场中限制能够同时保持某种几何的两标根数；另一个方向是在一份普通真空中找出对磁方差影响不能自平均的一族障碍。两者均保留原有限体积的配分比，固定宏观尺度后可先自由耗尽。
