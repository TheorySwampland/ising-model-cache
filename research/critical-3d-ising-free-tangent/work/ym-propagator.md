# 原格逆传播子的热响应与匹配温度带

取三维零场最近邻 Ising 无限自由态，每条无向键的耦合为 $\beta$。写 $G_\beta(x)=\langle\sigma_0\sigma_x\rangle_\beta$，$Q_\beta(k)=1/\widehat G_\beta(k)$，$\chi_\beta=\widehat G_\beta(0)$，$\chi_R=\sum_{|x|_\infty\le R}G_c(x)$，下标 $c$ 表示临界。令 $v=(1,1,1)/\sqrt3$，$k=v/R$。若临界轴向最慢指数 $p_*=\liminf_{r\to\infty}[-\log G_c(re_1)]/\log r$ 等于 $3/2$，则对任意固定 $0<\epsilon<1/4$ 及**所有**充分大的 $R$，$Q_c(k)$ 的主要动能增量都发生于
$$
          R^{-3/2-\epsilon}\le\beta_c-\beta\le R^{-3/2+\epsilon}.
                                                                    \tag{1}
$$
两侧各自的带符号净贡献为 $o(Q_c(k))$。在这个带内另取轴频率并以真实磁化率换时，式 (19) 给出一温度，使相邻两根分离时的平均 $1-\cos(Z_1/R)$ 至少为其未筛选均值的 $7/6-o(1)$ 倍，$Z$ 是两外端间的位移。对一般指数，式 (16) 给出允许正反常维数的非高斯充分条件，式 (17) 只须在所列温区把同一偏置上盖到 $1/18$ 以下。严格一倍率规律失效时，式 (12) 还把任意足够高的固定阶非仿射响应定位到双侧温度带。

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
第一式也在每个有限周期格的实际 Fourier 动量成立。对每条键微分 $G_\beta(x)$，其结果为两种跨键磁配对减去 $-\kappa_4$。两项配对的 Fourier 和恰好是 $(6-\lambda(k))\widehat G_\beta(k)^2$。GKS 使键微分非负，Lebowitz 使 $-\kappa_4$ 非负，给出绝对可和性及任意紧亚临界温区上的微分支配。在亚临界 $\widehat G_\beta$ 严格正；例如按二分子格条件化，在条件独立的奇点和偶点上分别用单站条件方差下界，可得协方差二次型一致支配一个正的单位阵倍数。用 $Q_0(k)=1$、$Q_c(0)=0$ 积分得第二式。积分在临界端按原函数的极限理解。固定开正八分体动量的点态传递来自弱谱收敛、逐坐标单调性和临界谱在该处的连续性。[原热微分的收敛支配](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-2/msg/native-offcritical-mass.md) · [原格正动量密度](../../critical-3d-ising-lorentzian/work/microscopic-shell-prediction.md) · [Aizenman–Duminil-Copin 的转移谱](https://arxiv.org/html/1912.07973v4#S5.SS3)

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
下盖由 $0\le\partial_\beta\chi_\beta\le6\chi_\beta^2$ 得到。磁化率上盖由真实同温平方泡的热不等式给出。为说明指数长度上盖的范围，令 $a_q=(2-q)/(3-q)$。对 $\sum_{n\ge0}(n+2)G_\beta(ne_1)$ 在 $\chi_\beta^{1/(3-q)}$ 切分，内圈用临界上盖，外圈用 $\sum(n+1)^2G_\beta(ne_1)\lesssim\chi_\beta$，得到 $C_q\chi_\beta^{a_q}$。锐长度以内的 Duminil-Copin–Panis 点态下盖与 $\chi_\beta\ge c r^3G_\beta(re_1)$ 给 $\chi_\beta^2+r\chi_\beta^{1+a_q}\gtrsim r^3$。故锐长度至多 $C_q\chi_\beta^{(1+a_q)/2}$，其外的指数上盖传到 $\xi_\beta$。这些幂不等式对全部 $1<q<3/2$ 成立；旧稿取 $q>5/4$ 用以取得超线性占据质量，此处只取其长度估计。[Duminil-Copin–Panis 的点态及锐长度估计](https://arxiv.org/html/2404.05700v2#S1) · [同温磁化率估计 (2)、(6)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-2/msg/native-offcritical-mass.md) · [锐长度推导 (10)–(17)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-2/msg/current-local-growth.md)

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

## 只以本尺度两点读数定价的分离偏置

这一估计直接使用轴向格动量 $k=e_1/R$，全部读数在亚临界进行。设 $\chi_R=o(R^2)$；$p_*>1$ 已足够。存在仅依赖模型的正常数 $A,K,c$，对每个充分大 $R$ 写
$$
 M=2+\max_{n\le KR}n^{3/2}G_c(ne_1),\qquad
 D=1+M^2(\chi_R/R^{3/2})^4 .
$$
则有实际磁化率 $w=\chi_\beta$ 落在 $[\max(1,c\chi_R/D),A\chi_R]$，使 $S=C^{\rm c}$（两对源在并图分离）满足
$$
 \boxed{\quad
 \mathbb E_\beta\cos(Z_1/R)-
       \mathbb E_\beta[\cos(Z_1/R)\mid S]\ge c/D .\quad}          \tag{13}
$$
改为相遇指示函数的无条件协方差时，下盖为 $c/(D B_R)$，其中 $B_R=\sum_{|z|_\infty\le R}G_c(z)^2$。$p_*=3/2$ 时 $D\le C' M^6$，(13) 的代价只由实测临界两点的历史振幅和当级磁化率给出。

为证，先在 $1\le w\le A\chi_R$ 逐温度使用原模型。取 $s=(w/M)^{2/3}$。MMS 给 $\chi_R\le C_0 M_RR^{3/2}$，$M_R=2+\max_{n\le R}n^{3/2}G_c(ne_1)$，从而选取定义 $M$ 的固定倍数 $K$ 充分大便有 $s\le KR$。在 $s$ 内求和临界上盖，外面用 $w/s$，得 $\sum_{n\ge0}(n+2)G_\beta(ne_1)\le C M^{2/3}w^{1/3}$。$s<1$ 时直接取 $Cw$。如同 (3) 的锐长度论证，这给每个这些温度
$$
                    \xi_\beta\le C M^{1/3}w^{2/3}.                 \tag{14}
$$
取 (8) 证明中的单轴 Poisson 比，只移动一次动量即得 $1\ge H_w(k)\ge[1+C\xi_\beta^2/R^2]^{-1}$，$H_w=\widehat G_\beta/w$。此外 $\widehat G_\beta(k)\le C_1\chi_R$：在 $|p|_1\le1/R$ 的小动量窗，ADC 推论 5.5 使 $\widehat G_\beta(p)\ge\widehat G_\beta(k)-C/\beta$。用论文式 (5.28)、(5.30) 的高斯窗积分，再以正实空间核用 $\chi_R(\beta)\le\chi_R$。$\beta\le\beta_c/2$ 的部分用同一固定亚临界磁化率上盖。取 $w_+=A\chi_R$、$A>2C_1$，便有 $Q_{w_+}(k)-1/w_+\ge (2C_1\chi_R)^{-1}$。写 $w_-=\max(1,\eta\chi_R/D)$，$\eta>0$ 是充分小的固定数。$w_-=1$ 时其动能为零，否则由单轴 Poisson 比和 (14)，
$$
 \chi_R[Q_{w_-}(k)-1/w_-]\le
 C\chi_R M^{2/3}w_-^{1/3}/R^2\le C\eta^{1/3}.
$$
于是这两个真实温度之间，减质量的逆谱至少增加 $c_0/\chi_R$。此处完全避开临界旋转不变性和非零动量的极限传递。[ADC 推论 5.5 和定理 5.6](https://arxiv.org/html/1912.07973v4#S5.SS3)

令 $b_w(k)=\mathbb E[\cos(k\cdot Z)\mid S]-\varphi(k)H_w(k)^2$。凝聚为一对实磁腿的温度微分给 $\partial_w\widehat G_w(k)=\mathbb E[\cos(k\cdot Z)\mid S]$，而 $\varphi(k)H_w(k)^2=\mathbb E\cos(k\cdot Z)$。故
$$
 -\int_{w_-}^{w_+}\frac{b_w(k)}{\widehat G_w(k)^2}\,dw
     =[Q_{w_+}(k)-1/w_+]-[Q_{w_-}(k)-1/w_-]
          -(1-\varphi(k))(1/w_--1/w_+)\ge c_1/\chi_R .
$$
最后的格步贡献至多 $C/R^2=o(1/\chi_R)$。另一方面，单轴 Poisson 比给出积分权的总价
$$
 \begin{aligned}
 \chi_R\int_{w_-}^{w_+}\frac{dw}{\widehat G_w(k)^2}
 &\le C\chi_R\left(w_-^{-1}+M^{4/3}w_+^{5/3}/R^4\right)\\
 &\le C'\big[D+M^{4/3}(\chi_R/R^{3/2})^{8/3}\big]\le C''D .
 \end{aligned}
$$
两式相除证明 (13)。同温磁化率微分下盖也给 $\Pr(S)=w'/(6w^2)\gtrsim 1/B_\beta$ 于充分大的 $w$；因为 $B_\beta/w\to0$，可直接用旧稿的 $\beta B_\beta w'\ge w(w-B_\beta)$，在有界 $w$ 则由连续性与 $w'>0$。在 $w\le A\chi_R$ 时，$B_\beta\le B_R+C G_c(Re_1)\chi_R\le C'B_R$，用 $G_c(Re_1)\lesssim\chi_R/R^3$ 和 Cauchy–Schwarz 即可。于是 $\operatorname{Cov}(\cos(Z_1/R),\mathbf1_C)=\Pr(S)(-b_w(k))\ge c/(D B_R)$。[实际磁化率的精确换时 (1)–(3)](massive-kinetic-clock.md) · [同温热微分下盖 (6)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-2/msg/native-offcritical-mass.md)

保留裸格步费用，证明实际给出对每个充分大 $R$ 的无条件估计
$$
  1\le C\left[
  \frac{\chi_R}{R^2 w_-}
   +D\sup_{w_-\le w\le A\chi_R}[-b_w(e_1/R)]_+\right].           \tag{15}
$$
因此，如果原模型在一列 $R$ 上的第二项趋零，就有同一子列的 $\chi_R\gtrsim R^2$。这使 $p_*=1$，因为任何 $p_*>1$ 的 MMS 上包络都会给 $\chi_R=o(R^2)$，而红外上盖保证 $p_*\ge1$。经已有的 $p_*<6/5$ 条件定理即得非高斯磁化子列。这条充分条件覆盖严格指数和端点两支，且只测试原格两点在实际磁化率下的动量响应，因为 $b_w=\partial_w\widehat G_w-\varphi H_w^2$。若 $p_*=3/2$，该测试的代价至多是实测历史振幅的六次，式 (1) 中的温度幂窗也包含这里所有候选 $w$。尚缺对同一带中的 $[-b_w]_+$ 的相应上盖。原电流表述表明它只计两根在分离条件下的有号外端偏置。[轴向慢指数的非高斯充分条件](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md)

## 允许正反常维数的有界动量测试

仍取轴频率 $k_R=e_1/R$，写 $d_w=1-H_w(k_R)$，$s=1-\varphi(k_R)\asymp R^{-2}$，$T_R(Z)=1-\cos(Z_1/R)\in[0,2]$。真实分离偏置 $-b_w=\mathbb E_w[T_R\mid S]-\mathbb E_w T_R$。定义带符号的温度积分
$$
 I_R(u,V)=\int_u^V\frac{-b_w(k_R)}{s+d_w}\,\frac{dw}{w}.
$$
则原格实际两点给
$$
     d_V+s\le (d_u+s)\,(V/u)\exp I_R(u,V).                         \tag{16}
$$
确实 $\partial_{\log w}d_w=H_w d_w+sH_w^2-b_w$。$0<H_w\le1$ 使 $H_w d_w+sH_w^2\le d_w+s$，除以 $d_w+s$ 后积分即可。该式允许在 $u$ 用已知实际两点直接定初值。

固定任意 $9/5<a<2$。若一列 $R$ 满足 $I_R(1,R^a)/\log R\le 2-a-\eta$，$\eta>0$ 固定，则 (16) 由 $d_1=0$ 给 $d_{R^a}\to0$。因此 $\chi_R\ge c\widehat G_{R^a}(k_R)\gtrsim R^a$，从而 $p_*\le3-a<6/5$，得到非高斯磁化子列。特别地，有一个原电流的固定比例条件：若可在一列 $R$ 上、某固定 $u_0>1$ 与 $R^a$ 之间的全部 $w$ 上证
$$
   \mathbb E_w[T_R\mid S]\le (1+\rho)\mathbb E_w T_R,
       \qquad \rho<1/18,\qquad 9/5<a<2/(1+2\rho),
                                                                    \tag{17}
$$
即已充分。因为 $\mathbb E_w T_R=1-\varphi H_w^2\le2(d_w+s)$，所以 $I_R(u_0,R^a)\le2\rho\log(R^a/u_0)$。固定亚临界起点的二阶矩给 $d_{u_0}+s=O(R^{-2})$，再用 (16)。条件 (17) 允许分离使同一有界位移读数增大一个固定比例，且所推的轴向幂可严格介于 $1$ 和 $6/5$。要求 (16) 中的有号平均只需控制温度积分，无须逐温度满足 (17)。[原模型 $p_*<6/5$ 的条件结论](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md)

在端点 $p_*=3/2$，还可在任意窄的匹配对数窗迫出固定比例的分离偏置。任选 $0<\theta<3/2<a<2$。在 $u=R^\theta$，(14) 给 $\xi_{\beta(u)}\le R^{2\theta/3+o(1)}$，因 $M=R^{o(1)}$ 且 $u\le A\chi_R$。单轴 Poisson 比给 $d_u+s\le R^{-2+4\theta/3+o(1)}$。在 $V=R^a$，直接用 $H_V(k_R)\le C\chi_R/V\to0$。将这两个端点反代 (16)，即得对每个大 $R$
$$
         \frac{I_R(R^\theta,R^a)}{\log R}
                \ge 2-a-\theta/3-o(1).                              \tag{18}
$$
取 $\theta=3/2-\epsilon$，$a=3/2+\epsilon^2$，先令 $R\to\infty$ 再让 $\epsilon\downarrow0$。除以窗口的对数长度 $(a-\theta)\log R$，下界趋向 $1/3$。由于 $\mathbb E_w T_R\le2(d_w+s)$，可对角选出每个大 $R$ 的一个实际温度，使
$$
 w_R=R^{3/2+o(1)},\quad \beta_c-\beta(w_R)=R^{-3/2+o(1)},\quad
 \frac{\mathbb E_{w_R}[1-\cos(Z_1/R)\mid S]}
      {\mathbb E_{w_R}[1-\cos(Z_1/R)]}\ge 7/6-o(1).                 \tag{19}
$$
(3) 给此处温度距离和 $\xi_{\beta(w_R)}=R^{1+o(1)}$，后者的下界同 (9)。式 (19) 是两枚相邻原磁腿在分离条件下对**有界**宏观位移测试的正常数相对增幅。它在全部充分大的尺度各给一个温度，允许未筛选均值和分离概率本身变小。此前零动量二阶导只迫使从固定温度累积到大截止的无界二阶矩平均超额；这里以一枚固定格频率和移动短窗作比较。若要从这一正常数比值走到宏观四点缺口，仍须以真实近临界磁腿的避免事件压住 (16) 的偏置，或直接比较相邻内根与宏观分离内根。[实际动能二阶矩的旧平均 (4)–(6)](massive-kinetic-clock.md)

在最近邻高斯参考中 $Q_w(k)=1-\varphi(k)+\varphi(k)/w$，故 $b_w=0$，$d_w=(w-1)s/[1+(w-1)s]$。要使位移测试在频率 $1/R$ 已明显感受质量截断，参考需 $w\asymp R^2$。三维 $p_*=3/2$ 分支在 $w=R^{3/2+o(1)}$ 就必须完成这项变化，(18) 中的余量由二者的对数尺度差而来。四维临界高斯对照的磁化率幂为二，这个余量为零；有限格距四维 Ising 的 $b_w$ 仍由其实际电流决定。[四维 Ising 高斯极限](https://arxiv.org/html/1912.07973v4#S1) · [四维两点幂及其对数修正界](https://arxiv.org/html/2404.05700v2#S1)
