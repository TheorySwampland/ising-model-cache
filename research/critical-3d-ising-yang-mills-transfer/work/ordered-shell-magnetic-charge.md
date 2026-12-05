# 逐层删去普通电流簇的磁腿乘积与临界两点判据

三维单位最近邻、精确临界、零外场、无限体积自由态的磁两点记为 $g_x=G(0,x)$、$q(t)=g_{\lfloor t\rfloor e_1}$。记 $u_t=\sum_{Q_t}g_x$、$h_t=u_t/t^3$、$J_t=u_th_t$、$B_t=\sum_{Q_t}g_x^2$。取正的可测慢变函数 $\ell$，即每个固定 $a>0$ 都有 $\ell(at)/\ell(t)\to1$。在全部充分大的半径假设
$$
                 q(t)\asymp t^{-3/2}\ell(t).                         \tag{1}
$$
两侧常数固定，容许格上的实际振幅在常数倍内振荡。则对每个固定非负光滑宽窗 $\varphi$，在整个大半径极限中有
$$
       d_R(\varphi)=\frac{-\kappa_4(M_R(\varphi))}
                            {\operatorname{Var}(M_R(\varphi))^2}
                   \ \longrightarrow\ 0 .                            \tag{2}
$$
因此这条两点分支的每个场极限均高斯。还可定量到
$$
 \ell(t)=(\log t)^\alpha\exp[b(\log t)^\gamma],\quad
 b>0,\quad \alpha\in\mathbb R,\quad 0<\gamma<1
 \quad\Longrightarrow\quad
 d_R(\varphi)\asymp J_R/B_R\asymp(\log R)^{\gamma-1}.                \tag{3}
$$
原四点下盖及从宽窗到分布场的传递见[反泡图与真实场极限](bubble-four-point-bound.md)。以下推导 (2) 和 (3) 的上侧。用到的余图全由同一批原临界双无源分量经独立站钟删去。

## 相隔多层的实际远磁腿

慢变函数的一致收敛及 Potter 界给 $u_t\asymp t^{3/2}\ell(t)$、$h_t\asymp q(t)$、$J_t\asymp\ell(t)^2$，且任意 $\epsilon>0$、$v\ge t$ 充分大时，$\ell(v)/\ell(t)$ 和其倒数均至多 $C_\epsilon(v/t)^\epsilon$。对任一二幂端距 $t$ 可选整数 $n=n_t\to\infty$，使 $n=o(\log t)$ 并满足两项要求。

* 在 $[\sqrt t,2t]$ 内，任一 $O(n)$ 个连续二幂等级上的 $J$ 只变固定倍。这里及下文 $O(n)$ 的常数均为预定常数。
* $n[1+\log(2+J_t)/\log n]=o(\log t)$。

一般 (1) 下，取 $\epsilon_t=\sup_{r\ge\sqrt t/2,\,1\le b'\le2}|\log[\ell(b'r)/\ell(r)]|\to0$。可取 $n$ 不超过 $\epsilon_t^{-1/2}$、$\sqrt{\log t}$、$\sqrt{\log t/\log(2+J_t)}$ 三者的整数部。若 $\epsilon_t=0$，略去该约束。三者均趋无穷。在 (3) 则直接取 $n=\lfloor(\log t)^{1-\gamma}\rfloor$；在所用的范围，$(\log r)^\gamma$ 的导数给第一项要求，第二项有 $O(\log t/\log n+n)$ 上盖。

取一个远端平台 $f=f_t\ge0$，支撑在 $|y|\asymp t$，总量可比一，$f\le C t^{-3}$，一阶格差分至多 $C t^{-4}$。有限枚这类平台的中心区域可盖住整个固定倍径环。置 $g_f=G(0,f)\asymp q(t)$，按 $f(y)g_y/g_f$ 取真实端 $y$，再抽 $0y+\varnothing$ 的完整根 $K$，其期望记 $E_f$。在远端与原点之间，从外到内选实块 $1,\ldots,m$。每块有 $n$ 个连续二幂等级，所用的每对相邻块及远端与最外块之间留至少 $4n$ 个空等级。所有块半径均在 $[\sqrt t,t]$。取非零、非负的固定光滑环带 $\phi$，定义
$$
 W_i(w)=\sum_{a\in I_i}q(2^a)\phi(w/2^a),\quad X_i=\sum_{w\in K}W_i(w),
 \quad J_i=J_{2^{\min I_i}},\quad \mu_i=\sum_w W_i(w)g_w\asymp nJ_i .
