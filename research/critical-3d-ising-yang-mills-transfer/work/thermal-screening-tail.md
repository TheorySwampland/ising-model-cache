# 远处正钉的能量差和真实热分量的下尾

取三维最近邻零场自由态，$c=\beta_c$，$v=\chi(\beta,0)$，$u_{\beta,r}=\sum_{Q_r}G_{\beta,0}$，$u_r=u_{c,r}$。以下的场均为进入 Gibbs 指数的真实场。给定一枚近邻键 $e=uv$，$N_r(e)$ 为距其两端至少一端不超过 $r$ 的格点，$B_r(e)$ 为其补集。本页的 $B_r(e)$ 是施场区域。记远处硬正钉的能量增量为
$$
 \gamma_\beta(r)=E_\beta[\sigma_u\sigma_v\mid \sigma_{B_r(e)}=+]
                        -G_{\beta,0}(u,v).
$$
无限正钉按有界递增的有限场极限定义，等于给 $N_r(e)$ 加普通正边界。格子对称性使它与所选键无关。

## 一条正场热流的上界

令 $S_\beta(h)=m_\beta(h)/h$。对每个 $h>0$、$\beta<c$ 和 $r\ge1$，有
$$
 \partial_\beta S_\beta(h)
    \le C u_{\beta,r+2}\,S_\beta(h)+C h^{-2}\gamma_\beta(r).            \tag{1}
$$
第二项也可用更小的真实软场能量 $E_{\beta,h\mathbf1_{B_r(e)}}[\sigma_u\sigma_v]-G_{\beta,0}(u,v)$ 替代。为证，写 $g_e(h)=E_{\beta,h}\sigma_u\sigma_v$、$b_e(h)=g_e(h)-g_e(0)$。场下的逐键热增量公式给 $b'_e(h)/h=A_e P_{\beta,e}(h)$，其中 $A_e$ 是零场键导数，$P_{\beta,e}$ 是非增的两分量保留率。故 $b'_e(h)/h\le2b_e(h)/h^2$。平移恒等式给 $\partial_\beta S_\beta(h)=3b'_e(h)/h$。先在 $B_r(e)$ 施 $h$，再只给近区 $N_r(e)$ 升场。GHS 给任一中间非负场下的
$$
 \partial_{h_a}E\sigma_u\sigma_v
 \le m(u)G^T(v,a)+m(v)G^T(u,a).
