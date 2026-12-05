# 逐壳的删根投影给出与反泡下盖同阶的四点上界

在三维单位最近邻、精确临界、零场无限自由态，若原两点在全尾有双侧包络 $q(r)\asymp (1+r)^{-3/2}[\log(2+r)]^\alpha$、$\alpha\ge0$ 固定，则每个充分大尺度有
$$
                 c_\varphi\frac{J_R}{B_R}\le d_R(\varphi)
                     \le C_\varphi\frac{J_R}{B_R}
                     \asymp \frac1{\log R}.                           \tag{1}
$$
$u_R=\sum_{Q_R}G(0,z)$、$h_R=u_R/R^3$、$J_R=u_Rh_R$、$B_R=\sum_{Q_R}G(0,z)^2$；$\varphi$ 为固定非负光滑宽窗，在一个固定体立方上为正。也可用立方的指示函数。本式的下界是已证的[原四点反泡图](bubble-four-point-bound.md)。上界把删去同一根造成的方差损限制在各个真实空间壳，并保留原磁窗内的同簇站数一起定价。这样直接得到常数倍，没有从极高矩阶取极限造成的损失。在该两点假设下，所有方差归一标度极限均为高斯。

## 删方差时保留测试磁窗内的一次实访

先固定 $Y=\sum_{Q_R}\sigma_z$，$V=G(Y,Y)\asymp R^3u_R$、$F_x=G(x,Y)\asymp u_R$，按 $\mu_x=F_x/V$ 选窗内锚。在普通双无源图上读 $x$ 的全分量 $C$，令 $N=|C\cap (x+Q_{2R})|$。真实删损 $Q_C=V-G_{H-C}(Y,Y)$ 与换源占站恒等式给
$$
 \frac{d_R^\square}{2}\le\sum_x\mu_x E_{00}
 \left[\frac{Q_C}{F_x^2}\frac{F_x}{V}
               \sum_{z\in C\cap Q_R}\frac1{G(x,z)}\right],
 \qquad
 \frac{F_x}{V}\sum_{z\in C\cap Q_R}\frac1{G(x,z)}\le C N/u_R.        \tag{2}
