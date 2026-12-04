# 齐次冷却保留的临界磁谱与面片穿出

在三维最近邻零场无限自由态记 $G_c=G_{\beta_c}$、$u_R=\sum_{Q_R}G_c$、$H_R=u_R/R^{3/2}$。$d_R$ 是入口所定非负光滑磁窗在临界端按方差平方归一的负四阶。给定真实齐次逆温 $\beta\in[\beta_c/2,\beta_c]$，令
$$
 e_R=(\beta_c-\beta)u_R\,d_R^{1/4}/\sqrt{H_R}.
$$
温度可以随 $R$ 变化。对任意固定 $A>0$，有与温度及尺度无关的 $C_A$，使充分大 $R$、$e_R\le1$ 时
$$
 0\le \frac1{u_R}\sum_{x\in Q_{\lfloor AR\rfloor}}(G_c(x)-G_\beta(x))
              \le C_A e_R^{4/9}.                                    \tag{1}
$$
若 $q_c(r)=G_c(\lfloor r\rfloor e_1)\asymp r^{-3/2}\ell(r)$，$\ell$ 正且慢变，(1) 的指数可换成任意固定 $0<\alpha<2/3$。特别地，$e_R\to0$ 就使两温在所有固定宏观窗中有相同的协方差切核。两点结论自身允许 $d_R$ 有正下界。

## 从真实热导数读取两温之差

取一枚非负光滑窗 $f$，在 $Q_{2A+2}$ 上等于一，支撑在固定更大立方。记 $V_{\beta,B}$ 是有限自由立方 $B=Q_{\lceil MR\rceil}$ 中 $M_R(f)$ 的方差，$M\ge C_A$。在临界无限态有限次平移原正平台覆盖 $f$；负四阶核逐点非负，四槽 Hölder 及平移不变性给 $D_{c,\infty}(f^4)\le C_A d_R (R^3u_R)^2$。设 $F_i=\sum_x f(x/R)G_{\beta,B}(x,i)$。对每个真实温度应用本色电流首次命中下盖，按边作 Hölder，
$$
 (\partial_\beta V_{\beta,B})^4
   \le C D_{c,\infty}(f^4)
           \left(\sum_{ij\in E(B)}F_i F_j^{1/3}\right)^3 .            \tag{2}
