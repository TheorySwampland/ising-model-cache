# 四个预定分离盒内的真实接通率与两尺度源压力

固定三维最近邻临界自由态、题面的 $b_R$，置 $h_R=\chi_R/R^3$、$d_R=3-E X_{1/R}(\psi)^4$。预定 $\{\psi=1\}$ 内的四个两两分离的开立方 $D_i$，各边长严格为正。令 $A_R=\prod_i (RD_i\cap\mathbb Z^3)$，$q(n)=G(ne_1)$。取固定 $D$ 足够大使四窗任两点的 $\ell^1$ 距离不超过 $DR$，记 $v_R=\min(1,q(\lceil DR\rceil)/h_R)$。真正按 $12|34$ 的原二点权抽四枚有序格端、再按这两对抽双电流时，同时落入四盒并四端全接通的概率为
$$
 L_R^*=b_R^4\sum_{A_R} U(x_1,x_2,x_3,x_4),\qquad U=-\kappa_4/2.
$$
所有充分晚的实半径都有
$$
                 c\, d_R v_R^9\ \le L_R^*\le C d_R,\qquad
                 L_R^*\ge c\exp(-C d_R^{-1/3}).                     \tag{1}
$$
常数可依四盒，且全程采用实际连通概率。尤其，在任一具有非零非接触协方差部分的场子列，即使 $d_R\to0$，固定的四个分离盒也保留与原接通总质量同阶的量。此前的[形状记录](connected-endpoint-record.md)从一批记录上选择一组盒；这里盒的位置事先任定，可在每个实半径用同一二点读数估计其实际相对质量。

## 从轴谱到指定宏观距离的磁腿

写
$$
 H_R=\sum_z G(z)e^{-|z|^2/R^2},\qquad
 u_R=H_R^{-1}\sum_zG(z)(|z|/R)^2e^{-|z|^2/R^2}.
$$
$H_R\asymp\chi_R$，而 $u_R$ 一致有界。对所有晚 $R$ 有
$$
            v_R\ge c u_R e^{-C/\sqrt{u_R}},\qquad
            d_R\le C u_R^{3/2}.                                      \tag{2}