$$
取 $v_i=A\log n/(nJ_i)$，$A$ 为稍后所需的大固定数，$F_i=\exp[-\sum_{a\le i}v_a X_a]$、$p_i=E_f F_i$，令 $p_0=1$。$D_i$ 为普通双无源图中在前 $i$ 个块按相应剂量播钟、删去所有响钟分量后的余图，删站上的 $G_{D_i}$ 取零。带钟换源给 $E G_{D_i}(0,f)=g_f p_i$。若 $b_i$ 是第 $i$ 块的最小支撑半径，$|z|\le 2^{-n} b_i$，则一致有
$$
 p_i\ge n^{-C}p_{i-1},\qquad
 L_i(z):=E G_{D_i}(z,f)=g_fp_i[1+O(n^{-2})].                       \tag{4}
$$
常数与选择多少个块无关。无块时第二式在 $|z|\le t\,2^{-n}$ 直接平移 $f$ 得到。

以块数归纳。给定外钟，一访恒等式将 $E_f[F_{i-1}X_i]$ 写成 $g_f^{-1}\sum_w W_i(w)E[G_{D_{i-1}}(0,w)G_{D_{i-1}}(w,f)]$。第一腿由 $g_w$ 上盖，第二腿的平均在整个第 $i$ 块由前一步 (4) 给出。于是 $E_f[F_{i-1}X_i]/p_{i-1}\le C nJ_i$，Jensen 给第一式。

为证第二式，将起点移回零。被平移的是远窗及所有外钟。平移 $f$ 的绝对误差除以 $g_f$ 至多 $C|z|/t$，因可舍去全部避钟因子，再在稍扩的远环对真实端权求和。由第一式，除回 $p_i$ 至多再乘 $n^{Ci}$；$|z|/t\le C2^{-ni}$。对各钟乘积作望远镜差，在第 $j$ 项中其外侧所有因子保持原值，内侧移位因子均至多一。写 $k=i-j+1$。留住 $F_{j-1}$，该项绝对值至多
$$
 v_j E_f\!\left[F_{j-1}\sum_{w\in K}|W_j(w+z)-W_j(w)|\right].