$$
热迹线段上的微观耦合有统一正下界。这里已用温度与自由图上的未归一负四阶单调性。$i,j$ 按每个轴的正向取边。[同温首次命中和任意温度处的方差导数 (11)、(13)](current-encounter.md#从普通-fk-割键到四磁源首次命中) · [四槽 Hölder (2)](../../critical-3d-ising-lorentzian/work/linearized-fourpoint-spectrum.md#铁磁二次型给出的四线性-hölder-界) · [铁磁单调性的勘误](https://arxiv.org/abs/2611.09151)

近区用原临界行和，远区以 MMS 与滑动红外上盖 $G_c(z)\le C (u_R/R^3) R/|z|_\infty$，故 $F_i\le C_A u_R(1+|i|_\infty/R)^{-1}$。从半径 $R$ 至 $MR$ 的格壳把 (2) 中的边和上盖于 $C_A R^3u_R^{4/3}M^{5/3}$。临界自由盒的六面镜像给 $V_{c,\infty}-V_{c,B}\le C_A R^3u_R/M$，冷端的无限方差从上支配冷自由盒方差。沿真实温段积分 (2)，得到
$$
 \frac{V_{c,\infty}-V_{\beta,\infty}}{R^3u_R}
       \le C_A(M^{-1}+e_R M^{5/4}).                                  \tag{3}
$$
对 $|z|_\infty\le AR$，同窗自卷积 $\sum_x f(x/R)f((x+z)/R)\ge c_A R^3$，且每项 $G_c(z)-G_\beta(z)\ge0$。取 $M\asymp_A e_R^{-4/9}$ 即得 (1)。$e_R=0$ 时直接用两温相同。若有双侧慢变包络，Potter 界将这里的远势和镜像分别改为 $C_{A,\epsilon}u_R(1+|i|_\infty/R)^{-3/2+\epsilon}$ 与 $C_{A,\epsilon}M^{-3/2+\epsilon}R^3u_R$。边和改为 $C_{A,\epsilon}R^3u_R^{4/3}M^{1+4\epsilon/3}$，同一个 $M$ 给 $2/3-4\epsilon/9$ 的指数。[自由盒六面镜像 (2)](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md#两点的镜像费用)

将 $u_R^{-1}\sum_xG_\beta(x)\delta_{x/R}$ 作为协方差测度。(1) 是冷、热两温在每个紧窗上的全变差比较，原盒质量的滑动上盖又统一控制远处的 Schwartz 尾。接触质量若存在，一并保留。用原场的同一光滑窗归一，或分别用各自方差归一，得到相同极限。沿 $d_R\to0$ 的尺度，冷图中任何有限组固定体磁源的四阶均由临界同形正包络及四槽平移覆盖支付。高阶的 Wick 比较取每个固定阶，随后才放大源的个数。[子图中固定阶 Wick 比较](../../critical-3d-ising-lorentzian/work/embedded-cylinder-transfer.md)

## 较冷的自由圆柱及单盒检验

设有上述双侧慢变包络。取任意 $R\to\infty$、$e_R\to0$，任意固定 $t>0$，$n=\lfloor tR\rfloor$。在**所有键同一 $\beta=\beta_R$**、横截面 $\Gamma=Q_{\lfloor MR\rfloor}^{(2)}$ 自由的圆柱，以该温圆柱自身的 Perron 值归一转移，得 $H_{\beta,\Gamma}$。有固定正紧能带 $I_t$，使对所有充分大的固定 $M$，
$$
 \begin{aligned}
 \liminf_R \operatorname{rank}{\bf1}_{I_t}(RH_{\beta,\Gamma})_{\rm odd}
      &\ge c_tM^2\sqrt{\log M},\\
 \liminf_R\log\operatorname{Tr} e^{-nH_{\beta,\Gamma}}
      &\ge c_tM^2\sqrt{\log M}\qquad(d_R\to0).                       \tag{4}
 \end{aligned}
$$
由 (1)，任一子列先取临界协方差切核，再沿同列取冷体磁源，得到同一个 $F(|p|^2)$，$F(v)\asymp v^{-3/4}$。在磁谱分带证明中可用支撑在正时间 $[1,2]$ 的固定光滑概率脉冲抹平各个时间插入；它在固定能带上的 Laplace 变换有一致正下盖。于是 (1) 直接给全格 Gram 的极限。重新在冷图用六面镜像，单项边界费用至多 $C q_c(cMR)/(u_R/R^3)$，固定 $M$ 后的上极限为 $C M^{-3/2}$。磁态制备、截面中丢去的少数方向及固定阶 Wick 乘积逐项使用冷图自己的二点，如此得 (4)。取极限先固定 $M$，因而无需对 $e_R$ 与增长的矩阵维数作额外配准。[有限能带制备、边界费用及体时间脉冲 (1)–(4)](separated-magnetic-mass-count.md)

用 $a_{\beta,\eta}(n)$ 表全接线 $Q_{\lfloor n/4\rfloor}$ 中，中心格面半宽 $\lfloor\eta n\rfloor$ 的方片未连到盒边的普通 FK 概率，$0<\eta<1/16$。用 $b_\beta(n)$ 表 $n$ 周薄膜同号与反号时间接缝的横向热力学压强差，按每个横向微观站计。同温的 FK 覆盖及横向超可加性分别给
$$
 \log\operatorname{Tr}e^{-nH_{\beta,\Gamma}}
 \le C_{t,\eta}M^2\log(1/a_{\beta,\eta}(n)),\qquad
 \log\operatorname{Tr}e^{-nH_{\beta,\Gamma}}\le |\Gamma|b_\beta(n).
$$
这两条有限图推理对温度没有临界点要求。于是 (4) 在 $d_R\to0$ 时迫出
$$
        a_{\beta,\eta}(\lfloor tR\rfloor)\to0,\qquad
        \lfloor tR\rfloor^2 b_\beta(\lfloor tR\rfloor)\to\infty.    \tag{5}
$$
每个 $\beta$ 的横向压强先按通常的固定周长热力学极限定义。这里正、反号配分的比较用的是普通铁磁 FK 中无奇绕圈的概率。[接线面片覆盖 (6)–(8)](../../critical-3d-ising-lorentzian/work/finite-magnetic-entropy.md#一枚固定接线盒的后果) · [接缝压强的横向极限 (9)](../../critical-3d-ising-lorentzian/work/film-pressure-bound.md#横向热力学极限的接缝压强)

具体地，给定 $\epsilon>0$ 或有限 $K$，若某实际温度有 $a_{\beta,\eta}(R)\ge\epsilon$ 或 $R^2 b_\beta(R)\le K$，原临界窗满足
$$
     d_R\left[1+\frac{((\beta_c-\beta)u_R)^4}{H_R^2}\right]
                   \ge c_{\eta,\epsilon,K}>0                         \tag{6}
$$
于全部充分大 $R$，常数还可依赖两点包络。在任何违反统一下盖的序列上同时有 $d_R\to0$ 与 $e_R\to0$，与 (5) 矛盾。于是可按**面片的真实温度阈值**选冷端。例如取最小降温使 $a_{\beta,\eta}(R)\ge\epsilon$，有限盒连续且随降温单调；若临界自身已满足，则降温为零。$\beta<\beta_c/2$ 也不会成为此阈值的必要选择，因为在固定 $\beta_c/2$，盒内任一点的正边界磁化由从内点到边界邻点的冷二点之和上盖，指数尾支配方片的多项式站数。上盖可由自由盒中把外一层正自旋写成相邻点的有界正场，再沿场积分 GHS 得到。(6) 用一次面片试验便能回传四阶，那里磁方差可以仍超过临界值的一半。

在 $\ell(r)=(\log r)^a$、$a>0$ 的双侧可比分支，令 $s_\delta=\delta^{-2/3}[\log(1/\delta)]^{-a/3}$，$\delta=\beta_c-\beta$。若所有临界切向高斯，每个固定 $t>0$ 都有 (5) 于 $R=\lfloor s_\delta\rfloor$，遍及所有充分晚的真实亚临界温度，因为 $\delta u_R/\sqrt{H_R}\asymp1$。任一固定倍数处的面片避让率有正上极限，或接缝压强乘周长平方有有限下极限，即给原精确临界非高斯子列。另一端的齐次格点几何仍须供给这种上盖或避让。[真实热谱在同一温标上的已有质量界 (10)](spectral-width-thermal-flow.md#每个亚临界温度去掉谱底以后)

一般振荡的平方边际可用长二幂窗。若全部临界切向高斯，取任意温度族满足 $e_{2^j}\to0$（也可只在下述标记集合上要求）。满足 $1+\epsilon\le u_{2^{j+1}}/u_{2^j}\le4-\epsilon$ 且 $a_{\beta_{2^j},\eta}(2^j)\ge\epsilon'$ 的二幂指数集，其上 Banach 密度必为零；最后一条件也可换成 $2^{2j}b_{\beta_{2^j}}(2^j)\le K$。若有正密度，按临界协方差的尺度平稳律抽到一枚没有零质量原子、在有限能带有无限正质量支撑的切核，并来自同一批标记尺度。式 (1) 传递这枚核；有限自由圆柱的镜像费用始终可用热端的 $q_c(cMR)$ 支付。固定任意多个质量带后再放大 $M$，得到冷柱每宏观面积热迹对数的下极限为无穷，与标记条件冲突。[尺度平稳选择、定性热迹与面片判据 (4)–(5)](separated-magnetic-mass-count.md#允许振荡时用尺度驻留选物理面片)

## 在振幅新高的单个半径定位边界簇

上面的冷面片还有独立于圆柱谱的定量证明，能处理振荡的个别半径。令 $\gamma_R=(u_R-u_{\lfloor R/2\rfloor})/u_R$，$\Omega=Q_{\lfloor R/8\rfloor}$ 在同一冷温度全接线。$K$ 是实际连到 $\partial\Omega$ 的站集，$U=Q_{\lfloor R/16\rfloor}$。对 $x\in U$ 记 $m_x=\Pr_\beta^{\rm w}(x\in K)$。则
$$
         m_x^2\ \ge\ c\,\frac{h_R}{d_R}
                      [\gamma_R-Ce_R^{4/9}]_+^3,\qquad h_R=u_R/R^3.
                                                                         \tag{7}
$$
取固定非负外窗 $Y$，避开 $\Omega$，且平移回任何 $x\in U$ 后均能覆盖 $\{R/2<|z|_\infty\le R\}$ 的权一平台。由 (1)，$G_\beta(\sigma_x,Y)\ge u_R(\gamma_R-C e_R^{4/9})$。临界下将四个槽共同平移 $Q_R$ 个位移，把三个平移后的 $Y$ 按固定宽窗上盖，再求和第四槽的单站，由四槽比较得 $D_\beta(\sigma_x,Y,Y,Y)\le C d_R R^3u_R^2$。对同温无限自由态的这两枚真磁源，施任意强的正外场于 $Y$ 时 $\sigma_x$ 的均值至多为 $m_x$。混合 Lee–Yang 饱和给 $D_\beta(\sigma_x,Y,Y,Y)m_x^2\ge(3/2)G_\beta(\sigma_x,Y)^3$，即得 (7)。这里加正外壁只提供上盖，四阶始终在齐次零场中读取。[单站或任意内源的饱和不等式 MR4](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md)

设 $\gamma_R\ge\gamma>0$、$e_R\le e_0(\gamma)$。给任一确定的非空 $S\subset U$ 及其上任一确定概率权 $w$，记 $\mathcal E_c(w)=\sum_{x,y}w_xG_c(x-y)w_y$、$N_w=\sum_xw_x{\bf1}_{x\in K}$。固定边界簇着正色，其余簇公平着色。$N_w$ 是磁窗 $\sum w_x\sigma_x$ 给定边后的条件均值。任意实场下的截断二点上盖和条件 Jensen 给 $E\exp[t(N_w-EN_w)]\le\exp[t^2\mathcal E_c(w)/2]$，对正负 $t$ 均成立。由 (7)，
$$
 \Pr_\beta^{\rm w}\!\left(N_w\le c_\gamma\sqrt{h_R/d_R}\right)
           \le\exp[-c'_\gamma h_R/(d_R\mathcal E_c(w))].              \tag{8}
$$
于是面片避让的上盖可用 $S$ 的确切 $G_c$ 容量优化。在双侧慢变边际，边长 $\asymp r$ 的格面方片之均匀权有 $\mathcal E_c(w)\le C h_r$，由 MMS 及二维壳求和即得。此处 $\gamma_R$ 在双侧可比而系数相差较大时未必由一倍径比较直接读出；用同一外窗覆盖固定厚度的壳，并以 MMS 及 $q_c(CR)\asymp h_R$ 给磁权下盖 $c u_R$，仍得 (7)–(8) 的固定正常数。[接线簇磁量的条件着色与两侧集中 (1)–(3)](../../critical-3d-ising-lorentzian/work/wired-patch-pressure.md#原混合四点给出边界簇质量的下尾)

更一般地，取 $R=2^j$ 使 $H_R\ge\max_{k<j}H_{2^k}$。此时 $\gamma_R\ge1-2^{-3/2}$。对 $1\le s\le R$，二幂包络和 MMS 给 $q_c(s)\le C H_R(1+s)^{-3/2}$，故上述面片权有 $\mathcal E_c(w)\le C H_R r^{-3/2}$。这些纪录只须 $e_R\le e_0$，于是
$$
 \Pr_\beta^{\rm w}\left(|K\cap S|\le c |S|\sqrt{h_R/d_R}\right)
      \ \le\ \exp[-c'(r/R)^{3/2}/d_R] .                              \tag{9}
$$
设沿纪录 $d_R\to0$。在各坐标方向取格距与
$r=\lceil C_* R[d_R\log(1/d_R)]^{2/3}\rceil$ 可比的网，只计落在 $U$ 中的面片。共有 $O((R/r)^3)$ 片，选固定充分大的 $C_*$，由 (9) 及并集界，趋一概率下每片同时保有上述磁质量。特别是更小的固定内部立方各点距 $K$ 至多 $C r$。这些二幂纪录有 $B_R\le C H_R^2\log(2+R)$，原反泡下盖给 $d_R\ge c/\log(2+R)$，因此 $r$ 远大于格距。这一结论在假设全高斯后可用于趋于无穷的振幅新高，允许此前的两点振幅任意振荡。在正对数幂双侧包络的所有大半径，同一计算以 $H_R\asymp(\log R)^a$ 上盖所有较短尺度，也给 (9)。对普通全接线盒在一列这样的冷半径给出固定比例面片的正避让，即可排除全高斯。

在纪录半径可完全用临界两点先指定温度。取 $\beta_R=\beta_c-\sqrt{H_R}/u_R$，以 $a_R$ 记该温度下 $U$ 中边长 $\eta R$ 的中心面片未接 $\partial\Omega$ 的概率，$\eta>0$ 固定且足够小。则在每个充分大的纪录上
$$
              d_R\ge \frac{c_\eta}{1+\log(1/a_R)} .                   \tag{9a}
$$
确实此时 $e_R=d_R^{1/4}$；若 $d_R$ 小到可以用 (9)，取 $r\asymp\eta R$ 并取对数即得。其余 $d_R$ 由同一式以较小常数涵盖。故只需在这些已由两点选定的尺度与温度上，给 $a_R$ 一个正常数上极限。

## 两枚独立真实边界簇能否由微弱实键相连

在 (7) 给出 $m_x\ge m_0=c\sqrt{h_R/d_R}$ 的同一尺度，取两张独立实盒，各自将边界收为一枚自由磁符号，两图的内立方 $U$ 逐站对应。可用同温同形盒。写 $K_1,K_2$ 为两枚边界簇。若还满足
$$
             d_R\to0,\qquad d_R^2 B_R/J_R\to0,\qquad J_R=H_R^2,        \tag{10}
$$
则以趋一概率有 $|K_1\cap K_2\cap U|\ge c u_R/d_R$；此交集以两个胞的对应格址计。在正对数幂两点历程，(10) 的第二项等价于 $d_R^2\log R\to0$，包括四点缺口与反泡下盖同阶的情形。

确实，以 $m_{i,x}=\Pr(x\in K_i)$ 将各站的两个命中指示分别除以自己的均值，取两归一指示的乘积在 $U$ 的平均 $Z$。其均值为一。给第 $i$ 张图的边界簇正色，两个站都在该簇的概率上盖于其正壁自旋二点。减去均值乘积后由任意场截断二点比较，上盖于 $G_c(x-y)$。两份图独立，按站对展开得
$$
 \operatorname{Var}Z
 \le \frac1{|U|^2}\sum_{x,y\in U}
         \left[\frac{2G_c(x-y)}{m_0^2}+\frac{G_c(x-y)^2}{m_0^4}\right]
 \le C(d_R+d_R^2 B_R/J_R).
$$
故 $Z\ge1/2$ 的概率趋一，而实际交数至少 $m_0^2 |U| Z$。

沿 (10) 可选 $A_R\to\infty$ 充分慢，使 $A_R^2 d_R^2B_R/J_R\to0$ 且 $A_R d_R\to0$。在对应的 $U$ 站间加入真实正键，逐键强度 $g_R=A_R d_R/u_R$。其后两枚边界符号属于同一 FK 簇的概率趋一。新增边的条件开率至少 $\tanh g_R$，且原内边边际随机支配先前的独立接线双盒。在原共同磁站上以独立的 $\tanh g_R$ 开率比较即可。

将两张盒的侧边与端面全部释放，作**同样的加键**，则整个两盒自旋联合律与未加键时的总变差却趋零。令 $Q=\sum_{x\in U}\sigma_x\tau_x$，$G_U$ 为原临界二点限于 $U$ 的矩阵。独立的两份零场自由磁矩逐项受 Gaussian Wick 和上盖，故
$$
 E_0 e^{2g_R Q}\le \det(1-4g_R^2 G_U^2)^{-1/2}=1+o(1).
$$
这是两份独立高斯向量内积的矩母函数；$\|G_U\|\le C u_R$，$\operatorname{Tr}G_U^2\le C R^3B_R$，所选 $A_R$ 恰能支付两项。再由 $E_0 e^{g_R Q}\ge1$ 得卡方上盖及总变差结论。这个试验显示在接线宿主中能用趋零的体温单位 $g_Ru_R$ 接通两枚原边界簇，而把同一批键送回普通自由磁窗仍需额外的边界传递。两份盒的对应站和新键都已预定，未把独立接线根的共址认作单张自由图中的接通。[原自由副本的磁窗加键与高斯比较](marginal-replica-normalization.md)

## 将每站的一枚实键局限在同一个小胞

在 (9) 的振幅纪录上，两图若使用小胞内的一对一配对，则对**每一列** $d_R\to0$ 都能完成上述传递。取边长 $r=\max\{1,\lceil R\exp(-1/d_R)\rceil\}$，在 $U$ 内用不交整 $r$ 胞铺一枚子立方 $U'$，使 $|U'|\asymp R^3$。有一个在取两张 Ising 图前即可确定的逐胞置换 $\pi$，使得只添每站到另一图 $\pi x$ 的一枚原自旋间正键，强度
$$
       g_R=d_R^{3/4}/u_R,\qquad
       |\pi x-x|_\infty\le r=o(R),\qquad g_R u_R\to0,                 \tag{11}
$$
在两图接线时仍以趋一概率接通两个外边界符号，在两图自由时整份双盒自旋律的总变差仍趋零。更早的两张**未加键**接线图已有至少 $c u_R/d_R$ 枚匹配点对被两侧边界簇同时占据，概率趋一。这里完整微观对位可用 (10)；(11) 实现的是原尺上明确标明最大横向位移的加键。

在各胞独立抽均匀置换。定义 $G=G_c|_{U'\times U'}$。对 $x\ne y$ 且 $|x-y|_\infty\le4r$，两像在同胞时是无放回两点，在异胞时独立；每一像条件于另一像的站概率至多 $C/r^3$，同胞 $r=1$ 时没有不同点。按纪录上盖，半宽 $6r$ 内的两点和至多 $C H_Rr^{3/2}$，故 $E_\pi G_{\pi x,\pi y}\le C H_R r^{-3/2}$。更远时用确定的 $C H_R|x-y|_\infty^{-3/2}$ 上盖。将这两个界乘 $G_{xy}$ 分壳，再单列正好相同的指示，必能选定一份 $\pi$ 使
$$
 \sum_{x,y\in U'}G_{xy}G_{\pi x,\pi y}
 \le C |U'|\,[1+J_R(1+\log(R/r))].                                 \tag{12}
$$
取整不整除 $U$ 的窄边从 $U'$ 略去即可。$r$ 接近一时也有 $\log(R/r)\le1/d_R$；记录上的 $J_R$ 有固定正下界。

在 (10) 的二阶矩证明中，以 $m_{2,\pi x}$ 归一第二枚指标。常数项仍给均值一，两项单腿各至多 $C d_R$，两腿乘积用 (12) 后至多 $C d_R^2[1+J_R^{-1}+\log(R/r)]\le C'd_R$。按固定的这同一份配对，有至少 $c u_R/d_R$ 枚共同磁站对的概率趋一。以 $\tanh g_R$ 独立开率比较，其中的合格新边以趋一概率至少打开一枚。自由端则以 $G^{1/2}P_\pi G^{1/2}$ 的奇异值代入前一节的 Wick 行列式，$P_\pi$ 为置换矩阵。其算子范数至多 $C u_R$，Hilbert–Schmidt 平方恰为 (12) 左端。乘 $g_R^2$ 后费用为 $O(d_R^{1/2})$，故全图卡方与总变差均趋零。没有使用额外的端点独立性。若有双侧正对数幂包络，全尾的同一上盖 $q_c(s)\le C H_R(1+s)^{-3/2}$ 同样成立，(11)–(12) 也适用于这些半径。

这一步把两份高密度接线簇迫近到 $R e^{-1/d_R}$ 加一个格距，并让趋零的体温耦合在同一次试验上读出它们。现在每个纪录只用严格同位的物理键也能让两端号接通，且可在有源骨架中选取只跨一次的两条磁轨迹。这个证明允许加键时真空重新平衡。加键前两份接线簇在同一站已有共访，以及释放外壁后两份本色磁根在该站相遇，仍须另外估计。[消去平方泡费用后的同位赔率和轨迹 (11)–(13)](conditional-magnetic-link.md#严格同位的端号赔率不收平方泡历史)
