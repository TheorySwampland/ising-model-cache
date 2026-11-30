# 用易感率增量选择余图中的真实磁标点

在精确临界三维最近邻 Ising 无限自由态，从轴向磁核的一个严格平方和纪录选择外尺度 $R=2^N$；纪录的固定移位覆盖下面所有几何窗。原长磁腿 $bd$ 长为 $\asymp R$，根 $b$ 距固定中心 $u$ 至多 $2^{a-3}$。给定壳号区间 $[a,b_1]$，设 $s_i=2^i$、$A_i=\{z:s_i\le |z-u|_\infty<2s_i\}$、$s_+=2s_{b_1}\ll R$。下述估计允许选取区间内的任意非空壳集 $I$。写
$$
        M_i=\sum_{|y|_\infty<s_i}G(y),\quad
        D_i=\frac{M_{i+1}-M_i}{M_i},\quad L=\sum_{i\in I}D_i ,
        \qquad w(z)=\frac1{L M_i}\quad(z\in A_i,\ i\in I).
$$
区外取 $w=0$。令 $\omega(z)=w(z)G(u,z)$，则 $\sum_z\omega(z)=1$。只关注 $L\ge1$，否则以下加性误差本已为常数。独立选两份 $\omega$ 点，$z_{\min}$ 与 $z_{\max}$ 分别取壳号小和大的那一份，同号时按固定次序。对**每一同样的真实删点图** $H'$，置 $\Gamma_{xy}=G_{H'}(x,y)/G(x,y)$、$\Delta=1-\Gamma$，有
$$
     \Delta_{bd}\le E\Delta_{z_{\min}d}
                          +2 E\Delta_{bz}+C(L^{-1}+s_+/R).         \tag{1}
$$
系数一的远端读数只计一次。这里 $C$ 与每个中间尺度的 $M_i/(s_i^3q(s_i))$ 无关，故容许个别壳内的一访率很低。大外尺度只要所有远端长腿有统一相对梯度与上下比较，$|b-u|\le s_a/8$；本单元的平方和纪录给出这些性质。[严格外纪录的几何预算](near-root-record-shell.md) · [余图中不带权的多壳标记](fused-hole-propagation.md)

## 带号位移只按整层质量收费

