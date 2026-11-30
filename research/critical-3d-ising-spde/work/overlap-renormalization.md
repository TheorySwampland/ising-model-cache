# 模长冻结、逐站二值观测与重叠的磁化标记

2026-11-30，作者推导。在三维格点 Markov 高斯场上逐站取符号，两份副本的重叠已经严格取值于 $\{-1,1\}$。把整张无限格都交给强度 $t/J_R$ 的高斯接收器，两种磁化平方标记的数据总变差仍至多为 $C\sqrt t+o_R(1)$，适用于 $1\le p<3/2$ 的 Green 核。相同数据在原最近邻 Ising 上有另一项必要性质。若严格记录上的 Binder 缺口趋零，仅保留窗内每站一个符号就足以在趋零强度下恢复宏观重叠。两项结论都允许用真正格点 Langevin 提升的站点行乘积作输入。

在 $p=1$ 的简单游走调节中，冻结高斯场的全部模长恰好给指定的最近邻自由 Ising。冻结势在两副本旋转坐标中引入正混合四次项。其对两个磁化平方的高斯端连通导数为 $-12\sum_i(Ca)_i^4$，在观测窗上已经是 $-cJ_R$ 量级。这给出连接两种微观自旋律的一个具体作用项。冻结流在有限非零耦合下的统一估计仍待证明。[原重叠的均方恢复](overlap-reconstruction.md) · [连续高斯标记、原根分量的后验交集](overlap-order.md)

## 符号高斯场的标度与平方标记

设 $X,X'$ 是独立的平稳中心格点高斯场，单站方差为一。假定协方差是对称瞬时 Markov 链的 Green 核，$C=c\sum_{n\ge0}P^n$，$c>0$，且

$$
 C_{ij}\asymp (1+|i-j|)^{-p},\qquad 1\le p<3/2,\qquad
 \alpha=3-p,\qquad J_R=R^{3-2p}.
 \tag{1}
$$

取固定紧支非负非零光滑磁源，采样于尺度 $R$，再以 $a^{\mathsf T}Ca=1$ 归一化。因此 $0\le a_i\le C_aR^{-3+p/2}$，$F=Ca$ 满足 $\|F\|_\infty\le C_aR^{-p/2}$，在含源的固定倍数宏观盒内有对应下界。观测窗 $W_R$ 同样是有界固定窗的 $R$ 倍。下文的 $J_R$ 可乘任一上下有界的正系数。特别地，用符号自旋自身易感率计算的 $\chi_R^2/R^3$ 具有此数量级。

写 $S_i=\operatorname{sgn}X_i$、$Y=a\cdot X$、$Y_S=(a\cdot S)/\sqrt{\operatorname{Var}(a\cdot S)}$，第二份加撇。置 $k_1=\sqrt{2/\pi}$。由二元高斯符号的弧正弦公式，$S_i-k_1X_i$ 正交于所有线性高斯场，且其协方差为 $k_1^2(\arcsin C_{ij}-C_{ij})\le C' C_{ij}^3$，包括 $i=j$。在源窗内求和得

$$
 \|Y_S-Y\|_2^2\le C_a e_R^2,\qquad
 e_R^2=R^{-(3-p)}\begin{cases}\log(2+R),&p=1,\\ 1,&p>1.\end{cases}
 \tag{2}
$$

归一化只用到 $\operatorname{Var}(a\cdot S)=k_1^2+O(e_R^2)$。由 $|Y_S|\le C R^{p/2}$，在 $|Y|\le C'R^{p/2}$ 上，误差的四次矩至多为 $C R^p e_R^2=o(1)$，其余部分由 $Y$ 的高斯尾支付。因此也有 $L^4$ 收敛、符号磁化的 Binder 缺口趋零。两份副本的正、负平方标记 $M_S^\pm=(Y_S\pm Y'_S)^2/2$ 与 $M_G^\pm=(Y\pm Y')^2/2$ 各自的 $L^1$ 距离均为 $O(e_R)$。它们都是均值一的概率权。

重叠 $q_i=S_i S'_i=\operatorname{sgn}(X_iX'_i)$ 同样有正确的宏观归一化。用两份独立性，$q_i-k_1^2 X_iX'_i$ 的协方差为 $k_1^4[(\arcsin C_{ij})^2-C_{ij}^2]\le C'C_{ij}^4$。故对固定有界紧支 $f$，

