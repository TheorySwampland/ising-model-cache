# 热温差、指数长度和历史泡图的共同幅度

取三维零场最近邻 Ising 无限自由态。记 $q_\beta(n)=G_\beta(ne_1)$，$u_R=\chi_R(\beta_c)$，$B_R=\sum_{Q_R}G_c^2$，$v=\chi(\beta)$，$B(\beta)=\sum G_\beta^2$，$\delta=\beta_c-\beta>0$。用 $\xi=\xi(\beta)$ 表示**轴向指数长度**，$L(\beta)$ 表示 Duminil-Copin–Panis 的锐长度。以下 $R\ge2$，近临界时格点长度的取整只改常数。定义
$$
 H_R=\frac{u_R}{R^{3/2}},\quad P_R=R^{-1/2}\sum_{j\le R}(j+2)q_c(j),
 \quad J_R=H_R^2,\quad t=\delta u_R,\quad V=v/u_R .
$$
MMS 比较、壳求和及 Cauchy–Schwarz 给 $H_R\lesssim P_R\lesssim\sqrt{B_R}$。所有常数均按一条无向边耦合为 $\beta$ 的规范。

## 不需要指数的长度比较

对任意近临界温度有
$$
 v\le C\chi_{\lceil\xi\rceil}(\beta)\le C u_{\lceil\xi\rceil},
 \qquad \mathbb E_{G_\beta/v}|X|^j\le C_j(1+\xi)^j\quad(j>0).       \tag{1}
