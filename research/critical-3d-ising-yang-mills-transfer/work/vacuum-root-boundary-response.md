# 用原热导和独立的自由边界探查限制真空根的小半径

保持 [盒窗根的原零场取样](critical-vacuum-root-radius.md)。$Y=\sum_{z\in Q_R}\sigma_z$，$F_x=G(x,Y)$，$V=G(Y,Y)$，$u_R=\sum_{Q_R} G(0,z)$，$x\in Q_R$ 的权为 $F_x/V$。普通双无源中 $x$ 的完整分量为 $C_x$。给定 $x$，以 $Q_C=V-G_{H-C}(Y,Y)$ 除以 $F_x^2$ 重新取权，记为 $\nu_x$。用真实零场测量
$$
 \epsilon_R=\sup_{e=ij:\ e\subset Q_{3R}}
       \frac{\operatorname{Cov}_H(\sigma_i\sigma_j,Y^2)}{u_R^2}.
$$
$H$ 是三维精确临界无限自由态。若所有磁化场子列高斯，则 $\epsilon_R\to0$，且对每个固定 $0<\gamma<2/9$，
$$
 \inf_{x\in Q_R}\nu_x\{\operatorname{rad}_x C_x>\epsilon_R^{-\gamma}\}
                        \longrightarrow1 .                            \tag{1}
$$
普通双无源中达到同一发散半径的概率却趋零。这是以单一原热导定量的格距下界。$q(r)=r^{-3/2+o(1)}$ 和全正壁中心磁化 $b_+(r)\le r^{-3/4+o(1)}$ 均按上述反设使用。相对 (1)，得到非高斯子列所需的目标是有正概率达到固定比例的 $R$。

