# 临界折叠把低磁化率宽度夹在两段不同的增长区间之间

取题面的三维最近邻临界自由态，$\chi_R=\sum_{|x|_\infty\le R}G(x)$。记 $a_R=\chi_R/R^{3/2}$，$b_R$ 为[正磁窗的反射二点](reflected-source-plateau.md)。另记 $P_0,P$ 为从格距一起算的 $\log\chi_R/\log R$ 的下、上极限，$m,q$ 分别为[所有趋晚趋长对数区间的下、上增长指数](supporting-momentum-tangent.md)。以下限制只用原格折叠、MMS、红外上盖和原磁场的既有紧性。

1. 若 $\liminf a_R=0$，则 $m\le1$、$\limsup a_R=\infty$。因此题面**方差归一**的原临界场有连续统多枚协方差不同的切线。另外，固定纯幂系数 $R^{-9/4}$、不再按方差调整的原场，可在不同的全实宽子列实现任意预定的正参考窗方差，每一列同时取得全部混合矩收敛。
2. 两个绝对指数满足
$$
                       P_0\ \ge\ \frac{2P}{2P-1}.                      \tag{1}
$$
若 $x=P_0<3/2$，则 $m<1$，$q\ge P>3/2$，且四个指数有联合限制
$$
 (3-2x)(q-1)(P-m)\ \le\ (2q-3)(1-m)(P-x).                           \tag{2}
$$
特别地，若 $P_0=2P/(2P-1)<3/2$，则同时有 $m=0,q=2$。原模型的方差归一切线中此时既有纯白噪声，又有无质量高斯自由场。该等号是否发生仍未决定。
3. 若已知 $\chi_R\le C R^{2-\eta}$（$0<\eta\le1/2$），则所有充分大实宽均满足
$$
                 \chi_R \ge c R^{\,4/3+2\eta/[3(3-2\eta)]}.           \tag{3}
$$
这会把既有 $\chi_R/R^{4/3}\to\infty$ 的无速率结论改成严格的幂增益。两条给出严格上幂的仓内推导分别采用待独立复核的[反泡界](susceptibility-power-bound.md)或[四叶体积界](strict-record-power.md)；(1)–(2) 及下一节的有限原宽估计均不依赖这两项输入。

## 低读数之前必有多大的实际磁化率

记 $g(k)=G(ke_1)$，$H_R=\sum_{0\le k\le R}(k+2)g(k)$。MMS 的轴向单调与比较给 $\sum_{k\le R}(k+1)^2g(k)\asymp\chi_R$，固定倍数改变 $R$ 时 $H_R$ 至多变一个常倍。Duminil-Copin–Panis 定理 1.3 在临界点给 $g(n)\ge c/(\chi_{4n}+nH_{4n})$。因 $\chi_{4n}\le CnH_{4n}$，对任何固定 $D\ge1$ 有
$$
  g(\lceil DR\rceil)\ge c_D/(R H_R),\qquad
  \chi_R\ge c R^2/H_R,\qquad b_R\ge cR^2/(\chi_R H_R).              \tag{4}
