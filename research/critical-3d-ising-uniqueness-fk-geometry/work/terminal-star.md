# 一条临界磁腿对四点空间增量的强制贡献

在原三维最近邻临界自由态令 $H_R=\chi_R$，$V_R=\mathbb E_c M_R^2$ 为固定正窗的未归一化方差，$D_R=-\kappa_4(M_R)/V_R^2$。固定 $k=2,3$，记 $q_R=k^3(V_R/V_{kR})^2$，$J_R=(D_{kR}-q_RD_R)/(1-q_R)$。对 $r\ge1$ 定义
\[
 L_2(r)=\sum_{|z|_\infty\le r}|z|_\infty^2G_c(z),\quad
 A_R=\sum_z G_c(z) W_2(z/R),\qquad W_2(y)=\int\psi(u)\psi(u+y)\,du .
\]
对全部充分大的实 $R$，存在常数 $c=c_{k,\psi}>0$ 使
\[
 J_R\ \ge\ c\frac{L_2(R)}{R^5}\ \asymp\ \frac{A_{kR}-A_R}{R^3},\qquad
 J_R\ \ge\ c\max\left\{\frac{H_R^2}{R^5},\frac{1}{R\sqrt{H_R}}\right\}.       \tag{1}
\]
其中 $\asymp$ 连接的是 $L_2(R)/R^5$ 与二点增量。另有某个 $\gamma>0$ 使
\[
 J_R\ge cR^{-9/5}[\log(2+R)]^\gamma,\qquad
 \limsup_{j\to\infty}(k^j)^{3/2}J_{k^j}>0 .                                 \tag{2}
\]
原临界窗与等方差独立副本模型在任一固定 $0<|t|<\sqrt2$ 的负对数特征值差也满足以上下界，常数另依赖 $t$。这是由于[相位平均后的各阶增量均非负](overlap-order.md)，故该差至少是 $t^4(1-q_R)J_R/24-O_m(R^{-m})$。

## 逐标记的星形不等式

