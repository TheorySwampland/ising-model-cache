# 从两端的磁权估计同一分量在厚壳中的站数

设三维最近邻零场临界自由态满足 $q(r)\asymp r^{-3/2}\ell(r)$，其中 $\ell>0$ 慢变。记 $u_R=\sum_{Q_R}G$、$h_R=u_R/R^3$、$J_R=u_R^2/R^3$、$B_R=\sum_{Q_R}G^2$。取闭壳 $A=Q_{2R}\setminus Q_{\lfloor R/4\rfloor}$，内端 $x\in Q_{\lfloor R/4\rfloor}$，外端 $y\in Q_{9R}\setminus Q_{2R}$。记 $\mathbb P_{x,y}$ 为原双零源整数电流条件于 $x\leftrightarrow y$ 的律，$K$ 为含两端的整个并分量，$N_A=|K\cap A|$。固定 $0<\eta<1/2$，置 $W_R=(1+B_{CR})^2[\log(2+R)]^{3/2+\eta}$，其中 $C\ge1$ 固定。

对于任意固定 $M>0$，所有大 $R$、近临界的真实无序侧耦合 $\beta=\beta_c e^{-v}$、整数 $n\ge1$，有
$$
 \mathbb P_{x,y}(N_A\le n)\le C_M R^{-M}
    +C_M W_R \exp\!\left(Cvn-\frac{c R}{1+L(\beta)}\right).          \tag{1}
$$
这里 $L$ 是冷侧锐长度。可先给定目标误率 $0<\delta<1/2$，取 $t=1+\log(W_R/\delta)$、$b=\lfloor R/(K_0t)\rfloor$，$K_0$ 固定充分大。当 $b$ 充分大时，以至少 $1-\delta-C_MR^{-M}$ 的条件概率有
$$
 N_A\ge c\frac{t\,u_b}{(1+B_b)(1+J_b)}
 \ge c_\eta\frac{u_R}{(1+B_{CR})(1+J_R)t^{1/2+\eta}}.               \tag{2}
$$
式中常数可依 $M,\eta$ 及固定几何，统一于两端的位置。若 $\ell(r)=(\log r)^\alpha$ 且 $\delta$ 固定，或 $\delta=(\log R)^{-a}$、$a>0$ 固定，第二式的 $t^{1/2+\eta}$ 可直接取 $\sqrt{1+\log\log R}$，常数可依 $\alpha,a$。这里使用了同一分量在厚壳内部的许多不同格站，只向这些已见的站收取一次逐站估计的费用。

## 在闭壳中标一站，再去掉标记

