# 本色磁根与独立删根的近接半径

取三维临界无限自由态的固定非负宽窗 $f$、归一四点缺口 $d_R$、轴向二点 $q(n)=G(0,ne_1)$。沿尚未闭合的全高斯反设，$q(n)=n^{-3/2+o(1)}$、$1/d_R=R^{o(1)}$。按原 $ff$ 权抽本色根 $S$，独立取另一套 $ff+0$ 的完整分量 $K$。对任何固定 $M<\infty$ 和 $0<\alpha<1/6$，有
$$
 \Pr\big(\exists z\in K\cap Q_{MR}:\operatorname{dist}_\infty(z,S)
                      \le d_R^{-\alpha}\big)\longrightarrow0 .        \tag{1}
$$
同一结论容许连续删去 $k$ 枚完整根，只要 $k d_R\to0$，半径相应换为 $(k d_R)^{-\alpha}$。以下证明更细的近接胞数估计。原逐步加开偶键的有限能量比较在距离 $l$ 处付指数价格；这里在原格检测删站后的两个实际磁端，改付 $l^{6+o(1)}$。[逐键首次近接](physical-arm-encounter.md) · [整根联合自旋律的预算 (3)](root-spin-prediction.md#一枚普通本色根保留多少信息)

## 从一枚删站得到两点的严格下降

有限自由宿主为 $H$，已删站为 $Z$，余图为 $D=H-Z$。写 $g(v)=G(0,v)$ 表示无限自由态，$G_H$ 表示有限宿主核。对余图中任意 $a,b$ 和任意受删原键 $e=zw$（至少一端在 $Z$），有
$$
 G_H(a,b)-G_D(a,b)\ge\tanh\beta_c\,
  |G_H(a,z)G_H(b,w)-G_H(a,w)G_H(b,z)| .                            \tag{2}
$$
事实上 $D$ 的二点至多为只删去 $e$ 后的二点。后者由精确单键重权与原值相差 $\tanh\beta_c\operatorname{Cov}_H(\sigma_a\sigma_b,\sigma_z\sigma_w)/(1-\tanh\beta_c G_H(z,w))$。热协方差为两个交叉二点乘积之和加四阶累积量。按两种交叉配对各自换源，负累积量至多为其中较小乘积的两倍，故热协方差至少为 (2) 中绝对行列式。

一整片被删边能保住其中的真实磁腿。令 $L$ 含全部受删边，顶点包括删站及其在 $D$ 中的边界邻站。对任意偶集 $B\subset V(L)$、$X\subset D$（$X$ 亦偶），写 $t=\langle\sigma_B\rangle_L$、$\sigma_A=\prod_{v\in A}\sigma_v$。若 $B$ 非空，有
$$
 \langle\sigma_X\rangle_H-\langle\sigma_X\rangle_D
 \ge \frac{t}{1-t\langle\sigma_B\rangle_H}
                     \operatorname{Cov}_H(\sigma_X,\sigma_B).       \tag{2a}
$$
给 $L$ 的玻尔兹曼权乘以 $1-t\sigma_B$，积去其余图以外的站。在共享顶点自旋上所得函数的每个 Walsh 系数都正比于 $\langle\sigma_A\rangle_L-t\langle\sigma_{A\triangle B}\rangle_L\ge0$，因为在 $L$ 中由 GKS 可将 $A$ 分为 $B$ 和 $A\triangle B$。因此以该函数给 $D$ 重权，$X$ 的均值至少是原 $D$ 的均值，再将左边改写回 $H$ 即得 (2a)。例如当 $x,y\in S$ 也是两个不同的外边界邻站时，取 $X=B=\{x,y\}$，就得到 $\Delta_{xy}\ge c_{\beta_c}G_L(x,y)$。这里 $1-G_H(x,y)^2$ 的固定下盖来自度数六的单站有限能。$L$ 上可叠有多条实际回路；它的两点强度给另一种热信号，而只知道两端在被删站中连通时，这份强度可随距离指数衰减。

下一步需要原二点在**一个格步**上的严格下降。设 $v$ 为坐标单位向量并按需要定向。在 $|t|\asymp l$、$v\cdot t\ge c l$ 的锥中，有
$$
 \frac{g(t)-g(t+v)}{g(t)}\ge\frac{c'}l .
 \qquad
 \frac{|g(u+v)-g(u)|}{g(u)}\le C\frac{\log(2+|u|)}{|u|}
                       \quad (|u|\gg1) .                              \tag{3}
$$
上界对一切方向成立。证明使用与原二点有同一正磁谱的径向参照 $K_0(t)=\mathscr L(|t|)/(4\pi |t|)$。$\mathscr L$ 是正质量的 Laplace 变换，$|g-K_0|\le C_\epsilon l^{-2+\epsilon}$，且 $g/K_0\to1$ 一致于方向。对投影大小 $|v\cdot t|\ge c l$ 的任一坐标或面对角法向和任意固定 $m$，原正转移给 $|\Delta_v^m g(t)|\le C_m l^{-1-m}$。径向核有同界，由 Laplace 积分中指数的各阶导数得出。[同格磁谱参照 (1)–(2)](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md) · [允许法向上的各阶格差](../../critical-3d-ising-lorentzian/work/rotation-spectral-reserve.md)

具体地，令 $F(n)=(g-K_0)(t+nv)$、$h=\lfloor l^{1-1/m}\rfloor$。以 $\sum_{j<m}\binom{n}{j}\Delta^jF(0)$ 作前向差分多项式，在 $n=0,h,\ldots,(m-1)h$ 的误差至多 $C_m h^m l^{-1-m}$。在这 $m$ 枚点插值后，其在零和一处的差至多 $C_m h^{-1}(C_\epsilon l^{-2+\epsilon}+C_m h^m l^{-1-m})$。该差恰是 $\Delta F(0)$，故为 $O_{m,\epsilon}(l^{-3+1/m+\epsilon})$。对投影很小的坐标 $v$，取有大投影的另一主坐标 $w$，将 $v$ 的一步写作沿 $w+v$ 一步再沿 $-w$ 一步，得到相同的误差。剩余边际 $g(t)=l^{-3/2+o(1)}$ 上取 $m=4$、$\epsilon<1/8$，该误差为 $o(g(t)/l)$。最后 $\mathscr L$ 非增，使向外的大投影格步仅由 $1/|t|$ 就下降至少 $c K_0(t)/l$。对数凸性及 $\mathscr L(l)\ge l^{-C}$ 则给 $|\partial_l\log K_0(l)|\le C\log(2+l)/l$，证得 (3)。

令 $s=\lceil A l\log(2+l)\rceil$，其中 $A$ 是充分大的固定数。若 $z\in Z$，格站 $a,b\in S\subset D$ 满足 $l\le |a-z|_\infty\le C_0l$、$s\le|b-z|_\infty\le C_0s$，选择 $z$ 上使 $a-z$ 距离增大的主轴入射键。在 (2) 中，第一条磁腿的相对变化至少 $c/l$，第二条至多 $C\log s/s\le c/(2l)$。故一致地有
$$
 \Delta_{ab}:=G_H(a,b)-G_D(a,b)
       \ge c\,q(C_1l)q(C_1s)/l .                                    \tag{4}
$$
这里及下文 $l$ 充分大，$C_1$ 依 $C_0$ 固定。有限宿主的使用次序为固定 $R,l$ 和有界工作窗，再取充分大的自由盒，使工作窗及其 $C_1s$ 缓冲内所有两点以比 (4) 所需更高的绝对精度逼近原核。也可在每个 $R$ 的自由耗尽上使用同一常数。

## 一条出路上的全部端对

冻结 $S$ 与连续 $k$ 次删根报告，令 $Z$ 为全部删站。只在 $U=\{S\cap Z=\varnothing\}$ 上测初末 $S$ 自旋边际的 $\chi^2=\chi^2(\mu_{D,S}\Vert\mu_{H,S})$。若 $S$ 有站距 $z\in Z$ 至多 $l$，且其直径超过 $10s$，其一条本色实路在距 $z$ 的 $[2l,4l]$ 和 $[2s,4s]$ 两个立方环带均从内壁走到外壁。各取位于环带内的一段，在到达外壁的主坐标方向选择每个整数层的一站，分别得 $A_z,B_z$，基数可取 $\asymp l,\asymp s$。这些层的选择可依全部几何。

对 $A_z$ 或 $B_z$ 中任一站集，原 $G_H$ 限制到该集的算子范数一致有界。因沿选定坐标各层最多一站，任取 $1<p'<3/2$ 后每行和至多 $C\sum_{n\in\mathbb Z}(1+|n|)^{-p'}$。对
$$
 X_z=\frac{(\sum_{a\in A_z}\sigma_a)(\sum_{b\in B_z}\sigma_b)}
              {\sqrt{|A_z||B_z|}}
$$
用 Lebowitz 的两个交叉配对与两点核的半正定性，得 $\operatorname{Var}_H X_z\le C$。由 (4)，$E_H X_z-E_D X_z\ge c\sqrt{ls}\,q(C_1 l)q(C_1s)/l$。均值差的平方除以原方差是初末报告 $\chi^2$ 的下盖。故一次这种近接至少付
$$
 \chi^2\ \ge\ c\,v_l,\qquad
 v_l=(s/l)q(C_1 l)^2q(C_1s)^2=l^{-6+o(1)} .                         \tag{5}
$$
根上 $ls$ 个端对使用的是同一个删站，只需在 (2) 中为每个端对各自选择一枚受删键。

## 不同近接胞的计数

用格边长 $l$ 的不交立方铺工作窗 $Q_{MR}$，记 $M_l$ 为同时含有 $S$ 和 $Z$ 中格站的胞数。相邻胞的近接亦可用固定倍扩大胞计数，计数的原坐标仍取格胞指标。令 $I=U\cap\{\operatorname{diam}_\infty S>10s\}$。除 (5) 的单次下盖外，同一真实采样还有
$$
 E[\mathbf1_I M_l^{2/3}]
     \le C\frac{(s/l)^2}{v_l}\,k d_H
     = k d_H\,l^{6+o(1)}.                                              \tag{6}
$$
投影格胞到任一二维坐标平面，每个有贡献的投影格胞选一个近接胞。按两个坐标的同余类再筛选，可留下至少 $c(l/s)^2$ 的投影数，使所留胞按二维投影互距至少 $C_2s$，$C_2$ 足够大。于每个胞选一枚删站 $z_i$ 与上述两云。若共留 $n$ 胞，则 $\operatorname{Var}_H(\sum_i X_{z_i})\le Cn$。对角已证。两不同胞按投影间距 $t$，各自的两云在 $Cs$ 缓冲内，四个端点之间的两条跨胞腿各至多 $C(1+t)^{-p'}$，故归一热协方差至多 $Cls(1+t)^{-2p'}$。以 $C_2s$ 为网格作二维装箱，每行和至多 $C l s^{1-2p'}\sum_{m\ge1}m^{1-2p'}\le C$。各胞均值差为正，合并给 $\chi^2\ge cn v_l$。对三种投影取最大，离散 Loomis–Whitney 不等式使最大的投影格胞数至少为 $M_l^{2/3}$。再用 $E[\mathbf1_U\chi^2]\le2k d_H$ 得 (6)。

对 (1) 的单次近接直接用 (5)，不需付投影筛选。已命中 $S$ 的概率至多 $2kd_H$。本色根的两个磁端距离小于 $10s$ 的权至多 $C u_{10s}/u_R$，这上盖根直径不足的概率。取 $l=(kd_R)^{-\alpha}$ 时 $s=R^{o(1)}$ 且该比值趋零，$kd_R/v_l\to0$。宽窗可先自由耗尽。也可在固定 $R$ 对有限宿主使用 (2)–(6)；端点和工作窗位置固定后，用[有源整根触及远层的界](marginal-root-distribution.md)截断各次电流探索，再取自由耗尽。连续删除在每个已揭有界几何内只再删有限站；其余图的固定端有源加真空根逃逸权由普通原图两点的边界平方和上盖（换源一访），剩余磁方差为零则停止。

在[内胞的两根报告 (1)–(3)](interior-cell-contact.md)中，两枚独立增广根的共访胞已有期望下盖。式 (1) 表明，在通常未加权的报告上，一侧原本色不能在 $d_R^{-\alpha}$ 格距以内接回另一侧整根。同时 (6) 对避开报告里一侧保有本色的共访胞支付 $2/3$ 次方的重复数。按全部增广共访数偏置的报告仍须另计其密度；换色后两条伙伴路能否保留也仍由同一带源图决定。上述排除半径目前小于反泡配准的内胞尺度。