$$
为证，将真实轴二点写成 $q(n)=\int_{[0,1]} t^n\,\nu(dt)$，$q(0)=1$。这正是 Aizenman–Duminil-Copin 命题 5.3 在横向向量 $\delta_0$ 上的谱表示；在 $t=e^{-m}$ 上先取亚临界概率的紧弱极限，再用逐格临界左连续性。MMS 给 $q(|z|_1)\le G(z)\le q(|z|_\infty)$。[原格转移矩阵谱及空间单调性](https://arxiv.org/html/1912.07973v4#S5.SS3)

置 $\ell(t)=\min(R,(1-t)^{-1})$，$t=1$ 时为 $R$，$Z=\int\ell^3\,d\nu$。在 $\ell^\infty$ 壳 $n=|z|_\infty$ 上有 $O((1+n)^2)$ 个格点，$|z|_1\le3n$。上界用 $t^n e^{-n^2/R^2}$ 求和，得到 $H_R\le C Z$；二阶位移矩多出 $C n^2/R^2$，给 $H_R u_R\le C R^{-2}\int\ell^5d\nu$。两个上界均可分别作几何级数与高斯矩估计后取较小者。对下界，$\ell\ge2$ 时取 $n\le \ell/4$，则 $t^{3n}e^{-3n^2/R^2}\ge c$；$\ell<2$ 时保留原点。故 $H_R\ge c Z$，并有 $E_\pi(\ell/R)^2\ge c_0 u_R$，其中 $d\pi=\ell^3d\nu/Z$。因 $(\ell/R)^2\le1$，事件 $\ell\ge R\sqrt{c_0 u_R/2}$ 的 $\pi$ 概率至少 $c_0u_R/2$。

[白噪声端点四点界](../../critical-3d-ising-uniqueness-scale-path/work/white-endpoint.md)给 $d_R\le C(\sqrt{u_R}+1/R)^3$；[原单自旋下界](connected-endpoint-record.md)给 $d_R\gtrsim R^{-5/3}$。故 $R\sqrt{u_R}\to\infty$，得到 (2) 第二式。在上述事件内因 $1-t\le C/(R\sqrt{u_R})$，有 $t^{\lceil DR\rceil}\ge\exp[-C_D/\sqrt{u_R}]$。再用 $\nu(dt)=Z\ell^{-3}\pi(dt)\ge c h_R\,\pi(dt)$，即得第一式。这个估计把同尺度接近白噪声的程度换成任一固定宏观距离上真实磁腿的定量下盖。若场律沿某列趋于非白协方差，$u_R$ 沿该列有正下界，否则白端点估计会在子列产生白噪声极限。

## 把三个磁端送入另外三个盒

令 $F_i$ 为 $RD_i$ 内格点的均匀概率，$A=F_1$，$L=\sup_{\mathrm{supp} A}GA$。行和比较给 $L\le C h_R$，每个 $j=2,3,4$ 在第一盒上满足 $c h_R v_R\le GF_j\le C h_R$，下界来自 MMS。正窗有限平移覆盖及四槽 Hölder 给 $U(A^4)\asymp d_R h_R^2$，也有 $U(F_1,F_2,F_3,F_4)\le C d_R h_R^2$。格点数及 $b_R^2\asymp(R^3\chi_R)^{-1}$ 将后一张量换算成 $L_R^*$。

采用相邻稿[局部钟逐槽换端式 (3)–(7)](../../critical-3d-ising-lorentzian/work/one-clock-four-leg-relay.md)，这里需要追踪不均匀常数。将每个 $F_j$ 除以 $\inf_{\mathrm{supp} A}GF_j$，得各新入势在 $[1,K]$，$K\le C/v_R$。用该稿的 $b_J(s)$ 表已换入 $J$ 内的外槽、对 $A/L$ 清钟时间 $s$ 的未归一四点。换入第 $m$ 枚槽时，原式 (5) 对 $|J|=m-1$ 给
$$
 -b'_J(s)\le 4 b_J(0)+(K/L)\sum_{j\in J} b_{J\setminus j}(0).
$$
第 $m-1$ 步若有 $b_J(0)\ge c_{m-1}(1+K)^{-(m-1)} b_{J\setminus j}(0)/L$，则此导数至多 $C_m(1+K)^m b_J(0)$；$J$ 空时直接使用首项。故在 $0\le s\le c_m(1+K)^{-m}$ 有 $b_J(s)-sK b_J(0)\ge b_J(0)/2$。原 (6) 的单槽一访下盖积分后即给第 $m$ 步。对 $m=1,2,3$ 依次还原磁强，损失至多三个 $m_j/L\gtrsim v_R$ 因子，以及 $(1+K)^{-1-2-3}$。这证明 (1) 首式；(2) 给其次式。继承局部钟换端输入的研究证明地位。若 $P=\limsup\log\chi_R/\log R=3/2$，[四盒磁腿下界](separated-source-allocation.md)的同一平方壳估计给 $v_R\ge R^{-o(1)}$，故此时 $L_R^*/d_R\ge R^{-o(1)}$ 对所有晚实半径有效，无需反泡输入。

## 两个实半径的未条件化读数

取固定非负光滑紧源 $f$ 在四盒上至少为 $m>0$，缩小 $m$ 使 $m\le1$。运行[带鬼点磁源与配对的分配实验](separated-source-allocation.md)。在原两种标签的接受条件中都增加同一个事件，即去除鬼边后的并图须四端全部接通。记两种**未条件化**标签接受质量为 $a_R,b_R'$（撇号用于区别场规范）。四点换源逐个保留并图事件，所以
$$
 (a_R,b_R')=\tfrac{m^4}{25}L_R^*(1,Z_R(f)^{-1}),\qquad
 Z_R(f)=E e^{X_{1/R}(f)}.                                            \tag{3}
$$
对任意两晚实半径 $R,S$，令 $\epsilon=\max(|a_R-a_S|,|b_R'-b_S'|)\le1/4$，$Q_R(f)=\operatorname{Var}X_{1/R}(f)$。有
$$
 |\log Z_R(f)-\log Z_S(f)|
 \le \tfrac12 |Q_R(f)-Q_S(f)|
                     +\frac{C_f}{[\log(2/\epsilon)]^3}.              \tag{4}
$$
若两侧最大 $a$ 至少 $\sqrt\epsilon$，则质量的下盖及 $1\le Z\le C_f$ 给比值的对数误差 $C_f\sqrt\epsilon$（有界的较大 $\epsilon$ 可调常数）。否则两次 $a$ 都很小，(1) 给 $d_R,d_S\le C[\log(2/\epsilon)]^{-3}$。Lee–Yang 的正源乘积在固定强度下给 $0\le Q_R(f)/2-\log Z_R(f)\le-\kappa_4(X_{1/R}(f))/24\le C_f d_R$，末步只用正窗有限覆盖。合并即得 (4)；$\epsilon=0$ 时直接用 (3)。因此即使真实接通很稀，观察两枚不经过除法的标签质量，连同协方差也能作跨尺度压力比较。尤其任一固定非高斯子列，都以统一正的概率在预定四盒中实现真正接通。

也可去掉附加的全接通要求，记录原实验两种普通接受质量 $\widetilde a_R,\widetilde b_R$，以同样公式定义 $\tilde\epsilon$。此时在 (3) 的位置是两枚二点权之积，其归一质量至少 $c v_R^2$。若两尺度接受均很小，(2) 给 $u_R,u_S\le C[\log(2/\tilde\epsilon)]^{-2}$。同一白端点方差估计对紧测试给 $Q_R(f)=\|f\|_2^2/\|\psi\|_2^2+O_f(u_R+R^{-2})$；$R^{-2}$ 可由上述 $R\sqrt{u_R}\to\infty$ 吸收。正源压力相对该固定白噪声值的一半的误差亦为 $O_f(u_R)$。若质量不小，依旧直接比较标签比值。因此普通的两标签读数给
$$
       |\log Z_R(f)-\log Z_S(f)|
               \le C_f [\log(2/\tilde\epsilon)]^{-2}.                 \tag{5}
$$
(4)–(5) 的常数对任意两晚尺度统一。这些估计给绝对读数精度，不要求先假定任一接通率有正下界。真实模型中这些读数是否在任意两晚尺度相互趋近，仍待控制。


## 固定四端形状，允许在实验中改变大小和位置

预给四个有界的开立方 $V_i$，闭包间距均正，例如规则四面体四个顶点的任意小邻域。固定方向。现在接受 $x_i\in a+rV_i$ 同时对四槽成立的构形，允许共同平移 $a$ 及伸缩 $R^\kappa\le r\le c_1 R$，并要求端点全在预先选定的 $\psi=1,\ f\ge m$ 开盒内。常数 $c_1>0$ 取足够小，$\kappa<4/9$ 任意固定且正。记 $L_R^\triangle$ 为这一事件和真实四端接通的共同质量，$\widetilde L_R^\triangle$ 为同一形状上的普通配对质量。每个充分晚的实半径均有
$$
 c\,d_R^4\le L_R^\triangle\le C d_R,\qquad
 \widetilde L_R^\triangle\ge c\,u_R^2.                               \tag{6}
$$
因此即使只接受六个距离同阶、相似形状位于任意预定小邻域的四元组，原两尺度实验在有限绝对精度下仍可作幂次比较。接受事件本身只查四枚格端点和当前半径，不需先测 $d_R$ 或 $u_R$。

以下证明比较中尺度及其全部平移的贡献。置 $x_j=c_1 2^{-j},r_j=x_jR$，$j=0,1,\ldots$，选 $D_0$ 大于整个模板的 $\ell^1$ 直径，使 $D_0 c_1 R$ 也覆盖原参考窗的差集半径（提高 $D_0$ 即可）。写
$$
 v_j=x_j^3 q(\lceil D_0r_j\rceil)/h_R,\qquad
 w_j=x_j v_j^{2/3}.
$$
对 $r_j\ge1$ 有 $v_j\le C$，由 MMS 内球下盖及 $\chi_{D_0 r_j}\le C\chi_R$。对 $r_j<1$ 直接用 $v_j\le C$。有两个原格壳估计
$$
             d_R^{1/3}\le C\sum_j w_j+o(d_R^{1/3}),\qquad
                       u_R\le C\sum_j x_j^2v_j+o(u_R).               \tag{7}
$$
第一式用[白端点的四端生成树上盖 (3)–(5)](../../critical-3d-ising-uniqueness-scale-path/work/white-endpoint.md)，其右端取三次根以后是固定差集内 $R^{-3}\sum_z[G(z)/h_R]^{2/3}$。按 $D_0r_j$ 二幂壳及 $G(z)\le q(|z|_\infty)$ 求和，得到 $C\sum w_j$。格点原点及固定半径内各项至多 $C R^{-3}h_R^{-2/3}=o(d_R^{1/3})$，用了 $\chi_R\gtrsim R^{4/3}$ 和 $d_R\gtrsim R^{-5/3}$。第二式同样对 $H_Ru_R$ 在 $|z|_\infty\lesssim R$ 分壳；更远的尾用 $q(\lceil D_0 r_0\rceil)$ 的单调性及高斯衰减，固定倍率间的壳按相邻更小一层计。格心和有界壳的二阶项是 $O(1/(R^2\chi_R))=o(u_R)$，由 (2) 即可。两处取整可给每个壳改用下一固定层的 $q$，定常数吸收。

取 $c_0>0$ 小于模板各盒之间的最小 $\ell^\infty$ 距离。对于充分大的 $r_j$，在第一个模板盒上，其余任一均匀盒源的势上界为 $q(\lfloor c_0r_j\rfloor)$，下界至少 $q(\lceil D_0 r_j\rceil)$。称其比值不超过固定 $K_0$ 的壳可用。取固定 $k$ 使 $D_0 2^{-k}<c_0/2$。若某层不可用，则 $w_j\le 2^{3k} K_0^{-2/3} w_{j+k}$，因为 $w_j=x_j^3(q(\lceil D_0r_j\rceil)/h_R)^{2/3}$。选 $K_0$ 足够大使该系数小于 $1/2$。所有 $r_j=O(1)$ 的层合计是 (7) 首式中的同阶小量。因此可用层的 $w_j$ 之和至少 $c d_R^{1/3}$。此外 $w_j\le C x_j$，丢弃 $x_j<c_2 d_R^{1/3}$ 的全部层仍保留该下盖，$c_2$ 取足够小。留下的 $r_j\gtrsim R d_R^{1/3}\gtrsim R^{4/9}$，最终符合实验要求。

固定任一留下的壳，以 $F_i$ 表 $a+r_j V_i$ 中的格均匀概率。$L=\sup_{\mathrm{supp}F_1} GF_1\le C \chi_R/r_j^3$。此时三枚需替换的源的入势比均至多 $K_0$，每枚 $m_i/L\ge c v_j$。还具有 $U(F_1^4)\ge c d_R h_R^2$，常数与 $r_j/R$ 无关。事实上，用 $O((R/r_j)^3)$ 个平移的小立方覆盖原大窗，将原大窗的概率密度由小立方均匀概率的正组合逐点上盖，各系数之和有统一上界。可取整数平移的格子盒放在小模板盒内以避免边沿取整，再用共同平移及四槽 Hölder。由三次局部钟换端得到 $U(F_1,F_2,F_3,F_4)\ge c d_R h_R^2v_j^3$。将四个概率槽恢复为原窗格权，乘数与 $x_j^{12}/h_R^2$ 同阶。在允许的开盒内放置 $\gtrsim x_j^{-3}$ 枚同向模板，第一端的小盒取成互不相交。于是
$$
                      L_R^\triangle\ge c d_R x_j^9 v_j^3 .           \tag{8}
$$
这里累加的各组端点由第一槽划分，不会把同一条件样本重复计数。不同宽度只取最好的一层。

令 $M=\max_j x_j^9 v_j^3$，只在留下的可用层取最大值。则 $w_j\le\min(C x_j,M^{2/9}x_j^{-1})$。二幂和在 $x_j=M^{1/9}$ 处分开得到 $\sum w_j\le C M^{1/9}$。结合保留下来的下盖得 $M\ge c d_R^3$；(8) 证得 (6) 首式。对于普通配对，不需限制入势比，每层同样平移铺放给 $\widetilde L_R^\triangle\ge c x_j^9(q(\lceil D_0r_j\rceil)/h_R)^2=c x_j^3 v_j^2$。从 (7) 次式可去掉 $x_j<c_3\sqrt{u_R}$ 的层，因其总贡献至多 $C c_3^2 u_R$。留下的半径也至少 $c R d_R^{1/3}$。取 $M'=\max x_j^3v_j^2$ 于留下的层，$\sum x_j^2v_j\le \sqrt{M'}\sum x_j^{1/2}\le C\sqrt{M'}$，故 $M'\ge c u_R^2$。这给 (6) 次式。

对这个形状事件的两种原始标签质量，仍以 $\epsilon$ 或 $\tilde\epsilon$ 表二尺度最大绝对读数差，分别要求或不要求真实接通。沿 (4)–(5) 的同一分类，用 (6) 的幂下盖，分别在接受质量 $\epsilon^{4/5}$ 及 $\tilde\epsilon^{2/3}$ 处分开，得到
$$
 \begin{split}
 |\log Z_R(f)-\log Z_S(f)|&\le\tfrac12|Q_R(f)-Q_S(f)|+C_f\epsilon^{1/5}
                   &&\text{要求真实接通},\\
 |\log Z_R(f)-\log Z_S(f)|&\le C_f\tilde\epsilon^{1/3}
                   &&\text{只要求同一端点形状}.
 \end{split}                                                         \tag{9}
$$
(1)、(4)–(5) 保持预定的绝对宏观位置，(6)、(9) 将同一个指定相似形状放在不同位置和中尺度上。两者都允许在任意两个实半径上以未条件化的实际源响应进行比较。
