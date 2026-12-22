# 在磁端的矩半径上定位首次转折

在题面的高温原模型中，以 $G_\beta(x)/\chi$ 抽一个位移，记 $R=1+|x|_\infty$。对固定 $p\ge3$ 置
$$
 s=\lceil(ER^p)^{1/p}\rceil,\quad z_s=\chi/u_s,\quad
 g_s=D/(s^3\chi^2),\quad A_s=g_sz_s^2,\quad
 h_s=\sqrt\chi/(s^{3/2}u_s).
$$
$z_s,g_s$ 有共同上界。前者由 $2s$ 内至少有一半磁化率和临界盒行和的固定倍率比较给出，后者由最近端对估计给出。对 $p>6$，任意高温趋临界子列上有
$$
 H_1/h_s\ \text{一致有界}\quad\Longleftrightarrow\quad
 \liminf A_s>0 .
$$
原二阶矩窗给出从正四点到首次转折的方向。这里用六点积分控制反向，将首次转折与三场强差分都标定在磁端的矩半径上。取 $p=3$ 时还有 $D_6\le C\chi^3s^6$，所以若 $g_s$ 沿列有正下界，便有 $H_1\asymp (s^3\chi)^{-1/2}$。[二阶矩窗和原四点的传回](second-moment-window.md)

## 六点的直径尾

记 $T=u_{6,\beta}\ge0$、$H=-u_{4,\beta}\ge0$、$D_6=\sum T(0,x_2,\ldots,x_6)$。若 $R_1,R_2,R_3$ 是三个独立的上述半径，则有
$$
 \sum_{\mathrm{diam}>L} T(0,x_2,\ldots,x_6)
 \le C\chi^3 E\!\left[
    \min(R_2,R_3)^3\max(R_1,R_2,R_3)^3\,
    \mathbf1_{\max(R_1,R_2,R_3)>L/C}
 \right].                                                        \tag{1}
$$
取 $L=0$ 时可在两边分别计入全重合项，得到无截尾的总量界。

旧稿对任意指定标号 $j$ 给出 $T\le \sum_{a,b\ne j,\,a<b} G_{ab}H(\text{其余四端})$。若六端直径 $d>0$，仅以长度 $<d/6$ 的边连接标号，则所得图不连通。取一个分量及其补集作割；在 $2+4$ 割时将 $j$ 放在两端的一侧。这样，每项要么 $ab$ 跨割，要么其余四端跨割。故 $d\le6\max(|x_a-x_b|,\mathrm{diam}_4)$。全重合时直接使用相同的核上界。[六点换源式 (4) 与选割](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md)

把那四端的最近端对重锚为 $0,w$，另两端为 $u,w+v$。有 $H\le2G_\beta(u)G_\beta(v)$ 且 $|w|\le\min(|u|,|v|)$。设 $v_1=x_b-x_a$。给定 $v_1,u,v$，四端内部的 $w$ 至多有 $C\min(R_2,R_3)^3$ 种取法，其中 $R_2=1+|u|$、$R_3=1+|v|$。由于 $\mathrm{diam}_4\le3\max(|u|,|v|)$，$x_a$ 相对新根的位置有至多 $C\max(R_1,R_2,R_3)^3$ 种取法，$R_1=1+|v_1|$。对有限种标号选择分别重锚并求和，三条磁腿给 (1)。

若最大半径由 $i$ 取得，两个体积因子的乘积至多 $R_i^3 R_j^3$，其中可以选 $j\ne i$。因此全和至多 $C\chi^3(ER^3)^2$；对 $p>3,\ K\ge1$，独立性和截尾三阶矩给
$$
 \sum_{\mathrm{diam}>Ks} T \le C_p\chi^3s^6 K^{-(p-3)} .          \tag{2}
$$

## 由近区插值返回实场

对近区，将根在 $Q_{\lceil Ks\rceil}$ 内平移，所有端都落在两倍盒 $B$。六点核非负，故近区逐根质量至多 $\kappa_6(S_B)/|Q_{\lceil Ks\rceil}|$。局部 Lee–Yang 乘积给 $\kappa_6(S_B)\le C[-\kappa_4(S_B)]^{3/2}$，四点核非负给 $-\kappa_4(S_B)\le |B|D$。于是近区至多 $C(Ks)^{3/2}D^{3/2}$。合并 (2)，取 $K=\max(1,g_s^{-3/(2p-3)})$ 得
$$
 \frac{D_6}{\chi^3 s^6}\le C_p g_s^{a_p},\qquad
 a_p=\frac{3(p-3)}{2p-3}\qquad(p>3).                              \tag{3}
$$
常数吸收有界的 $g_s\ge1$ 区间。此估计使用同温磁端的 $p$ 阶矩；当该半径远小于指数长度时，六点预算相应缩小。

对任意 $h>0$，原零点公式给 $4-Q(h)\le3h^2D_6/D$。于是 $p>6$ 时，$a_p>1$ 且
$$
 4-Q(\lambda h_s)\le C_p\lambda^2 z_s^2 g_s^{a_p-1},\qquad
 \frac{H_1}{h_s}\ge \frac{c_p}{z_s g_s^{(a_p-1)/2}}.               \tag{4}
$$
在首次转折处 $Q(H_1)=1$。若 $A_s\to0$，因 $g_s,z_s$ 有界，(4) 的分母趋零。若 $A_s$ 有一致正下界，则 $g_s,z_s$ 也各有一致正下界，而无截尾的 (1) 使 $M=3\chi D_6/(10D^2)\le C/g_s^2$ 有界。原实场估计给 $H_1\asymp h_b=\sqrt{6\chi/D}\asymp h_s$，得到开头的等价判据。$p=3$ 且 $g_s$ 有正下界时，同一 $M$ 估计给出开头的量级。[首次转折的六阶预算 (3)](first-turn.md)

在 $p=6$ 的边界，若沿所考察的列有一致可积性
$$
 \varepsilon(K)=\sup_\beta E[(R/s)^6\mathbf1_{R>Ks}]\longrightarrow0 ,
$$
同一等价判据也成立。事实上 (2) 的尾界可增加因子 $\varepsilon(K/C)$，因为长腿的截尾三阶矩至多 $C s^3K^{-3}\varepsilon(K/C)$。当 $g_s\to0$ 时，在近远分割中先固定 $b>0$ 并取 $K=b g_s^{-1/3}$。除以 $g_s\chi^3s^6$ 后，近区至多 $C b^{3/2}$，远区至多 $C b^{-3}\varepsilon(K/C)$。先使 $g_s\to0$ 再令 $b\downarrow0$，即得 $D_6/(s^3\chi D)\to0$。若 $g_s$ 有正下界而 $A_s\to0$，则 $z_s\to0$，无截尾界也使 $h_s^2D_6/D\to0$。由 $4-Q(h)\le3h^2D_6/D$ 即可排除匹配尺度的首次转折。所需一致可积性是一项额外的尾部假设。

若 $A_s$ 有正下界，(1) 的四点对应式或已有二阶矩窗估计均可将实际四点传回精确临界。例如令 $s_2=\lceil(ER^2)^{1/2}\rceil\le s$，则 $A_{s_2}\ge A_s$，直接应用二阶矩窗结论。入口采用 $r=\lceil\xi_{\exp}\rceil$；在 $s/r$ 有正下界的列上，已有指数加权二点和还给 $s/r\le C_p$，故两种匹配场强相差固定倍数。当前尚缺正振幅子列。
