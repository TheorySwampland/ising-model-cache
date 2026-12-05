# 原倍频谱、两端实键和同一温段的磁曲率

在三维剩余平方边际，记 $F(s)$ 为精确临界的轴磁谱，$s=k^2=2(1-\cos p_1)$，$Q=1/F$，$L_\lambda(k)=F(s/\lambda^2)/[\lambda^2 F(s)]$。用 $k^2 F(k^2)^2dk$ 在 $[1/R,k_0]$ 上归一抽波数，用 $r^2q(r)^2dr$ 在 $[1,R]$ 上归一抽实距（测格键时取整），两均值记作 $E_f,E_x$。假定 $p_*=3/2$、$B_{2r}/B_r\to1$ 及仓内全高斯分支的实泡结论。固定 $k_0>0$ 足够小。以下配准适用于所有充分大的截止。

在 $0,n e_1$ 两源的临界奇图，令 $B_z^\star=(\deg_{\rm odd}(z)-1)/2$ 为端点的实际分叉数，$c_x=2[(\tanh\beta_c)^{-1}-\tanh\beta_c]$，并置
$$
 D_R=E_x[c_x^2 n^4
         \operatorname{Cov}_{0,n e_1}(B_0^\star,B_{n e_1}^\star)].
$$
定义 $A_n$ 为两端各一枚朝外真键的归一协方差，沿用[同源换键的定义 (3)–(4)](marginal-kinetic-matching.md)。则
$$
 E_f\!\left[-\frac{s^2F(s)Q''(s)}2\right]
       =\frac{D_R}{64}+o(1)
       =\frac3{16}E_x[A_n-1]+o(1).                                 \tag{1}
$$
另一项完全不用频率微分。对固定 $\lambda>1$，
$$
 c_\lambda D_R-o(1)\le E_f L_\lambda-\frac2{\lambda+1}
                             \le C_\lambda D_R+o(1).                 \tag{2}
$$
精确式见 (6)。特别是 $E_f L_2\to2/3$ 等价于这两枚真实源星的泡均热协方差消失。在四维，原倍频实验给 $L_\lambda\to1$ 于频率泡概率；(1)–(2) 的系数则来自三维格磁核。[两维数的实际频率测量 (1)–(3)](four-dimensional-magnetic-frequency.md)

## 在共同质量对上配准波数和格距

用原零横动量 Stieltjes 测度按 $m=\sqrt{\tau}$ 推来的有限正测度 $\nu$。动量核是 $F(s)=\int\nu(dm)/(s+m^2)$，实空间连续参照是 $K(r)=(4\pi r)^{-1}\int e^{-mr}\nu(dm)$。可以在 $E_x$ 的归一取样中用 $K$ 替 $q$，所付总变差为 $o(1)$。这是原格 $p_*>1$ 时的实空间相对比较，有限内芯只花有界质量。[实际磁谱及原格与连续参照的相对误差 (1)–(2)](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md)

设 $S=m+n$。以 $\mathbf1_{S\ge1/R}\nu(dm)\nu(dn)/S$ 归一取一对质量，所得均值记为 $E_*$。在这对质量下可独立抽 $r,k$，条件概率密度分别是
$$
 S e^{-Sr}\,dr,\qquad
 \frac{2S}{\pi}\frac{k^2\,dk}{(k^2+m^2)(k^2+n^2)}.                  \tag{3}
$$
第二项的原积分为 $\pi/(2S)$，部分分式及连续极限覆盖 $m=n>0$ 与一枚质量为零。剩余三维磁核不含零质量原子。与 (3) 只截取质量的律相比，真正频率截取或空间截取的相应联合边际分别只差 $o(1)$ 的总变差。两个原规范之比满足 $\int_{1/R}^{k_0} k^2 F(k^2)^2dk/\int_1^R r^2q(r)^2dr\to8\pi^3$。

具体地，实空间的质量对权中截断因子为 $e^{-S}-e^{-RS}$。$S<1/R$ 部分至多 $R\int_{S<1/R}\nu(dm)\nu(dn)$，由 $[R/2,R]$ 实泡增量的常数倍支付，在慢变实泡中占 $o(1)$。对 $1/R\le S\le M/R$，这一增量控制全部配对权，常数可依固定 $M$。对 $S>M/R$ 漏掉的空间上端质量份额至多 $e^{-M}$，下端 $r<1$ 只花有界未归一量。频率下 $S<1/R$ 的误加也至多 $C R\int_{S<1/R}\nu(dm)\nu(dn)$。当 $S>M/R$ 时，至少一枚质量 $\ge S/2$，(3) 给 $P(k<1/R)\le C/(RS)$；$k>k_0$ 只花有界未归一量。先固定 $M$ 再令其增大即得两种截取的总变差结论及规范比。实泡固定倍壳占 $o(1)$ 由原 $B$ 慢变和格壳比较得到。[原轴实泡的固定倍率增量](marginal-kinetic-matching.md)