令 $A_0=Q_{\lfloor 3R/2\rfloor}\setminus Q_{\lfloor 3R/4\rfloor}$。对 $z\in A_0$，立方 $D_z=z+Q_{\lfloor R/16\rfloor}$ 含于 $A$，到 $x,y$ 的距离均至少 $cR$。只将 $D_z$ 的内部键降到 $\beta$。固定原双真空中 $z$ 的整个分量，以每条内键每色的零、正偶、奇类别为记录。单色非零类别的权为 $\cosh J-1$ 或 $\sinh J$；对于 $\beta\ge\beta_c/2$，它们由 $\beta$ 升到 $\beta_c$ 的比至多 $e^{Cv}$。当 $|K_z\cap D_z|\le n$ 时，至多 $6n$ 根改过的键可在该分量中为正。其余图与全图的无源配分比在减弱耦合时由 GKS 增加。于是该薄记录在原图的概率至多是改键图中的 $e^{Cvn}$ 倍。可在有限自由盒先作此比较再耗尽；根在临界双真空几乎必有限，也可由下引穿环上盖从每个固定内盒令外半径趋无穷取得。[完整无源根的记录及热比较 (1)–(3)](magnetic-annulus-guard.md#自由删域中的双真空)

在改键图将 $x,y,z$ 三点同簇概率用三条改键磁腿的乘积上盖。$x,y$ 腿不超过 $C h_R$。从 $z$ 起反复平移真实冷锐长度的出口见证，达到 $cR/(1+L(\beta))$ 次前都在 $D_z$，每次行和至多 $1/2$；最后的端点至 $x$ 或 $y$ 仍有宏距，末腿由 $C h_R$ 支付。若见证太大，一次不切即可。由 $G(x,y)^2\asymp h_R^2$，得到
$$
 \mathbb P_{x,y}\{z\in K,\ |K\cap D_z|\le n\}
       \le C h_R\exp\!\left(Cvn-\frac{cR}{1+L(\beta)}\right).        \tag{3}
$$
相同估计容许在 $A$ 内作固定比例的缩放。[有限图的同簇三访圈 (3)](../../critical-3d-ising-lorentzian/work/vacuum-multiple-disk.md#用一条圈控制同一分量的多点访问)

每条 $x$ 到 $y$ 的并图路径必到 $\partial Q_R$，以该面的一站 $w$ 为锚，$w+Q_{\lfloor R/16\rfloor}\subset A_0$。取半径 $R$ 对应的原热保护温度，其 $k_R\ge c_{M,\eta}u_R/W_R$、$v_R k_R\le1$、$\exp[-cR/(1+L)]\le C_M R^{-M-4}$。对面的 $O(R^2)$ 站用 (3)，可见
$$
                \mathbb P_{x,y}(|K\cap A_0|<k_R)\le C_M R^{-M}.        \tag{4}
$$
薄壳 $N_A\le n$ 若未落入 (4)，至少提供 $k_R$ 个不同的 $z\in K\cap A_0$，且每个都有 $|K\cap D_z|\le n$。把 (3) 在 $A_0$ 求和再除以 $k_R$，其确定前因子至多 $CR^3 h_R/k_R\le C_MW_R$，即得 (1)。第一轮在较小的中心壳数站，为第二轮增大温度见证的长度留出了空间，两轮使用同一双真空分量。

令 $\chi(\beta)=u_b/(1+J_b)$；随 $b\to\infty$ 这个水平趋于无穷。真实热长度估计给 $1+L(\beta)\le Cb$ 及 $v\le C(1+B_b)(1+J_b)/u_b$。在 (1) 的指数中可用 $Cvn\le cR/[2(1+L)]$，故 $n$ 的允许量含有 $t$ 倍。选足 $K_0$ 即可使剩余指数支付 $C_MW_R/\delta$。给两次 Potter 界分别预留小指数，$u_b/u_R\gtrsim (b/R)^{3/2+\eta/3}$、$1+J_b\lesssim(1+J_R)(R/b)^{\eta/3}$，即得 (2)。正对数幂的情形下 $b\asymp R/(1+\log\log R)$，$\ell(b)\asymp\ell(R)$，可用相同的固定对数振幅而无需 Potter 损失。[真实温宽和锐长度的选取](magnetic-annulus-guard.md#自由删域中的双真空) · [同温泡对温差的积分上盖 (4)–(5)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md#温差与泡图在同一幅度上比较)

## 在原双真空中计带两枚面片的薄簇

设 $S_-\subset Q_{R/4},S_+\subset Q_{9R}\setminus Q_{2R}$ 是边长与 $R$ 同阶的两张方片。任取 $a>0$。若有一枚分量在两片都至少占 $aR^2h_R$ 站，且其壳站数不超过 $n$，则按该簇所有跨片站对计数，每份这类记录至少贡献 $(aR^2h_R)^2$。各端对的原同簇概率恰是 $G(x,y)^2$。从而在原来的两份普通无源电流中，
$$
 \Pr(\exists K:\ |K\cap S_\pm|\ge a R^2h_R,\ N_A(K)\le n)
       \le C a^{-2}\sup_{x\in S_-,\, y\in S_+}\mathbb P_{x,y}(N_A\le n). \tag{5}
$$
该上盖同样适用于有四个分离大足迹的同一分量，只须保留一内一外两枚端片。[原双真空的宏观四端与薄穿越 (1)](vacuum-shell-crossing.md)

若薄穿越的原概率有固定正下盖、$N_A\le C u_R d_R^{1/4}$，则 (1)、(5) 对每个实际无序侧温度都迫使 $R/(1+L(\beta))\le C[1+\log W_R+v u_Rd_R^{1/4}]$。这里可以直接代实际测得或独立证明的热长度；(2) 所用的一般热估计仍容许相当大的 $(1+B_b)(1+J_b)$。故已排除体积小于 (2) 的四端宏簇以正常数频率出现，尚缺把所付泡图与热宽提高到能够排除 $o(u_R)$ 的强度。

## 整壳同时减键与真实热长的费用

把 $A$ 中两端都在壳内的全部键同时降至 $\beta$，所得磁二点记为 $G_{A,\beta}$。这次在 $x$ 的整个分量上用同一记录比较，变弱的正键只触及 $N_A(K)$ 个壳站，故有逐端的另一估计
$$
 \mathbb P_{x,y}(N_A\le n)
       \le e^{Cvn}\left[\frac{G_{A,\beta}(x,y)}{G(x,y)}\right]^2
       \le C m_R^2\exp\!\left(Cvn-\frac{cR}{1+L(\beta)}\right).       \tag{6}
$$
第一式将全部站和换成一次可直接检验的夹层磁传输。第二式中 $m_R=\beta_c\sum_{i\in Q_R,j\notin Q_R,\ i\sim j}G_{Q_R}^{\rm f}(0,i)$。在 $x+Q_R$ 先用 Simon–Lieb，将起点送到壳的深处，出口行和至多为 $m_R$。然后逐次平移冷锐长度见证，经过 $cR/(1+L)$ 步仍在壳内、距外端仍至少 $c'R$，末腿至多 $C h_R$。因此 (1) 的前因子可与 $m_R^2$ 比较取小。若某个有大足迹的端片本身离壳的两界都足有 $cR$、另一端距该片至少 $cR$，则从深处的标记直接作冷出口，此时开头的 $m_R$ 确可省去。薄穿越 (1) 提供的内外两组端片均在所清除的壳之外。[冷热夹层中的第一次热出口与后续冷出口 (5)](surface-sharp-exit.md#把一份较冷锐长见证放进两窗之间)

即使 (6) 的单次混温透射有纯 $C\exp[-cR/(1+L)]$ 的归一上盖，按 $v n$ 给整个分量收费也可能已经过高。这个限制可以在原模型的正对数边际上检验。设 $\ell(r)=(\log r)^\alpha$、$\alpha>0$，并固定 $0<\epsilon<1$。原四阶已满足 $d_R\gtrsim J_R/B_R\asymp1/\log R$，故有无界的半径 $R$ 使 $R^\epsilon d_R$ 是向后纪录。所有 $b\le R$ 在这些尺度都满足 $d_b\le(R/b)^\epsilon d_R$。沿此列取实际冷温度，对于 $b=\lceil C_*(1+L(\beta))\rceil\le R$、$b$ 充分大，
$$
 \frac{v u_R d_R^{1/4}}{R/(1+L(\beta))}
 \ \ge\ c\,(R/b)^{1/2-\epsilon/4}
                  \frac{\ell(R)}{\ell(b)}J_b^{1/4}.                    \tag{7}
$$
事实上取 $C_*$ 充分大，冷见证可嵌在 $Q_{\rho b}$ 内，冷侧易感率至多 $u_{\rho b}/(1-\kappa)$，$\kappa<1$ 固定。宽窗半方差温宽遂给 $v u_b\ge c(J_b/d_b)^{1/4}$，此处 $d_b$ 和纪录共用同一固定包络窗。再用 $u_R/u_b\asymp(R/b)^{3/2}\ell(R)/\ell(b)$ 即得 (7)。当 $b$ 留在有界范围，锐长度的有限个见证在临界均无冷收缩，故 $v$ 离零，原比值也趋无穷。正对数幂使 $\ell(R)/\ell(b)$ 在 $b\le R$ 时有正常数下盖，$b\to\infty$ 时 $J_b\to\infty$。所以 (7) 的左边在这组温度上一致发散。此结论针对多次冷出口能启动的 $C_*(1+L)\le R$；热纪录可以从真实四阶直接选出。[原冷锐长度对应的半方差温宽 (7)](surface-sharp-exit.md#把一份较冷锐长见证放进两窗之间) · [原四点下盖](bubble-four-point-bound.md)

式 (7) 说明在这组真实半径上，将 $n$ 取为四端薄簇上盖 $C u_R d_R^{1/4}$ 后，(6) 内按站估的升温费用会超过通常的锐长指数。即使消掉第一次热出口或两轮标站的对数，这一比较仍无法排除该薄簇。更小的实际夹层磁传输，或保留 $Z_{H-K}/Z_H$ 中抵消后按该簇的实际热响应定价，均不受 (7) 对这组粗估计的限制。