$$
 E\left|R^{-\alpha}\sum_i f(i/R)(q_i-k_1^2 X_iX'_i)\right|^2
       \le C_f/J_R .                                                       \tag{3}
$$

在 $p\ge1$，$\sum_j C_{ij}^4$ 一致有界。若使用符号易感率，主项的 $k_1^2$ 同时进入易感率。式 (2)–(3) 可以比较有限个平滑宏观读数；完整微观资料需要以下另外一项估计。

## 独立占据桥与全分辨率接收器

记 $Q_i=X_iX'_i$。以 $M_G^+$ 加权后，$Q$ 的律是 $Q+L$，其中 $L$ 是与整个 $Q$ 独立的非负格点 Green 桥占据。负标记给 $Q-L$。事实上对支撑有限且在零的充分小邻域内的实对角测试 $h$，高斯积分给

$$
 \frac{E[M_G^+e^{\sum h_iQ_i}]}{E e^{\sum h_iQ_i}}
   =a^{\mathsf T}(I-Ch)^{-1}Ca=E_{\rm br}e^{\sum h_iL_i}.               \tag{4}
$$

最后一式可直接给出概率构造。离散路径 $i_0,\dots,i_n$ 的权为 $c a_{i_0}P_{i_0i_1}\cdots P_{i_{n-1}i_n}a_{i_n}$，对所有 $n\ge0$ 及端点求和恰为一。给路径的 $n+1$ 个访问各附均值 $c$ 的独立指数时间。所得连续占据就是 $L$，其有序时刻展开给 (4)。可等价地把连续时间终端对 Lebesgue 时长积分。$K$ 表示桥访问过的顶点，给 $Q$ 后它仍有原桥律。$\operatorname{sgn}(Q_i\pm L_i)$ 与 $\operatorname{sgn}(Q_i)$ 的一切变化只在 $K$ 内。Markov 占据与高斯平方的背景见 [Le Jan](https://arxiv.org/abs/0808.2303)。

令每站独立地通过二元输入信道发出数据，给定输入 $\pm1$ 的输出律记为 $p_i^\pm$。假定

$$
 \max_{i,\,s=\pm1}\chi^2(p_i^{-s}\Vert p_i^s)\le b\,t/J_R.             \tag{5}
$$

对 $q$ 这样观测，$P_S^\pm$ 表示用 $M_S^\pm$ 加权的**全部** $W_R$ 微观资料律。对小 $t>0$，统一于 $R$ 有

$$
                   \|P_S^+-P_S^-\|_{\rm TV}
                       \le C_{a,p,b,W}\sqrt{t}+C_a e_R.                   \tag{6}
$$

为证 (6)，取 $I_v(K)=\sum_i v_i\mathbf1_{i\in K}$，$v\ge0$ 支撑有限。一条路径的重复访问可用带重数的时序访问上盖。把 $k$ 个访问按弱递增的时刻排序，保留相等时刻，再按 (4) 的路径权求和，得

$$
 E I_v(K)^k\le k! c^{-k}
 \sum_{i_1,\dots,i_k}F_{i_1}v_{i_1}C_{i_1i_2}v_{i_2}\cdots
                         C_{i_{k-1}i_k}v_{i_k}F_{i_k}
 \le k! C_0^k R^{-p}\|v\|_1\|Cv\|_\infty^{k-1}.                       \tag{7}
$$

在半径 $1\le r\le C_W R$ 的格点球中，(7) 给 $E|K\cap B_r|^k\le k!(C_1r^\alpha)^k$。在 $W_R$ 用各层 $r_j\asymp 2^{-j}R\ge1$ 的格盒覆盖，容许固定倍数放大每盒。第 $j$ 层只用 $C_W2^{3j}$ 个格盒。由球矩的指数尾和并集界，有一个随机量 $H_R\ge1$，满足 $\mathbb P(H_R>u)\le C e^{-cu}$（$u\ge1$），且每个这样的盒上 $|K\cap B_{r_j}|\le C H_R(1+j)r_j^\alpha$。逐壳求和，$\alpha-p=3-2p>0$ 保证

$$
       R^{-p}|K\cap W_R|+\|C\mathbf1_{K\cap W_R}\|_\infty
                           \le C J_R H_R.                                  \tag{8}
$$

远离 $W_R$ 的起点只用 $C_{ij}\le C R^{-p}$ 和总量界，最细的单站壳也计入 (8)。常数可随 $p$ 逼近 $3/2$ 而增大。

先将两种标记各自的独立桥截到 $H_R\le c_*/t$ 后归一化，丢弃质量至多 $C e^{-c/t}$。给定共同背景 $Q$，用输入 $\operatorname{sgn}Q$ 的乘积信道律为参照。针对同一种标记，取两份独立的截后桥 $K,K'$。输出似然的交叉二阶矩在只有一条桥更改输入的站点恰为一，二者都更改输入才付 $1+\chi^2(p_i^{-s}\Vert p_i^s)$。故条件 $\chi^2$ 至多为 $E[\exp(bt|K\cap K'\cap W_R|/J_R)-1]$。在第一条桥固定后，以 $v=\mathbf1_{K\cap W_R}/J_R$ 对原律的第二条桥使用 (7)–(8)。级数从 $k=1$ 起，由 $Cbt H_R/(1-Cbt H_R)$ 上盖。因被积函数非负，第二条桥的截后律只多付逆归一常数。取足够小的 $c_*$，对第一条桥积分，用到 $E H_R\le C$，得到 $O(t)$。于是每种标记与共同参照的总变差均至多 $C\sqrt t+C e^{-c/t}$，平均 $Q$ 保持此界。再用 (2) 对两种权分别支付 $C_a e_R$ 即证 (6)。此估计始终允许观测者读所有格点和任意阶统计，不涉及未标记整份数据相对白底的二阶矩。