条件于每一质量对，$P(k/S>K)+P(k/S<1/K)\le C/K$，而 $rS$ 是速率一指数律。因此 $P(kr\notin[1/K,K])\le C/\sqrt K$，一致于截止，再加上述 $o(1)$。测真实格壳时可取 $n=\lfloor r\rfloor$，再在 $0,ne_1$ 按真正源律抽奇图。

## 角向质量的有限倍频测量

置 $u=m/S$、$\gamma_R=E_*[(2u-1)^2]$。按实空间截取时，条件于 $r$，两枚质量独立按 $e^{-rm}\nu(dm)$ 倾斜。按 $r$ 放缩的单质量，其 Laplace 变换为 $(1+t)K((1+t)r)/K(r)$。因此沿原实泡取样的每个子极限，两质量的角变量同[实泡两磁质量定律 (2)](marginal-kinetic-matching.md)中的 $U$ 同律。$rS$ 在极限为率一指数，角变量的分母几乎处处为正。原有限格差的矩一致可积性已在该文 (4) 核对，故
$$
                    D_R=12\gamma_R+o(1),\qquad
                    E_x[A_n-1]=\gamma_R+o(1).                        \tag{4}
$$
无需角分布沿全列有唯一极限。

对真正频率截取，条件于 $k$，两质量独立按 $\nu(dm)/(s+m^2)$ 倾斜；令 $T_m=m^2/(s+m^2)$。写 $d(s)=\partial_{\log s}\log(sF(s))$，则 $d(s)=E[T_m\mid k]$，$-s^2F(s)Q''(s)/2=\operatorname{Var}(T_m\mid k)$。两项都有统一上盖。在 (3) 的有理积分中分别将质量替为 $e^h m,e^t n$，对 $\pi/[2(e^hm+e^tn)]$ 微分，有
$$
 E_k T_m=u/2,\quad E_k T_m^2=(2u^2+u)/8,\quad
 E_k(T_mT_n)=u(1-u)/2 .
$$
故 $E_k(T_m-T_n)^2=3(2u-1)^2/8$。这里 $E_k$ 给定质量对，$\operatorname{Var}(T_m\mid k)$ 则先给波数。两种联合律的截取误差为 $o(1)$，得到 (1) 及
$$
 E_f d=1/4+o(1),\qquad
 \operatorname{Var}_f d=(1-2\gamma_R)/16+o(1).                      \tag{5}
$$

直接给两个独立质量分别乘 $\lambda,\eta>0$，重用同一有理积分，得到
$$
 E_f[L_\lambda L_\eta]
          =E_*[(\lambda u+\eta(1-u))^{-1}]+o(1).                     \tag{6}
$$
固定倍率时各条件权比有界，故上述总变差比较仍适用。取 $\eta=\lambda$ 恢复二次矩 $1/\lambda$；取 $\eta=1$ 并用 $u$ 与 $1-u$ 可交换，得到 $E_f L_\lambda-2/(1+\lambda)$ 等于
$\frac{2}{1+\lambda}E_*[a^2(2u-1)^2/(1-a^2(2u-1)^2)]+o(1)$，其中 $a=(\lambda-1)/(\lambda+1)$。这给 (2)，且全部一次矩随 $\lambda$ 的曲线通过紧区间上的 Stieltjes 变换唯一决定任何子极限的角分布。若 $D_R\to0$ 于一列，(1) 使条件质量变量 $T_m$ 围绕 $d(s)$ 集中。在 (6) 的二次矩取各 $\lambda>1$，可知该列的 $d(s)$ 趋于 $\mathrm{Beta}(1/2,3/2)$：$(1+(\lambda^2-1)d)^{-2}$ 的均值极限为 $\lambda^{-1}$，与该 Beta 密度的积分相同，其在 $\lambda=1$ 附近的展开决定全部矩。在这支上，固定两端的实星协方差可以很小，原频率局部斜率仍有 (5) 的正常数涨落。

## 同一个三频测试所读取的真实热费