先核对热导的大小。对 $e=ij$，它是两种无场交叉配对的磁权乘相应的双有源分离率。在 $F_i,F_j$ 中，离近端固定 $l$ 内的磁权各至多 $u_l$；各全腿至多 $C u_R$。两远端均远于 $l$ 时，临界 IIC 的有限见证使两源分离率随 $l\to\infty$ 一致趋零。先送 $R$ 再送 $l$，得到 $\epsilon_R\to0$。另在盒内任一相邻 $i,j$，只取 $Y^2$ 的第一槽为 $i$ 或 $j$，其热导合计恰为 $(1-G(i,j))(F_i+F_j)\ge c u_R$，其余各项非负。因此 $\epsilon_R\ge c/u_R$，(1) 的幂次截止最多为 $u_R^{2/9}=R^{1/3+o(1)}$。这一估计本身达不到固定比例的宏观半径。三维平方边际 $u_R=R^{3/2+o(1)}$ 保证下文截取的盒留在 $Q_{3R}$ 内。[两电流在无穷远的接通及有限远端一致性](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md#有限远端冷侧及固定磁源)

## 辅助 FK 的探查只付真正检查的键

取任意确定的 $A\subset Q_s(x)$、$k=|A|$，$2s+4\le t\le R/2$。在独立的同一临界普通自由 FK 中，记 $B$ 为没有开路从 $A$ 抵达 $x+\partial Q_t$，$p_B=\Pr(B)$。以下是确定站集的磁方差损：
$$
 \frac{Q_A}{F_x^2}
   \le\frac{C}{p_B}
        \left[\frac{t^3u_{2t}}{u_R^2}+\epsilon_R k u_{3t}\right],
 \qquad
               p_B\ge1-Ck b_+(\lfloor t/4\rfloor).                  \tag{2}
$$
每个测试站若有开路到远壁，必须穿出其周围的 $t/4$ 小盒；正壁的 FK 一臂率上盖原自由率。这样无论 $A$ 的形状如何都有第二式。

为证第一式，给任意两个磁端 $a,b$，$J_{ab}=\mathbf1_{\{a\leftrightarrow b\}}$。在 $B$ 上揭尽全体碰 $A$ 的 FK 簇，其站并 $U$ 全在 $x+Q_t$；出 $U$ 的键均闭，余域为自由 FK。若两端均在余域，其相通率至多为 $G_{H-A}(a,b)$；若恰有一端在 $U$，相通率为零。两端都在 $U$ 时可仍保有连接，要保留这项费用。用 $G_{H-A}$ 在所删站补零，得到
$$
 p_B[ G_H(a,b)-G_{H-A}(a,b)]
  \le \operatorname{Cov}_{\rm FK}(J_{ab},\mathbf1_{B^c})
       +\mathbf1_{\{a,b\in x+Q_t\}}G_H(a,b).
$$
乘两个盒窗权求和，末项至多 $Ct^3 u_{2t}$。此处无需磁端同洞分离。

求事件 $B^c$ 的一棵树从 $A$ 的各个站依次探其在 $x+Q_t$ 内的开分量，遇外壁即可停。记 $\delta_e$ 为它在普通 FK 律中检查真实键 $e$ 的概率。每枚被查键有一端已由某站 $z\in A$ 通过开边抵达，故 $\sum_e\delta_e\le C\sum_{z\in A,y\in x+Q_t}G(z,y)\le Ck u_{3t}$。对 FK 的递增函数 $J_{ab}$、由该树决定的指标 $\mathbf1_{B^c}$，单调测度的两函数 OSSS 界给
$$
 \operatorname{Cov}_{\rm FK}(J_{ab},\mathbf1_{B^c})
       \le C\sum_e\delta_e\operatorname{Cov}_{\rm FK}(J_{ab},\omega_e),
 \qquad
 \operatorname{Cov}_{\rm FK}(J_{ab},\omega_e)
       =\frac{p}{2}\operatorname{Cov}_H(\sigma_a\sigma_b,\sigma_i\sigma_j).
$$
这里 $p=1-e^{-2\beta_c}$，第二式只对这枚 $e=ij$ 微分其开闭赔率，由 $\partial_{J_e}\log[p/(1-p)]=2/p$ 得出。就所得不等式对 $a,b$ 求和，代入 $\epsilon_R$ 和 $F_x\asymp u_R$ 得 (2)。先在任意含 $x+Q_t$ 的有限自由盒比较，再耗尽；决策树只用其中的有限键。[Hutchcroft，两函数 OSSS 不等式，定理 2.2](https://msp.org/pmp/2020/1-1/pmp-v1-n1-p.pdf#page=160)

现在才令 $A$ 等于另一份双无源流的根。对任一确定站集，$Q_A\le\sum_{z\in A}F_z^2$。可在一次新的双无源中先清除所有触 $A$ 的分量，删去这批分量比直接删 $A$ 更降低两点；前者的平均损失等于原 $ab+0$ 完整磁根触 $A$ 的磁权。以单访 $G(a,z)G(z,b)$ 对 $z\in A$ 求和即证。因此在 $C_x\subset x+Q_s$ 时，$Q_{C_x}/F_x^2\le C|C_x|$。实际大体量的费用由普通双无源三站界支付：
$$
  E_{00}\!\left[\frac{Q_{C_x}}{F_x^2};
          \ C_x\subset x+Q_s,\ |C_x|>k\right]
 \le \frac{C}{k} E_{00}|C_x\cap(x+Q_s)|^2
 \le \frac{C}{k}\|G\mathbf1_{Q_{2s}}\|_{3/2}^3
 =\frac{s^{3/2+o(1)}}{k}.                                             \tag{3}
$$
取 $s=\lfloor\epsilon_R^{-\gamma}\rfloor$、$k=\lceil s^{3/2+\delta}\rceil$、$t=\lceil s^{2+2\delta}\rceil$。任给 $\gamma<2/9$，可取固定小 $\delta>0$ 使 $k b_+(t/4)=o(1)$、$\epsilon_R k u_{3t}=o(1)$ 和 $t^3u_{2t}/u_R^2=o(1)$。后两式分别用 $\gamma(9/2+4\delta)<1$ 与 $u_R^{-2}\le C\epsilon_R^2$、$\gamma(9+9\delta)<2$ 留几何余量。由 (2) 处理小站数、由 (3) 处理大站数，证得 (1)。同一 $A$ 随根自适应没有透支普通 FK 的揭露率，因为 (2) 在给定这份根之前已对每个确定形状成立。[普通双无源的三访界 (2)](reflected-root-contact.md)

(1) 可进一步由原宽窗四阶给出读数。在 $J_R=u_R^2/R^3$、$d_{CR}$ 对应一枚包含固定倍大盒的临界平台时，
$$
                     \epsilon_R\le C(d_{CR}/J_R)^{1/4}.               \tag{4}
$$
为证，先平移 $e$ 到 $Q_R$ 内的任一同向键。平移后的 $Y$ 受一个共同且宽 $CR$ 的非负磁平台 $M$ 包含，热导逐端非负；于是 $\epsilon_R u_R^2$ 可用 $M^2$ 在该方向的平均热导上盖。对这些原键，$F_i(M),F_j(M)\asymp u_R$。逐键首次相遇的四次方界给 $\sum_e F_i(M) F_j(M)^3[\operatorname{Cov}(\sigma_e,M^2)/(2F_i(M)F_j(M))]^4\le C[-\kappa_4(M)]$。取四次根及平均，代入 $\operatorname{Var} M\asymp R^3u_R$ 即得。因而当 $J_R/d_{CR}\to\infty$，(1) 在任意固定 $\alpha<1/18$ 下也排除半径至多 $(J_R/d_{CR})^\alpha$ 的份额。[原热导的逐键四次方界 (11)](current-encounter.md)

## 同一张平衡壁的预测可以远大于直接挖孔

设 $A=x+Q_s$，在格键边界 $\partial_E A$ 上同时从耦合零恢复到 $\beta_c$，孔内各键从未改动。有限图原式给
$$
 Q_A\le C s^3 u_{2s}
            +C e^{Cs^2}\sum_{e\in\partial_E A}
                         \operatorname{Cov}_H(\sigma_e,Y^2).         \tag{5}
$$
的确当边界全关时，余域和独立孔内的自由两点总方差分开，只需再减去孔内方差。恢复期间每个中间域的键热导是两交叉分离的非负双电流原记录和除以其零场配分平方。减键不增加每份未归一记录；恢复一整个切口使配分比至多 $e^{\beta_c |\partial_E A|}$。积分即得 (5)。对只在孔外取的 $Y_{\rm out}$，首项为零。这项热比较始终只断表面，在 $s\to\infty$、$s^2=o(\log(1/\epsilon_R))$ 时给 $Q_A(Y_{\rm out})/F_x^2\to0$。[有限热导的未归一分离记录](bare-root-neutral-energy.md#一色清除与真空孔的大小)

现给原平衡自旋在孔内一站厚边界 $\Sigma$ 的全部实号。记 $Y_{\rm out}=\sum_{z\in Q_R\setminus A}\sigma_z$、$P_\Sigma=\operatorname{Var}E(Y_{\rm out}\mid\sigma_\Sigma)$。对 $s\to\infty$ 且上述 $s^2$ 条件成立，有
$$
 \frac{P_\Sigma}{F_x^2}\ge
     c\frac{s^2}{\sum_{j=0}^{Cs}(1+j)q(j)}
       =s^{3/2-o(1)},\qquad
 \frac{\operatorname{Var}_{H-A}(Y_{\rm out})
                -E\operatorname{Var}(Y_{\rm out}\mid\sigma_\Sigma)}
      {P_\Sigma}\longrightarrow1 .                                    \tag{6}
$$
$\Sigma$ 中可选一枚面积 $\asymp s^2$ 的面片 $P$，各站都在 $Q_R$（靠边的 $x$ 取向内半侧）。各站对 $Y$ 的磁权均 $\asymp u_R$，删去孔内的源至多失 $C u_{2s}=o(u_R)$。以真实 $M_P=\sum_{z\in P}\sigma_z$ 作一项线性预测，有 $P_\Sigma\ge G(M_P,Y_{\rm out})^2/\operatorname{Var}M_P$。面上二维壳及 MMS 给 $\operatorname{Var}M_P\le C s^2\sum_{j\le Cs}(1+j)q(j)$。此外全方差分解使 (6) 次项的分子准确为 $P_\Sigma-Q_A(Y_{\rm out})$。给定 $\Sigma$ 后，实际孔外图正是 $H-A$ 施加所给有号面场的条件图。这一测量说明，在真实临界模型的反设分支，即使一张平衡壁仅用一项线性磁读数已具有发散的 $F_x^2$ 单位，整孔的零场磁损仍可趋零。将该磁预测或它的容量直接当作小簇挖孔造成的损失，会漏掉 (6) 中与它同量级的真实壁场效应。

## 减掉整条簇外缘的成本可以在普通根上检验

固定一枚有限连通站集 $C\ni x$。记 $w_H(C)=\Pr_{00,H}(C_x=C)$，$w_{\rm iso}(C)$ 是只保留 $C$ 的诱导子图时两份独立普通无源覆盖全部 $C$ 为一簇的概率。冻结簇内所有整数、全部出边为零，$Z$ 用每站归一自旋先验。则在有限宿主有
$$
 \frac{w_{\rm iso}(C)}{w_H(C)}
      =\left[\frac{Z_H}{Z_C Z_{H-C}}\right]^2
      \ge (\cosh\beta_c)^{2|\partial_E C|}.                           \tag{7}
$$
跨切口高温展开的零阶项就是单边 $\cosh$ 乘积，余下各项由两侧零场铁磁矩非负。可固定 $C$ 耗尽宿主。若在逐形状的热恢复中一次把整个周围真空规范消掉，这恰是所覆盖的形状权之比。

还可证有常数 $c_0,c_1>0$ 使
$$
 \Pr_{00,H}\{n\le |C_x|<\infty,\
                 |\partial_E C_x|\le c_0|C_x|\}\le C e^{-c_1 n}       \tag{8}
$$
于全格原态成立，此式只用固定正有限耦合与局部有限能。以固定大整数 $L$ 的不交立方分块。在每一格块内选至少 $cL^3$ 个顶点，使其半宽二的小盒顶点互不交、且完全在格块内。固定所有这些小盒内边以外的两色电流。每色在每一小盒的剩余源只在边界，且必为偶数个。删去中心顶点后小盒仍连通，各偶源都可只用余站实现。有限多种奇性与固定盒给中心在两色同时孤立的条件概率一个统一正下盖。小盒之间剩余记录条件独立。因此任何 $m'$ 个指定格块全部被一枚非孤立簇占满的概率至多 $\exp(-c m' L^3)$。

若一枚 $N$ 站低边界簇触及 $m$ 个格块，它们为包含根块的连通粗格动物。每个部分占据的格块内部至少有一枚不同的出簇边，故部分占据的块至多 $c_0N$。取 $c_0\le1/(4L^3)$，因 $N\le mL^3$，至少一半的块全满。含根的 $m$ 块连通动物有至多 $C_d^m$ 种，挑选满块再付 $2^m$。先取 $L$ 足够大使前述指数盖过这两个因子，对 $m\ge n/L^3$ 求和得 (8)。

在三维平方边际，普通双无源根的原质量尾为 $n^{-1+o(1)}$。任意固定 $\delta>0$，$n\le |C_x|\le n^{1+\delta}$ 这批真报告即有 $n^{-1+o(1)}$ 的概率；用 (8) 排除小边界后同幂保持。因而对所有足够大 $n$，
$$
               \sum_{C:\ n\le |C|\le n^{1+\delta}} w_{\rm iso}(C)
                    \ge e^{c_2 n} n^{-1+o(1)} .                       \tag{9}
$$
这给出了在实原格上的指数障碍。不能仅将每个形状独立隔离、按其孤立图的占满概率相加，再期望只付站数的一个幂。两份周围真空规范、或 (2) 那样不依赖隔离每枚边的 FK 试验，对该合计是实质性的。[原双真空的临界质量尾及三访](parallel-line-current.md#同一条真奇圈上有多少键不能绕开)

若只问确定球洞且另外知道一列 $s$ 上，$Q_s$ 不以普通 FK 穿到 $Q_{Cs}$ 的概率有统一正下盖（$C>4$ 固定），(2) 中还可改查随机中层。令 $t=Cs$，在 $[t/2,3t/4]$ 匀选整数半径 $j$，于 $x+Q_t$ 内探尽一切触 $x+\partial Q_j$ 的簇。若有从 $Q_s$ 到外壁的开路必被看见，故这棵树决定原穿越事件。每枚边按 $j$ 平均的揭露率至多为 $C t^{-1}\sum_{l\le 2t} b_+(\lfloor l/3\rfloor) = t^{-3/4+o(1)}$，近距离取一。这是被查的边至少有一端有臂到所选中层。于是热项只付 $C\epsilon_R t^{9/4+o(1)}$，两端在已揭簇的误差仍由 (2) 证明中的 $t^3 u_{2t}/u_R^2$ 支付。沿同时满足该固定倍径 FK 条件且 $s\le\epsilon_R^{-\gamma}$ 的 $s$，任意固定 $\gamma<4/9$ 时整孔损失是 $o(F_x^2)$。上述固定倍径条件尚无一般的原格保证，(1) 不使用它。

把辅助 FK 换成双无源的正支撑会失去上述 OSSS 的单调测度前提。有限图上这份支撑 $\omega$ 的未归一权为
$$
  2^{k(\omega)}\prod_{e\in\omega}(\cosh(2J_e)-1)
     \sum_{\substack{\eta\subset\omega\\\partial\eta=0}}
                         \prod_{e\in\eta}\coth J_e ,
$$
$k$ 计全站集上的分量数，孤站也计。确实固定编号总单位后，两色均为偶源的分色数是总图圈空间的大小；再按正奇、正偶单位求和即得。在立方格保留相邻两站间三条内部不交的实路：直接键及其左右两枚方格绕路。令 $\omega_{12}$、$\omega_{13}$ 各由相应两条组成，其余键可条件均闭。记第 $i$ 路的 $\coth J_e$ 之积为 $w_i>1$。在并集乘交集与两个原配置相乘的格条件中，分量及单键因子完全相消；余下的差是 $w_2w_3(1-w_1^2)<0$。这是最近邻原图真正有限条件权违反格条件的构形。因此只有双无源的同比环穿越率小，尚不足以将其代入 (2) 的算法比较。

## 对普通根先平均查键费，再恢复孔内的磁端

上面的发散下端可以再提高。仍用完全相同的 $\nu_x$、$\epsilon_R$ 和 $Q_R$。若全高斯，对每个固定 $0<\gamma<1/3$ 有
$$
 \sup_{x\in Q_R}\nu_x(\operatorname{rad}_x C_x\le \epsilon_R^{-\gamma})
                  \ \le\ \epsilon_R^{\,1/3-\gamma-o(1)}.              \tag{10}
$$
在 (4) 的振幅纪录，相应地可取任一 $\alpha<1/12$，排除 $\operatorname{rad}\le(J_R/d_{CR})^\alpha$ 的亏损权。只需改变同一棵普通 FK 决策树的记账。

写 $B_s=\sum_{z\in Q_s}G(0,z)^2$、$T_s=\sum_{v,w\in Q_s}G(0,v)G(v,w)G(w,0)$。对 $3s+4\le t\le R/2$ 有逐锚上盖
$$
 \nu_x(\operatorname{rad}_x C_x\le s)
 \le C\left[\frac{u_{2t}}{u_R}+
          \epsilon_R\, B_s u_{3t}+
          b_+(\lfloor t/4\rfloor)\,T_s\right].                       \tag{11}
$$
先将原正窗 $f$ 的两磁端都限于 $(x+Q_t)^c$，称此源为 $f_o$。把截去的磁端 $f_i=f-f_o$ 恢复时，逐簇差额非负。在所有根上求和恰为 $F_x(f)^2-F_x(f_o)^2\le2 F_x(f)u_{2t}$，这是单根删域二点的准确一访；限制为小根只会减小这笔费用。因此只付 (11) 首项，免去逐个孔上两枚磁端同时落在探查区的费用。

令 $k=(2C_0 b_+(\lfloor t/4\rfloor))^{-1}$，$C_0$ 为 (2) 的一臂常数。给定实际小根 $A=C_x\subset x+Q_s$，若 $|A|\le k$，(2) 中 $p_B\ge1/2$。对 $f_o$ 作同一个独立探查，两外端都不在探查区，完全没有两端同时在 $U$ 的项。对这份 $A$ 的费用因而至多 $C\epsilon_R |A|u_{3t}$；删去的测试端不增加原热导，因每个近邻键的逐端响应非负。现在才按普通双无源根求和，$E[|A|;\, A\subset x+Q_s]\le\sum_{z\in x+Q_s}G(x,z)^2=B_s$。对 $|A|>k$ 的剩余报告用原来的 $Q_A/F_x^2\le C|A|$，三访给 $E|C_x\cap(x+Q_s)|^2\le 2T_s$，故只花 $C b_+(t/4)T_s$。这证明 (11)。

在平方边际 $B_s=s^{o(1)}$、$T_s\le s^{3/2+o(1)}$、$u_t=t^{3/2+o(1)}$。取 $s=\lfloor\epsilon_R^{-\gamma}\rfloor$，$t=\lceil\epsilon_R^{-4/9}s^{2/3}\rceil$。由 $\epsilon_R\ge c/u_R$、$\gamma<1/3$，有 $t=o(R)$ 且 $t/s\to\infty$。代 $b_+(t/4)\le t^{-3/4+o(1)}$ 入 (11)，三个费用至多为 (10) 的量级。即使矩和及一臂的余量随尺度振荡，这里用的也只是沿发散的 $s,t$ 的次幂包络。

若同一列普通自由 FK 在 $Q_s$ 到 $\partial Q_t$ 间的未穿率本来就至少为固定的 $\delta>0$，则每个 $A\subset x+Q_s$ 的 $p_B\ge\delta$，(11) 最后一项可整个撤去。于是当 $t\asymp s$ 且存在这一实测的未穿份额，有 $\nu_x(\operatorname{rad}\le s)\le C_\delta[u_{2t}/u_R+\epsilon_R B_su_{3t}]$。在相应的 $s=\lfloor\epsilon_R^{-\gamma}\rfloor$，任何固定 $\gamma<2/3$ 都已足够使其趋零。这个条件用普通未加场 FK 的环带，不假设三维临界有统一的固定宽高比穿越上盖。