实际可在 (6) 中取观测域为整张 $\mathbb Z^3$。取 $L=t^{-1/(2p)}$，先使它大于源窗直径的固定倍数。设 $\tau$ 为离开 $B_{LR}$ 的首时刻。按 (4) 的链权及强 Markov 性，

$$
 P_{\rm br}(K\not\subset B_{LR})
  =\sum_x a_x E_x[\mathbf1_{\tau<\infty}F(X_\tau)]\le C L^{-p}=C\sqrt t.
 \tag{8a}
$$

用到 $\sum a_x\le CR^{p/2}$、$F(y)\le C R^{p/2}|y|^{-p}$ 于 $|y|\ge LR$。在扩至 $B_{LR}$ 的网格，每个球对 $1\le r\le CLR$ 由 (7) 满足 $E\exp(|K\cap B_r|/(C r^\alpha))\le1+C(r/R)^p\le C(1+L^p)$。以 $r_j\asymp LR\,2^{-j}\ge1$ 覆盖各层，再丢至多 $C\sqrt t$ 的质量，所有网盒上同时有 $|K\cap B_{r_j}|\le C r_j^\alpha(1+j+|\log t|)$。于是保留的路径满足

$$
 \frac{t}{J_R}\|C\mathbf1_K\|_\infty
   \le C t L^{3-2p}(1+|\log t|)
   =C t^{1-(3-2p)/(2p)}(1+|\log t|)=o(1).                                \tag{8b}
$$

为避免大窗的体积因子，在 (7) 的第一项保留 $\sum F_i^2 v_i$。事实上其有序核是 $\langle\sqrt v F,(\sqrt v C\sqrt v)^{k-1}\sqrt v F\rangle$，用权 $\sqrt v$ 作 Schur 估计，算子范数至多 $\|Cv\|_\infty$。对于保留的第一条桥取 $v=\mathbf1_K/J_R$，(8b) 使第二条桥的指数级数从一阶起至多为 $C_b t\sum_i F_i^2\mathbf1_{i\in K}/J_R$。平均第一条桥时，$P(i\in K)\le c^{-1}F_i^2$ 且 $\sum_i F_i^4\le C J_R$，后者由源内外的 $F$ 上界及 $4p>3$。截两条桥都只多付有界逆归一常数。因此截后 $\chi^2=O(t)$，加回 (8a) 及网格截去的 $O(\sqrt t)$，仍得 (6)。先作用于任意有限资料，再取递增穷竭即可覆盖全格。以下关于已解释方差的结论同样容许读取全格。

例如 $g_i+\delta q_i$，其中 $\delta=\sqrt{t/J_R}$，满足 (5)，单站费用为 $e^{4\delta^2}-1$。对保留真实站点行噪声的读数，令 $s>1$ 固定，观测

$$
      Z_i=g_i+\delta(S_i+\xi_i/s)(S'_i+\xi'_i/s).                        \tag{9}
$$