固定 $0<h<1$，令 $\mathcal D_h f(s)=[2f(s)-f((1-h)s)-f((1+h)s)]/(2h^2)$。逆轴谱是完全 Bernstein 函数；对其正表示中的 $s/(s+t)$ 逐项计算，得
$$
 -s^2Q''(s)/2\le\mathcal D_h Q(s)
             \le [-s^2Q''(s)/2]/(1-h^2).
$$
常数与裸格动能都在这个测试中精确消去。在真实无序态令 $e_\beta(s)=\widehat{\sum_{z,i}[-\kappa_{4,\beta}(\sigma_0,\sigma_\cdot,\sigma_z,\sigma_{z+e_i})]}(p_1e_1)/F_\beta(s)^2$，其中 $2(1-\cos p_1)=s$。最近邻微分给 $\partial_\beta Q_\beta(s)=s-6+e_\beta(s)$，由此
$$
 \frac{D_R}{64}-o(1)\ \le\
 E_f\left[F(s)\int_{\beta_-}^{\beta_+}\mathcal D_he_\beta(s)\,d\beta\right]
 \ \le\ \frac{D_R}{64(1-h^2)}+o(1).                                 \tag{7}
$$
可取全温段 $[0,\beta_c]$，临界端按原函数的极限理解。在每个真实 $\beta$，$e_\beta$ 是邻键两份磁源电流接通与 $\cos(p_1 Z_1)$ 的联合读数，除以相应归一磁腿谱的平方并乘维数常数。三种频率共用同一温度和同一最近邻步。式 (7) 是有号温积分的上下盖；对各温度的绝对热量没有此上盖。[近邻键的磁热导及端位移试验 (2)](../../critical-3d-ising-free-tangent/work/ym-propagator.md)

在三维还可对每个波数取 $\beta_\mp=\beta_c-k^{3/2\mp\epsilon}$，$\epsilon>0$ 固定足够小；远离零的波数可改用整个温段。较热缘 $\beta_-$ 的真实 $\chi,\xi$ 给所有三个频率 $s'\asymp s$ 以 $|Q_{\beta_-}(s')-1/\chi|\le C\chi^{-1}(k\xi\log(2+\xi))^2=o(Q(s))$。这是剩余 $p_*=3/2$ 的同温长度上盖，仅用二阶位移矩，与动量的方向无关。较临界缘 $\beta_+$ 处同温两点损在每个格站均至多 $C_\delta(\beta_c-\beta_+)^{1-\delta}$，$\delta>0$ 任意固定小。取 $L=k^{-1-\zeta}$，$\zeta>0$ 足够小，在 $Q_{2L}$ 上求和得到 $O(k^{-3/2+\epsilon/3})$。对 $Q_L$ 外的平滑剩余分壳，沿第一轴作四次分部。两温度的 $j$ 阶格差在半径 $l$ 的壳受 $C_j l^{-j}q_c(\lfloor c_jl\rfloor)$ 上盖，即使最长坐标与第一轴不同也可用原格能–动量锥。每个二幂壳的 Fourier 费用至多 $C k^{-4}l^{-5/2+o(1)}$。按 $l\ge L$ 求和亦比 $k^{-3/2}$ 省固定幂。由 $F(s)=k^{-3/2+o(1)}$，三个轴频率同时有 $Q_{\beta_+}(s')/Q(s')\to1$。同样分部在各固定非零轴频率给连续的温端代表。这些余项只读区段的净差，因此对 $k\to0$ 皆为 $o(Q(s))$，再按发散频率泡取平均即可得 (7) 的窄带版本。[两温边缘 (3)–(6)](../../critical-3d-ising-free-tangent/work/ym-propagator.md) · [格谱锥的格差估计](../../critical-3d-ising-free-tangent/work/ym-kinetic-transfer.md)

所以若 $E_x[A_n-1]$ 在同一列有正下界，仅以随温度移动的质量、局部动量二次项和泡均可忽略的剩余来支付上述温带，已与原两枚实键不符。反过来，若实测带内三频热积分的正部分在泡均中消失，则 (5)–(6) 给出了同列原斜率的具体 Beta 律。两种结论都未假设空间半径与频率取倒数后逐个相等。

## 在配准的实距上保留实际热键和三枚磁腿

还可在 (3) 的同一个实距 $n=\lfloor r\rfloor\ge1$ 做严格正权实验。以真实密度
$$
       \frac{2 q_\beta(n)\partial_\beta q_\beta(n)}{q_c(n)^2}\,d\beta
                                                              \tag{8}