$$
右侧两磁化至多 $m_\beta(h)$，两截断腿至多零场二点。求和积分，近区的真实费用至多 $C h m_\beta(h)u_{\beta,r+2}$。这就给出 (1)，包括两外端中有一个贴近热键的记录。[真实热记录的全剂量式 (1)–(2)](field-work-flow.md#从一对相邻磁根读取场费用) · [GHS](https://doi.org/10.1063/1.1665211)

以 $\beta(w)$ 表示零场易感率等于 $w$ 的实际温度。$r(\beta)$ 可在各个温度确定性选择。固定 $h$ 积分 (1)，得到
$$
 \frac{m_c(h)}h\le
 \exp\!\left(C\int_{\beta(w)}^c u_{\beta,r(\beta)+2}\,d\beta\right)
 \left[w+\frac C{h^2}\int_{\beta(w)}^c\gamma_\beta(r(\beta))\,d\beta\right]. \tag{2}
$$
初端由 GHS 给 $S_{\beta(w)}\le w$。末端先到严格亚临界，再因正场态唯一取 $\beta\uparrow c$。在 $w\asymp u_R$、$h=b/\sqrt{R^3u_R}$ 的一列高振幅前向记录上，只须
$$
 \int_{\beta(w)}^c u_{\beta,r(\beta)+2}\,d\beta=O(1),\qquad
 R^3\int_{\beta(w)}^c\gamma_\beta(r(\beta))\,d\beta=O(1)               \tag{3}
$$
便有 $S_c(h)\lesssim_b u_R$。前向记录上有一个固定 $L$ 使实际匹配半径 $R(h)\le LR$，故 $R(h)^3 h m_c(h)=O(1)$，原临界场有非高斯子列。第一项可以独立支付，取满足 $[c-\beta(w)]u_{r+2}\le1$ 的最大 $r$ 即可，其随 $R$ 趋于无穷。第二项保留远处正钉对**近邻能量**的实际作用。[磁功与子列 (2a)](field-scale-matching.md#先指定真实外场的全部取值) · [无条件存在的前向记录](../../critical-3d-ising-lorentzian/work/centered-ghost-window.md#以原磁化调到正场)

例如 $q_c(r)\asymp r^{-3/2}(\log r)^\alpha$、$\alpha>0$ 时取 $w=u_R$，$T=[c-\beta(w)]u_R$。真热钟给 $T\to\infty$ 且 $T\lesssim(\log R)^{1+2\alpha}$。在 $r=\lfloor R T^{-2/3}\rfloor$，有 $u_r\asymp u_R/T$。因而只要同温段上 $\gamma_\beta(r)$ 的平均不超过 $C (u_r/r^3) T^{-2}$，(3) 在这列半径成立。若 $T\lesssim(\log R)^t$，能量平均上盖 $C r^{-3/2}(\log r)^{\alpha-2t}$ 就足够。此处正则形状让固定倍放大的磁量在每个大尺度上足够。反之若全高斯，(3) 的第一项已付时，第二项在该类记录的每条子列上都须趋向无穷。无条件已有 $\gamma_\beta(r)\le m_{+,\beta}(r-O(1))^2$，尚未从它得到这两次温宽因子。[真温差上盖 (4)–(5)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md#温差与泡图在同一幅度上比较) · [普通正边界在平方边际的估计](boundary-marginal.md)

## 硬钉对真实热分量的倒数收费

在任一有限零场铁磁图 $D$ 上取非负测试 $f$，$F=\sum f_x\sigma_x$、$V=E F^2$、$U=-\kappa_4(F)$。令 $A_e=\partial_{J_e}V$。按这枚键的未归一热测度 $\nu_{e,f}$（质量 $A_e$）取两枚不同源分量 $K_1,K_2$，写 $K=K_1\cup K_2$、$X=V_D-V_{D-K_1}$、$Z=V_D-V_{D-K}$。令 $b_e(\infty)=E[\sigma_u\sigma_v\mid \sigma_{\operatorname{supp}f}=+]-G(u,v)$。则
$$
 \int\frac{d\nu_{e,f}}{Z}
 \ \le\ \int\frac{d\nu_{e,f}}{\sqrt{XZ}}
 \ \le\ \int d\nu_{e,f}\int_0^1\frac{dt}{X+t^2(Z-X)}
 \ \le\ 2b_e(\infty).                                                  \tag{4}
$$
以 $b_e(s)=E_{sf}[\sigma_u\sigma_v]-G(u,v)$ 记，真实两分量积分式及全剂量 $W_D(sf;K')\le s^2\Delta_{K'}V_D/2$ 给 $b'_e(s)\ge s\int d\nu_{e,f}\int_0^1e^{-s^2(X+t^2(Z-X))}dt$。先积分 $s$ 再平均，即得最后一项。中间下盖来自 $\arctan z\ge z/\sqrt{1+z^2}$，其中 $z=\sqrt{(Z-X)/X}$，极端值取单侧极限。因此小损失事件 $Z\le a$ 的未归一热质量至多 $2 a b_e(\infty)$。把 (4) 沿任一真实增耦温段及各键积分，右端正好是 $2\log[\mu_1(\sigma_{\operatorname{supp} f}=+)/\mu_0(\sigma_{\operatorname{supp} f}=+)]$。先作 Jensen 只会保留已知的热损均值。[逐键公式和硬钉端点式 (4d)](marginal-block-root.md#一段真实补键过程的上盖只需要两个端点) · [全剂量的删域上盖](field-current-sampling.md#任意正场下全部带标分量的命中只用一枚普通本色根定价)

也可在指定远区 $B$ 真的独立稀钉。令 $S\subset B$ 按 Bernoulli$(p)$ 选，则
$$
 E_S\!\left[E(\sigma_u\sigma_v\mid\sigma_S=+)-G(u,v)\right]
 \le E_{(\operatorname{arctanh} p)\mathbf1_B}\sigma_u\sigma_v-G(u,v).   \tag{5}
$$
确实，取 $p'=2p/(1+p)$，将 Bernoulli$(p')$ 的集按 $\mu(\sigma_S=+)$ 倾斜。给定其余站，本站的正钉因子为 $\mu(\sigma_i=+\mid\sigma_{S-i}=+)\ge1/2$，所以其条件入选率至少 $p'/(2-p')=p$，该随机集支配原独立 $p$ 集。钉后边能随集递增。对倾斜后的联合律先求和钉集，余下正好是 $B$ 上的真实软场 $\operatorname{arctanh}p$。故在一段真实热路径上可以用同一软场在两个端点间的压力差收费。

例如 $B$ 为整有限环面，$f=\mathbf1_S$。$\nu_{e,\mathbf1}$ 的两外端 $a,b$ 必不相同，亦都在 $K$ 内。按 (4) 先保留 $a,b\in S$，再给定二者入钉，其余站独立。在冻结的完整热记录上，令 $Z=\Delta_K V_D(\mathbf1)$、$Z_S=\Delta_K V_D(\mathbf1_S)$，则
$$
 E[Z_S\mid a,b\in S]
 =p^2 Z+p(1-p)(|K|-2)+4p(1-p)v+2(1-p)^2(1+G(a,b)).
$$
对冻结的删域二点差求和即得：对角损失恰在 $K$，被植入的两行之和各为 $v$。Jensen 因而给
$$
 \int\frac{d\nu_{e,\mathbf1}}{
       Z+(1-p)(|K|-2+4v)/p+2(1-p)^2(1+G(a,b))/p^2}
 \le 2\,[E_{\operatorname{arctanh}p}\sigma_u\sigma_v-G(u,v)].           \tag{6}
$$
取 $p\asymp h=(R^3u_R)^{-1/2}$、$w\asymp u_R$，在以前的有限真温带 $w\le v\le v_*=\chi(c-\lambda/u_R,0)$、$p_*=3/2$ 时，删掉 $p|K|>1$ 的热质量为 $o(u_R)$。事实上每键未归一 $|K|$ 均值 $\le C v^3$，因为普通根的一访为 $G_\beta$，再用余图磁势不超过 $v$ 并交换两根。由热钟及 $v_*\le u_R^{1+o(1)}$、$B(\beta(v_*))=u_R^{o(1)}$，这项质量至多 $Cp\int_{\beta(w)}^{\beta(v_*)}v^3\,d\beta\le Cp B(\beta(v_*))v_*^2=u_R^{1/2+o(1)}$。在保留的报告上，(6) 的加性费用为 $O(h^{-2})$。这使 $Z\le O(h^{-2})$ 的下尾由原小场两个端点的磁压差按 $O(h^{-2})$ 倍支付。将上端磁压粗换成 $\Pi_c(h)$ 会回到本来待控制的临界磁功。[有限热带 (3a)](field-work-flow.md#从一对相邻磁根读取场费用)

## 有限剂量只需同一删除造成的四点损失

对同一图的任意增耦路径，写 $\Delta V=V_1-V_0$、$\Delta U=U_1-U_0$、$\Delta m(t)=E_{1,tf}F-E_{0,tf}F$，$\Delta\Pi(t)$ 为两端 $\log E_{J,0}e^{tF}$ 的差。已有逐键正热积分在场强 $t$ 给 $\partial_e E_{tf}F\ge t(\partial_e V)\exp[-t^2\partial_e U/(6\partial_e V)]$。按全部键及耦合增量积分，以 $dV/\Delta V$ 作 Jensen，再把 $t$ 从零积分，得到
$$
 \frac{t^2\Delta V}{2}\ \ge\ \Delta\Pi(t)
 \ \ge\ \frac{3(\Delta V)^2}{\Delta U}
       \left[1-\exp\!\left(-\frac{t^2\Delta U}{6\Delta V}\right)\right].
                                                                            \tag{7}
$$
其中 $\Delta m(t)\ge t\Delta V\exp[-t^2\Delta U/(6\Delta V)]$。$\Delta V=0$ 时 (7) 两端按零取值。若比较两端为 $D-K$ 和 $D$，先把删去的站作为孤点加入。各自的两笔起始增量为 $f_x^2,2f_x^4$，且 $f_x\tanh(t f_x)\ge t f_x^2\exp[-t^2f_x^2/3]$，由标量 Lee–Yang 有理下盖可得。连同恢复各键的 $dV$ 作同一次 Jensen，(7) 就给每个确定 $K$ 的 $W_D(t;K)$。因此在原热保留率上盖中，可把余项分母 $U_D$ 改成同一删除的 $\Delta_K U_D$，它等于删域丢掉的非负四点量。[原有限剂量的热导及硬钉极限](marginal-block-root.md#一段真实补键过程的上盖只需要两个端点)

这笔四点损失有独立的正热预算。记 $C_6=\kappa_6(F)$，在一个热记录中写 $Y=Z-X$，$U_1=\Delta_{K_1}U_D$、$U_2=\Delta_{K_2}U_{D-K_1}$。逐键两分量恒等式按场强从 $t^2$ 再展开到 $t^4$，得到
$$
 \frac{\partial_e C_6}{120}
 =\int \left[\frac{U_1+U_2/5}{12}
       +\frac{X^2+2XY/3+Y^2/5}{2}\right]d\nu_{e,f}.                    \tag{8}
$$
具体地，$W_D(t;K_1)=t^2X/2-t^4U_1/24+O(t^6)$，第二项费用在 $[0,1]$ 上以 $st$ 作场强，分别用 $\int s^2ds=1/3$、$\int s^4ds=1/5$。每份删域负四点随原耦合增加，故右端各项非负。沿任意增耦路径，以总质量 $\Delta V$ 的 $d\Lambda$ 表示真实热增量。(8) 给 $\int [\Delta_K U_D+Z^2]\,d\Lambda\lesssim\Delta C_6$。同窗的四阶恒等式还给 $\int Z\,d\Lambda\asymp\Delta U$。[同一热记录的四阶恒等式 (4b)](field-work-flow.md#从一对相邻磁根读取场费用)

因此能用同一温段两端的三项真实零场增量定价非线性响应。有限图上 $\Delta U>0$ 时，
$$
 \frac{c_1\,t^2\Delta U/\Delta V}
      {1+C_1t^2\Delta C_6/\Delta U}
 \ \le\ 1-\frac{\Delta m(t)}{t\Delta V}
 \ \le\ 1-\exp\!\left(-\frac{t^2\Delta U}{6\Delta V}\right).           \tag{9}
$$
为证左边，在两个真实磁功的积分参数 $s\ge1/2$ 部分，两项之和至少是同一并集的 $W_D(t/2;K)$。应用 (7) 及 $1-e^{-z}\ge z/(1+z)$，该报告支付的保留率亏损至少为 $ct^2 Z/[1+Ct^2(Z+\Delta_K U_D/Z)]$。再以 $Z\,d\Lambda$ 作 Jensen，代入 (8) 及四阶式，即为 (9)。所有量均为同一 $f$，紧亚临界热段的每站齐次版本可先除体积再耗尽，有限阶截断矩在此段可和。若 $\Delta C_6\,\Delta V\le C(\Delta U)^2$，则 $t^2\asymp\Delta V/\Delta U$ 时真实热增量丢失正常数份额。对数场幂次本身不保证这个六阶条件。

在固定宽窗的温段设 $\Delta V\asymp V$、$\Delta U\asymp U$，其中 $V,U$ 为终端值，$d=U/V^2$。Lee–Yang 零点的三次幂和给 $C_6\le C U^{3/2}$。由 (8)，在归一的真实热记录上，$E Z\gtrsim dV$、$E[Z^2+\Delta_K U_D]\lesssim d^{3/2}V^2$。按 $Z$ 偏置，去掉 $Z<c d V$ 以及 $\Delta_K U_D/Z>C\sqrt d\,V$ 的报告还可保留一半的损失质量。用 Cauchy–Schwarz 回原热律得至少 $c\sqrt d$ 的概率，且这批报告在 $t^2V\le c'/\sqrt d$ 的整个剂量区间有 $W_D(t;K)\asymp t^2Z$。若有 (9) 所述的六阶比较，原概率可取正常数，剂量可到 $t^2 V\le c'/d$。这些结论给有界窗真实热记录的下尾及可用场强；(2) 中尚需按同一实际温段支付的外侧能量另有 (3) 的要求。
