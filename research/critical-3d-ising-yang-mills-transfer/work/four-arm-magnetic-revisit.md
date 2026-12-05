# 四枚原磁臂在共同回访站旁能留下几种本色

固定[重叠块的原四色试验 (2)](overlap-pivot-magnetic-block.md#先在实际共同点处保住回访次数)。实内块 $T$ 的体积 $\asymp R^3$，与四个分别指定的宏距端 $a_i$ 相隔 $\asymp R$，$g_i(z)=G(z,a_i)\asymp h_R$ 于 $T$。按 $\prod_i g_i(w)$ 在 $T$ 选站 $w$，给定四端和 $w$ 后独立抽四枚 $w a_i$ 源电流 $n_i$，以 $S_i$ 记 $n_i$ 自己的带源分量。$K_{ij}$ 是 $n_i+n_j$ 中含 $w$ 的分量。对配对 $\pi=ij\mid km$ 置 $E_\pi=K_{ij}\cap K_{km}\cap T$、$N_\pi=|E_\pi|$。预定端的归一四点写 $d_4=-\kappa_4(a_1,a_2,a_3,a_4)/h_R^2$。抽四枚分隔窗中各一端时，将四端再按 $\sum_{w\in T}\prod_i g_i(w)$ 及原窗系数选择，记共同标记律为 $P_*$；这时下文可将 $d_4$ 换为覆盖体窗的 $C d_R$。两种取样都有 $E_*[1/N_{\rm med}]\le C d_4/J_R$。所有回访都是未改键、同一原温度的整数。

## 冻结四个本色根

对每个已定 $S_i$，在独立的完整原格双真空中读
$$
 p_i(z)=P_{00}(C_z\cap S_i\ne\varnothing).
$$
这是给定本色根的确定势，所有 $z$ 可以在同一双真空上取边际。对任何有限零场铁磁图，有
$$
 k_{ij}(z):=P(z\in K_{ij}\mid S_i,S_j)
 \le P_{00}(C_z\cap(S_i\cup S_j)\ne\varnothing)\le p_i(z)+p_j(z).
 \tag{1}
$$
给根时可保留根内全部整数。写 $D=H-(S_i\cup S_j)$、$D_i=H-S_i$。对 $z\in D$，先在 $D,D$ 的两份真空中揭出 $C_z=C$。在实际两个补域 $D_i,D_j$ 中，同一份避开两根的记录只多权 $\theta_{D_i,D}(C)\theta_{D_j,D}(C)$，其中 $\theta_{L,D}=Z_{L-C}Z_D/(Z_L Z_{D-C})$，各 $Z$ 用归一独立自旋计。由 GKS，$\theta_{D_i,D},\theta_{D_j,D}\ge\theta_{H,D}$：从 $D_i$ 添键到 $H$ 时，未删 $C$ 的键能至少与删 $C$ 后一样大。故实际避免概率至少为 $E_{D,D}\theta_{H,D}^2$，即全格双真空的避免率。已在两根内的站直接成立。同一证明只冻结一根、留另一色全域无源时，两种避免权分别为 $\theta,\theta^2$，所以
$$
 E[p_i(z)\mid w,a_i]\le2G(w,z)g_i(z)/g_i(w).
 \tag{2}
$$
此步用一份 $wa_i$ 加独立真空完整根的一访。先在有限图证明，固定端及窗口后作全格耗尽。[一根的准确配分比及全格双真空镜面 (6a)、(8)](annular-contact-density.md#冻结本色根后的一张真实条件方差预算)

给这四个本色根，两个不共色的组独立。写 $P_\pi=\sum_{z\in T}(p_i+p_j)(z)(p_k+p_m)(z)$，$P_{(1)}\le P_{(2)}\le P_{(3)}$ 为三值排序。中位数至多为任何两项之和，故 $E(N_{\rm med}\mid S_1,\ldots,S_4)\le P_{(1)}+P_{(2)}$。由条件 Jensen 得原格反向检验
$$
 d_4\ge c J_R E_*[(P_{(1)}+P_{(2)})^{-1}].
 \tag{3}
$$
式 (3) 只需四枚未增广的磁根和独立原真空势，不必在三个不同着色之间识别回访站。

## 三枚真实磁臂同时靠近的回访只花有限个站

在当前正慢变平方边际写 $\rho_z=1+|z-w|_\infty$，任给 $0<\epsilon<1$ 取 $s(\rho)=\max(1,\lfloor c_0\rho^{1-\epsilon}\rfloor)$。若另有双侧固定对数幂 $\alpha\ge0$ 的全尾包络，可取 $s(\rho)=\max(1,\lfloor c_0\rho/[\log(2+\rho)]^{K}\rfloor)$，$K$ 为依 $\alpha$ 的充分大固定数。以下先给定全部四端及 $w$。在每一对磁根的势乘积 $p_i p_j$ 中，擦去 $z+Q_{s(\rho_z)}$ 碰到两枚其余本色根中任一枚的站。设 $A_{\rm iso}$ 为六个无序对的剩余势乘积总和，$A_{\rm drop}$ 为擦去的总和，则
$$
 \sup_{w,a,R} E[A_{\rm drop}\mid w,a]\le C,\qquad
 \lim_{L\to\infty}\sup_{w,a,R} E[A_{\rm drop}(\rho_z>L)\mid w,a]=0.
 \tag{4}
$$
确实对 $k\notin\{i,j\}$，其本色根和两个势独立。$w,a_k$ 都离 $z$ 至少 $c\rho_z$（近心有限层单计）。$S_k$ 包含在这个单源加独立真空的完整根内。[真实两源远离小盒的命中界 (3)、(5)](magnetic-annulus-guard.md#一枚真实有源电流的整幅边图)给
$$
 P\{S_k\cap(z+Q_s)\ne\varnothing\}\le C_M s^{-M}
             +C_\eta(1+B_s)^2[\log(2+s)]^{3/2+\eta}(s/\rho_z)^{3/2-\eta}.
$$
由 (2)，半径 $l\le\rho_z<2l$ 的一层中 $\sum_z E(p_ip_j)\le C J_l$。第一种处方所余层费为 $O(l^{-c_\epsilon+o(1)})$，因为 $J_l,B_l=l^{o(1)}$；第二种 $J_l\lesssim(\log l)^{2\alpha}$、$B_l\lesssim(\log l)^{2\alpha+1}$，$K$ 可使整层费用为 $O((1+\log l)^{-2})$。对二幂 $l$ 可和，且任意远尾统一消失。这一论证只在调用上述保护界时使用对应的两点包络。

这同时控制原四份整数**尚未增减任何真空**时的站。记 $Z$ 为对三种 $\pi$ 相加的 $z\in E_\pi$ 中，小盒 $z+Q_{s(\rho_z)}$ 至少碰到三枚不同 $S_i$ 的次数。给全部 $S_i$ 用 (1)。每个付费对 $p_i p_j$ 必有至少一枚未付费本色根碰到小盒，所以 $E_* Z\le C$ 且 $P_*\{Z(\rho_z>L)>0\}\to0$ 一致于尺度、锚及四端。于是可在全部够远的实际共同站同时剔除三色附近的回访。两套总分量仍可经真实中性单位回到远方的本色源。若 $p=P_*(A_{\rm iso}\le b)$，$(3)$、$(4)$ 及 $P_{(1)}+P_{(2)}\le 2(A_{\rm iso}+A_{\rm drop})$ 给对 $b\ge1$ 的有限尺度结论
$$
 d_4\ \ge\ c J_R\,\frac{(p-C/b)_+}{b}.
 \tag{5}
$$
其中 $1/N_{\rm med}$ 的原四臂付费关系用在未截断报告上，再删去尾费。在 $J_R\to\infty$ 的列，孤立两色费用 $O(J_R)$ 有固定正概率就够。固定对数幂整尾支上 $d_R\asymp J_R/B_R$ 已知；该支只需在 $J_R\ll b=o(B_R)$ 验出固定正概率，亦能与原上盖冲突。

## 两种配对所占的不同小胞

将内块按边长 $s$ 的格盒平铺，$1\le s\le R$，记 $L_\pi(s)$ 为 $E_\pi$ 所占不同胞数，$L_{\rm med}(s)$ 为三配对的中位数。记 $H_R$ 为当前端律给出的 $E_*[B_R/N_{\rm med}]$ 上盖。分隔窗联合取端、且实际宽窗 $d_R\lesssim J_R/B_R$ 时可取 $H_R=C$。则
$$
 E_*\!\left[\left(\frac{B_R}{B_{Cs}\,L_{\rm med}(s)}\right)^{1/3}\right]
       \le C H_R^{2/3}.
 \tag{6}
$$
确实，设 $D_\pi=\sum_{z\in E_\pi}|E_\pi\cap(z+Q_{2s})|$。在固定 $w$ 给定的一套配对中，$z,y$ 两站都被该组访问的概率由
$C[G(w,z)G(z,y)+G(w,y)G(y,z)+G(w,z)G(w,y)]$ 上盖。沿原 $a_i a_j$ 源加真空的磁链将三枚中标 $w,z,y$ 作六种排序，再除以 $w$ 的一访权；两端腿比在整个 $T$ 有界。另一组独立。三项先平方再求和，前两项在 $|y-z|\le2s$ 给 $CB_{CR}B_{Cs}$。末项先固定 $z$，任一半宽 $2s$ 球内 $\sum_yG(w,y)^2\le C B_{Cs}$，由 MMS 按到 $w$ 的距离计数，故同界。$E_* D_\pi\le C B_R B_{Cs}$，允许重合站。[增广磁根的多站有序磁链](../../critical-3d-ising-lorentzian/work/conditional-arc-scale.md)

逐报告 $N_\pi^2\le L_\pi D_\pi$。取 $N_\pi\ge N_{\rm med}$ 的至少两种配对，共用分母 $\sum_\pi D_\pi$，得到 $L_{\rm med}\ge N_{\rm med}^2/\sum_\pi D_\pi$。Hölder 用一次正矩及中位数的同一逆一阶矩即证 (6)。选 $B_{Cs}\asymp J_R$ 时，两种配对各占 $\gtrsim B_R/J_R$ 枚胞的概率可任意接近一，调小下盖的固定常数即可。各自用固定种网格颜色保留正比例互隔至少 $s$ 的胞。正对数幂、$J_R\to\infty$ 时这里的 $s$ 可以发散，所占胞数下盖为 $c\log R$。由 (4) 的 $E_* Z\le C$，只计小盒内至多有两枚真实本色根的回访，仍保留同一量级。每对的胞列可以不同。

三枚本色根靠近同一回访的费用已经一致可和。余下是两种配对各自的孤立两色返回与长中性连接能否在同一报告给出 (5) 所需低尾。(4) 与 (6) 容许这些两色返回承担整个 $B_R$。