$$
轴向正转移给 $q_\beta(n)=\int_0^1 x^n\,\mu_\beta(dx)$，测度支撑的上端恰为 $e^{-1/\xi}$。于是 $q_\beta(n+m)\le e^{-m/\xi}q_\beta(n)$。令 $r=\lceil\xi\rceil$，$|x|_\infty\ge 2r$ 时，由 MMS，$G_\beta(x)\le e^{-(|x|_\infty-r)/\xi}q_\beta(r)$。在原点内层留体积 $cr^3$、$|x|_1\le r$ 的点，得到 $r^3q_\beta(r)\le C\chi_r(\beta)$。逐壳求和得 (1)。同理 $B(\beta)\le C B_{\lceil\xi\rceil}$。轴向正转移保留一个真实的前段磁腿，因此端点矩上界没有额外的 $\log\xi$。[正转移](https://arxiv.org/html/1912.07973v4#S5.SS3) · [长度定义和 MMS 比较](https://arxiv.org/html/2404.05700v2#S1)

若 $0<t\le t_0$ 且固定模型常数 $t_0>0$ 足够小，则
$$
                        1+\xi(\beta_c-t/u_R)\ge cR/\sqrt t .           \tag{2}
$$
确实 $v'\le6v^2$ 给 $v\ge1/(6\delta)$。与 (1) 合用，$u_{\lceil\xi\rceil}/u_R\ge c/t$，故 $t_0$ 足够小时 $\lceil\xi\rceil\ge R$。滑动红外界再给 $u_{\lceil\xi\rceil}/u_R\le C(\lceil\xi\rceil/R)^2$。[滑动红外界，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6)

从相反方向有
$$
 \frac{\xi}{R}\le C\left[(V H_R)^{2/3}
                   +\sqrt{V H_R(P_R+V H_R)}\right] .                 \tag{3}
$$
DCP 的锐长度外指数界给 $\xi\le C_0 L(\beta)$，取 $r=\lfloor\xi/(2C_0)\rfloor$ 可用其定理 1.3。由 MMS，
$\sum_{j>R}(j+2)q_\beta(j)\le C v/R$；具体用 $\sum_j(1+j)^2 q_\beta(j)\le C v$，这是对 $\ell^1$ 球壳的下界。又 $v\ge cr^3q_\beta(r)$。DCP 下界的分母在三维至多 $C[v+r(\sqrt R P_R+v/R)]$，所以 $r^3\le Cv[v+r(\sqrt R P_R+v/R)]$，解出 (3)。有界的小 $r$ 可由第一项 $v^{2/3}/R$ 吸收。[DCP 定理 1.3 和式 (1.11)](https://arxiv.org/html/2404.05700v2#S1.SS1)

若取温度使 $v=A u_R$，其中 $A$ 为固定的充分大常数，由 (1) 有 $\lceil\xi\rceil\ge R$。由 (3) 得 $\xi/R\lesssim_A H_R^{2/3}+\sqrt{H_RP_R}$。在仓内 $H_RP_R=O(1)$ 的尺度上，原磁易感率按 $Au_R$ 匹配时，轴向指数长度确实与 $R$ 同阶。这个温度由实际的 $v$ 而非裸温差决定。[既有有限费用尺度的临界结论](../../critical-3d-ising-lorentzian/work/gaussian-scale-orbit.md)

## 温差与泡图在同一幅度上比较

以 $w=\chi(\beta(w))$ 参数化温度。对所有充分大的 $R,v$ 有
$$
             \frac1{6t}\le V\le C\left[\frac{B_R}{t}
                                         +\left(\frac{J_R}{t}\right)^2\right].
                                                                        \tag{4}
$$
特别地 $w=u_R$ 的实际温度满足 $1/6\le [\beta_c-\beta(u_R)]u_R\le C B_R$，没有空间正则变化假设。

证明使用同温真热微分不等式 $w^2\le w B(\beta(w))+\beta(w)B(\beta(w))w'$。$B(\beta(w))/w\to0$，因为任何大球外一根磁腿均受趋零的临界轴值上盖，内球贡献在 $w\to\infty$ 时可忽略。故
$$
 \delta\le C\int_v^\infty \frac{B(\beta(w))}{w^2}\,dw .                \tag{5}
$$
这个积分使用较冷温度的泡图。仅用 $B$ 的单调性无法将其从上换回 $B(\beta(v))$。[有限图微分不等式及无限体积式 (6)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-2/msg/native-offcritical-mass.md)

固定 $R$。若 $w\le u_R$，在 $Q_R$ 外以上界 $C u_R/R^3$ 支付一根磁腿，故 $B(\beta(w))\le B_R+CJ_R$。若 $w\ge u_R$，滑动红外界结合 MMS 得 $G_c(x)\le C u_R/(R^2 |x|_\infty)$ 于 $|x|_\infty\ge R$。在 $R$ 与 $S=R\sqrt{w/u_R}$ 之间平方此界求和，在 $S$ 外以上界 $C u_R/(R^2S)$ 支付一根腿，另一根求和得 $w$。因此
$$
 B(\beta(w))\le B_R+CJ_R\sqrt{w/u_R}\quad(w\ge u_R).
$$
当 $V\ge1$，(5) 得 $t\le C(B_R/V+J_R/\sqrt V)$。当 $V\le1$，先在 $u_R$ 截开积分，得 $tV\le C B_R$，使用 $J_R\lesssim B_R$。解不等式并用 (2) 的热微分下界即得 (4)。因子 $B_R$ 的实际取值与 $R$ 对齐；这里没有证明它能由常数替换。

## 任意趋零的冷侧温差

当 $R\to\infty$ 且 $t_R=\delta_R u_R\to0$，对每个固定 $K>0$，
$$
 \frac{1}{u_R}\sum_{Q_{KR}}(G_c-G_{\beta_c-\delta_R})\longrightarrow0,
 \qquad
 \frac{1}{\sqrt{B_R}}\|G_c-G_{\beta_c-\delta_R}\|_{\ell^2(Q_R)}
                       \longrightarrow0.                            \tag{6}
$$
先取 $K=1$，在固定大 $M$ 的自由盒 $Q_{MR}$ 比较。临界两点与盒内两点的六面反射误差逐点至多 $C u_R/(MR^3)$。盒内从临界至实际温度的损失，由 Lebowitz 逐键热微分受固定个近邻平移的截断磁腿自卷积乘 $\delta_R$ 上盖，两根均截在 $Q_{3MR+2}$。相应 $\ell^1$ 代价至多 $C_M\delta_R u_R^2$，$\ell^2$ 代价至多 $C_M\delta_R u_R\sqrt{B_R}$，后者使用 Young 不等式。原亚临界态从上支配亚临界自由盒；$u_R/R^{3/2}\le C\sqrt{B_R}$。所以两个归一误差均不超过 $C/M+C_M t_R$。先取尺度极限，再令 $M$ 趋无穷。固定 $K$ 用固定倍率比较即可。这个估计加强了先前的固定比例泡图保留。[原六面截断与热降温论证](../../critical-3d-ising-lorentzian/work/marginal-bubble-response.md)

对固定 $k=v_0/R$，$v_0=(1,1,1)/\sqrt3$，(6) 和共同的温和分布尾界使临界、亚临界的归一谱有相同的弱聚点。在正八分体用小立方体平均夹住各自坐标单调的谱密度，故 $\widehat G_\beta(k)/\widehat G_c(k)\to1$。结合 $\chi_\beta^{-1}\le6\delta$，冷侧的归一动能 $u_R[Q_\beta(k)-Q_\beta(0)]$ 与临界 $u_R Q_c(k)$ 相差 $o(1)$，$Q_\beta=1/\widehat G_\beta$。此步适用于非正则尺度。[实动量密度及同切向传递](ym-propagator.md)

## 正则边际支的热响应落在泡图给定的温度带内

再设 $q_c(r)=r^{-3/2}\ell(r)$，$\ell$ 正慢变。此时 $u_R$ 正则变化指数为 $3/2$，由分离二点的旋转切向、Potter 上盖和立方体积分得到 $u_R\asymp R^{3/2}\ell(R)$ 及固定倍率极限。$B_R$ 发散、慢变：固定倍率环的平方质量 $O_K(\ell(R)^2)$，由任意多个固定内二幂环的下界得 $\ell(R)^2=o(B_R)$。DCP 的临界泡图发散也保证下述温度趋临界。[正则变化的二点与空间积分](../../critical-3d-ising-lorentzian/work/endpoint-axial-window.md) · [DCP 定理 1.8](https://arxiv.org/html/2404.05700v2#S1)

固定 $M>4$。对任意 $a_R>0$ 趋零，令 $\beta_+=\beta_c-a_R/u_R$、$\beta_-=\beta_c-B_R^M/u_R$。在这个更热的边缘，由 (4) 得 $V\le C B_R^{1-M}$，同时 $v\to\infty$。取 $s$ 为 $u_s$ 第一次达到 $v$ 的整数半径，则 $u_s\asymp v$，$s\le R$，Potter 给 $s/R\le C_\eta V^{1/(3/2+\eta)}$。在 $s$ 上用 (3) 得 $\xi\lesssim s\sqrt{B_s}\le s\sqrt{B_R}$。再由 (1) 的二阶矩，$v^{-1}\widehat G_\beta(k)\ge1-C(\xi/R)^2$。于是
$$
 0\le u_R[Q_{\beta_-}(k)-Q_{\beta_-}(0)]
       \le C_\eta B_R V^{2/(3/2+\eta)-1}=o(1),                      \tag{7}
$$
其中 $\eta>0$ 选得足够小以使 $(M-1)[2/(3/2+\eta)-1]>1$。这也先给 $\xi/R=o(1)$，使取倒数合法。

$e_\beta(k)$ 表示[热逆谱公式 (2)](ym-propagator.md)中的截肢键四点，$\partial_\beta[Q_\beta(k)-Q_\beta(0)]=\lambda(k)+e_\beta(k)-e_\beta(0)$。由 (6)、(7) 得
$$
 \int_{\beta_-}^{\beta_+}[e_\beta(k)-e_\beta(0)]\,d\beta
                          =(1+o(1))Q_c(k).                           \tag{8}
$$
这里 $Q_c(k)\asymp1/u_R$，区间上的最近邻项乘 $u_R$ 至多 $C R^{-2}B_R^M=o(1)$。因此在同一温度带有实际 $e_\beta(k)-e_\beta(0)\ge c B_R^{-M}$ 的温度。式 (8) 将已知端点上的 $R^{-3/2\pm\epsilon}$ 带在正则支缩窄到过冷端任意 $a_R/u_R$、过热端 $B_R^M/u_R$。其中的带内读数仍含一次逆磁传播子平方，物理四点的正常数需要另证。

## 一种可消去温度迁移误差的慢变幅度

若这个正则分支还满足对于每个固定 $K>0$，
$$
            B_{\lfloor R B_R^{K}\rfloor}/B_R\to1,\qquad
            B_{\lfloor R B_R^{-K}\rfloor}/B_R\to1,                   \tag{9}
$$
则对每个固定 $M>0$，在 $B_R^{-M}\le t\le B_R^M$ 的整个温度带上有
$$
                         B(\beta_c-t/u_R)/B_R\longrightarrow1        \tag{10}
$$
且收敛一致。例如 $\ell(r)=(\log r)^a$、$a>0$ 的标量幅度满足 (9)；这里只用它说明条件覆盖的函数类。

为证，(4) 给 $V\le C B_R^{2+2M}$；(3) 及 $H_R,P_R\lesssim\sqrt{B_R}$ 随即给出 $\xi/R\le C B_R^{3+2M}$。取 $K$ 大于 $4+2M$ 并可再增大，令 $U=\lceil R B_R^K\rceil$。轴向谱给 $q_\beta(n)\le e^{-n/(2\xi)}q_\beta(\lfloor n/2\rfloor)$（奇数取整只会加强）。将 $Q_U$ 外分为二幂环，MMS 的固定倍率比较或滑动红外的壳界给 $\sum_{Q_{2^{j+1}U}}q_c(\lfloor |x|_\infty/2\rfloor)^2\le C2^{3j}B_U$。因此整个外泡图至多 $C B_U e^{-c U/\xi}=o(B_U)$；内泡图用 $B_U$ 上盖。由 (9) 得上极限至多一。下界取 $s=\lfloor R B_R^{-K}\rfloor$，Potter 给 $t u_s/u_R\le C B_R^{M-K(3/2-\eta)}\to0$。由 (6)，$Q_s$ 内的真实亚临界泡图至少 $(1-o(1))B_s$，再用 (9) 即得。全部估计对区间内任意温度列成立。

(10) 使临界与同温泡图之间的幅度误差在此分支消失。剩下的 $B_R$ 因子来自真实热分离概率。由易感率时钟的精确等式，若 $S$ 表示相邻两根在有源并图中分离，
$$
              \delta v=\frac16\int_1^\infty
                     \frac{da}{a^2\Pr_{av}(S)} .
$$
仅知道哪一批热尺度贡献逆谱以及 $B(\beta)\sim B_R$，均未给这个概率或端点位置与 $S$ 的协方差所需的严格估计。正 pin 的质量位移亦不能直接代入该式。[有源热分离的实际时钟](massive-kinetic-clock.md) · [折叠余图所需的另一项屏蔽估计](folded-shell-gain.md)

## 在同一温度带读未截肢的原电流协方差

仍只假定 $q_c(r)=r^{-3/2}\ell(r)$ 正则变化，本节**不用 (9)**。在 $\beta$ 独立抽 $X,Y\sim G_\beta/v$ 及均匀有向格步 $e$，$Z=X+e+Y$。以 $(-X,0)$ 和 $(e,e+Y)$ 各抽一根有源电流，$C$ 为两对源在完整并图中接通。对每个 $M>4$，取 $a_R=1/\log(2+B_R)$，则每个充分大 $R$ 均有一枚实际温度满足
$$
 a_R\le (\beta_c-\beta)u_R\le B_R^M,\qquad
 \operatorname{Cov}_\beta(\cos(k\cdot Z),\mathbf1_C)
                                      \ \ge\ c_M B_R^{-M}.            \tag{11}
$$
式 (11) 是对有界真实观测的绝对振幅；它容许随历史泡图发散而趋零。外端按实际亚临界自由磁腿而非固定宏观源抽样。

首先在近临界温区、$R\to\infty$ 有
$$
               \widehat G_\beta(k)+C \ ge\ c\min(u_R,1/\delta).
                                                                        \tag{12}
$$
写 $q$ 为动量积分变量。ADC 的坐标谱单调性、轴线上 $x^2\widehat G_\beta(xe_1)$ 非减及推论 5.5 给
$$
 \widehat G_\beta(q)\le \widehat G_\beta(\|q\|_\infty e_1)
 \le C[1+(R\|q\|_\infty)^{-2}][\widehat G_\beta(k)+C].
$$
第二步取轴向比较频率 $\|k\|_1$。乘上 $R^3e^{-c R^2|q|^2}$ 在 Brillouin 区积分，三维原点的 $|q|^{-2}$ 可积，得到 $\chi_R(\beta)\le C(\widehat G_\beta(k)+C)$。再取 $r\le R$ 为满足 $\delta u_r\le c_0$ 的最大整数，近临界必有 $r\to\infty$。由 (6) 的有限误差证明选定小常数 $c_0$，得 $\chi_R(\beta)\ge\chi_r(\beta)\ge u_r/2$。相邻 $u_r$ 统一可比，使 $u_r\gtrsim\min(u_R,1/\delta)$。[ADC 命题 5.4、推论 5.5 及 Gaussian 权 (5.28)–(5.30)](https://arxiv.org/html/1912.07973v4#S5.SS3)

在 $B_R^{-M}\le t\le B_R^M$ 时进一步有 $\delta v\le B_R^{1+o(1)}$，误差统一。为证，固定充分大的 $K$，置 $W=u_R B_R^K$，(4) 给 $v<W$。取 $s$ 为 $u_s\ge W$ 的首个半径，正则变化给 $s/R\le B_R^{O_K(1)}$。$B$ 的慢变性与 Potter 界给 $B_s\le B_R^{1+o(1)}$。任一 $w\le W$ 有 $B(\beta(w))\le B_s+C J_s$，这是 (5) 后在 $s$ 的小 $w$ 估计。故 $v\int_v^W B(\beta(w))\,dw/w^2\le C B_s$。尾 $w>W$ 回用 (5) 后在 $R$ 的大 $w$ 上盖，尾积分乘 $v$ 至多 $CV[B_R B_R^{-K}+J_R B_R^{-K/2}]$。既有 $V\le C B_R^{2+2M}$，固定 $K$ 足够大使这一项趋零。因此 (5) 给出上述 $\delta v$ 上盖。这项估计保留缓变的 $o(1)$ 指数，并未把慢变性放大成 (9)。

写 $H(k)=\widehat G_\beta(k)/v$，固定 $7/4<b<2$。当 $a_R\le t\le B_R^b$，(12) 的右端一致发散，由 $\delta v\le B_R^{1+o(1)}$ 得 $H(k)\ge B_R^{-1-o(1)}$。当 $B_R^b\le t\le B_R^M$，(4) 给 $V\le C B_R^{1-b}$。在 (7) 的匹配尺度上取 $\eta$ 小，使 $2(b-1)/(3/2+\eta)>1$；上面得到的 $\xi^2/R^2\le C B_R V^{2/(3/2+\eta)}$ 一致趋零。由 (1)，$H(k)=1-o(1)$。两部分合起来有
$$
             \int_{a_R}^{B_R^M}\frac{dt}{H(k)^2}
              \le B_R^{b+2+o(1)} + (1+o(1))B_R^M = O(B_R^M).
$$
换源给 $e_\beta(k)-e_\beta(0)=6\operatorname{Cov}_\beta(\cos(k\cdot Z),\mathbf1_C)/H(k)^2+6(\varphi(k)-1)\Pr_\beta(C)$，$\varphi(k)=\frac13\sum_j\cos k_j\le1$。把这式代回 (8) 并以 $t$ 积分，左端乘 $u_R$ 有固定正下界。以带内协方差的上确界乘刚证的积分上界，即得 (11)。[真实电流的去截肢公式 (7)](ym-propagator.md)

## 固定宏观频率的绝对值改进

仍在正则边际支，令 $\mathscr D Q=5Q(k)-Q(2k)-4Q(k/2)$、$k=v_0/R$。对每个充分大 $R$，在 $a_R\le t\le B_R^{5/2}$ 内有实际温度和 $k_i\in\{k/2,k,2k\}$ 使
$$
       |\operatorname{Cov}_\beta(\cos(k_i\cdot Z),\mathbf1_C)|
                              \ge B_R^{-3-o(1)} .                   \tag{13}
$$
临界正则谱给 $\mathscr D Q_c/Q_c(k)\to 5-3\sqrt2$，因为正则变化的径向磁核 $|x|^{-3/2}$ 的谱同样正比于 $|k|^{-3/2}$。在过冷端，(6) 给三个归一逆谱与临界值均相差 $o(1)$。在过热端 $t=B_R^{5/2}$，$V\lesssim B_R^{-3/2}$。由 (1) 的四阶矩和反演对称性，$v Q_\beta(k_i)=1+\mathbb E(k_i\cdot X)^2/2+O((\xi/R)^4)$，这里 (7) 的长度估计先给 $\xi/R=o(1)$。$\mathscr D$ 精确消去常数及二次项，故
$$
    u_R |\mathscr D Q_\beta|\le C V^{-1}(\xi/R)^4
       \le C_\eta B_R^2 V^{4/(3/2+\eta)-1}=o(1)
$$
（固定足够小 $\eta>0$）。在两端之间积分热微分，$|\mathscr D\lambda|=O(R^{-4})$。因而归一热积分有固定正下界。

对每个 $k_i$，记 $H_i=\widehat G_\beta(k_i)/v$。在 $a_R\le t\le B_R$ 用 (12) 及 $\delta v\le B_R^{1+o(1)}$ 得 $H_i^{-2}\le B_R^{2+o(1)}$。在 $B_R\le t\le B_R^{5/2}$ 用轴向单一 Poisson 分母和 ADC 推论 5.5 比较 $\widehat G_\beta(\|k_i\|_1 e_1)$ 与 $\widehat G_\beta(k_i)+C$，得到 $H_i^{-2}\lesssim[1+(\xi/R)^2]^2$；加性常数由 (12) 的一致发散吸收。轴频率的单分母见下节 (14) 的 $m^2\gtrsim \xi^{-2}$。再用 $V\lesssim B_R/t$；若 $V$ 未小于一，只大于一固定倍数，匹配半径 $s=O(R)$，同一估计仍成立。故以 $a=1/(3/2+\eta)$ 记有
$$
 \int_{B_R}^{B_R^{5/2}} H_i^{-2}dt
   \le C\int_{B_R}^{B_R^{5/2}}[1+B_R^2(B_R/t)^{4a}]dt
   =O(B_R^3).
$$
$\mathscr D$ 的绝对系数和为十；原热公式中每个 $6(\varphi(k_i)-1)\Pr(C)=O(R^{-2})$ 对积分的总代价趋零。以带内三个真实协方差的最大绝对值乘估出的积分总价，即得 (13)。该二阶空间差分的系数异号，故 (13) 给的是绝对值。式 (11) 保留了正号。

## 跟随原磁腿半高点的择一

下述变换只读**轴向**频率，不依赖正则变化。令实际易感率 $w\to\infty$，$H_w(k)=\widehat G_{\beta(w)}(ke_1)/w$，$\lambda=2(1-\cos k)$，$l_w^2=\mathbb E_{G_\beta/w}|X|^2$。在每个亚临界温度，用横向零动量处的轴向转移谱，以每个 Poisson 核在零频的贡献作概率权。若 $E$ 为时间能量，置 $m^2=2(\cosh E-1)$；零格距接触对应 $m^2=\infty$。这给出
$$
 z=\frac{m^2}{m^2+\lambda},\qquad H=\mathbb E z,\qquad
 -\partial_{\log\lambda}H=H(1-H)-\operatorname{Var}z,\qquad
 \mathbb E(1/m^2)=l_w^2/6.                                         \tag{14}
$$
$\sum_{a\in\mathbb Z^2}G_\beta((a,n))$ 由 MMS 与 $q_\beta(j)\le e^{-j/\xi}$ 从上受依赖温度的多项式乘 $e^{-n/\xi}$ 控制，故该谱 $E\ge1/\xi$，$m^2\ge\xi^{-2}$。Poisson 核的正法向频率与零频之比即为 $z$。最后一式比较 $k=0$ 的二阶展开，使用坐标置换对称性和亚临界指数可和。[轴向谱的原格构造](massive-momentum-window.md)

固定 $h\in(0,1)$。在所有大 $w$，$H_w=h$ 在 $0<k<\pi/2$ 有唯一解；$H_w(0)=1$，而固定 $k>0$ 时红外上界给 $H_w(k)\to0$，(14) 给出严格单调性。记该处的 $n_w=\lambda^{-1/2}$、$W=\operatorname{Var}z/[h(1-h)]$，并写 $b_w=\mathbb E_w[\cos(k Z_1)\mid S]-\mathbb E_w\cos(k Z_1)$，$S=C^{\rm c}$。亚临界的局部可微性及 (14) 允许隐式微分。对固定 $k$，时钟公式给 $\partial_{\log w} H_w=\varphi(k)H_w^2-H_w+b_w$，其中 $\varphi(k)=1-\lambda/6$。沿此等高线遂有
$$
 \frac{d\log n_w}{d\log w}=
   \frac{1+\lambda h/[6(1-h)]-b_w/[h(1-h)]}{2(1-W)}.                \tag{15}
$$
这里 $0\le W<1$，有限正能量核给 $\mathbb E[z(1-z)]>0$。上盖 $h w=\widehat G_{\beta(w)}(ke_1)\le C\chi_{\lceil n_w\rceil}(\beta_c)$ 来自 ADC 单调性和 Gaussian 小频窗积分，也见[未放大端点响应的上盖](ym-propagator.md)。因此 $\liminf\log n_w/\log w\ge1/(3-p_*)$；(5) 后的泡图比较给 $B(\beta(w))\le C B_{\lceil n_w\rceil}$。

例如 $p_*=3/2$、$h=1/2$，在任意晚的易感率之后，存在实际时刻满足 $W\ge1/8$ 或 $-b_w\ge1/32$。否则 (15) 将给尾部 $d\log n_w/d\log w\le 9/14+o(1)<2/3$。后一支通过 $\Pr(S)=w'/(6w^2)\gtrsim1/B(\beta(w))$ 给正的实际协方差至少 $c/B_{\lceil n_w\rceil}$。前一支也只需一个附加的二点读数：在同温度将 $\lambda$ 加倍，则 $H_w(2\lambda)$（以 $\lambda$ 作自变量）为 $\mathbb E[z/(2-z)]$。在 $z=1/2$ 的切线以上，其逐点余量为 $2(z-1/2)^2/[(3/2)^2(2-z)]$；故 $H_w(2\lambda)-1/3\ge W/9$。这里临界尺度按真实半高点选择。对任意 $p_*>1$，只要 $W_0<(p_*-1)/2$，同理可以取某个 $b_0>0$，使 $W\ge W_0$ 或 $-b_w\ge b_0$ 在任意晚的时刻发生。

尤其若能够独立控制 $\xi/l_w\le A$ 于所有充分大的 $w$，在轴频率接近零处可去掉前一支。由 (14)，
$$
 1-h\ge\frac{\lambda l_w^2}{6(1+\lambda\xi^2)},\qquad
 W\le\frac{\sup(1-z)}{h}\le\frac{\lambda\xi^2}{h}.
$$
先固定 $h<1$ 足够接近一，便有 $\lambda\xi^2\le 12 A^2(1-h)$，使 $W$ 统一小于任一预定 $0<W_0<(p_*-1)/2$。此时 (15) 保证一列原温度的协方差至少 $c_{h,p_*}/B_{\lceil n_w\rceil}$。纯质量极点的 $W$ 为零；在四维自由场典型 $w\asymp n_w^2$ 的增长处，(15) 的基准斜率 $1/2$ 正好允许 $b_w=0,W=0$。

## 正则边际支的移动低频正下界

在正则边际支还能得到**无需两长度比先验**的改进。给每个实际易感率 $w$ 取 $s=s(w)$ 为 $u_s\ge w$ 的首个整数半径。沿一列 $w\to\infty$，存在显式选择的轴频率 $k=k(w)$，使
$$
 [2(1-\cos k)]^{-1/2}\asymp s(1+H_s),\qquad
 \operatorname{Cov}_{\beta(w)}(\cos(kZ_1),\mathbf1_C)
                    \ge \frac{c}{B_s(1+J_s)}.                       \tag{16}
$$
上一节空间变量 $Z_1=X_1+e_1^{\rm step}+Y_1$ 为两外端的有向法向位移。$s$ 用原临界磁化率与实际温度匹配，$k$ 随同温磁腿选择；(13) 的结论则是在每个预定 $R$ 只检三枚固定频率。

为证，$u_s\sim w$ 且 $s(w)$ 在 $w$ 的正则变化指数为 $2/3$。$P_s\asymp H_s$ 来自端点的指数与慢变和。故 (3) 在实际磁化率 $w$ 给 $\xi\lesssim s(1+H_s)$。另一方面 $w/2\le u_{\lceil 2l_w\rceil}$；因 $u_s\sim w$ 且 $u_{cs}/u_s\to c^{3/2}$，选小的固定 $c$ 得 $l_w\ge c's$。设 $a(w)=s(w)(1+H_{s(w)})$，它正则变化指数同为 $2/3$。选固定大 $K$，以
$$
 n(w)= K\left[1+\frac23\int_{w_0}^w a(y)\,\frac{dy}{y}\right],
 \qquad \lambda=2(1-\cos k(w))=n(w)^{-2}
$$
确定探针。按正则变化换元 $y=wz$、用 Potter 界在 $z\downarrow0$ 控制积分，可得 $n(w)\sim K a(w)$，$d\log n/d\log w\to2/3$（分段定义的半径在交换点取几乎处处导数即可）。因此 $1-z\le\lambda\xi^2\le C/K^2$ 对同一真实谱的每一能量成立。置 $d=1-H_w(k(w))$、$W=\operatorname{Var}z/(Hd)$；由 (14) 得
$$
 d\asymp\lambda l_w^2\ge c_K/(1+J_s),\qquad
 W\lesssim K^{-2},\qquad \lambda/d\to0 .
$$
因为 $\operatorname{Var}z\le\mathbb E(1-z)^2\le d\sup(1-z)$。按真实时钟沿此频率对 $d$ 求导，得到
$$
 \frac{d\log d}{d\log w}
 =H\left[1-2\frac{d\log n}{d\log w}(1-W)\right]
     +\frac{\lambda H^2}{6d}-\frac{b_w(k(w))}{d}.                   \tag{17}
$$
取定足够大 $K$，右边第一项在尾部小于 $-1/4$，第二项趋零。另一方面 $1+J_{s(w)}=w^{o(1)}$。若全部充分晚的时刻均有 $-b_w(k(w))/d<1/8$，积分 (17) 将迫使 $d$ 至少按固定负幂衰减，与上述下界矛盾。因此任意晚的时刻以后都有 $-b_w(k(w))\ge d/8$。在 $w\sim u_s$ 处用 $B(\beta(w))\le C B_s$ 和 $\Pr(S)\gtrsim1/B(\beta(w))$，以及恒等式 $\operatorname{Cov}(\cos(kZ_1),\mathbf1_C)=-\Pr(S)b_w$，即证 (16)。

固定足够大的常数 $A,D$ 后，还可在每个充分大的 $w_1$ 后的区间 $[w_1,A w_1(1+J_{s(w_1)})^D]$ 中找到上述时刻。否则 (17) 给出全段 $d\log d/d\log w\le-c_1<0$。而正慢变函数 $1+J_{s(w)}$ 的 Potter 界给 $d(w_2)\ge c_K C_\eta^{-1}(1+J_{s(w_1)})^{-1}(w_2/w_1)^{-\eta}$。用 $d(w_1)\le1$，取 $\eta<c_1/2$，再固定 $D>2/c_1$ 和充分大的 $A$ 即矛盾。

在该正则支 $J_s=o(B_s)$，所以 (16) 比 $B_s^{-2}$ 大一个发散因子；当 $1+J_s=B_s^{o(1)}$ 时，得到 $B_s^{-1-o(1)}$。例如轴向幅度如 $(\log\log s)^a$，$a>0$，便满足后一条件。若只有 $q_c(s)=s^{-3/2+o(1)}$，仍可用 (15) 的半高点择一；(16) 的选频需要可匹配的正则磁长度。上述正量仍按两根融合的亚临界实际源读取，且保留一个历史泡图费用。还缺将选择偏置压低的独立上盖，或把这个分离偏置支付到同一临界宏观四点的比较。

只需在预选的谷值 $s_j\to\infty$ 有 $1+J_{s_j}=B_{s_j}^{o(1)}$，即能在那里使用最后这个近逆泡图结论。具体地，自 $w_1=u_{s_j}$ 出发，用 (17) 后的有限区间选择时刻 $w$。$s(w)/s_j$ 至多是 $2+J_{s_j}$ 的一个固定幂，乘固定常数。对 $1+J$ 和 $B$ 各用 Potter 界可得 $1+J_{s(w)}=B_{s_j}^{o(1)}$、$B_{s(w)}=B_{s_j}^{1+o(1)}$。因此每个指定谷值后都有一项正的原电流读数至少 $B_{s_j}^{-1-o(1)}$。这个选择不要求峰值也满足该条件。

一种可由正质量谱实现的振荡轴向幅度是，在 $r\ge e$ 置 $Y=\log r$，
$$
 \ell(r)=\log(e+Y)\exp\!\left[Y^{1/2}(1+\sin Y^{1/4})\right].
$$
$\partial_Y\log\ell(e^Y)\to0$，故它正慢变并趋无穷。为检查可实现性，只作连续三维协方差对照，
$$
 C(x)=\frac1{|x|}\int_0^{e^{-1}}e^{-m|x|}m^{-1/2}\ell(1/m)\,dm
         \sim \sqrt\pi\,|x|^{-3/2}\ell(|x|).
$$
最后一步换元 $a=m|x|$，再以 Potter 界结合 $e^{-a}a^{-1/2}$ 控制积分。此核是 Yukawa 协方差的正混合。在连续比较场可把 $B_R$ 的内截断固定在 $|x|=1$，远端增量与 $\int_1^R \ell(r)^2dr/r$ 同阶，$J_R\asymp\ell(R)^2$。沿 $\sin Y^{1/4}=-1$ 的谷值，$\log(1+J_R)=O(\log\log Y)$，而前一峰与此谷的横坐标之比趋一，峰旁一个单位 $Y$ 窗口已使 $\log B_R\ge c\sqrt Y$。沿 $\sin Y^{1/4}=1$ 的峰值，所有更早的幅度至多当前幅度，当前值附近一个单位 $Y$ 窗口亦有同阶幅度；所以 $\log J_R/\log B_R\to1$。该比较展示了为何在 (16) 单独保留当前区域的 $J_s$ 有效。原模型是否具有这类谷值尚无证明，比较场也没有提供原 Ising 温度流。

## 用实测热长度选频的无正则性平均

最后可按真实指数长度直接选频。在所有 $p_*>1$ 的分支，存在任意大的固定 $K$ 所对应的移动频率 $k_w$，使 $1/k_w\asymp K(1+\xi_w)$，记 $d_w=1-H_w(k_w)$，有
$$
 \liminf_{W\to\infty}\frac{1}{\log(W/w_0)}
       \int_{w_0}^{W}\frac{-b_w(k_w)}{d_w}\,\frac{dw}{w}
    \ \ge\ \frac{p_*-1}{3-p_*}-\frac{C}{K^2}.                       \tag{18}
$$
这是对有界位移 $1-\cos(k_w Z_1)$ 的选取偏置，归一量为同温单腿的 $1-H_w$。在端点 $p_*=3/2$，第一项为 $1/3$。比较[实际动能钟的二次矩版本 (4)–(6)](massive-kinetic-clock.md)。

令 $n(w)$ 为 $1+\xi_w$ 的向上二幂取整再乘 $K$，$\lambda=1/n(w)^2$。在每段恒定的 $n$ 上 (17) 给
$$
 \frac{d\log(n^2d_w/w)}{d\log w}
     =H-1+\frac{\lambda H^2}{6d_w}-\frac{b_w}{d_w}.
$$
由 (14)，$1-z\le K^{-2}$、$1-H=O(K^{-2})$、$\operatorname{Var}z/[H(1-H)]=O(K^{-2})$，而 $n^2d_w\asymp l_w^2$。$l_w^2\gtrsim w$ 由半份磁质量在 $O(l_w)$ 内及红外上界得到，故 $\int_{w_0}^\infty(\lambda/d_w)\,dw/w<\infty$。

在 $n$ 向上跳变时，固定温度从旧频率连续变到新频率。沿该单步有
$$
  \frac{\partial\log(n^2d)}{\partial\log n}
        =2[1-H(1-\operatorname{Var}z/(H(1-H)))]\le C/K^2 .
$$
旧的 $n$ 在此过渡时仍至少为 $K\xi_w$。确实 $\xi_w$ 单调非减且从左连续：由 GKS 轴向超乘性，$1/\xi_\beta=\inf_j[-\log q_\beta(j)]/j$ 是连续函数族的下确界，故上半连续且随 $\beta$ 单调非增。在可能的右跳点用该温度自身的谱插入连续过渡，单个点不影响时钟积分。任意有限亚临界温区内只经过有限多个不同二幂。对所有跳变计费至多 $(C/K^2)\log(n(W)/n(w_0))$。而 $\xi_W\lesssim W$：锐长度内 DCP 及红外界给 $q_\beta(r)\gtrsim r^{-2}$，壳求和得 $L(\beta)\lesssim w$，再用 $\xi\lesssim L$。由于 $H-1\le0$，上述恒频积分和跳变预算共给
$$
 \int_{w_0}^{W}(-b_w/d_w)\,d\log w
   \ge \log(l_W^2/W)- (C/K^2)\log W-O_{w_0,K}(1).
$$
$w/2\le u_{\lceil 2l_w\rceil}$ 与 $u_r\le C_\eta r^{3-p_*+\eta}$ 给 $\liminf\log(l_w^2/w)/\log w\ge(p_*-1)/(3-p_*)$，于是有 (18)。

取 $K$ 足够大，(18) 保证一列时刻 $w$ 的 $-b_w\ge c_{p_*}d_w$。令 $s$ 仍为 $u_s\ge w$ 的首个半径，使用 $B(\beta(w))\le C B_s$，得到正的实际观测
$$
 \operatorname{Cov}_{\beta(w)}(\cos(k_w Z_1),\mathbf1_C)
      \ \ge\ c_{K,p_*}\Pr_w(S)\frac{l_w^2}{(1+\xi_w)^2}
      \ \ge\ \frac{c'_{K,p_*}}{B_s}\frac{l_w^2}{(1+\xi_w)^2}.        \tag{19}
$$
所以若要在非正则分支将这一正下界提高至逆泡图，足够在承担 (18) 正偏置的一列时刻证明二阶矩长度与指数长度之比有正下界。若按非负权 $( -b_w/d_w)_+\,dw/w$ 选择时刻，(18) 还给出了这类时刻的未归一总质量。现有估计允许很轻的长距离谱权增大指数长度；(19) 中保留的比值可以直接区分由这类细尾付费的记录。即使得到逆泡图，仍须估计同一温度相邻根选择如何传到临界磁化四点。