在任意有限自由、零场铁磁 Ising 图中，$\rho(o,x,y,z)=-U_4(o,x,y,z)$ 满足
\[
                 \rho(o,x,y,z)\ge 2G(o,x)G(o,y)G(o,z).                       \tag{3}
\]
中心可以是四个标记中的任一个。取 $xy$ 源及独立空源双电流中 $x$ 的分量 $C$，$D=V\setminus C$。未求和的删域恒等式是 $\rho(o,x,y,z)=2G(x,y)\mathbb E^{xy,\varnothing}[G(o,z)-G_D(o,z)]$，其中任一端被删即规定 $G_D(o,z)=0$。在 $o\in C$ 上损失整个 $G(o,z)$，其余图由 GKS 给非负损失。一次切换给 $G(x,y)\Pr^{xy,\varnothing}(o\in C)=G(o,x)G(o,y)$。合并即证，断连及共点由上述零值约定或连续性得到。[逐标记删除与一访恒等式](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/thermal-response-route.md#current-cluster-loss)

另可仅在 $o$ 加场 $h>0$。写 $\lambda=\tanh h$，三外端的三阶连通函数正是 $\lambda U_4(o,x,y,z)+2\lambda^3G(o,x)G(o,y)G(o,z)$。由 GHS 该式非正，取 $h\to\infty$ 亦得 (3)。取自由盒穷尽，以上逐标记不等式传到原态。

## 二点空间增量的强制项

记 $W_4(\mathbf y)=\int\psi(u)\prod_{i=1}^3\psi(u+y_i)\,du$，$\Delta W_m(\mathbf y)= W_m(\mathbf y/k)-W_m(\mathbf y)$。由[重合差、相位传回 (3)–(5)](overlap-order.md)，$J_R$ 等于
\[
 \frac{k^3 R^3}{(1-q_R)V_{kR}^2}
   \sum_{x,y,z}\rho(0,x,y,z)\,\Delta W_4((x,y,z)/R) + O_m(R^{-m}).           \tag{4}
\]
前因子与 $1/(R^3H_R^2)$ 可比。取固定足够小的 $b>0$。当 $|x|_\infty,|y|_\infty,|z|_\infty\le bR$ 时，二阶严格曲率给 $\Delta W_4\ge c|x|_\infty^2/R^2$。代入 (3)，两条外腿 $y,z$ 各求和得到 $H_{bR}\asymp H_R$，另一条腿正好给出 $L_2(bR)$。因此 $J_R\ge cR^{-5}L_2(bR)-O_m(R^{-m})$。亦可让三条腿按归一化的 $G\mathbf1_{\Lambda_{bR}}$ 独立取样。任意中心半径 $s$ 的球内磁质量至多 $C(1+s)^2$，由红外上界及格点球重排得出；逐腿排除之前所有端点的 $c\sqrt{H_R}$ 球只损失固定的小比例。这部分的六个距离都超过该半径，已给出 $cH_R^2/R^5$ 的贡献。

$L_2(bR)\asymp L_2(R)\asymp L_2(CR)$ 对任意固定 $0<b<1<C$ 成立。写 $g(s)=G_c(\lfloor s\rfloor e_1)$，采用 MMS 的 $g(|z|_1)\le G(z)\le g(|z|_\infty)$ 及 $g$ 递减。在 $\Lambda_{bR}$ 内取 $\ell^1$ 距离位于 $[bR/2,bR]$ 的层给 $L_2(bR)\ge c_b R^5g(bR)$，$\Lambda_{CR}\setminus\Lambda_{bR}$ 则贡献至多 $C R^5g(bR)$，取整可一致选择。对二点窗，$\Delta W_2(z/R)\ge c|z|^2/R^2$ 于 $|z|_\infty\le bR$，全空间有 $0\le\Delta W_2\le C|z|^2/R^2$，支撑于 $\Lambda_{CR}$。故 $A_{kR}-A_R\asymp R^{-2}L_2(R)$。这些正下界也吸收了 (4) 的任意逆幂误差。

临界红外界使 $\Lambda_{c\sqrt{H_R}}$ 对 $H_R$ 的贡献至多一半，故 $L_2(R)\ge cH_R^2$。再记 $P_N=\sum_{j\le N}(j+2)g(j)$。Duminil-Copin–Panis 的临界反射下界给 $g(n)\ge c/[H_{4n}+nP_{4n}]\ge c/(nP_{4n})$。末步用 MMS 的 $H_{4n}\le C nP_{4n}$。在 $s=\sqrt{H_N}$ 处分割 $P_N$，近部用 $g(j)\le C/(j+1)$，远部用 $P_{[s,N]}\le CH_N/s$，故 $P_N\le C\sqrt{H_N}$。在 $\Lambda_R$ 内固定正比例距离的壳用 MMS 下盖并用 $H_{4R}\asymp H_R$，得 $L_2(R)\ge c R^5g(cR)\ge c R^4/\sqrt{H_R}$。至此得 (1)。[临界反射下界、MMS 及滑动红外界 (2)–(4)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md)

(1) 的两个幂在 $H_R=R^{8/5}$ 处相等，故已有 $J_R\ge cR^{-9/5}$。为得 (2) 的对数因子，使用[原磁振幅的对数红外上界 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/2eae9725b005946878258d98bf6e1e145c62e891/research/critical-3d-ising-lorentzian/work/running-magnetic-amplitude.md)。设其正对数指数为 $\eta_0$，令 $B=(\log(2+R))^{\eta_0}$。在 $s=c\sqrt{H_R B}$ 处，$\log(2+s)\asymp\log(2+R)$ 由 $R^{4/3}\lesssim H_R\lesssim R^2/B$ 得出。半径 $s$ 内质量至多 $C s^2/B$，故 $L_2(R)\ge c B H_R^2$。在 $s\asymp\sqrt{H_N(\log(2+N))^{\eta_0}}$ 处分割 $P_N$，近部至多 $Cs/(\log(2+s))^{\eta_0}$，远部至多 $CH_N/s$，得 $P_{4R}\le C\sqrt{H_R/B}$。于是 $J_R\ge c\max\{BH_R^2/R^5,\sqrt B/(R\sqrt{H_R})\}\ge cB^{3/5}R^{-9/5}$，可取 $\gamma=3\eta_0/5$。

## 一段真实格距上的变化约束

对 $R_j=k^j$，由 (1)、$A_R\asymp H_R$ 及 $A_R$ 单调，
\[
 \sum_{j=m}^n \frac{R_j^3J_{R_j}}{H_{R_j}}
    \ \ge\ c\log\frac{A_{R_{n+1}}}{A_{R_m}}
    \ \ge\ c\log\frac{H_{R_{n+1}}}{H_{R_m}}-C .                             \tag{5}
\]
若 $R_j^{3/2}J_{R_j}\to0$，逐层求和 $A_{kR}-A_R\le C R^3J_R$ 就得到 $A_{R_n}=o(R_n^{3/2})$，和[原磁化率正上极限 $\limsup H_R/R^{3/2}>0$](one-arm.md)矛盾。由此得到 (2) 的第二项。更一般地，若只知 $H_R=R^{d+o(1)}$，其中 $d>0$，对每个 $a<1$ 有 $H_{R^a}=o(H_R)$，从而 $L_2(R)\ge R^{2a}(H_R-H_{R^a})$。故 $\liminf\log J_R/\log R\ge d-3$，无需逐点的二点幂律。

## 实际终层四点的直径

以 (4) 中的正核归一化抽取相对位置 $(x,y,z)$，令 $r_*=\max(|x|_\infty,|y|_\infty,|z|_\infty)$。对 $1\le r\le bR$，有
\[
 \Pr(r_*\le r)\le C\frac{r^5 H_{r}^2}{R^5 H_R^2 J_R}
       \le C\frac{r^9}{R^4 H_R^{3/2}} .                                     \tag{6}
\]
首先 $\Delta W_4\le C r^2/R^2$ 在此域成立。逐标记上界 $\rho(0,x,y,z)\le2G(x)G(y-z)$ 使根固定的近部总质量至多 $Cr^3 H_rH_{2r}\le C r^3H_r^2$。除以 (4) 中的总质量得第一个不等式，第二个使用 $H_r\le Cr^2$ 及 (1)。因 $H_R/R^{4/3}\to\infty$，对任意固定 $B_0$ 有 $\Pr(r_*\le B_0 R^{2/3})\to0$。此外，对任意一对标记，用另一种交叉配对并限制这对的位移，其距离至多 $r$ 的未归一尺度贡献至多 $Cr^3/R^3$，$\Delta W_4$ 有界且支撑于 $O(R)$。具体地，若指定对是 $0,x$，对 $x$ 有 $O(r^3)$ 种取值，另两点的配对和各至多 $CH_R$；任意指定对可重新以其中一端为共同平移原点。结合 (2)，按此终层概率抽中的全部六个点距均超过 $B_0R^{2/5}$ 的概率趋于一。

对 $D_R$ 不小的尺度另有依赖实际缺口的估计。未取重合差的四点近部归一化质量至多 $C(r/R)^3(H_{Cr}/H_R)^2$。取 $r=c(R^3H_R^2D_R)^{1/7}$，由 $H_{Cr}\le C(1+r)^2$ 使近部质量不超过 $D_R/2$，再用 $\Delta W_4\ge c W_4\min(1,r_*^2/R^2)$，得
\[
 J_R\ge cD_R^{9/7}(H_R/R^2)^{4/7}.                                         \tag{7}
\]
$D_R\ge cH_R/R^3$ 及 $H_R\to\infty$ 保证可吸收取整和相位误差。如果是满足 $H_s\le C(s/R)^qH_R$（$1\le s\le R$）的磁增长纪录，取 $r=cR D_R^{1/(3+2q)}$，同理得 $J_R\ge c_qD_R^{1+2/(3+2q)}$。当该半径有界时 $D_R\gtrsim R^{-5/3}$ 使这种情况对固定 $q>0$ 最终不可能。式 (5) 限制磁质量增长期间的实际四点增量，仍允许分离构型的归一化响应在不同子列选取不同值。