$$
抽温度。因 $q_0(n)=0$，其积分为一；条件于任何 $r,k,m,n_{\rm mass}$，磁腿保留比 $q_\beta(n)/q_c(n)$ 都精确服从 $\mathrm{Beta}(2,1)$。按各无向键对 $\partial_\beta q_\beta(n)$ 的贡献抽一枚热键。换源后它的两个邻站分别朝 $0,ne_1$ 各出一条同温有源流，且两份流在并图中分离；两种配对按原磁权选。前面的 $q_\beta(n)$ 是同温同两端的一枚独立普通磁源，可以保留完整报告。这个实验对每个实际格距严格成立，与 (3) 接合时只有半径边际的既述 $o(1)$。[热导的两条真实源腿](../../critical-3d-ising-free-tangent/work/massive-kinetic-clock.md)

固定 $0<\zeta<1/2$，仅保留磁腿比在 $[\zeta,1-\zeta]$，其概率为 $1-2\zeta$ 且独立于所选谱标。给任意固定 $\delta>0$，除去趋零概率，该热键到**两个**端点的距离都在 $[n^{1-\delta},n^{1+\delta}]$。为证，固定足够小的 $\epsilon\ll\delta$。保留比的条件把实温限制到 $n^{-3/2-\epsilon}\le\beta_c-\beta\le n^{-3/2+\epsilon}$：近临界端由上述逐站温差上盖及 $q_c(n)=n^{-3/2+o(1)}$；远端由该温的 $\xi_\beta\le n^{1-c\epsilon}$ 和指数衰减。整个所取温带则有 $\xi_\beta\le n^{1+O(\epsilon)}$，这些结论来自同一无序长度界，所用幂指数可任意逼近 $2/3$。在 (8) 的近端热键部分用 Lebowitz，上盖一腿用 $q_c(\lfloor cn\rfloor)$、另一腿求和至多 $C u_{\lceil2n^{1-\delta}\rceil}$。再用 $q_\beta(n)\le q_c(n)$，积温段给出的概率至多为 $n^{-3\delta/2+\epsilon+o(1)}$。另一端相同。到一端超过 $n^{1+\delta}$ 时，远腿由同温轴向指数隙上盖，另一腿的行和为至多多项式的 $\chi_\beta$，故这部分小于任意负幂。这样仍保留的是同一份两根分离的热报告。

例如在三维的倍频泡实验，$E_f L_2^2\to1/2$ 保证 $L_2\le4/5$ 有严格正的概率下限。可选一个固定大 $K$，在这批谱标上保住 $K^{-1}\le kr\le K$、上面的中间保留比及这枚实际热键的位置，联合概率仍有正下限。四维真实临界的相同倍频事件本身概率趋零。这项配准保留了裸格温度、热键与同温端点；没有将同一组格点上有号的累计热导取正部后再当成原概率。

在双侧慢变平方边际 $q(r)\asymp r^{-3/2}\ell(r)$ 中，(7) 左端的正供应对每个充分小的波数都成立。写 $P_s$ 为 $\nu(dm)/(s+m^2)$ 的归一律。对固定充分小 $d>0$、充分大 $D$，两端 $F(ds)/F(s)\gtrsim d^{-3/4}$、$F(Ds)/F(s)\gtrsim D^{-3/4}$ 的常数可独立于 $d,D$（起始 $s$ 可依选择）。这是 $F(r^{-2})\asymp u_r$ 和慢变的直接结果。第一比值在 $m^2\ge s/2$ 部分的被积比至多三，全部至多 $d^{-1}$；第二比值在 $m^2\le2s$ 部分的被积比至多 $3/D$，全部至多一。因此 $P_s(m^2<s/2)$ 和 $P_s(m^2>2s)$ 各有固定正常数下盖。它们使 $\operatorname{Var}(T_m\mid k)\ge c>0$。由上面的逐频率温带端点估计，
$$
 \liminf_{k\downarrow0} F(k^2)
  \int_{\beta_c-k^{3/2-\epsilon}}^{\beta_c-k^{3/2+\epsilon}}
                    \mathcal D_h e_\beta(k^2)\,d\beta>0 .             \tag{9}
$$
故在正对数幂等该类包络下，沿任一列实际波数把这份有号温积分的正侧估到 $o(1/F(k^2))$ 即可排除此支，毋须在频率泡的大多数波数作上盖。一般振荡支的实际支付份额仍由两枚固定源键的 (1)–(2) 决定。