$$
两点正下包络在 $|x-z|\le2R$ 给 $G(x,z)\ge c h_R$。[实际删根和占站 (2)–(4)](critical-vacuum-root-radius.md#有限图中的方差损和实际占站)

令 $s_j=2^j R$，$K_j=C\cap(x+Q_{b s_j})$，$b$ 为固定大常数。写 $\operatorname{cap}_*$ 为同谱格 Markov 参照 $C_*$ 的全格容量。存在只依包络的非负可和权 $a_j\le C(1+j)^C 2^{-3j/4}$，使每个确定的 $C$ 有
$$
               Q_C/V\le C h_R\sum_{j\ge0}a_j
                                  \operatorname{cap}_*(K_j).          \tag{3}
$$
这保留了[全格任意真孔投影 (8)](boundary-magnetic-transport.md#全格任意真孔的容量与实际远窗损失)证明中的各壳。在 $Q_R$ 上先盖一枚同尺度平滑平台，未归一的两点删损逐项非负。对平台的原磁势，按以 $x$ 为心的平滑单位分割分壳延拓到 $C$。第 $j$ 份试探的能量平方根，除以 $\sqrt{h_R}$ 后至多为
$$
       C \frac{h_{s_j}}{h_R}\sqrt{1+u_{s_j}/u_R}\,
                                   \sqrt{\operatorname{cap}_*(K_j)} .
$$
原证中盒内平衡势的能量可用 $2\operatorname{cap}_*(K_j)$，因在其自身的支撑上作杀死 Green 的常数倍比较即可。磁窗中心与 $x$ 相隔至多 $O(R)$，全部试探界对 $x$ 一致。前面系数有 (3) 中的几何衰减，求和再以可和权作一次 Cauchy 得 (3)。由 $Vh_R/F_x^2\asymp1$，只需估同一普通报告中的 $E[N\operatorname{cap}_*(K_j)]$。这一步始终保留了 $N$ 和 $K_j$ 的关联。

## 只给远势不足的实际站另付费用

为简明平移 $x=0$，任意 $s\ge R$ 取 $K=C\cap Q_{bs}$。令 $D=C\cap Q_{2bs}$。对每个 $y\in K$、$r_y=|y|_\infty\ge R^{3/4}$，记 $U_y$ 为以 $y$ 为心、$r_y^{1/4}\le|v-y|\le r_y^{1/2}$ 的真同簇站对 $y$ 的 $C_*$ 势。所用站都在 $D$。称 $r_y<R^{3/4}$ 或 $U_y<c_0 B_{r_y}$ 的站为例外，记其集为 $A$；$c_0$ 来自[每个确定远端上的真实多壳势低尾 (1)](magnetic-shell-potential-tail.md)。其余站对 $\mathbf1_D$ 的势至少为 $c B_R$。$K$ 的平衡荷 $e_K$ 有 $C_* e_K(v)\le1$ 于整格、$e_K(y)\le1/C_*(0,0)$。将正常站的荷乘上该处的势再交换正和，逐报告得到
$$
                  \operatorname{cap}_*(K)\le C |D|/B_R+C |A|.         \tag{4}
$$
对任意 $y$ 落在远部的例外率，换源到 $0y,0y$ 后度量的是同一枚有源根，以 $y$ 为锚、以 $0$ 为远端、尺度恰取 $r_y$。由所引 (1)，给定 $y\in C$，有
$$
       \Pr(U_y<c_0 B_{r_y}\mid y\in C)
             \le C_P [\log(2+r_y)]^{-P}                              \tag{5}
$$
对任意预定 $P$ 成立，原同簇概率恰为 $G(0,y)^2$。下文只需取一次有限 $P>4\alpha+6$。

首先，三访上盖给 $s=2^jR$ 时
$$
 E_{00}[N|D|]\le C\sum_{\substack{|z|\le C R\\|y|\le C s}}
           G(0,z)G(z,y)G(y,0)
   \le C u_R J_R (1+j)^{1+2\alpha}.                                 \tag{6}
$$
$|y|\le C'R$ 的三腿环由 Young 与 $\|G\mathbf1_{Q_{C''R}}\|_{3/2}^3\le C h_R u_R^2$ 上盖。在更远的每张 $2^i R$ 壳中，$G(z,y)\le C G(0,y)$，两远腿之和至多 $C J_{2^iR}\le C J_R(1+i)^{2\alpha}$，近腿求和至多 $C u_R$。小例外 $r_y<R^{3/4}$ 的贡献甚至为
$$
 E_{00}[N|C\cap Q_{R^{3/4}}|]\le C u_{\lceil R^{3/4}\rceil} B_{CR}
                                      =o(u_R/\log R).                 \tag{7}
$$
仍用三访，把关于 $z$ 的两腿乘积用 Cauchy–Schwarz 以 $B_{CR}$ 上盖。

远部的例外需要同时保留 $N$。对任意确定 $y$，两同端真源条件下有
$$
                       E_{00}[N^2\mid y\in C]\le C u_R^2 .           \tag{8}
$$
由[普通四标单圈上盖 (3)](../../critical-3d-ising-lorentzian/work/vacuum-multiple-disk.md#用一条圈控制同一分量的多点访问)，未除以 $G(0,y)^2$ 时只须加总经过 $0,y,z,w$ 的三种圈，$z,w\in Q_{2R}$。当 $y$ 与 $0$ 在圈中相邻，余部是三腿卷积；若 $|y|\le C'R$，该卷积由 Young 至多 $C h_Ru_R^2\le C G(0,y)u_R^2$。若 $|y|>C'R$，与 $y$ 相接的那一腿至多 $C G(0,y)$，另外两腿的行和各至多 $C u_R$。当 $0,y$ 不相邻时，余和是 $\big[\sum_{z\in Q_{2R}}G(0,z)G(z,y)\big]^2$；每项的较远一腿至多 $C G(0,y)$，另一腿在该盒内的行和至多 $C u_R$。以上也容许重合的近标，证 (8)。

用条件 Cauchy–Schwarz 将 (5)、(8) 合在同一枚根上。甚至允许对所有 $r_y\ge R^{3/4}$ 求和，所得
$$
 E_{00}[N|A\setminus Q_{R^{3/4}}|]\le C_P u_R
     \sum_{r_y\ge R^{3/4}}G(0,y)^2[\log(2+r_y)]^{-P/2}
       \le C_P u_R(\log R)^{2\alpha+1-P/2}.                           \tag{9}
$$
末步按二幂壳求和。在 (4) 乘 $N$ 并取期望，(6)–(9) 给 $C u_R[(1+j)^{1+2\alpha}J_R/B_R+o((\log R)^{-1})]$，误差对 $j$ 一致。回 (2)–(3) 用 $a_j$ 的几何可和性，即得 (1) 对盒窗的上盖。未归一四槽逐项同号、方差规范可比，故固定光滑窗亦由足够大固定倍盒上盖。热力学极限在每个固定 $R$ 先取，求和中的所有量非负或有上述一致支配。

(1) 确认了这种边际两点历程的整个反泡代价。若该历程成立，逐处再发现更大的局部四端非线性，也必须与每个宽窗的这个上界相容。在三维 $0\le\alpha<3/16$，同一临界格的原纪录下界已经超过 (1) 而排除此包络。其余固定正幂若要用于非高斯证明，仍须依靠真实齐次模型另外的估计排除该两点历程，或证明原场确实进入另一个分支。
