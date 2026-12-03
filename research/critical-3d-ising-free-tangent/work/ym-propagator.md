# 原格逆传播子的热响应与匹配温度带

取三维零场最近邻 Ising 无限自由态，每条无向键的耦合为 $\beta$。写 $G_\beta(x)=\langle\sigma_0\sigma_x\rangle_\beta$，$Q_\beta(k)=1/\widehat G_\beta(k)$，$\chi_\beta=\widehat G_\beta(0)$，$\chi_R=\sum_{|x|_\infty\le R}G_c(x)$，下标 $c$ 表示临界。令 $v=(1,1,1)/\sqrt3$，$k=v/R$。若临界轴向最慢指数 $p_*=\liminf_{r\to\infty}[-\log G_c(re_1)]/\log r$ 等于 $3/2$，则对任意固定 $0<\epsilon<1/4$ 及**所有**充分大的 $R$，$Q_c(k)$ 的主要动能增量都发生于
$$
          R^{-3/2-\epsilon}\le\beta_c-\beta\le R^{-3/2+\epsilon}.
                                                                    \tag{1}
$$
两侧各自的带符号净贡献为 $o(Q_c(k))$。温度带内存在一温度，使相邻磁腿的相遇事件与两外端间的 Fourier 测试有正协方差；对角选带宽后，该协方差至少为 $R^{-o(1)}$。另一项择一结论在 $1<p_*\le3/2$ 时给出任意固定阶非仿射响应的双侧温度带，内含条件是原易感率严格一倍率规律失效。

YM 的移位预解估计控制精度矩阵有隙时留下的系数及其局域余量。原 Ising 零均值格块已有 $\langle f,G_cf\rangle\le C\chi_r\|f\|_2^2$ 的 Poincaré 型结论。只用该界作逐级消元时，非局域的广义高斯协方差也可满足同样的上盖。这里用原最近邻温度作为有隙正则化，并以增加差分阶数消去可由有隙区产生的局部系数。关键估计是两个有不同来源的温度截断，一个用位移矩，一个用原热微分的绝对上盖。[YM 的 resolve_point 与 resolve_schur](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Push/FREE_RESOLVENT/Inverse.lean) · [原格块中性荷上盖 (8)](ym-block-input.md) · [实际磁化率下的动能流](massive-kinetic-clock.md)

## 相邻键插入

定义
$$
 E_\beta(x)=\sum_{y\in\mathbb Z^3}\sum_{j=1}^3
       [-\kappa_{4,\beta}(\sigma_0,\sigma_x,\sigma_y,\sigma_{y+e_j})],
 \qquad e_\beta(k)=\frac{\widehat E_\beta(k)}{\widehat G_\beta(k)^2},
 \qquad \lambda(k)=2\sum_{j=1}^3(1-\cos k_j).
$$
在亚临界温度，$E_\beta(x)\ge0$，$\sum_xE_\beta(x)\le6\chi_\beta^2$。对任一动量有
$$
 \partial_\beta Q_\beta(k)=\lambda(k)-6+e_\beta(k),\qquad
 Q_c(k)=\beta_c\lambda(k)
             +\int_0^{\beta_c}[e_\beta(k)-e_\beta(0)]\,d\beta
                    \quad(k_i>0).                                  \tag{2}