在 $H'$ 的 $bd+0$ 源分量 $K$ 上读 $Z=\sum_z w(z){\bf1}_{z\in K}$。一次访问给
$$
 \left|\Gamma_{bd} E_{H'}Z-
             E_\omega[\Gamma_{bz}\Gamma_{zd}]\right|
                            \le C(L^{-1}+s_+/R).
$$
由于 $G(z,d)/G(b,d)=1+O(s_+/R)$，仅需比较 $G(b,z)$ 和 $G(u,z)$。原点到 $s_i$ 处的加性梯度给
$$
       \sum_{z\in A_i} w(z)|G(b,z)-G(u,z)|
          \le \frac{C}{L}\frac{|b-u|}{s_i} ,
          \qquad  s_i^3 q(\lfloor c s_i\rfloor)\le C_c M_i.        \tag{2}
$$
后式由 MMS 在半径 $c s_i$ 的稍小立方体下盖。各壳相加即得。记 $W_i=D_i/L$、$V_i=\sum_{A_i}w(z)G(b,z)$，则 $|V_i-W_i|\le C |b-u|/(L s_i)$，特别 $\sum V_i\le C$。

对二次访问用原两种次序的三段链上盖，得到
$$
             \Gamma_{bd}E_{H'}Z^2
                       \le E_{\omega\otimes\omega}\Gamma_{z_{\max}d}
                                      +C(L^{-1}+s_+/R).             \tag{3}
$$
逐项说明。若 $i<i'-1$、$z\in A_i,z'\in A_{i'}$，顺序先访问 $z$ 的项保留最外一腿 $\Gamma_{z'd}$，其余放回全图后，对每个固定 $z$ 有
$$
    \sum_{A_{i'}} w(z')\,|G(z,z')-G(u,z')|
                          \le C(s_i/s_{i'})/L .
$$
据此替换大壳磁腿，对 $i'$ 求和只花 $C/L$，再按 $V_i$ 求和。最先的 $G(b,z)$ 换为 $G(u,z)$ 用 (2)，每份误差只乘其余各壳总概率至多一。远端比另付 $Cs_+/R$。逆序项则由
$$
       C V_{i'}\,\frac{s_i^3 q(\lfloor c s_{i'}\rfloor)}{L M_i}
                         \le \frac{C V_{i'}}{L}\,\frac{s_i}{s_{i'}}
$$
上盖，末步用滑动红外 $M_{i'}/M_i\le C(s_{i'}/s_i)^2$。同壳及相邻壳，对最先一腿按 $V_i$ 积分；中腿的实际行和至多 $C M_{i'}$，乘 $w$ 后只付 $C/L$。重复点可用同一两访上盖。两次独立取样的两种标签次序都在此计算中，顺行主项的总和至多是 (3) 的概率平均。最后以 $\Gamma_{bd}\ge2\Gamma_{bd}E Z-\Gamma_{bd}E Z^2$ 合并；当分母磁腿为零，一次访问未归一式右侧为零，可直接作同一推导。$2E\Delta_{zd}-E\Delta_{z_{\max}d}=E\Delta_{z_{\min}d}$ 给 (1)。[滑动红外与原格梯度，定理 5.6 和第 5.5 节](https://arxiv.org/html/1912.07973v4#S5.SS3)

## 选择还能读取宽磁源的壳

原滑动红外给 $1\le M_{i+1}/M_i\le C$，所以 $\sum_{i=a}^{b_1}D_i\asymp\log(M_{b_1+1}/M_a)$。为使后续真实占据换端费用至多为 $N$ 的固定幂，可在这段中只保留
$$
                 I=\{i:a\le i\le b_1,\ D_{i+d_0}\ge N^{-3}\}
$$
的壳，$d_0$ 是大于全部几何余量的固定整数。MMS 给 $D_i\ge c D_{i+d_0}$：外移壳所有点的磁腿至多 $q(s_{i+d_0})$，而小壳每个点的磁腿至少 $q(6s_i)\ge q(s_{i+d_0})$，两枚 $M$ 比值及固定体积比可在常数上支付。故
$$
   L\ge c\log(M_{b_1+1}/M_a)-C,\qquad
   cq(C_1s_i)\ge c' N^{-3} M_i/s_i^3\quad(i\in I),               \tag{4}
$$
其中 $C_1$ 先固定，$\sum D_{i+d_0}$ 与目标区间和只差固定多个有界首尾项；放弃 $D_{i+d_0}<N^{-3}$ 的总费用为 $O(N^{-2})$。第二式由 $D_{i+d_0}M_{i+d_0}\le C s_{i+d_0}^3 q(s_{i+d_0})$。给定入选壳号，$\omega$ 点的格密度 $G(u,z)/(D_iM_i)$ 因而至多 $CN^3/s_i^3$，任一该尺度下的固定比例长腿在 $[cN^{-3} M_i/s_i^3,C M_i/s_i^3]$。这些较松的常数只用在指数小的尾项或四盘的小量上，(1) 的加性误差始终是 $C/L$。

## 全尺度固定幂上盖会强迫长的易感率平台

若对每一个固定 $\eta>0$ 都有
$$
                  \chi_{\lfloor T^{1+\eta}\rfloor}/\chi_T
                           \longrightarrow\infty,\quad T\to\infty,
                                                                    \tag{5}
$$
则原四个预定分离磁盘的迟滞积分不可能在全部大尺度满足 $\mathcal D_R\le C R^{-\delta}$，即使轴向幂指数没有极限。这里只要求比例幂区间内的易感率增长无界，局部磁腿的巨幅比值和许多不规则壳均被允许。

为证，在这样的反设下使用[无指数的强近根结论 (6)–(8)](near-root-record-shell.md#全尺度幂次小的假设自身供应近根壳)。得到无界好外 $R=2^N$ 和 $j_0=\lfloor\kappa_\delta N\rfloor$，使原近根接通率趋一。原 $p_*=1$ 或 $3/2$ 的端点由已有无条件次幂子列即可。固定 $\epsilon>0$ 足够小，取 $w=\lfloor\epsilon N\rfloor$。对 $j_0\le j\le N-6w$ 使用[同一余图外磁腿递推 (5)–(9)](fused-hole-propagation.md#从远端按壳移回近根)，每个原来均匀的区间用 (1) 的 $\omega$ 代替，按 (4) 选壳。由于所有窗口宽为 $w$，且指数与 $N$ 之比在同一正紧区间中，(5) 使这些窗口的 $L$ 最小值也趋无穷。具体若最小值不发散，取其左端 $j_N$，其整个窗口含从 $2^{j_N}$ 至 $(2^{j_N})^{1+\epsilon/2}$ 的子区间，便违反 (5)。

原先三近一远的压强输入仍可在这些弱比较壳支付。记 $\bar q_i=M_i/s_i^3$。在 $j+w\le i<j+2w$ 与 $j+3w\le l<j+4w$，$s_i/s_l\le2^{-w}$。$(bz;xv)$ 的交叉配对上盖用 $G(b,z)\ge cN^{-3}\bar q_i$、$G(x,b)\le C\bar q_l$，及远 $v$ 两腿比的一致界。由滑动红外 $\bar q_l/\bar q_i\le C s_i/s_l$，故为 $O(N^3 2^{-w})$。对于 $(bz;ux)$，先独立平移整组到宽 $\asymp 2^l$ 的立方体，(4) 的条件格密度给其相对于四份独立宽体先验的费用至多 $C N^9 2^{Cw}$。这里直接读未加权的原接通概率 $p$。已选壳的新端点条件律始终为 $G(u,z)/(D_iM_i)$，两次独立抽壳后挑较小者只改变壳号概率；最初 $j_0$ 也可直接用均匀壳。故递推对壳号作概率平均的系数仍然正、总和为一。最后距 $N$ 不过 $6w$ 时以同一平移密度上盖直达宽体源；一枚确定性宏观远窗和其余平滑窗也有相同体积分预算。

在尺度 $T=2^l$ 原磁盘的未归一两条长腿各在 $[cN^{-3}\bar q_l,C\bar q_l]$，而固定三维体参考的方差为 $\asymp T^6\bar q_l$，后式只需 $\chi$ 的常倍上下比较和普通正窗。故方差归一 $\mathcal D_T\le CT^{-\delta}$ 亦使目标盘的二点加权接通率 $\le C N^6T^{-\delta}$，将其改为不加权端点平均至多再付固定多项式。将目标整组搬至宽体源外，以该宽体逐端替换。一步真实占据换端中，只需 $\sup_b\sum_z\pi_T(z)G(b,z)\le C\bar q_l$ 及固定远腿的 $N^{-3}\bar q_l$ 下界，故原 $U$ 的二矩至多 $C N^{C_2}$。每次 Cauchy–Schwarz 开平方，四次后未加权宽体先验的 $E p$ 至多 $C N^{C_3}T^{-\delta/16}$。此步骤容许宽体四点相碰，省去了带两条磁腿的宽 Binder 归一及其平方行和。[逐端点的真实占据更换](fused-hole-propagation.md#将宽体源换成四枚预定分离磁盘)

选 $\epsilon$ 小到 $C\epsilon<\delta\kappa_\delta/32$。每步上的小率乘 $2^{Cw}$ 与任意上述 $N$ 的固定幂仍趋零，新的加性费用由 $o(1)+C/L$ 支付。递推链至多 $1+N/w$ 步，为先固定的常数。如此近根接通率应趋零，与近根下界矛盾。这证明 (5) 的推论。等价地，若原四盘确有全部尺度的同一个固定幂上盖，则必有 $\eta>0$ 和无界 $T$ 使 $\chi_{\lfloor T^{1+\eta}\rfloor}\le C_\delta\chi_T$。在该区间的内部可选越来越长的双向 dyadic 子窗口，其各固定倍率易感率比都趋一；由原切向的正径向谱，该序列的二点归一极限为纯接触白噪声。这个必要条件没有排除这种临界易感率平台本身。[原尺度轨道及增量趋一的白噪声协方差](gaussian-scale-orbit.md)

## 四盘幂次与磁二点幂指数的振幅

对每个固定 $0<\delta<1/10$，全尺度 $\mathcal D_{2^j}\le C2^{-\delta j}$ 还蕴涵下列更窄的必要条件。存在仅由固定几何及维数确定的 $c_0>0$，以及 $\lambda_\delta>0$、$K_\delta<\infty$，使每个充分大的 $X$ 都含有
$$
     X^{\lambda_\delta}\le s\le s^{1+c_0\delta}\le X,\qquad
          \chi_{\lfloor s^{1+c_0\delta}\rfloor}\le K_\delta\chi_s .
                                                                   \tag{6}
$$
这给真正的原磁幂指数振幅一个定量下界。记 $e_q(r)=-\log q(r)/\log r$、$e_\chi(r)=\log\chi_r/\log r$，并置 $\operatorname{osc}_\infty f=\limsup_{r\to\infty}f(r)-\liminf_{r\to\infty}f(r)$。有
$$
        \operatorname{osc}_\infty e_q\ \ge\
          \operatorname{osc}_\infty e_\chi\ \ge c_1\delta,
                                                                   \tag{7}
$$
其中 $c_1>0$ 同样不依赖 $\delta$。在 (6) 的每个这样的大窗中，$e_\chi$ 都有至少 $c_1\delta$ 的落差。端点取整数半径，均可把取整误差合入 $o(1)$。

具体地，先令 $n=\lfloor\log_2 X\rfloor$。由[近根纪录的 (7)](near-root-record-shell.md#全尺度幂次小的假设自身供应近根壳) 可取 $c_\delta n\le N\le n$ 的好外记录，使 $R=2^N$ 上 $P_{j_0}\ge3/4$，其中 $j_0=\lfloor\kappa_\delta N\rfloor$。对每个当前 $j$ 改用 $w_j=\lfloor d\delta j\rfloor$，常数 $d>0$ 依几何而足够小。当 $j+7w_j<N$ 时，两次标壳的带分别为 $[j+w_j,j+2w_j)$、$[j+3w_j,j+4w_j)$。新末端指数 $l\ge j$，故 $N^C 2^{C w_j}\mathcal D_{2^l}^{1/16}\le N^C 2^{-\delta j/32}$；选 $Cd<1/32$ 即可。若 $j+7w_j\ge N$，已可直接比较宽体，密度费用至多 $C N^C2^{21w_j}\mathcal D_R^{1/16}$，再减小绝对常数 $d$ 即趋零。对固定 $\delta$，所有这些余项及 $N^C2^{-w_j}$ 一致趋零。每一步将指数乘以至少 $1+d\delta/2$，故最多走
$$
            J_\delta=2+\left\lceil
             \frac{\log(2/\kappa_\delta)}{\log(1+d\delta/2)}
                         \right\rceil
$$
步。若全部所需带的易感率对数增量都大于足够大的常数 $H_\delta$，由 (4) 每步的加性误差至多 $C/H_\delta+o(1)$。取 $H_\delta>8CJ_\delta$ 便与 $P_{j_0}\ge3/4$ 冲突。因此某个标记带 $[k,k+w_j)$ 的对数增量有界，且 $j\le k\le j+3w_j$。置 $s=2^k$，固定 $c_0<d/4$ 即有 $s^{1+c_0\delta}\le2^{k+w_j}\le R$，也有 $s\ge X^{\lambda_\delta}$。这证明 (6)。上述费用中的 $Cw_j$ 只计三枚格点密度的体积比，宽体换端的幂 $1/16$ 固定；其它记录常数可依 $\delta$ 而不影响 $d$。

临界三维原格的 $q(r)\ge c r^{-2}$ 与 MMS 给 $\chi_s\ge c s$。在 (6) 中取 $t=\lfloor s^{1+c_0\delta}\rfloor$，则 $e_\chi(t)\le e_\chi(s)/(1+c_0\delta)+o(1)$，所以差至少 $c_1\delta$。另设 $p_-=\liminf e_q,\ p_+=\limsup e_q$。MMS 的内盒下盖及对所有壳的 dyadic 上和给 $3-p_+\le\liminf e_\chi\le\limsup e_\chi\le 3-p_-$，因 $p_+\le2$。此即 (7)。还可在 (6) 的几何窗口内每次选择一段长至少 $c(\log s)^{1-\alpha}$ 的壳号，使全段易感率比至多 $1+C_{\delta,\alpha}(\log s)^{-\alpha}$，任意固定 $0<\alpha<1$；把整段均分成 $\asymp(\log s)^\alpha$ 段后取对数增量最小者即可。这样的白噪声二点子窗在每个 $[X^{\lambda_\delta},X]$ 内均可取得。[所有整数尺度的原二点下盖](critical-field-alternative.md#全部整数尺度的无条件下界)