各噪声均为独立标准高斯。给两份硬自旋后，行乘积的条件律为 $q_i D_i$，$D_i=(1+N_i/s)(1+N'_i/s)$ 为独立同律增益，与全部硬自旋独立。在这个等律表示中额外揭出第一个增益 $A_i=1+N_i/s$。给定 $A_i$，输出是均值 $\pm\delta A_i$、方差 $1+\delta^2A_i^2/s^2$ 的正态。于是单站的两个方向均满足

$$
 \chi^2(p_i^-\Vert p_i^+)\le
 E\!\left[\exp\!\left(\frac{4\delta^2 A_i^2}{1+\delta^2 A_i^2/s^2}\right)-1\right]
 \le 4e^{4s^2}E[A_i^2]\,\delta^2 .                                    \tag{10}
$$

只揭出一个增益使另一个增益的方差进入了分母。(6) 因而也约束 (9) 的整份实数资料。如果磁化标记本身从站点行读取，将 $(a\cdot S)$ 和 $(a\cdot S')$ 换成对应的行磁化并分别归一化，标记权的 $L^1$ 扰动为 $O_s(\|a\|_2)=O_s(R^{-\alpha/2})$。这直接在实际联合律中用 Cauchy–Schwarz 得到，允许信号和磁化共用同一份行噪声。

对上述两种实值接收器，$\sqrt t$ 的阶可由一个宏观方向达到。取非负、非零的窗函数 $f_i=f(i/R)$，$n_f=(R^{-3}\sum f_i^2)^{1/2}$。用有界测试 $\sin(\sum_i f_i Z_i/\sqrt{\sum_i f_i^2})$ 检验两种标记。积分掉独立高斯仪器噪声给 $e^{-1/2}\sin(\sqrt t\,B_R)$，其中硬输入时 $B_R=R^{-\alpha}\sum_i f_i q_i/n_f$；(9) 只再加一个 $L^2$ 范数为 $O_s(J_R^{-1/2})$ 的宏观行噪声。按 (3)，$B_R$ 距 $B_R^G=k_1^2R^{-\alpha}\sum_i f_iQ_i/n_f$ 的 $L^2$ 距离也为 $O_s(J_R^{-1/2})$。由于 $E[YY'B_R^G]=k_1^2R^{-\alpha}\sum_i f_iF_i^2/n_f\ge c>0$，而二阶高斯混沌 $B_R^G$ 的六阶矩由其一致二阶矩控制，展开正弦得到

$$
 \|P_S^+-P_S^-\|_{\rm TV}
  \ge c\sqrt t-Ct^{3/2}-C_a e_R-C_s\sqrt{t/J_R}.                         \tag{10a}
$$

这里用 $\|Y_SY'_S-YY'\|_1=O(e_R)$ 与 $|\,\sin x-\sin y\,|\le |x-y|$，两端的探针均按相应方差归一化。在先令 $R\to\infty$ 的小强度极限，(6) 和 (10a) 给相同的强度指数。

对于具有强 $L^2_{\rm loc}$ 协方差标度极限的核，包括三维简单游走，(6) 还有均方后果。记 $\Psi^S_R(f)=R^{-\alpha}\sum_i f(i/R)S_iS'_i$。对 (5) 的整份资料 $\mathcal Y$ 和固定光滑紧支 $f$，

$$
       \lim_{t\downarrow0}\limsup_{R\to\infty}
                 E\big|E[\Psi^S_R(f)\mid\mathcal Y]\big|^2=0.            \tag{11}
$$

对每枚固定的非负光滑源，恰有 $E|E[Y_SY'_S\mid\mathcal Y]|=\|P_S^+-P_S^-\|_{\rm TV}$。两副本独立、(2) 后的四阶矩有界，给条件均值一致 $L^4$ 界，故由插值其 $L^2$ 范数至多为 $C\|P_S^+-P_S^-\|_{\rm TV}^{1/3}$。用 (3) 将 $\Psi_R^S(f)$ 换成原高斯乘积，再把两份高斯场分别按固定宽度光滑化，协方差核的强 $L^2$ 收敛使乘积的均方误差对先 $R\to\infty$ 再撤光滑化趋零。固定宽度时的积分由有限个非负平滑源的两副本磁化乘积线性组合逼近，系数允许有符号，误差同样只涉及核的平方。各项再以 (2) 换回符号磁化，借独立副本得到 $L^2$ 误差趋零。条件期望收缩即得 (11)。此处只要求每次固定有限个源的常数有界。

## 原格点的二元对称信道

恢复原零场近邻 Ising，取两个独立副本 $\sigma,\tau$，$q_i=\sigma_i\tau_i$。在严格记录上取原归一 $J=\chi_R^2/R^3\to\infty$ 和 $\Psi_R(f)=\chi_R^{-1}\sum_{i\in W_R} f(i/R)q_i$。对一个方差一的非负磁源写 $U=(Y_\sigma+Y_\tau)/\sqrt2$、$V=(Y_\sigma-Y_\tau)/\sqrt2$、$d_a=3-EY_\sigma^4$ 以及 $f_+(q)=E[U^2\mid q]$、$f_-(q)=-E[V^2\mid q]$。原模型给 $f_+,f_-$ 递增，$f_-(q)=-f_+(-q)$，$\operatorname{Cov}(f_+,f_-)=d_a/2$。逐站加任意实外场的重叠律均满足 FKG，有限自由盒穷竭的顺序同原恢复定理。[原重叠的格条件及互补域](overlap-reconstruction.md)

观测每站一枚比特 $T_i$，给定 $q$ 时互相独立，且 $E[T_i\mid q]=r q_i$，$0<r\le1/2$。令 $F_\pm(T)=E[f_\pm(q)\mid T]$。则

$$
    r^2\sum_{i\in W_R}\big[E\operatorname{Cov}(f_+,q_i\mid T)\big]^2
                        \le C_a\sqrt{d_a}.                                \tag{12}
$$

同一式对 $f_-$ 成立。证明中每个报告的后验只增加实场 $T_i\operatorname{atanh}r$，故 $F_\pm$ 都递增，且给 $T$ 时二者的原变量保持正关联。先只给 $T_{-i}$，记 $m=E(q_i\mid T_{-i})$、$c_i=\operatorname{Cov}(f_+,q_i\mid T_{-i})\ge0$。补充最后一枚报告所产生的跳跃精确为

$$
 F_+(T_{-i},+)-F_+(T_{-i},-)=\frac{2r c_i}{1-r^2m^2}.                  \tag{13}
$$

给 $T_{-i}$ 作全协方差分解，$E[\operatorname{Cov}(f_+,q_i\mid T)\mid T_{-i}]\le c_i$，因为两个后验均值都随 $T_i$ 递增。用与 $q$ 独立的标准高斯 $w_i$ 实现 $T_i=\operatorname{sgn}(2\Phi(w_i)-1+r q_i)$，$\Phi,\varphi$ 分别为标准高斯分布函数与密度。在给定 $q,w_{-i}$ 时对 $w_i$ 积分，阈值的密度对 $q_i=\pm1$ 完全相等。因此

$$
 \gamma_i:=E[w_i F_+(T)]
 =\varphi(\Phi^{-1}((1+r)/2)) E[F_+(T_{-i},+)-F_+(T_{-i},-)]
 \ge c r E\operatorname{Cov}(f_+,q_i\mid T),\qquad
 E[w_i F_-(T)]=\gamma_i .                                                 \tag{14}
$$

最后的相等用 $(q,w)\mapsto(-q,-w)$。给定全部 $w$，$F_\pm(T)$ 都是 $q$ 的递增函数，原重叠的 FKG 给非负条件协方差。故 $d_a/2\ge\operatorname{Cov}(F_+,F_-)\ge\operatorname{Cov}_w(h(w),-h(-w))$，其中 $h(w)=E_qF_+(T(q,w))$ 递增。令 $H_1=\sum\gamma_i^2$、$V_h=\operatorname{Var}h\le E U^4\le C_a$。在相关系数 $\rho\in[0,1]$ 的两组标准高斯上，两递增函数的混合协方差随 $\rho$ 增长。Hermite 展开的一次项是 $\rho H_1$，高次项的绝对和至多 $\rho^2 V_h$。取 $\rho=H_1/(2V_h)$，方差为零时结论直接成立，得 $H_1\le(2 V_h d_a)^{1/2}$。结合 (14) 即证 (12)。

由 (12) 及 $\|f(\cdot/R)\|_{\ell^2}/\chi_R\le C_f/\sqrt J$，$f_\pm$ 与 $\Psi_R(f)$ 的平均条件协方差绝对值至多 $C_{a,f}d_a^{1/4}/(r\sqrt J)$。这正是原均方恢复所需的单源估计。用 $f_++f_-=2E[Y_\sigma Y_\tau\mid q]$，对局部非负磁源作前述平滑逼近，在严格记录上 $d_a\le C_aD_R$，得到

$$
 \frac{\sqrt{D_R}}{r_R^2 J}\longrightarrow0
 \quad\Longrightarrow\quad
 E\operatorname{Var}(\Psi_R(f)\mid T)\longrightarrow0                    \tag{15}
$$

对每个固定紧支光滑 $f$ 成立，包括带符号的 $f$。所用强核紧性、局部探针的 Binder 比较和极限顺序见[原高斯接收器的恢复证明](overlap-reconstruction.md)。此外，当 $D_R\to0$ 时，对某个与窗、磁源有关的 $\eta>0$，每个小的固定 $r_R^2J\asymp t>0$ 都有 $\liminf_R\|P^+_{R,T}-P^-_{R,T}\|_{\rm TV}\ge\eta$。事实上选严格记录正平台上的 $f\ge0$，使 $E[Y_\sigma Y_\tau\Psi_R(f)]\ge c$。若 $T$ 渐近恢复 $\Psi_R(f)$，其截到 $[-M,M]$ 的后验均值仍与 $Y_\sigma Y_\tau$ 有至少 $c/2$ 的相关，$M$ 可由 $\Psi_R(f)$ 的一致四阶矩选定。用两种标记之差 $2Y_\sigma Y_\tau$ 检验这个有界读数，即给 $\eta\ge c/(2M)$。相同论证也适用于 (15) 的变强度序列。

式 (15) 可以直接从原格点平稳 Langevin 获取。给定两份真实自旋后，(9) 对应的两组站点行恰为 $z_i^\sigma/s=\sigma_i+\xi_i/s$、$z_i^\tau/s=\tau_i+\xi'_i/s$。给逐站实数据再取 $T_i=\operatorname{sgn}Z_i$，得到上述二元对称信道，其可靠度为

$$
 r=E[2\Phi(\delta D_i)-1]=\sqrt{2/\pi}\,\delta+O_s(\delta^3),
           \qquad \delta=\sqrt{t/J}.                                      \tag{16}
$$

这里 $ED_i=1$，且 $E|D_i|^3<\infty$。直接读硬重叠时取 $D_i=1$。因此两种实验都只须保存每站一个符号，(15) 的尺度条件就是 $\sqrt{D_R}/t_R\to0$。两种磁化平方也可由真正的站点行归一读取，其权的 $L^1$ 改变是 $O_s(\|a\|_2)=O_s(\chi_R^{-1/2})$。实数据相对其符号的资料增加保留标记 TV 下界。若重叠本身改用两份站点行乘积，宏观读数的额外均方误差为 $(2s^{-2}+s^{-4})\chi_R^{-2}\sum_i f(i/R)^2=O_s(J^{-1})$，故 (15) 仍成立。[原格点连续扩散及站点行的精确平衡态](lattice-langevin.md)

## 简单游走调节中的模长冻结

令 $p=1$，在有限自由子图 $\Lambda$ 用离开即杀死的三维简单游走，精度 $C_\Lambda^{-1}=c^{-1}(I-P_\Lambda)$。常数 $c$ 沿用整格点单站方差一的归一。条件于每个 $|X_i|=b_i>0$，高斯密度直接给符号律

$$
   \mathbb P(S\mid b)\ \propto\
     \exp\!\left(\sum_{\{i,j\}\in E(\Lambda)}
                             \frac{b_ib_j}{6c}S_iS_j\right).              \tag{17}
$$

对正 $b_i$ 此条件版本连续，包括所有 $b_i=b_*=\sqrt{6c\beta_c}$ 的取值。此时恰为题面的最近邻自由 Ising，边壁没有额外外场。这一有限盒恒等式允许先在固定 $R$ 穷竭 $\Lambda$。未冻结振幅时，整个有限窗的核趋于 (1) 的整格点 Green 核。高斯自由场符号和占据的其他表示见 [Lupu](https://arxiv.org/abs/1402.0298)。

一个显式有限盒插值以 $\exp[-\lambda\sum_i(X_i^2-b_*^2)^2]$ 加权单层高斯律，两次独立抽样。固定有限图先令 $\lambda\to\infty$，按模长积分或 Laplace 集中即得 (17) 的常模长律，线性场读数收敛于 $b_*S$。写 $u=(X+X')/\sqrt2$、$v=(X-X')/\sqrt2$。两副本在每站的总冻结势精确为

$$
 (X_i^2-b_*^2)^2+((X'_i)^2-b_*^2)^2
       =\tfrac12(u_i^2+v_i^2-2b_*^2)^2+2u_i^2v_i^2.                     \tag{18}
$$

完全展开的混合单项系数为 $3\lambda u_i^2v_i^2$。冻结时 $u_iv_i=0$ 且 $u_i^2+v_i^2=2b_*^2$，产生原 Ising 磁化平方所处的互补子图。在高斯端取 $a^{\mathsf T}C_\Lambda a=1$，$F=C_\Lambda a$，$U=u(a), V=v(a)$。固定有限盒的右导数为

$$
 -\left.\frac{d}{d\lambda}\operatorname{Cov}_\lambda(U^2,V^2)
           \right|_{0+}=12\sum_{i\in\Lambda}F_i^4,\qquad
 \left.\frac{d}{d\lambda}\!left[3-
       \frac{E_\lambda X(a)^4}{(E_\lambda X(a)^2)^2}\right]\right|_{0+}
           =24\sum_{i\in\Lambda}F_i^4.                                    \tag{19}
$$

在零耦合，$u$ 和 $v$ 独立。对连通协方差求导，只留下 $3 E[(U^2-1)u_i^2]E[(V^2-1)v_i^2]=12F_i^4$。因此加入任意在零处可导、两副本同形的额外二次质量调节，零点的该导数保持 (19)，前提是零点协方差仍为 $C_\Lambda$。第二式也可由两副本独立时 $2\operatorname{Cov}_\lambda(U^2,V^2)=E_\lambda X(a)^4-3(E_\lambda X(a)^2)^2$ 直接得到。若只在宏观窗给微扰，右端的和相应限制在微扰窗；在整格点极限，源尺度内 $F_i^4\asymp R^{-2p}$，源外 $|i|\gg R$ 时 $F_i^4\le C R^{2p}|i|^{-4p}$。所以 (1) 给 $\sum_i F_i^4\asymp J_R$，包括 $p=1$ 的 $J_R=R$。对一般 Markov 核，(18)–(19) 仍成立，冻结后的键由该核的逆决定；简单游走才在此直接给指定的最近邻端点。

在接收器本身，数据相对白底的格点对数似然含 $-\delta^2\sum_i q_i^2/2$。这一项在符号高斯场和原硬自旋上逐构型完全相等，然而前者给 (6)，后者在高斯化假设下给 (15)。对于未取符号的高斯乘积信号，似然中的 $-\delta^2\sum_i X_i^2(X'_i)^2/2$ 的 Wick 展开也含二次质量项；给定信号再在白底上积分，完整指数的均值逐构型恰为一。三维 Anderson 算子在白噪声势下确实需要发散的重整化常数，其构造控制相应线性算子；此处 (18) 则是由两个原副本和模长条件产生的先验作用。[Labbé 的三维 Anderson 算子构造](https://arxiv.org/abs/1809.03718)

这条冻结插值还能用**同一台仪器和同一有界测试**写出一项带标记的积分响应。记 $J_I=\chi_R^2/R^3$ 为原 Ising 标度，简单游走的 $J_G=R$。若 $D_R\to0$ 且 $\sqrt{D_R}\,R/J_I\to0$，固定足够小的 $t>0$，在两个端点都取同一站点强度 $\delta^2=t/R$。例如原二点具有上下同阶的 Coulomb 幅度时，第二个条件由第一个给出。对其他强度比，(6) 与 (15) 各自在其本身的 $\chi_R$ 下成立。

令 $H_R$ 为 (15) 中正窗口宏观重叠在原模型下给定全部站点符号资料的后验均值，截在足够大的固定 $[-M,M]$ 后除以 $M$。这是一项预先由原模型指定的有界数据函数。对有限 $\Lambda$ 中的冻结插值，用两份**符号**磁化的正、负平方标记分别记期望 $E_{\lambda,\pm}$，归一因子各自随 $\lambda$ 变化。令 $\mathcal V=\sum_{i\in\Lambda}[(X_i^2-b_*^2)^2+((X_i')^2-b_*^2)^2]$。有限体积直接微分归一化密度，给

$$
 \frac{d}{d\lambda}(E_{\lambda,+}H_R-E_{\lambda,-}H_R)
 =\operatorname{Cov}_{\lambda,-}(H_R,\mathcal V)
  -\operatorname{Cov}_{\lambda,+}(H_R,\mathcal V).                       \tag{20}
$$

同一 $R$ 先取足够大的自由盒，两端数据的误差可任意小，因仪器、磁源及被观测窗口都只有有限多站。冻结端由 (15) 使左边所微分的差至少为某个 $c_0>0$，高斯端由 (6) 使其绝对值至多 $2C\sqrt t+o_R(1)$。因此在以上尺度假设下，(20) 右边在 $\lambda\in[0,\infty)$ 的瑕积分沿所有足够大 $R$ 至少为 $c_0/2$。这给两种微观调节在同一资料上分离时必须出现的原位势连通响应。积分形式没有给出贡献所在的耦合区间或逐点符号。

## 冻结势的二阶质量反项

在一个有限微扰窗 $D$ 中可再算一阶，分出质量对二点的影响和磁化平方的连通变化。记 $:X_i^k:$ 用相应高斯格点方差 $C_{ii}$ 作 Wick 排序。加在单层冻结势上的一阶质量是 $\lambda\sum_{i\in D}(2b_*^2-6C_{ii}):X_i^2:$，恰把 $\lambda(X_i^2-b_*^2)^2$ 换成 $\lambda:X_i^4:$ 与一个常数。另在势中加 $\tfrac12\lambda^2\sum_{i\in D}m_{2,i}:X_i^2:$。两个质量调节都可乘一个在零附近为一、在 $\lambda\ge1$ 为零的光滑函数。在 $D=\Lambda$ 的有限盒中，这条调整后的路径仍有 (17) 的精确原模型端点。以下窗口大小固定后才在 $\lambda=0+$ 求导。

归一磁源记为 $Y=X(a)$。倾斜 $e^{zY}$ 使 $X$ 的高斯均值变为 $zF$。写 $L(\lambda,z)=\log E_\lambda e^{zY}$，对无量纲耦合 $\lambda$ 的右 Taylor 展开，零阶为 $z^2/2$，一次项为 $-\lambda z^4\sum_{i\in D}F_i^4$。二次项的 $z^2,z^4$ 系数分别为

$$
 \begin{aligned}
 [\lambda^2 z^2] L
   &=48\sum_{i,j\in D}F_i C_{ij}^3F_j-\tfrac12\sum_{i\in D}m_{2,i}F_i^2,\\
 [\lambda^2 z^4] L
   &=36\sum_{i,j\in D}F_i^2 C_{ij}^2F_j^2 .
 \end{aligned}                                                           \tag{21}
$$

实际计算只需在均值 $m_i=zF_i$ 的高斯律中取 $\tfrac12\sum_{ij}\operatorname{Cov}(:X_i^4:,:X_j^4:)$ 并扣去零源值。保留 $k$ 条跨点配对的系数为 $\binom4k^2 k!\,m_i^{4-k}m_j^{4-k} C_{ij}^k/2$。$k=3,2$ 给 (21)，$i=j$ 时也照此配对。质量项的符号来自势出现在密度的负指数中。因而在 $D$ 中消除零动量二阶质量的一项明确选择为

$$
 m_{2,i}=96\sum_{j\in D} C_{ij}^3,\qquad
 [\lambda^2]\,E_\lambda Y^2
     =-48\sum_{i,j\in D}C_{ij}^3(F_i-F_j)^2 .                            \tag{22}
$$

右端是具有确定符号的格点差分型。在 (1) 的整格点基准取 $D=D_R$ 为固定有内点的宏观窗。把 $i,j$ 的平移差转到光滑源上得到 $|F_i-F_j|\le C R^{-p/2}\min(1,|i-j|/R)$。故 (22) 右端绝对值至多

$$
 C R^{3-p}\sum_{|z|\le C R}(1+|z|)^{-3p}\min(1,|z|/R)^2
       \le C J_R^2 .                                                       \tag{23}
$$

在 $p=1$，窗内深处的反项行和 $\sum_jC_{ij}^3\asymp\log R$；在 $1<p<3/2$，其为常数量级。由于 $\sum_{i\in D_R}F_i^2\asymp R^{3-p}$，若代入 $\lambda=g/J_R$，未经 (22) 抵消的二阶质量系数乘 $\lambda^2$ 在 $p=1$ 为 $g^2\log R$ 量级，在 $1<p<3/2$ 为 $g^2 R^{3p-3}$ 量级。差分余项在同一替换下至多为 $Cg^2$。这是固定微扰窗先穷竭外盒、再放大 $R$ 的系数计算。格点随机量子化中两种质量重整化的连续构造见 [Gubinelli–Hofmanová](https://arxiv.org/abs/1810.01700)。

相应磁化 Binder 的两个局部系数都没有这个发散。因 $[\lambda]E_\lambda Y^2=0$，由 (21) 有

$$
 3-\frac{E_\lambda Y^4}{(E_\lambda Y^2)^2}
 =24\lambda\sum_{i\in D}F_i^4
  -864\lambda^2\sum_{i,j\in D}F_i^2 C_{ij}^2 F_j^2
  +o_D(\lambda^2).                                                        \tag{24}
$$

两项的系数绝对值在 $D_R$ 分别为 $J_R$ 与 $J_R^2$ 量级，前者加强 Binder 缺口，后者削弱它。这里使用的是在任一有限窗内确实存在的右导数。余项目前没有统一于增大的 $D_R$ 的界，不能由 (24) 将 $\lambda=g/J_R$ 视作已有实耦合展开。

在通常的随机量子化离散中，物理格距为 $R^{-1}$，$\Phi_i=R^{p/2}X_i$，所以物理作用 $gR^{-3}\sum_i\Phi_i^4$ 的格点系数确为 $g/J_R$。对最近邻 Laplacian，Gubinelli–Hofmanová 的定理 5.4 通过相应的全程质量重整化在固定物理 $g>0$ 时得到非零的连通四点。对分数 Laplacian，Duch–Gubinelli–Rinaldi 的定理 1.1 包含 $s=(3-p)/2\in(3/4,1]$ 及正质量，同样给非高斯极限。这两类结果处理按格距选择的软自旋测度。精确的临界硬自旋在 (17) 的冻结端，标记资料跨越两个取极限顺序的比较仍需原模型估计。[最近邻随机量子化，定理 5.4](https://arxiv.org/html/1810.01700) · [分数随机量子化，定理 1.1](https://arxiv.org/html/2303.18112)

对原硬格点，(4) 中标记桥与全部背景的独立性仍缺少对应物。真实根分量的外部颜色携带它的几何信息；给这份信息后的条件交集仍待控制。式 (19)、(22)、(24) 在精确冻结插值上辨认了连通四次项和质量补偿的符号，尚未给出从高斯端到原固定耦合的全程估计。原模型的方差归一化非高斯子列仍待证明。[真实根分量的条件交集与量级要求](overlap-order.md)
