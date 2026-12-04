# 原自由膜的一枚磁根为接回两道缝付多少热费

取精确临界耦合 $c=\beta_c$。在 $\Gamma_b=[-5b,5b]^2\cap\mathbb Z^2$ 上作真自由膜 $H=\Gamma_b\times[1,b]$，$P$ 是底、顶两面之并，$a=(0,0,1)$ 与 $v=(0,0,b)$ 为两面中心。写 $g_b=G_H(a,v)$。在一份普通两源电流 $av$ 加一份独立无源电流的并图里取含两端的完整分量 $K$。本文原期望 $E$ 都在这张未加缝的自由图。设
$$
 N=|K\cap P|,\qquad
 L_D=E^{\otimes2}_{D,0}\exp\!\left(c\sum_{i\in D\cap P}\sigma_i\tau_i\right),
 \qquad \mathcal D(K)=\log (L_H/L_{H-K}),\qquad \Xi=cN+\mathcal D(K).
$$
$L_D$ 用两份普通零场自旋的归一期望。若三维所有磁化场子列高斯，对每个固定 $0<\eta<1$ 及所有大厚度都有
$$
       \Pr\{\Xi\le (1-\eta)\log b\}\le b^{-\eta+o(1)}.                \tag{1}
$$
两端固定，所需费用是同一源根的壁站和它造成的真实接缝压强损失。下面给原四点的有限盒定量下盖，并将该费用传到只需逐站自由两点的读数。[有限真自由盒的原四点下盖 (5)](opposite-face-magnetic-supply.md)

## 半周相邻两点的准确归一

将两份 $H$ 各按相反法向排开，给 $P$ 所有同位站加耦合 $c$，恰得齐次 $\Gamma_b\times C_{2b}$。记 $k_j$ 为这个圆柱中，同一横向中心、法向相隔 $j$ 格的磁两点，$C_\pm=k_{b-1}\pm k_b$。同副本的端距为 $b-1$，异副本为 $b$。双电流的逐分量换源给精确式
$$
          C_\pm=g_b E\exp\{\pm cN-\mathcal D(K)\},\qquad
          \mathcal D(K)\ge0,\qquad C_+\ge g_b.                       \tag{2}
$$
在零剂量报告内展开全部同位键，除根外每分量只容偶数枚所选站；同副本磁端在根上亦取偶，异副本在根上取奇。对两项作和、差，根因子变为 $\exp(\pm c N)$。已报的根外两流独立，给 $L_{H-K}$。删去站用 GKS 使 $L$ 下降。末式由保留同副本两点和增键得到。[同位正键的两种原根权 (3)](antisymmetric-plane-transport.md)

齐次截面的一步转移 $T$ 严格正定，是正对角水平半层乘以各法向单键转移的张量积再乘同一半层。写本征值 $\exp(-E_i)$，在横向中心插入自旋算子 $S$。以非负的 $w_{ij}=|\langle i,Sj\rangle|^2 e^{-b(E_i+E_j)}/\operatorname{Tr} T^{2b}$ 配对两个指标，有
$$
 k_{b-m}=\sum_{ij}w_{ij}\cosh[m(E_i-E_j)],\qquad
 C_-\le \frac{C}{b^2}\,k_{b-\lfloor b/2\rfloor}
      \le \frac{C}{b^2}\,b_+(\lfloor b/12\rfloor)^2.                \tag{3}
$$
$b_+(r)$ 是全正壁立方中心在同温的磁化。第一界由 $\cosh(mx)-1\ge m^2(\cosh x-1)$，取 $m=\lfloor b/2\rfloor$。为证第二界，在圆柱中两相距半个膜厚的探针各取半宽 $\lfloor b/12\rfloor$ 的不相邻小盒。给定两盒之外的自旋，两中心独立，其各自条件磁化的绝对值均被全正壁上盖。此法对 $k_{b-1},k_b$ 也成立。法向齐次仅在拼成圆柱以后使用。

