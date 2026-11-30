# 独立随机磁场中远瓣四点的双侧温度窗口

2026-11-30，作者推导。取实验的两个光滑径向正瓣，形状与最近自由壁的相对距离固定。下面的温度比较适用于两端各自重新计算磁化方差及逐点外场强度的实际实验。写 \(\chi_R=\sum_{|x|_\infty\le R}G_c(x)\)，取固定大倍数 \(C_0\)，写 \(B_R=\sum_{|x|_\infty\le C_0R}G_c(x)^2\)。若两逆温度 \(s,s'\) 均位于 \(|s-\beta_c|\le c/\chi_R\) 的有限盒窗口内，则同一对瓣的外场平均连通四点满足

\[
 \boxed{\qquad
 |\theta_R(s')-\theta_R(s)|
 \le C_{t,\varphi}|s'-s|
       \min\{R^3 B_R/\chi_R,\;R^{3/2}\sqrt{\chi_R}\}.
 \qquad}                                                               \tag{1}
\]

特别地，\(|s_R-\beta_c|\,R^3B_R/\chi_R\to0\) 可以把该温度下的精确期望转到精确临界的同一自由盒和同一场源。严格二点记录上只需 \(|s_R-\beta_c|\chi_R\to0\)。两项取小还给全尺度的 \(C_t R^{9/4}[\log(2+R)]^{-3\varepsilon/4}\) 斜率上界。此外还有一个对任意有限温区成立的热浴比较，右侧只涉及两个端点的零场校准及同一份独立磁场下的平均能量差。现有两组 Monte Carlo 结果测于 \(s_0=0.221654626\)。Qiu 预印本给 \(0.2164203058<\beta_c<0.2293910295\)，其区间并不随 \(R\) 收缩。这些数值和 (1) 尚未在精确临界给出符号。[同形两盒的直接测量](../output/lobe-cumulant.md) · [Qiu，定理 1.1](https://arxiv.org/html/2611.31872v1#S1.SS3)

## 给定外场时的温度阶跃

在有限自由图 \(\Lambda\) 取 \(E=\sum_{i\sim j}\sigma_i\sigma_j\)，无向边计一次。用 \(G_s\) 表示同图逆温度 \(s\) 的零场二点矩阵。两瓣的未归一化系数为 \(b_L,b_R\ge0\)，令 \(b=b_L+b_R\)，

\[
 F_s=G_sb,\qquad V_s=b^{\mathsf T}G_sb,\qquad
 w_{s,i}=b_i/F_{s,i}\quad (b_i>0).
\]

支撑外令 \(w_{s,i}=0\)，\(W_s=\operatorname{diag}w_s\)。给定 \(s,W,V\)，用 \(h=\sqrt{tW}\,g\) 施加独立标准高斯 \(g\)，四枚磁源的系数分别为 \(b,b,b_L,b_R\) 除以 \(\sqrt V\)。记独立场平均的四阶连通矩为 \(\Theta(s;W,V)\)，则 \(\theta_R(s)=\Theta(s;W_s,V_s)\)。固定任意 \(t>0\)，实验取 \(t=1\)。[四阶读数与校准定义](../output/lobe-cumulant.md)

先固定 \(W,V\)。在每一份场中，以 \(Y_j\) 表示这四枚磁源，令

\[
 {\cal H}_{s,h}=\left.\partial_{z_1}\cdots\partial_{z_4}
   \frac{\exp(\sum_j z_jY_j)}
        {\langle\exp(\sum_j z_jY_j)\rangle_{s,h}}\right|_{z=0}.
\]

直接微分连通矩生成函数给 \(\partial_s\kappa_{s,h}(Y_1,\ldots,Y_4)=\operatorname{Cov}_{s,h}(E,{\cal H}_{s,h})\)。若 \(V_s/V\le M\)，任意实背景中，Ding–Song–Sun 二点比较及 FKG 将每枚非负磁源的方差上盖为 \(M\)。沿同一源再倾斜即可控制中心化八阶矩。上式中可将每个 \(Y_j\) 减去其当前均值，因此 \(\|{\cal H}_{s,h}\|_2\le C M^2\)。该界对整份空间变化、可正可负的 \(h\) 一致。[Ding–Song–Sun，任意外场中的协方差比较](https://arxiv.org/abs/2107.09243)

记 \(P_v^{s,h}\) 为真实率一单点热浴，\(\mathcal E_{s,h}\) 为它的 Dirichlet 型。固定多项式 \({\cal H}_{s,h}\) 后，平稳性给出无穷小温度阶跃在时长 \(u\) 内的响应 \(\operatorname{Cov}_{s,h}(E,(I-P_u^{s,h}){\cal H}_{s,h})\)。其余响应为 \(\operatorname{Cov}_{s,h}(E,P_u^{s,h}{\cal H}_{s,h})\)，从 \(u\) 到无穷对 \(\mathcal E_{s,h}(E,P_v^{s,h}{\cal H}_{s,h})\) 积分即得。于是完全松弛、只保留晚时或只保留早时的温度响应，沿 \(s_1\le s\le s_2\) 积分后的绝对值都至多

\[
 C M^2\sqrt{(s_2-s_1)
   [\bar E_W(s_2)-\bar E_W(s_1)]},\qquad
 \bar E_W(s)=\mathbb E_g\langle E\rangle_{s,\sqrt{tW}g},
 \quad M=\sup_{[s_1,s_2]}V_s/V .                                    \tag{2}
\]

这直接由半群及 \(I-P_u\) 在 \(L^2\) 中的收缩性、Cauchy–Schwarz 和 \(\bar E_W'(s)=\mathbb E_g\operatorname{Var}_{s,h}E\) 得到。平方根内恰是两端在相同 \(g\) 下的双向热相对熵之和的外场平均。式 (2) 没有将带场能量的逐点方差上盖为零场比热。[温度阶跃恒等式 (1)](thermal-window.md)

## 从零场比热约束独立场中的热信息

设 \(P(s)=\log Z_\Lambda(s,0)\)，\(P_W(s)=\mathbb E_g\log Z_\Lambda(s,\sqrt{tW}g)\)。对普通高斯方差强度从零积分至 \(t\)，硬自旋恒等式 \(\partial_i^2\log Z=1-m_i^2\) 给出

\[
 0\le P(s)+t\operatorname{tr}(W)/2-P_W(s)
  =\tfrac12\int_0^t\sum_i w_i\mathbb E_g m_i(u)^2\,du
  \le \tfrac{t^2}{4}\operatorname{tr}[(W^{1/2}G_sW^{1/2})^2].       \tag{3}
\]

这里 \(m_i(u)=\langle\sigma_i\rangle_{s,\sqrt{uW}g}\) 关于 \(g\) 为奇函数。其高斯梯度的平方范数至多 \(u\sum_jw_jG_s(i,j)^2\)，故末界由高斯 Poincaré 得到。两种压力在 \(s\) 上都凸，\(t\operatorname{tr}W/2\) 是常数，即使它随格点数增大也从温度割线中精确抵消。

具体地，在 \([s_1-\rho,s_2+\rho]\) 有 \(P''\le M_E\)、\(\operatorname{tr}[(W^{1/2}G_sW^{1/2})^2]\le M_W\) 时，分别用右、左长度 \(\rho\) 的割线上下控制 \(P'_W(s_2), P'_W(s_1)\)。由 (3) 即有

\[
 0\le\bar E_W(s_2)-\bar E_W(s_1)
 \le M_E(s_2-s_1+2\rho)+\frac{t^2 M_W}{2\rho}.                     \tag{4}
\]

还可以直接控制指定 \(s\) 上普通独立场中的平均比热。对每份固定 \(h=\sqrt{tW}g\)，记 \(p_h(s)=\log Z_\Lambda(s,h)\)，令

\[
 K(g)=p_h(s+\rho)+p_h(s-\rho)-2p_h(s)\ge0 .
\]

取该场该温度的两份独立能量 \(E,E'\)。条件矩母函数给
\(\langle e^{\rho(E-E')}\rangle=e^{K(g)}\)，交换副本给相反指数的同一值。因此 \(\mathbb P(\rho|E-E'|>x\mid g)\le\min(1,2e^{K(g)-x})\)。对尾积分得到 \(2\rho^2\operatorname{Var}_{s,h}E\le C(1+K(g)^2)\)。式 (3) 与零场割线二阶差分给 \(\mathbb E K\le\rho^2 M_E+t^2 M_W/2\)。另一方面 \(\nabla_g K=\sqrt{tW}(m_{s+\rho,h}+m_{s-\rho,h}-2m_{s,h})\)，对这三个温度均有 \(\mathbb E_g\|W^{1/2}m_{b,h}\|^2\le tM_W\)。再用一次高斯 Poincaré 得 \(\operatorname{Var}_g K\le16t^2 M_W\)。于是

\[
 \rho\,(\mathbb E_g\operatorname{Var}_{s,h}E)^{1/2}
 \le C[1+\rho^2M_E+t^2M_W+t\sqrt{M_W}].                             \tag{4a}
\]

此处只对两份自旋能量作条件尾估计，再平均真实白噪声。式 (4a) 将 (2) 在很窄温区上的平方根模数提高为线性模数。

## 两侧的零场控制和光滑瓣边

现在取 \(\Lambda=Q_H\)，\(1\le H/R\le C_H<\infty\) 固定，在 \(B_R\) 中取 \(C_0>2C_H+2\)。\(s=\beta_c\) 时有限自由图的二点受全格 \(G_c\) 支配，故 \(\|G_{\beta_c}\|_{\rm op}\le C\chi_R\)，\(\|G_{\beta_c}\|_{\rm HS}^2\le C R^3 B_R\)。在亚临界侧同样成立。对另一侧写 \(A\) 为无向图的邻接矩阵。零场温度微分和 Lebowitz 不等式逐项给 \(0\le G_s'\le G_s A G_s\)。当 \(0\le u\le c/\chi_R\) 时，

\[
 G_{\beta_c+u}
 \ \le_{\rm entry}\ G_{\beta_c}(I-u A G_{\beta_c})^{-1}.
                                                                         \tag{5}
\]

右侧的非负 Neumann 级数解等号矩阵微分方程。比较可在积分不等式上作单调迭代，或用有限维向量场 \(X\mapsto XAX\) 在非负锥上逐项保序的微分比较。取 \(u\|A\|\,\|G_{\beta_c}\|\le1/2\)，从右侧的算子和平方和范数得到两侧均有 \(\|G_s\|_{\rm op}\le C\chi_R,\ \|G_s\|_{\rm HS}^2\le C R^3 B_R\)。零场 Lebowitz 对两个格键求和因此给 \(P''(s)\le C R^3B_R\)。另外 \(0\le V'_s\le b^{\mathsf T}G_sAG_sb\le6\|G_s\|_{\rm op} V_s\)，所以两温度之差 \(\delta\le c/\chi_R\) 时 \(0\le V_{s_2}/V_{s_1}-1\le C\delta\chi_R\)。

该温区内实验双瓣的 \(w_{s,*}\le C_\varphi/\chi_R\) 对所有尺度成立。说明极小源权重的处理。每瓣是距盒壁至少 \(0.23R\) 的径向非增球形 bump。对支撑中任一 \(i\)，取朝该瓣球心的固定开角锥和 \(k\le\eta R\) 的 \(\ell^1\) 壳，在足够大的 \(k\) 每层至少有 \(c k^2\) 个位移 \(z\) 使 \(b_{i+z}\ge c_\varphi b_i\)。若 \(i\) 距瓣心少于其半径的一半，取 \(\eta\) 小后整个小球的源权重都与瓣内最大值可比。其余情况下朝内的锥与球心的距离不增加。这一论证只比较 \(b_i\) 自身，允许支撑沿的 \(b_i\) 指数小。[实验的径向公式](quenched-lobe-sign.md)

在锥上先求未加源权的二点和。全格 MMS 与滑动红外给它至少 \(c\chi_{\lfloor\eta R\rfloor}-C\ge c'\eta^2\chi_R-C\)。这里壳上使用 \(G_c(z)\ge G_c(k e_1)\)，而 \(\sum_{k\le\eta R}k^2G_c(k e_1)\) 从上控制同半径立方的易感率。六面镜像的每点误差至多 \(C\chi_R/R^3\)，合计至多 \(C\eta^3\chi_R\)。先固定足够小的 \(\eta\)，再令 \(R\) 大即可。对 \(s<\beta_c\)，点态温度差至多 \((\beta_c-s)(G_{\beta_c} A G_{\beta_c})_{ij}\)。该矩阵逐行求和至多 \(C\chi_R^2\)，因临界有限盒行和至多 \(C\chi_R\)。缩小 \(c\) 后，锥上仍有至少 \(c_\eta\chi_R\)。另一侧直接用 GKS。最后乘上 \(c_\varphi b_i\)，得到 \(F_{s,i}\ge c_\varphi b_i\chi_R\)。[有限盒严格记录的原锥比较](disorder-boundary.md) · [原格 MMS 与滑动红外，命题 5.1、定理 5.6](https://arxiv.org/html/1912.07973v4#S5) · [自由盒镜像证明](https://arxiv.org/html/2011.02814#S3)

因此对固定的外场方差 \(W=W_{s_2}\) 或上述温区任一点的校准，(4a) 可以取 \(\rho=c'/\chi_R,\ M_E=C R^3B_R,\ M_W=C R^3B_R/\chi_R^2\)。将 (1) 所用区间半径取为 (5) 允许半径的一小部分，留足两边割线的余量。由 \(\chi_R^2\le C R^3B_R\)，(4a) 的右侧至多 \(C_t R^3B_R/\chi_R^2\)。从而

\[
 (\mathbb E_g\operatorname{Var}_{s,\sqrt{tW}g}E)^{1/2}
       \le C_t R^3B_R/\chi_R .                                       \tag{5a}
\]

将这个上界用于 (2) 的证明，在固定 \(W\)、固定 \(V\asymp V_{\beta_c}\) 下，无论完全松弛还是截取温度脉冲的早时、晚时，积分响应的绝对值均至多 \(C_t\delta R^3 B_R/\chi_R\)。任何固定校准只要满足相同的 \(w_*\) 和 \(V\) 比较也可用。

另有一条逐场界。令 \(U=6\sum_{i\in\Lambda}\sigma_i\)，则 \(U+E\) 和 \(U-E\) 都关于各个自旋递增。对它们用 FKG，得到 \(\operatorname{Var}_{s,h}E\le\operatorname{Var}_{s,h}U\le36\mathbf1^{\mathsf T}G_s\mathbf1\le C R^3\chi_R\)。因此这个误差也至多 \(C_t\delta R^{3/2}\sqrt{\chi_R}\)。

## 各自重新校准时的代价

以下各式先对一般有限图写。置 \(G=G_{s_1}\)、\(V=V_{s_1}\)、\(a=b/\sqrt V\)、\(f=Ga\)、\(e=V_{s_2}/V-1\ge0\)，\(W_j=W_{s_j}\)。由 GKS 有 \(W_2\le W_1\) 逐项成立。保持自旋温度 \(s_1\)，沿直线把 \(W_1\) 变为 \(W_2\)。有无需逐点相对精度的估计

\[
 |\Theta(s_1;W_1,V)-\Theta(s_1;W_2,V)|
 \le C_t\left[e+\sqrt{e\,\operatorname{tr}[(W_1^{1/2}G W_1^{1/2})^2]}\right].
                                                                         \tag{6}
\]

证明对独立高斯方差微分。设 \(D_1,\ldots,D_4\) 是四枚源的方向导数。第 \(i\) 项等于 \(-t\,\mathbb E_g D_1\cdots D_4(m_i^2)/2\) 乘方差变化量。在任意实背景，任意非空 \(J\subseteq\{1,2,3,4\}\) 都有 \(|D_J m_i|\le C f_i\)。这是双副本异号域的带根导数界。具体地，对第一枚正源 \(Y_j\) 与 \(\sigma_i\) 的协方差，先在异号域平均其两副本差的乘积，给同号域上的正测度。在四枚源上实平移后，中心化矩母函数至多 \(f_i\exp(C\sum|z_j|^2)\)，由任意场二点比较及宏观源次高斯性得到。各个至多三阶的剩余混合矩因而至多 \(C f_i\)，分母的导数只含有界中心矩。[带根的任意背景导数，式 (7) 的证明](disorder-nonlinearity.md)

在方差插值的任何时刻，未微分的 \(m_i\) 有 \(\|m_i\|_2\le\sqrt{t (GW_1G)_{ii}}\)，证明同 (3)。将两因子的四枚导数分配后，用 \(\Delta_i=w_{1,i}-w_{2,i}\ge0\) 求和。非空的两组至多 \(C\sum_i\Delta_i f_i^2\)。其余项至多 \(C_t(\sum_i\Delta_i f_i^2)^{1/2}(\sum_i\Delta_i(GW_1G)_{ii})^{1/2}\)。第一个和有精确比较

\[
 \sum_i\Delta_i f_i^2
 =\frac1V\sum_i b_i(F_{s_2,i}-F_{s_1,i})
                   \frac{F_{s_1,i}}{F_{s_2,i}}\le e .
\]

第二个和至多 \(\operatorname{tr}[(W_1^{1/2}G W_1^{1/2})^2]\)，证得 (6)。最后在 \(s_2,W_2\) 把 \(V\) 换成 \(V_{s_2}\)，四阶读数精确乘 \((1+e)^{-2}\)。新归一化下四点的绝对值由中心四阶矩一致上盖。

以上三段依次为在低逆温端改变 \(W\)、用共同 \(W_2\) 改变耦合、在高逆温端改变 \(V\)。在 \(e\le1\) 时，合并给任意有限图的端点比较

\[
 |\theta_R(s_2)-\theta_R(s_1)|
 \le C_t\left[
 e+\sqrt{e\,\operatorname{tr}[(W_1^{1/2}G W_1^{1/2})^2]}
   +\sqrt{(s_2-s_1)[\bar E_{W_2}(s_2)-\bar E_{W_2}(s_1)]}
 \right].                                                               \tag{7}
\]

在上述双瓣临界窗口中，可将 (6) 在小温差处进一步改进。先用 \(\Delta_i f_i=w_{2,i}(F_{s_2,i}-F_{s_1,i})/\sqrt V\) 保留一阶温差，再取 Cauchy–Schwarz，得到

\[
 \sum_i\Delta_i f_i\sqrt{(GW_1G)_{ii}}
 \le\frac{\|W_1^{1/2}(F_{s_2}-F_{s_1})\|_2}{\sqrt V}
        \sqrt{\operatorname{tr}[(W_1^{1/2}G W_1^{1/2})^2]} .
\]

在这段温区 \(0\le F'_s\le G_s A G_sb\) 逐项成立，\(\|G_s b\|_2^2\le\|G_s\|_{\rm op}V_s\le C\chi_R V\)。配合 \(w_{1,*}\le C/\chi_R\)，第一个因子至多 \(C\delta\chi_R\)。第二个因子至多 \(C\sqrt{R^3B_R}/\chi_R\)，故这里的误差至多 \(C_t\delta\sqrt{R^3B_R}\)。其余外场项及磁化归一化共付 \(C_t e\le C_t\delta\chi_R\)。由于 \(\chi_R^2\le C R^3B_R,\ B_R\le\chi_{C_0R}\le C\chi_R\)，上述两种热响应上界都能支付校准误差，证得 (1)。

在所有尺度，按临界空间上界用 \(\sqrt{\chi_{C_0R}}[\log(2+\chi_{C_0R})]^{\varepsilon/2}\) 截断有限泡，得到 \(B_R\le C\sqrt{\chi_R}[\log(2+\chi_R)]^{-3\varepsilon/2}\)。内圈直接求二点平方，外圈用一个二点上界乘截断易感率。因 \(\chi_R\ge cR^{4/3}\)，故 \(R^3B_R/\chi_R\le C R^3\chi_R^{-1/2}[\log(2+R)]^{-3\varepsilon/2}\)。将此式与 (1) 的第二项取几何平均，消去 \(\chi_R\)，得到全尺度斜率 \(C_t R^{9/4}[\log(2+R)]^{-3\varepsilon/4}\)。在 \(p_*<3/2\) 的严格记录，已有 \(B_R\le C\chi_R^2/R^3\) 直接给出开头较宽的窗口。这些界比较同一盒内两个耦合的真实期望。统计误差、零场校准抽样误差，以及向无限自由态移去边界，均各有自己的估计。[热泡截断与临界红外输入](thermal-window.md) · [严格记录的平方泡比较](response-intersection.md)

## 仅用已知温度端点比较整段

给出包围 \(\beta_c,s_0\) 的确定区间 \([l,u]\)。令

\[
 e_*=V_u/V_l-1,\qquad T_*=\sum_{ij}w_{l,i}w_{l,j}G_u(i,j)^2,\qquad
 J_*=(u-l)[\bar E_{W_u}(u)-\bar E_{W_u}(l)] .
\]

当 \(e_*\le1\)，无需在区间内部取新的温度就有

\[
 \sup_{s,s'\in[l,u]}|\theta_R(s)-\theta_R(s')|
       \le C_t[e_*+\sqrt{e_*T_*}+\sqrt{J_*}].                          \tag{8}
\]

确实，对区间每一点先在该温度将 \(W_s\) 换为 \(W_u\)，(6) 中的相对方差差至多 \(e_*\)。由 \(W_s\le W_l,\ G_s\le G_u\) 的逐项界，平方迹至多 \(T_*\)。再把磁化共同除以 \(\sqrt{V_l}\)，依四次齐次性只付 \(C e_*\)。此后两点均用 \(W_u,V_l\)，(2) 中的能量随温度非减，故其平方根至多 \(\sqrt{J_*}\)。当两个端点本身有可认证的二点和能量差界时，(8) 比较区间内未知临界点的同盒期望。现有主实验没有给出这两个端点的 \(T_*,J_*\) 或相应精度的符号认证。

## 用有限零场图独立指定调温序列

上述窗口允许研究用的 \(s_R\) 完全由有限零场计算定义。这里给出两个能以有理运算核验的停止条件。取有理 \(v=\tanh s\in[1/8,1/3]\)，这个区间包含 \(\tanh\beta_c\)。所有有限自由图零场偶自旋矩都是 \(v\) 的有理函数，分母为严格正的无源高温图配分和。

* 若某个 \(Q_m\) 的 Simon–Lieb 边界和 \(v\sum_{x\in Q_m,y\notin Q_m,\ x\sim y}\langle\sigma_0\sigma_x\rangle_{Q_m,s}^{\rm f}<1\)，则 \(s<\beta_c\)。反过来每个 \(s<\beta_c\) 由指数衰减在充分大的立方体满足此条件。[Duminil–Copin–Tassion 的有限集判据和锐性](https://arxiv.org/abs/1502.03050)
* 对有 \(L^3\) 个点的内立方 \(C_L\)，若某个包含它的有限自由外盒在 \(s\) 下有 \(\langle(\sum_{x\in C_L}\sigma_x)^2\rangle^{\rm f}>1000 L^5\)，则 \(s>\beta_c\)。事实上对 \(1/10\le s<\beta_c\)，单位最近邻红外界以 \(1/[s\,\mathscr E(k)]\) 从上控制全格傅里叶二点，\(\mathscr E(k)=2\sum_j(1-\cos k_j)\ge4|k|^2/\pi^2\)。以 \(C_L\) 的指标傅里叶平方为测试，在 \(|k|\le1/L\) 用 \(|\widehat{\mathbf1}_{C_L}|\le L^3\)，其余用 \(|k|^{-2}\le L^2\) 与 Parseval，即得小于 \(1000 L^5\) 的上界。积分的测度为 \(d^3k/(2\pi)^3\)。GKS 把每个有限自由盒上盖于全格，在固定盒内令 \(s\uparrow\beta_c\) 即包括临界点。对于每个 \(s>\beta_c\)，平移不变的自由态是正负纯相的等权混合。正相中的 GKS 给每对自旋的二点至少 \(m_+(s)^2>0\)。故先选 \(L>1000/m_+(s)^2\)，再对该固定内盒作自由耗尽，一定出现严格越界。[红外界的归一化，式 (5.7)、(5.9)](https://arxiv.org/html/1912.07973v4#S5.SS2) · [Bodineau 的平移不变态定理](https://arxiv.org/abs/math/0409079)

对每个整数 \(R\ge2\)，按固定次序交错枚举上下有理端点、内外盒尺寸与两项严格证书，直到得到 \(v_-<v_+\)、\(v_+-v_-\le R^{-5/2}/2\)。两个开相在临界点两侧都有任意近的有理参数，每项所需有限盒的存在性已在上面证明。因此对每个 \(R\) 此定义会停止。令 \(s_R=\operatorname{arctanh}v_-\)，由区间内该函数导数至多 \(9/8\)，得到

\[
 0<\beta_c-s_R\le R^{-5/2},\qquad
 |\theta_R(s_R)-\theta_R(\beta_c)|
       \le C_t R^{-1/4}[\log(2+R)]^{-3\varepsilon/4}.                 \tag{9}
\]

两种零场证书均与远瓣四点的符号独立，也无需先知隐藏常数 \(c,C_{t,\varphi}\) 才能选出 \(s_R\)。这一构造只证明逐尺度有限终止，现有推导没有可供实验预算使用的外盒尺寸界。本文没有在 \(R=12,20\) 算出新的有理括区，亦没有把固定 \(s_0\) 的旧样本视作 (9) 定义的样本。