$$
第一式也在每个有限周期格的实际 Fourier 动量成立。对每条键微分 $G_\beta(x)$，其结果为两种跨键磁配对减去 $-\kappa_4$。两项配对的 Fourier 和恰好是 $(6-\lambda(k))\widehat G_\beta(k)^2$。GKS 使键微分非负，Lebowitz 使 $-\kappa_4$ 非负，给出绝对可和性及任意紧亚临界温区上的微分支配。在亚临界 $\widehat G_\beta$ 严格正；例如按二分子格条件化，在条件独立的奇点和偶点上分别用单站条件方差下界，可得协方差二次型一致支配一个正的单位阵倍数。用 $Q_0(k)=1$、$Q_c(0)=0$ 积分得第二式。积分在临界端按原函数的极限理解。固定开正八分体动量的点态传递来自弱谱收敛、逐坐标单调性和临界谱在该处的连续性。[原热微分的收敛支配](../../../../ising-model/research/critical-3d-ising-conformal-limit-2/msg/native-offcritical-mass.md) · [原格正动量密度](../../critical-3d-ising-lorentzian/work/microscopic-shell-prediction.md) · [Aizenman–Duminil-Copin 的转移谱](https://arxiv.org/html/1912.07973v4#S5.SS3)

## 温度带的两个边缘

任取 $1<q<p_*\le3/2$。MMS 给 $G_c(x)\le C_q(1+|x|)^{-q}$。Duminil-Copin–Panis 的定理 1.3 在临界任意大半径 $r$ 给 $G_c(re_1)\ge c_qr^{-(3-q)}$，因为分母中的磁化率与轴向加权和均至多 $C_qr^{3-q}$。因此
$$
 c_qR^q\le\chi_R\le C_qR^{3-q}.
$$
设 $\delta=\beta_c-\beta$，$B_\beta=\sum_xG_\beta(x)^2$，$\xi_\beta$ 为轴向指数相关长度。近临界有
$$
 c\delta^{-1}\le\chi_\beta\le C_q\delta^{-(3-q)/q},\qquad
 \xi_\beta\le C_q\delta^{-1/\alpha_q},\qquad
 \alpha_q=\frac{2q}{5-2q}.                                         \tag{3}
$$
下盖由 $0\le\partial_\beta\chi_\beta\le6\chi_\beta^2$ 得到。磁化率上盖由真实同温平方泡的热不等式给出。为说明指数长度上盖的范围，令 $a_q=(2-q)/(3-q)$。对 $\sum_{n\ge0}(n+2)G_\beta(ne_1)$ 在 $\chi_\beta^{1/(3-q)}$ 切分，内圈用临界上盖，外圈用 $\sum(n+1)^2G_\beta(ne_1)\lesssim\chi_\beta$，得到 $C_q\chi_\beta^{a_q}$。锐长度以内的 Duminil-Copin–Panis 点态下盖与 $\chi_\beta\ge c r^3G_\beta(re_1)$ 给 $\chi_\beta^2+r\chi_\beta^{1+a_q}\gtrsim r^3$。故锐长度至多 $C_q\chi_\beta^{(1+a_q)/2}$，其外的指数上盖传到 $\xi_\beta$。这些幂不等式对全部 $1<q<3/2$ 成立；旧稿取 $q>5/4$ 用以取得超线性占据质量，此处只取其长度估计。[Duminil-Copin–Panis 的点态及锐长度估计](https://arxiv.org/html/2404.05700v2#S1) · [同温磁化率估计 (2)、(6)](../../../../ising-model/research/critical-3d-ising-conformal-limit-2/msg/native-offcritical-mass.md) · [锐长度推导 (10)–(17)](../../../../ising-model/research/critical-3d-ising-conformal-limit-2/msg/current-local-growth.md)

**较热边缘。** 写 $P_\beta(x)=G_\beta(x)/\chi_\beta$，$L_\beta=(1+\xi_\beta)\log(2+\xi_\beta)$。对每个固定 $j\ge1$，$\mathbb E_{P_\beta}|X|^{2j}\le C_jL_\beta^{2j}$。取半径 $C_jL_\beta$，用 GKS 轴向超乘性和 MMS 给出的 $G_\beta(x)\le\exp(-|x|_\infty/\xi_\beta)$ 支付外尾即可。当 $L_\beta/R=o(1)$，对称性和二阶矩给
$$
 |Q_\beta(k)-Q_\beta(0)|\le C\chi_\beta^{-1}(L_\beta/R)^2.           \tag{4}
$$
在 $p_*=3/2$ 时选 $a=3/2-\epsilon$，$\beta_-=\beta_c-R^{-a}$。此时 $\chi_R=R^{3/2+o(1)}$ 且 $Q_c(k)\asymp1/\chi_R$。由 (3)，$\chi_{\beta_-}\gtrsim R^a$，$L_{\beta_-}\le R^{a/\alpha_q+o(1)}$。因此 (4) 除以 $Q_c(k)$ 后的幂上盖是 $3/2-a-2+2a/\alpha_q+o(1)$；选定 $q$ 充分接近 $3/2$，该幂严格负，因为在 $q=3/2$ 的极限是 $-\epsilon/3$。近似中的裸格动能 $O(R^{-2})$ 也为 $o(Q_c(k))$。[临界磁化率与非零动量间的常数比较](three-momentum.md)

**较冷边缘。** 逐点热微分与 Cauchy–Schwarz 给 $0\le\partial_\beta G_\beta(x)\le6B_\beta$。在 $\chi_\beta^{1/(3-q)}$ 切分泡图，内圈求和 $G_c^2$，外圈取一根磁腿的临界最大值并对另一根求和，得 $B_\beta\le C_q\chi_\beta^{(3-2q)/(3-q)}$。从 (3) 积分可得
$$
 0\le G_c(x)-G_{\beta_c-\delta}(x)
       \le C_q\delta^{\gamma_q},\qquad
              \gamma_q=\frac{3(q-1)}q .                              \tag{5}
$$
取 $b>b(q)=(3-q)/\gamma_q$，$\beta_+=\beta_c-R^{-b}$。在任意固定倍数的 $R$ 盒中，两温度测度 $\chi_R^{-1}\sum_xG(x)\delta_{x/R}$ 的总变差为 $O(R^{3-q-b\gamma_q})=o(1)$。两测度均受临界的共同多项式增长界支配，故沿任意子列再取临界切向，两温度的 Fourier 测度有同一分布极限。正八分体中用两个小方盒的平均夹逼逐坐标单调的密度，在共同连续谱处得到点值收敛。这也适用于 $Rk_R\to p$ 且 $p$ 的三个坐标均正。因此
$$
 Q_{\beta_+}(p/R)/Q_c(p/R)\longrightarrow1,\qquad
 Q_{\beta_+}(0)/Q_c(p/R)\longrightarrow0.                            \tag{6}
$$
第二式使用 $Q_{\beta_+}(0)\le6R^{-b}$、$\chi_R\le C_qR^{3-q}$ 和 $b(q)\ge 3-q$。这一步没有对带振荡的 Fourier 变换应用温度单调性。$p_*=3/2$ 时 $b(q)\to3/2$，任意 $b=3/2+\epsilon$ 均可用。将 (2)、(4)、(6) 在两个截止作差，得 (1) 内积分恰为 $(1+o(1))Q_c(k)$。

## 温度带上一份实电流的偏置

在同一温度独立抽 $X,Y\sim P_\beta$，$e$ 是独立均匀有向近邻步，$Z=X+e+Y$。以 $(-X,0)$、$(e,e+Y)$ 为两对源，各抽一份整数电流，$C$ 表示两对源在完整并图中相接，重复标签保留其标记顶点。令 $H(k)=\mathbb E\cos(k\cdot X)=\widehat G_\beta(k)/\chi_\beta$，$\varphi(k)=\sum_j\cos(k_j)/3$。两种磁配对各承担同一负四累积量的一半，换源给 $e_\beta(k)=6\mathbb E[\cos(k\cdot Z)\mathbf1_C]/H(k)^2$。所以
$$
 e_\beta(k)-e_\beta(0)
  =6\frac{\operatorname{Cov}_\beta(\cos(k\cdot Z),\mathbf1_C)}
              {H(k)^2}
       +6(\varphi(k)-1)\Pr_\beta(C).                                 \tag{7}
$$
式 (1) 的积分及 $\chi_R=R^{3/2+o(1)}$ 给出带内某点 $e_\beta(k)-e_\beta(0)\ge R^{-\epsilon-o(1)}$。要传至无放大的原电流，需控制 $H(k)$。亚临界一维坐标转移谱为 Poisson 核的正混合。固定两个横动量，法向两点的第 $n$ 个 Fourier 系数绝对值至多 $\sum_{z_\perp}G_\beta(n,z_\perp)\le C_\beta e^{-|n|/(2\xi_\beta)}$。正谱因而支撑在能量 $h\ge1/(2\xi_\beta)$，可含仅在零格距贡献的接触。每枚 Poisson 核在法向动量从零移至 $u$ 时的比为 $(\cosh h-1)/(\cosh h-1+1-\cos u)$，接触项的比为一。对三个坐标依次比较，利用亚临界谱连续性得
$$
           H(k)\ge [1+C\xi_\beta^2|k|^2]^{-3}.                       \tag{8}
$$
为正八分体选取 $p_*=3/2$ 的带宽 $\epsilon_R\downarrow0$ 足够慢，(3) 给整带 $\chi_\beta=R^{3/2+o(1)}$ 与 $\xi_\beta\le R^{1+o(1)}$。反向用 $\chi_\beta\le C_qL_\beta^{3-q}$（在 $C L_\beta$ 分内外圈）得 $\xi_\beta=R^{1+o(1)}$。式 (7)、(8) 遂给每个大 $R$ 的一个实际温度 $\beta_R$，满足
$$
 \beta_c-\beta_R=R^{-3/2+o(1)},\qquad
 \operatorname{Cov}_{\beta_R}(\cos(v\cdot Z/R),\mathbf1_C)
                          \ge R^{-o(1)}.                             \tag{9}
$$
这里的 $R^{-o(1)}$ 表示其对数除以 $\log R$ 的下极限非负，允许缓慢趋零。只要沿无界 $R$ 能对整个匹配带中的此有号协方差给出任一统一负幂上盖，即可排除 $p_*=3/2$ 分支。端点排除本身不覆盖较小 $p_*$。[相邻两腿与热微分的同一抽样律](massive-kinetic-clock.md) · [原转移谱的 Poisson 核](../../critical-3d-ising-lorentzian/work/lattice-magnetic-cone.md)

## 任意固定阶曲率的温度带

设严格一倍率条件失效。取三个动量给出的同一临界尺度子列，其逆切向 $P(s)$ 满足
$$
 P(s)=a+bs+\int_0^\infty \frac{s}{s+t}\,\kappa(dt),\qquad
 \int_{[1/16,16]}\frac{\kappa(dt)}{(1+t)P(1)}>0.16 .
$$
对固定 $m\ge2$，令 $k_{R,j}=2\arcsin(\sqrt{(1+j)/12}/R)(1,1,1)$，$0\le j\le m$，使 $\lambda(k_{R,j})=(1+j)/R^2$。定义 $D_m f=(-1)^{m-1}\sum_{j=0}^m(-1)^{m-j}\binom mj f(k_{R,j})$。在切向上 $D_m$ 对 $s/(s+t)$ 恰给 $m!t/\prod_{j=0}^m(1+j+t)$。故同一曲率子列对每个固定 $m$ 都有
$$
 \liminf \frac{D_mQ_c}{Q_c(k_{R,0})}
 \ge c_m=0.16\min_{1/16\le t\le16}
                \frac{m!t(1+t)}{\prod_{j=0}^m(1+j+t)}>0 .            \tag{10}
$$
这里所有动量是同一个原态的读数，极限由原谱正八分体局部收敛给出。$D_m$ 正好消掉 (2) 第一式的裸项。[有限质量区间的逆谱份额 (4)](three-momentum.md)

若 $L_\beta/R=o(1)$，则
$$
             |D_m Q_\beta|\le C_m\chi_\beta^{-1}(L_\beta/R)^{2m}.
                                                                    \tag{11}
$$
确实，在 $u=(1+j)/R^2$ 处，$\mathbb E\cos(2\arcsin(\sqrt{u/12})(X_1+X_2+X_3))$ 有次数 $m-1$ 的 $u$ 多项式近似，余项 $O_m((L_\beta/R)^{2m})$。逐阶来自余弦实 Taylor 及 $\arcsin^2(\sqrt{u/12})$ 在零的 Taylor，各 $u^j$ 系数至多 $C_mL_\beta^{2j}$。有限几何级数给倒数以同阶余项的多项式；$D_m$ 消掉全部多项式。现在任选 $a<\alpha(p_*)=2p_* /(5-2p_*)$ 且 $a>0$，选 $1<q<p_*$ 使 $a<\alpha_q$，再固定足够大 $m$ 使
$$
               3-q-a+2m(a/\alpha_q-1)<0 .
$$
在 $\beta_- =\beta_c-R^{-a}$ 将 (11) 除以 $Q_c(k_{R,0})$ 后即得 $o(1)$。冷边对任意 $b>b(p_*)=p_*(3-p_*)/[3(p_*-1)]$ 仍可用 (6)，必要时把 $q$ 再取近 $p_*$。因此沿 (10) 的曲率子列有纯亚临界估计
$$
 \liminf \frac1{Q_c(k_{R,0})}
       \int_{\beta_c-R^{-a}}^{\beta_c-R^{-b}} D_m e_\beta\,d\beta
                                      \ge c_m .                      \tag{12}
$$
$m$ 固定后 $c_m$ 不随尺度变化。式 (12) 把该子列上的非仿射项定位于原最近邻温度带，四维高斯自由极点的逆谱在这些差分下为零。若能对所有可能曲率尺度的同一积分给出严格小于 $c_m Q_c(k_{R,0})$ 的上盖，就有一倍率增长，并可接洛伦兹条件定理。正交格块的有隙上盖已经负责可展开的局部项；剩余输入是匹配相关长度处实际相邻磁腿的有号外端偏置。相遇总概率、局部四点正性以及 (9) 的次幂下界均未给出宏观 Binder 正常数。[一倍率条件定理](../../critical-3d-ising-lorentzian/work/stieltjes-four-leg-growth.md)