$$
中式用 $\chi_R\ge cR^3 g(\lceil DR\rceil)$（取足够大固定 $D$）；末式用所选两枚反射正窗各自的一个正内盒，每个点对二点至少为 $g(\lceil DR\rceil)$，而归一化总因子为 $\asymp(R^3\chi_R)^{-1}$。[折叠定理的原式 (1.13)](https://arxiv.org/html/2404.05700v2#S1.SS1) · [原格求和比较](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md) · [反射正窗的实际下盖](reflected-source-plateau.md)

用 (4) 的最后一项设 $L=cR^2/(b_R\chi_R)$，使 $H_R\ge L$。任意 $1\le u\le R$，有 $H_R-H_u\le C\chi_R/u$，又由二幂分壳
$$
             H_u\le C\sqrt u\max_{1\le r\le u}\frac{\chi_r}{r^{3/2}} .
$$
取 $u=\min(R,C_1\chi_R/L)$，$C_1$ 足够大，则 $H_u\ge L/2$。这里 $\chi_R/L\ge\chi_R/H_R\to\infty$，因 $\chi_R\to\infty$ 且 $H_R\le C+C\sum_{k\le R}(k+1)^2g(k)/(k+1)$，先截固定小半径即可。故有一枚真实过去半径 $r$ 满足
$$
      r\le \min(R,C b_R a_R^2 R),\qquad
               a_r \ge c\, b_R^{-3/2} a_R^{-2}.                       \tag{5}
$$
写 $A_R=\max_{1\le r\le R}a_r$。同时保留 $A_R\ge a_R$ 及 (5)，得 $A_R\ge c b_R^{-1/2}$。特别地，若反射读数沿真实宽度有 $b_R\le R^{-\zeta+o(1)}$，则既有平台右端给 $P\ge(1+\zeta/2)P_0$，平台之前的磁化率还要求 $P\ge(3+\zeta)/2$。若所有宽度 $a_R$ 都有共同上界，则 (5) 反给 $a_R$ 和 $b_R$ 共同的正下界，$\chi_R\asymp R^{3/2}$ 在全实宽成立。相对小球质量 $\chi_{rR}/\chi_R\le C r^{3/2}$ 遂排除每枚切线的接触项。

常数吸收取整及窗的固定位置。$b_R$ 由窗方差一致有界。这给每次 $a_R$ 很小时的前史及相对幅度，允许原态只在很稀的宽度出现谷底。若 $m>1$，取 $1<s<m$，由滑动指数定义有 $\chi_r/\chi_R\le C(r/R)^s$ 于所有 $1\le r\le R$。确实，对所有起点足够晚、长度大于某常数的区间，其斜率至少 $s$，否则可分别送起点和长度到无穷得到反例；短区间及有限初段只改常数。将其代入 $H_R\le C\sum_{2^j\le R}\chi_{2^j}/2^j$（末段与 $R$ 常比），得 $H_R\le C_s\chi_R/R$。于是 (4) 给 $a_R\ge c_s$。因此 $\liminf a_R=0$ 强制 $m\le1$，由 $q\ge P\ge3/2$ 和[支撑谱切线](supporting-momentum-tangent.md)取得第 1 项的方差归一结论。另一方面 (5) 迫使 $\limsup a_R=\infty$。原平滑窗的纯幂方差 $R^{-9/2}V(1/R)$ 与 $a_R$ 可比且在实半径连续，便无限次穿越每个给定 $v>0$。过 $v$ 时纯幂场恰等于 $\sqrt v$ 乘题面的方差归一场，故同列紧性与矩接口给所述纯幂子列。[归一与矩接口](../input/foundation.md)

## 未来尺度限制能由过去支付的折叠和

若全原格 $\chi_r\le C r^p$ 对某 $p>1$ 成立，则 $H_u\le C_p u^{p-1}$。用 $H_R-H_u\le C\chi_R/u$，取 $u$ 与 $\chi_R^{1/p}$ 可比（超出 $R$ 时只用首界），得到 $H_R\le C_p\chi_R^{1-1/p}$。因此 (4) 使 $\chi_R\ge c R^{2p/(2p-1)}$，取 $p>P$ 再令 $p\downarrow P$ 即证 (1)。若从一开始就有固定上幂 $p=2-\eta$，同一有限宽推导给 (3)。原模型的 $P\ge3/2$ 也可由 (1) 和 $P_0\le P$ 直接读出。

证明 (2)。设 $x=P_0<3/2$，先由 (1) 有 $P>3/2$。取 $\chi_R=R^{x+o(1)}$ 的序列，设
$$
                  w_R=\max(1,RH_R/\chi_R).
$$
由 (4)，$w_R\ge cR^3/\chi_R^2\to\infty$。选 $\bar q>q$ 接近 $q$，$\bar q>1$。上滑动指数给 $\chi_t\le C_{\bar q}\chi_R(t/R)^{\bar q}$ 对 $t\ge R$，含有限短区间的统一常数。按 $[R,t]$ 的二幂壳求和，
$$
 H_t\le H_R+C_{\bar q}(\chi_R/R)(t/R)^{\bar q-1}.
$$
现在取实际未来半径 $S=R w_R^{1/(\bar q-1)}$。上式给 $H_S\le C_{\bar q}H_R$，而 (4) 在 $S$ 给 $\chi_S\ge c_{\bar q}S^2/H_R$。结合 $\chi_S$ 的滑动上盖整理得
$$
             R^3/\chi_R^2 \ \le\ C_{\bar q}
                w_R^{(2\bar q-3)/(\bar q-1)}.                         \tag{6}
$$
尤其未来二点与平台前史用的是同一个 $H_R$。

再选 $\underline m<\min(m,1)$ 和 $p>P$。对 $r\le R$ 有 $\chi_r\le C\min(r^p,\chi_R(r/R)^{\underline m})$；当 $m=0$ 可取负的 $\underline m$，单调性便足够。二幂和 $H_R\le C\sum\chi_r/r$ 在两幂交点
$$
             r_*=(\chi_R/R^{\underline m})^{1/(p-\underline m)}
$$
处分段。第一段幂 $p-1>0$，第二段幂 $\underline m-1<0$，故 $H_R\le C r_*^{p-1}$。在所选列上 $1\ll r_*\ll R$，因为 $x\ge4/3$、$x<p$。得到
$$
 \limsup\frac{\log w_R}{\log R}
      \le \frac{(1-\underline m)(p-x)}{p-\underline m}.
$$
联同 (6) 左边的正指数 $3-2x$，先把 $\underline m$ 送到 $\min(m,1)$，可见 $m<1$。再把 $p,\bar q$ 送到 $P,q$ 即得 (2)。因 $m\ge0$，$(1-m)/(P-m)\le1/P$；由红外滑动界 $q\le2$，$(2q-3)/(q-1)\le1$。对 $P>3/2$ 两处分式分别只在 $m=0,q=2$ 取上界。故 (1) 的次边际等号同时要求这两个端点。

最后，在 $m=0$ 时取[支撑谱定理式 (2)](supporting-momentum-tangent.md)的上比较切线。其 Stieltjes 比 $H_\mu(s)\le1$ 于 $s>1$，而谱表示本给 $H_\mu(s)\ge1$；取等使全部谱质量在白接触。独立接触分解遂给整场纯白噪声。在 $q=2$ 时相应下比较切线有 $H_\mu(s)\ge s^2$，表示的自然上盖恰为 $s^2$，取等使全部谱质量在无质量端点。由[原场库仑协方差的刚性](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md)得到无质量高斯场。这些结论给出可从原磁化率单独触发的严格否定条件；实际的下幅度是否趋近零、绝对与滑动指数是否分开，仍有待选择估计。

## 等号处相邻的两个完整源区间

设 (1) 取等，且 $x=P_0<3/2$。沿**任意**满足 $\log\chi_R/\log R\to x$ 的原实宽序列，令 $t_0=x/P=2x-2$、$t_1=4-2x$。则 $t_0<1<t_1$，并在整个紧区间上一致有
$$
 \frac{\log\chi_{R^t}}{\log R}\longrightarrow
  \begin{cases}
     x,& t_0\le t\le1,\\
     x+2(t-1),&1\le t\le t_1 .
  \end{cases}                                                        \tag{7}
$$
第一段实际宽度的归一场在对数测度上以趋一比例进入纯白噪声的任一固定弱邻域，第二段则以趋一比例进入无质量高斯自由场的任一固定弱邻域。同样结论适用于两段中的二幂宽度的计数密度。故在发生该等号的条件下，一个低磁化率宽度就定位了两段不同的实际全源响应；每段的对数长度均与 $\log R$ 成正比。

为证，已有 $H_R\ge cR^2/\chi_R=R^{2-x+o(1)}$，而 $H_R\le C_p\chi_R^{1-1/p}$ 对所有 $p>P$ 成立，等号关系 $x(1-1/P)=2-x$ 遂给 $H_R=R^{2-x+o(1)}$。在前述二幂和中取最大项，可选过去宽度 $u\le R$ 使 $\chi_u/u\ge cH_R/\log R$。一方面 $\chi_u\le\chi_R$，故 $u\le R^{2x-2+o(1)}$；另一方面 $\chi_u\le C_p u^p$，故 $\liminf\log u/\log R\ge(2-x)/(P-1)=2x-2$。于是 $u=R^{t_0+o(1)}$，$\chi_u=R^{x+o(1)}$。固定滑动红外界 $\chi_v/\chi_w\le C(v/w)^2$ 把 $u$ 换到恰好 $R^{t_0}$，单调性给出整段平台。对 $v\ge R$，同一红外界给
$$
 H_v\le H_R+C\chi_R v/R^2 .
$$
故 $R\le v\le R^{t_1}$ 内 $H_v\le R^{2-x+o(1)}$。式 (4) 的 $\chi_v\ge c v^2/H_v$ 和 $\chi_v\le C(v/R)^2\chi_R$ 即在整段上夹得 (7) 的线性部分。

最后令 $F(y)=\log S(e^{-2y})$ 为原轴 Stieltjes 响应，$0\le F'\le2$，$F(y)=\log\chi_{e^y}+O(1)$。对 $\Delta_hF(y)=F(y+h)-F(y)$ 取 $h=\log2$。由 (7)，在第一段积分 $\Delta_hF$ 的平均趋零，在第二段积分 $2h-\Delta_h F$ 的平均趋零；移过两端只产生 $O_h(1)$ 的积分误差。二幂情形则直接对连续二幂之差求和。两被积量皆非负。任一宽列若 $\Delta_hF$ 趋于 $0$ 或 $2h$，在每个场聚点上精确谱比便在这一个固定倍率取端值，因此分别由上段的取等刚性识别整个场律。紧性使每个固定弱邻域的补集在对应被积量上与零一致分开。Markov 不等式给两种趋一比例；共同矩与指数矩界也将相同选择传给任意预选的有限个测试矩及实源压力。