由 (2)、(3) 及原四点的 $d_{5b}\ge c_\varphi/(b^5 B_{5b}g_b^2)$，得到无需预设全高斯的定量式
$$
 d_{5b}\ \ge\
      \frac{c_\varphi (E e^{-\Xi})^2}
            {b B_{5b}\, b_+(\lfloor b/12\rfloor)^4}.                \tag{4}
$$
若所有子列高斯，$g_b\gtrsim (b u_{5b})^{-1}\ge b^{-5/2-o(1)}$ 而 $b_+(\lfloor b/12\rfloor)^2\le b^{-3/2+o(1)}$。由 (2)–(3)，$Ee^{-\Xi}\le b^{-1+o(1)}$，给出 (1) 并有 $E\Xi\ge(1-o(1))\log b$。例如只需找到一列厚度，使 $\Xi\le\alpha\log b$ 的普通概率至少为 $b^{-\rho}$，其中 $\alpha+\rho<1$，就有非高斯子列。四维临界的对应首出下盖给 $g_b^{(4)}\gtrsim b^{-2}/u_{5b}^{(4)}\gtrsim b^{-4}$，真实正壁磁化平方至多 $b^{-2+o(1)}$。代 (3) 后分子、分母的幂相同，这一比较在四维不要求一笔正比例的 $\log b$ 费用。[三维全正壁磁化 (1)](boundary-marginal.md) · [两维数所用的正壁估计 (8)–(10)](free-wall-energy-spectrum.md)

## 把真空费用收回普通自由两点

令 $r(z)=\operatorname{dist}(z,P)$，$h(r)=b_+(\lfloor(r-1)/4\rfloor)^2$ 于 $r\ge5$，较小深度取 $h=1$。常数只依原格与耦合。对任意确定的删站集 $A\subset H$，
$$
 0\le\log(L_H/L_{H-A})\le C\sum_{z\in A}h(r(z)).                    \tag{5}
