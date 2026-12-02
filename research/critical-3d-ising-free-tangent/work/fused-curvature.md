# 逆协方差曲率的融合四点恒等式

取三维零场各向同性最近邻 Ising 自由态，耦合为 $\beta_c$。逆协方差在三个动量上的二阶差分可以在原自旋上精确写成一组三根融合的四点累积量。差分同时消去质量和最近邻动能。下面另给固定宽度的三个频带版本，在切向只须协方差按分布收敛。

## 单点条件恒等式

记 $N_x$ 为 $x$ 的六个邻居，$S_x=\sum_{i\in N_x}\sigma_i$，$t=\tanh(2\beta_c)$，$m_x=\tanh(\beta_c S_x)$。使用 SPDE 单元已推导的三次条件涨落

$$
\begin{aligned}
A_x&=5+t^2\sum_{\{i,j\}\subset N_x}\sigma_i\sigma_j,\\
C_x&=t^2\sum_{\{i,j\}\subset N_x}\sigma_x\sigma_i\sigma_j
       -\frac{t^3}{4}\sum_{\{i,j,k\}\subset N_x}\sigma_i\sigma_j\sigma_k,\\
E_x&=C_x+5\sigma_x-\frac{5t}{2}S_x=A_x(\sigma_x-m_x).
\end{aligned} \tag{1}
$$

$A_x\ge5-3t^2>0$。给定其余自旋取条件期望，得到 $\langle E_x\sigma_y\rangle=\nu\mathbf1_{x=y}$，其中 $\nu=\langle A_x(1-m_x^2)\rangle>0$。这些结论也逐项成立于每个边长至少五的立方环面。[三次条件涨落及 (1) 的验证](../../critical-3d-ising-spde/work/cubic-equation.md)

对每个三元组写 $:\!\sigma_i\sigma_j\sigma_k\!:=\sigma_i\sigma_j\sigma_k-G(i-j)\sigma_k-G(i-k)\sigma_j-G(j-k)\sigma_i$。以同一系数把 $C_x$ 中的每项替成这个三次式，所得记为 $W_x$，令 $U(z)=\langle W_0\sigma_z\rangle$。于是 $U$ 是 (1) 两类三元组按原系数取和的 $\kappa_4(i,j,k,z)$，重复指标也使用原 Ising 累积量。减掉的线性项支撑在原星上。立方对称让六个邻居的系数相同，故存在确定的实数 $a,b$ 使

$$
 E_x=W_x+(B\sigma)_x,\qquad
 \widehat B(k)=a+b\lambda(k),\qquad
 \lambda(k)=2\sum_{j=1}^3(1-\cos k_j).
$$

因此在整个 Brillouin 区有谱测度恒等式

$$
 \widehat U+ (a+b\lambda)\widehat G=\nu\,dk. \tag{2}
$$

这里 $dk$ 为归一 Haar 测度。以 $G(k),U(k)$ 简记两个测度相对于 $dk$ 的密度时，$Q(k)=1/G(k)$ 满足 $\nu Q=a+b\lambda+QU$。离开零动量的点值使用同一版本的谱密度，$U(k)$ 可由 (2) 连续延拓到 $G(k)$ 有连续版本的开集。在有限环面，$dk$ 换成均匀计数测度，所有等式在每个允许动量成立。对未证明存在点值的谱测度可以直接使用下文的频带公式。

## 同尺度的三个动量

在 $k_n=2^{-n}(1,1,1)/\sqrt3$ 上记 $Q_n=Q(k_n)$，$U_n=U(k_n)$，$\lambda_n=\lambda(k_n)$。令

$$
 \gamma_n=\frac{\lambda_{n-1}-\lambda_n}{\lambda_n-\lambda_{n+1}}\longrightarrow4,\qquad
 L_n F=(1+\gamma_n)F_n-F_{n-1}-\gamma_n F_{n+1},\qquad D_n=L_n Q.
$$

$L_n$ 精确消去 $1$ 和 $\lambda$，因而

$$
 \frac{D_n}{Q_n}
 =\frac{(1+\gamma_n)Q_n U_n-Q_{n-1}U_{n-1}-\gamma_nQ_{n+1}U_{n+1}}{\nu Q_n}. \tag{3}
$$

有限环面上任选三个允许的同方向非零动量，按相应 $\lambda$ 节点计算系数即可。式 (3) 没有用 $|k|^2$ 代替格点动能，因而即使 $a,b$ 对主项的贡献很大，消去仍然精确。[三个动量的二点判据](three-momentum.md) 给出全高斯反设下 $\limsup D_n/Q_n\ge5-3\sqrt2$ 的条件推论，使用那里列出的二点输入与一倍率条件定理。两篇的归一差分相差 $(\gamma_n-4)(1-Q_{n+1}/Q_n)=o(1)$，因为相邻比在该稿的二点比较下有界。式 (3) 将同一常数转给原模型的有号融合四点组合。要排除该反设，右端的严格较小上界就够了。单独的块 Binder 缺口所测试的四根均在宏观尺度上平均。(3) 的三根处在同一微观星上，且还有一次逆传播子乘法。

还有一个微观接触需要保留。式 (2) 给 $U(k)+aG(k)=\nu-b\lambda(k)G(k)$。若 $\chi_R/R^2\to0$ 且 $G(p/R)\asymp_p\chi_R$，固定非零动量 $p$ 上的右端趋于 $\nu$。这个常数密度对应位置空间的点接触，乘上 $Q$ 后产生 $\nu Q$，足以贡献全部曲率。只估计去掉接触后的远距融合余项不能支付 (3)。