$$
第 $j$ 块稍扩环上的真实一访仍由前归纳步上盖为 $C p_{j-1}g_w$。每个 $2^a$ 环的测试差至多 $C q(2^a)|z|/2^a$，其支撑也在该扩环。故除以 $p_i$ 后此项至多 $C\log n\,n^{Ck}2^{-nk}$。对 $k\ge1$ 求和得 $o(n^{-2})$，覆盖 $i$ 任意大的情形。归纳只用严格较外的前缀，不需要对所有外钟的联合稀有率预付一次费用。[普通双无源的真实源插入及一访](short-root-mass-transport.md#退去两枚宏观端标)

## 同一余图上恢复短磁腿

对正在测试的内块的任一站 $z$，令 $D$ 为已加的较外前缀 $1,\ldots,m$ 的最终余图。则
$$
 E[G_D(0,z)G_D(z,f)]\ \ge\ (1-Cn^{-2})g_z\,E G_D(z,f).             \tag{5}
$$
从最外块起按实际 Poisson 时间逐一揭掉响钟分量，写 $U=G_D(0,z)$、$V=G_D(z,f)$。一次删簇令两者分别减少 $A_1,A_2\ge0$。乘积亏损 $(g_z-U)V$ 的增量为 $V A_1-(g_z-U)A_2-A_1 A_2\le V A_1$。给定当前全部揭簇记录，余下两色仍是该余图的普通双真空。在 $w$ 揭一簇时的一访漂移准确等于 $E[A_1\mid D,w]=G_D(0,w)G_D(w,z)$。过去已经删除的站在本式两边均给零。

故加第 $j$ 块所造成的期望乘积亏损增量，至多是 $v_j L_{j-1}(z)\sum_w W_j(w)g_wG(w,z)$，因为 $V$ 随删站单调。写 $k=m-j+1$。按 (4)，$L_{j-1}(z)/L_m(z)\le C n^{Ck}$；且在该块 $|w|\ge c2^{nk}|z|$。由 (1) 及 Potter 界，$G(w,z)/g_z\le C2^{-nk}$，常数及指数可留固定余量。所有块的增量相加再除以 $g_z L_m(z)$，至多 $C\log n\sum_{k\ge1} n^{Ck}2^{-nk}\le Cn^{-2}$。初值为零，即得 (5)。这项乘积估计容许外钟总存活率远小于任一单块误差。

用同一余图的两次有序真访问。若 $W_i$ 属于当前内块，纯核有
$$
 \sum_{z,w}W_i(z)W_i(w)G(z,w)(g_z+g_w)\le\mu_i^2+C nJ_i^2 .
$$
对相邻固定倍以内的各壳对，短腿的行和给每对 $O(J_i^2)$。对相隔 $l$ 个等级的两壳，主序相较于乘积的误差为 $O(2^{-l}+t^{-c})$，反序至多 $C2^{-l}$。确实，全角格磁核与同谱的径向 Yukawa 混合有相对幂误差；(1) 给后者有界的固定倍径比，由正 Laplace 对数凸性得 $|(\log K_*)'(r)|\le C/r$。最小所用半径为 $\sqrt t$。对所有壳对求和即得上式。[两种有序真访问及相对位移](magnetic-shell-equilibrium-charge.md#一条普通源的两次实际访问) · [全角格参照](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md)

在两次访问的每个次序里，两条短腿均由原核上盖，余下远腿用 (4)。在一访下盖中用 (4)–(5)。两边的远腿有同一因子 $p_{i-1}$，中心化给 $E_f[F_{i-1}(X_i-\mu_i)^2]\le C nJ_i^2 p_{i-1}$。以 $\mu_i/2$ 分割并固定足够大的 $A$，得 $p_i\le(C/n)p_{i-1}$。因此前 $k$ 块的联合负指数矩至多 $(C/n)^k$。

对同端双源 $0y,0y$，避钟量为 $E[(G_D(0,y)/g_y)^2]$；因 $0\le G_D(0,y)/g_y\le1$，它由单源的避钟量上盖。把各块移到以 $y$ 为中心，平移并交换两个真实端，用上述有限枚平滑平台盖住固定倍径环 $\mathcal A_t$。取充分小的 $a_0>0$，在各块均有 $X_i<a_0 nJ_i$ 时以负指数作 Markov，得
$$
 \sum_{y\in\mathcal A_t}g_y^2 P^{0y,0y}
    \{\text{以 }y\text{ 为心的前 }k\text{ 块均低}\}
                  \le C J_t\,n^{-k/2}.                               \tag{6}
$$
因固定倍环上 $g_y\asymp q(t)$，从平台取回 $g_y^2$ 权仅需乘 $C t^3 q(t)^2$。这里需要的是一整个指定端距壳的正和。

## 将平衡荷交给同一根上的实际站

记 $C$ 为普通双无源图的原点分量，$N=|C\cap Q_{2R}|$。令 $C_*$ 为上引原谱的格 Markov 核，$\operatorname{cap}_*$ 为其容量。沿用保留一次实访的[原窗局部删根投影 (2)–(3)](localized-magnetic-root-projection.md#删方差时保留测试磁窗内的一次实访)，对某个固定 $b_0$、$K_j=C\cap Q_{b_0 2^jR}$ 有
$$
 d_R^\square\le C\sum_{j\ge0}a_j E_{00}[N\operatorname{cap}_*(K_j)]/u_R,
                 \qquad a_j\le C_\epsilon 2^{(-3/4+\epsilon)j}.       \tag{7}
$$
在 (1) 下应用该投影的条件如下。全格磁核的 Fourier 下盖 $G\succeq c C_*$ 来自全角比较及 $F(v)\asymp u_{1/\sqrt v}$，后者由径向正核及 (1) 得到。$F(k^2)\gg|k|^{-1}$ 在原比较的误差以上，高频用原格磁核的严格正下盖。$C_*(0,x)\asymp g_x$，且 $\sup_{|x|\ge A r}g_x$ 小于 $\inf_{|x|\le Cr}g_x$ 的一半，只需固定足够大的 $A/C$。原投影的外层系数是 $(h_{2^jR}/h_R)\sqrt{1+u_{2^jR}/u_R}$，Potter 界给 (7) 中的几何可和权。由各层能量平方根的三角不等式再用一次加权 Cauchy，常数与 $R,j$ 无关。

用 $t$ 表示受荷格站到原点的二幂距离。对 $y$ 在 $\mathcal A'_t=\{c_1t\le|y|\le C_1t\}$，需要的原窗内条件二矩有一笔空间衰减，取某个固定 $0<\eta<1/2$ 即有
$$
 \big(E_{00}[N^2\mid y\in C]\big)^{1/2}
      \le C u_R\,\omega(t/R),\qquad \omega(s)=\min(1,s^\eta).         \tag{8}
$$
条件同簇率的分母为 $g_y^2$。[普通真空根的四标单圈上盖](../../critical-3d-ising-lorentzian/work/vacuum-multiple-disk.md#用一条圈控制同一分量的多点访问)给三种经过 $0,y,z,w$ 的环，$z,w\in Q_{2R}$。若 $t\lesssim R$ 且 $0,y$ 在环中相邻，三腿截断卷积至多 $C\|G\mathbf1_{Q_{C'R}}\|_{3/2}^3\le C h_R u_R^2$。除以 $g_y$ 再开方，所得有 $(t/R)^{3/4-\epsilon}$ 的份额。若两者不相邻，只需估 $\sum_{z\in Q_{2R}}g_zG(z,y)$。在 $|z|\le C't$，距 $0,y$ 中较远一端的腿至多 $Cq(t)$，另一腿的行和至多 $C u_t$。在更外的每张 $v$ 壳上，两腿乘积和至多 $C J_v$。总和除以 $g_yu_R$，至多
$$
 C\,\frac{u_t}{u_R}(1+\log_+(R/t))\max_{t\le v\le C'R}\frac{J_v}{J_t}
          \le C_\epsilon (t/R)^{3/2-4\epsilon}
$$
于 $t\le R$，由 Potter 界可让 $\epsilon>0$ 足够小。$t$ 在 $R$ 的固定倍内常数可吸收；$t\gg R$ 时接到 $y$ 的每一腿均至多 $C g_y$，其余腿作行和即可。格站重合项同样有单圈上盖。这证明 (8)，可在每张远环对稀有报告先作条件 Cauchy–Schwarz，再按 $g_y^2$ 作一次 Cauchy–Schwarz。

在每个 $\sqrt R\le t\le C b_0 2^jR$ 的二幂距离，单独设上述以受荷站为心的块列，$n=n_t$。把相邻的固定 $p=8$ 个实块并为一层，层数取
$$
 H=\left\lceil D\left(1+\frac{\log(2+J_t)}{\log n}\right)\right\rceil .
$$
最外块距 $t$ 也留 $4n+O(1)$ 等级的空隙。取固定大 $D$，因 $p nH=o(\log t)$，所有块位于 $[\sqrt t,t]$ 内。相邻层间的 $J$ 比在固定上下界之间，故第 $i$ 层各块的 $J$ 均 $\ge c e^{-Ci}J_t$。对受荷站 $y\in K_j\cap\mathcal A_t$，测试它周围真实整根 $C$ 在各块内的势。取两种环带，宽测试在稍窄 $\phi$ 的支撑上及其固定小扩环有正平台，计算 (6) 时用窄测试。两种一访均值 $\asymp nJ_i$；各层的宽测试逐点受 $C C_*(y,\cdot)$ 上盖。当某个较内块的实际站 $w$ 向外层回看，以 $w$ 为心的窄支撑都落在以 $y$ 为心的对应宽平台，因 $|y-w|$ 小于前层最小半径的 $O(2^{-n})$ 倍。于是对 $y$ 低的所有前层宽测试，对 $w$ 也给 (6) 所用的全部前层窄测试低；固定小阈值可预留这个常数。各站距原点仍在同一扩环 $\mathcal A'_t$，故 (6) 适用这一套由 $t$ 确定的共同测试。

对有限集 $K_j$ 的平衡荷 $e$ 有 $C_*e(w)\le1$ 于整格，$e(y)\le1/C_*(0,0)$。若 $y$ 首次在第 $i$ 层有一个宽块超过小阈值，取该块真实站对 $y$ 的势除以 $c n e^{-Ci}J_t$，这个比至少一。将 $e(y)$ 乘该比交换正和。对每个收款的 $w\in C\cap\mathcal A'_t$，全部此类 $y$ 至多合计 $C(C_*e)(w)\le C$ 的加权势。站 $w$ 可以在 $K_j$ 外。故这一层的荷至多为 $C e^{Ci}/(nJ_t)$ 乘该环内前 $p(i-1)$ 个窄块都低的真实站数。相同一层内为每个 $y$ 选一达标块，势的上盖无需另计其地址。若所有 $H$ 层都低，用 $e(y)$ 的逐站上界及同心窄测试。

现在乘 $N$ 并取同一根的期望。按 (6)、(8) 以及 $P_{00}(y\in C)=g_y^2$，扩环内前 $k$ 个窄块都低的真实站，带 $N$ 求和至多 $C u_R\omega(t/R)J_t n^{-k/4}$，$k=0$ 亦可。因而首次达标各层的总费用至多
$$
 C\,\frac{u_R\omega(t/R)}{n}\sum_{i=1}^H e^{Ci} n^{-p(i-1)/4}
                  \le C'\frac{u_R\omega(t/R)}{n}.
$$
未达标的剩余费用为 $C u_R\omega(t/R)J_t n^{-pH/4}$，取上述固定大 $D$，它也至多 $C u_R\omega(t/R)/n$。所有 $\mathcal A_t$ 都按各自 $n_t$ 计价。$|y|<\sqrt R$ 直接用逐站荷界，原三访给 $E[N|C\cap Q_{\sqrt R}|]\le C u_{\sqrt R} B_{CR}$。因 $B_{CR}=R^{o(1)}$，这项除以 $u_R$ 为 $O(R^{-1/2})$。其余环在 $t\le R$ 时 $\omega(t/R)$ 的和有界，在 $R<t\le C b_0 2^jR$ 时只有 $O(1+j)$ 项。代回 (7) 得
$$
        d_R^\square\le C R^{-1/2}+
                  \frac{C}{\inf_{t\ge\sqrt R} n_t}.                  \tag{9}
$$
(6) 的测试及 (8) 的窗内占站都取自一枚原根，故这里没有将最优荷可能挑中的少数报告丢掉。各换源、逐簇和有限点容量可先在自由有限图作，再固定 $R$、全部有限环和测试取自由耗尽；整根的有限窗访问也由逐对联系或六面逃逸控制。非负求和及 (7) 的可和权容许去掉远部截断。未归一负四点逐项非负，光滑宽窗由固定倍的大盒上盖，方差规范在 (1) 下可比，(9) 因此给 (2)。

在 (3) 的全尾上，$B_R\asymp\int^{\log R} v^{2\alpha}e^{2b v^\gamma}\,dv\asymp(\log R)^{1-\gamma}J_R$。取上面给出的 $n_t=\lfloor(\log t)^{1-\gamma}\rfloor$，(9) 和原四点反泡下盖给 (3)。

## 两点分支与剩余原格问题

更一般地，若已知 $q(t)\asymp t^{-p}\ell(t)$，取正慢变 $\ell$，则可能的两点幂有完整的条件分界。$p<3/2$ 时 $J_R/B_R$ 有正常数下界，原场有非高斯子列。$p>3/2$ 违反临界反射预算 $q(t)t\sum_{r\le t}(1+r)q(r)\ge c$。$p=3/2$ 时 (2) 迫使各场极限高斯。本页没有给实际三维两点的幂次或慢变包络；只有 $q(t)=t^{-3/2+o(1)}$ 时，局部稳定的 $n_t$ 未必存在。在这样的振荡历史中，原反泡下盖和近邻热量提供的独立启动仍需保留。