$$
为证，先闭所有碰 $A$ 的内部键及碰 $A$ 的接缝键，此时删站与隔离这些自由自旋给相同的归一 $L_{H-A}$。在两份图中同步恢复碰 $A$ 的内部键，每一步对数配分的导数是另有接缝时与无缝时该键平均能量之差；此阶段保留 $P\setminus A$ 的缝。差非负。若键距 $P$ 有 $s\ge4$ 格，在原膜内取含两端、与缝隔开的半宽 $\lfloor s/3\rfloor$ 局部盒，其切向可含原盒自由侧壁。对两宿主取同一内盒及当前真实耦合。无缝宿主以 GKS 从下支配内盒的自由键能。有缝宿主给定盒外的自旋后，任意边界场的截断两点至多为同内盒自由零场两点，两端各自的磁化绝对值至多为距该键相应的全正壁磁化。缺键或较弱键只会减小这一磁化上盖。故键能差至多 $C h(r(z))$，$z$ 为其在 $A$ 的端。深度有界时取常数上盖。最后恢复 $P\cap A$ 上的缝，花至多 $c|P\cap A|$。每站只负担有界枚原键，得到 (5)。[任意边界场与自由零场截断两点比较，Ding–Song–Sun](https://arxiv.org/abs/2107.09243) · [相同局部域及改变部分格键的热比较 (1)](field-bridge-return.md)

于是令
$$
 W_b=\sum_{z\in H} h(r(z))\frac{G_H(a,z)G_H(z,v)}{G_H(a,v)} .
$$
由两源加真空根的一访等式，$W_b=E\sum_{z\in K}h(r(z))$。由 (5)，$\Xi\le C_1\sum_{z\in K}h(r(z))$。在 (4) 用 Jensen 换成完全确定的读数，也得
$$
 d_{5b}\ge
       \frac{c_\varphi e^{-2C_1 W_b}}
            {b B_{5b}\, b_+(\lfloor b/12\rfloor)^4}.
 \qquad\text{特别地，全高斯要求}\quad
                  W_b\ge (1-o(1))\log b/C_1 .                       \tag{6}
$$
概率层面还有 (1) 给出的带权占站低尾。特别，沿一列厚度得到 $W_b=o(\log b)$ 就足以闭合。[完整磁根的逐站一访](current-encounter.md)

这里可排除一批深度很浅的层。假设底面中心至整个底面的磁行和 $\chi_\partial(b)$ 在该列有界。面对面两点在横向中心取最大，故 $EN\le2\chi_\partial(b)$。更一般地，设 $\tau=\tanh c$。在固定同一横址的法向线上接一条长 $j$ 的实键链，GKS 给从深度 $j$ 的站至任一端的两点至多为最邻面相应两点的 $\tau^{-j}$ 倍。对离底面 $j$ 格的各站，联用在两条腿上，再作一访，得该层的期望站数至多 $\tau^{-2j}\chi_\partial(b)$。上半同理。若 $\chi_\partial(b)\le C(\log b)^\zeta$、$0\le\zeta<1$，取 $\alpha>0$ 使 $\zeta+2\alpha|\log\tau|<1$，则
$$
 E|K\cap\{r\le\alpha\log\log b\}|=o(\log b).
$$
因此 $\mathcal D(K)\ge(1-o_P(1))\log b$；对每个固定 $\epsilon>0$，以趋一概率，深于 $\alpha\log\log b$ 的各层单独就有至少 $(1-\epsilon)\log b/C_1$ 的带权占站。这项结论同时使用全高斯和所述面行和条件。[有限自由盒的横向反射单调性 (5)–(6)](free-film-face-flow.md)

## 从齐次有缝的磁根再读普通根的壁站高尾

(2) 还给完整缝图中磁根的空间含义。在未加缝根律上以 $g_b e^{cN-\mathcal D(K)}/C_+$ 重权得 $\nu_+$。在 $\nu_+$ 中
$$
 E_{\nu_+} e^{-2cN}=\frac{C_-}{C_+}
       \le C\left(\frac{\log b}{b}\right)^2 .                        \tag{7}
$$
这个相对上盖只要 $g_b$ 有多项式下盖，在原三维精确临界就成立。确实正迹中 $k_b=\sum w_{ij}\ge \tau g_b$，因为从同副本的 $v$ 添其跨缝邻键后由 GKS 接到另一份的 $v$。在 $|E_i-E_j|\le M\log b/b$ 部分，$\cosh(E_i-E_j)-1\le C_M(\log b/b)^2$。其余部分用 $\cosh(\lfloor b/2\rfloor(E_i-E_j))$ 支付，总代价至多 $C b^{-M/3} k_{b-\lfloor b/2\rfloor}$ 于充分大 $b$。由 $u_{5b}\le C b^3$ 与 $b u_{5b}g_b\gtrsim1$，可固定足够大的 $M$ 并除以 $k_b$。这一步不需要先知道正壁的衰减幂。

于是 $\nu_+\{N\le(1-\epsilon)\log b/c\}\le C(\log b)^2 b^{-2\epsilon}$。普通自由根本身也有一条独立于热费上盖的限制。对任意固定 $\lambda>c$，将 $E e^{sN-\mathcal D(K)}$ 在 $s=-c,c,\lambda$ 三个点用 Hölder 比较，解得
$$
       E e^{\lambda N}\ \ge\ E e^{\lambda N-\mathcal D(K)}
       \ \ge\ \frac{C_+}{g_b}
           \left(\frac{C_+}{C_-}\right)^{(\lambda-c)/(2c)}
       \ \ge\ c_\lambda\left(\frac b{\log b}\right)^{(\lambda-c)/c}.
                                                                         \tag{8}
$$
(8) 对未加任何接缝的原根取期望，在面行和有界时也适用。即使普通根的壁站一阶矩有界，其上述指数矩仍须由稀少的高访问报告供给。只由有限一阶矩推不出 (6) 所需的带权内层占站上盖。