在一倍率条件失败时，$\chi_R/R^2\to0$ 实际上自动成立。若有一列 $L\to\infty$ 使 $\chi_L/L^2\ge c>0$，滑动红外界 $\chi_L/L^2\le C\chi_R/R^2$ 对每个 $R\le L$ 给出全尺度下界。配合 $\chi_R\le C'R^2$ 即有 $\chi_{KR}/\chi_R\ge c' K^2$，取固定的大二幂 $K$ 得一倍率条件，矛盾。因此上面的接触贡献就在需要排除的分支出现。[Aizenman–Duminil-Copin，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6)

这项消去也能直接在 Hilbert 空间里核对。令 $\Pi$ 为向所有单自旋闭线性张成空间的正交投影，$H_x=(1-\Pi)E_x=(1-\Pi)W_x$。对 $x\notin \{y\}\cup N_y$，$E_y$ 可由 $x$ 以外的自旋测得，(1) 的条件中心化给出 $\langle E_x E_y\rangle=0$。故 $\widehat{\langle E_0E_z\rangle}=a'+b'\lambda$。在环面每个动量处，$E$ 对归一单动量自旋的回归所贡献的谱密度恰为 $\nu^2Q$，于是

$$
 S_H(k)=a'+b'\lambda(k)-\nu^2 Q(k),\qquad L_n S_H=-\nu^2 D_n. \tag{4}
$$

无限格点的同一结论在谱密度意义成立。对有限系数列 $v$，条件恒等式和 $E$ 的有限协方差程给出 $\nu\|v\|_2^2=\langle E(v),\sigma(v)\rangle\le C\|v\|_2\|\sigma(v)\|_2$（复系数取共轭内积）。因而 $\widehat G\ge c\,dk$。在单自旋谱表示 $L^2(\widehat G)$ 中，$\Pi E_0$ 是 $\nu\,dk/d\widehat G$，由它和每个平移自旋的内积直接识别。其谱测度是 $\nu^2Q\,dk$，可能的奇异部分上密度取零。式 (4) 精确指定要控制的三次涨落及动量差分。该涨落的总方差还含有格距量级的贡献，其大小不能单独控制 (3)。

## 三个固定宽度的频带

取三个非负 $C_c^\infty$ 函数 $\psi_i(p)$，每个对 $d^3p$ 积分为 $1$，支撑于严格依次分离的 $|p|^2$ 正区间。将它们按 $p=Rk$ 缩入格点动量区，用 $\psi_{i,R}$ 表示相对于 $dk$ 已归一化的权。记

$$
 g_i=\int\psi_{i,R}\,d\widehat G,\quad
 s_i=R^2\frac{\int\psi_{i,R}\lambda\,d\widehat G}{g_i},\quad
 u_i=\int\psi_{i,R}\,d\widehat U .
$$

任取共同的协方差密度归一量 $h_R>0$。由 (2) 的频带积分，$\nu h_R/g_i=a h_R+b h_R s_i/R^2+h_Ru_i/g_i$。以 $i=1,2,3$ 作行指标，得到两个消去局域项的精确行列式

$$
 \det[\,1,s_i,h_R/g_i\,]=\nu^{-1}\det[\,1,s_i,h_R u_i/g_i\,]. \tag{5}
$$

设某子列上的归一化协方差在这些频带收敛到径向密度 $F(|p|^2)>0$。具体指所有频带光滑权的 $g_i/h_R\to\int\psi_i(p)F(|p|^2)\,d^3p$，也适用于将权乘上 $|p|^2$。频带上 $R^2\lambda(p/R)\to|p|^2$ 一致。假设 $F$ 是 Stieltjes 函数，可以包含非负常数，即位置空间里的白噪声接触项。置 $P=1/F$ 并分别用概率密度 $\psi_i F/\int\psi_iF$ 抽取独立动量，令 $T_i$ 为其平方长度。(5) 的第 $i$ 行趋于 $(1,\mathbb ET_i,\mathbb EP(T_i))$。行列式对各行线性，其极限为

$$
 \mathbb E\det[\,1,T_i,P(T_i)\,]. \tag{6}
$$

Stieltjes 表示 $F(t)=c+\int (t+v)^{-1}\mu(dv)$ 给出 $F F''\ge 2(F')^2$，由 Cauchy–Schwarz 作用于 $(t+v)^{-1/2},(t+v)^{-3/2}$ 即得。若 $\mu\ne0$，等号恰要求 $c=0$ 且 $\mu$ 集中在一个点。因此 $P$ 或者仿射，或者在正半轴严格凹。仿射情形含有纯接触，也含有单独的任意质量自由极点。由于 $T_1<T_2<T_3$，严格凹时 (6) 中的行列式逐样本严格为负，仿射时为零。同一组三个频带可以检出任一这样的非仿射切向，包括白噪声叠加一个非零权重极点。定号源于极限的 Stieltjes 性，这里没有假定格点上的一般径向频带具有相同的符号。

三频带结论只辨别非仿射，与 (3) 所引用的点值常数分开使用。各个动量都避开原点，若容许额外的零动量原子，需要从别的输入排除。在本问题的块归一化下，滑动红外界 $\chi_{KR}\le C K^2\chi_R$ 给出切向大球的协方差质量至多 $C'K^2$。零动量原子对应位置空间的正常数协方差，叠加在非负 Stieltjes 核及位置接触上会贡献 $cK^3$，因此其权重为零。[滑动红外界，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6)
