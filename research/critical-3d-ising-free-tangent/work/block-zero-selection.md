# 接回真实块间键时的首个 Lee–Yang 零点

取有限连通的自由格块，在非负有限权 $a_x$ 上用未归一化磁源 $S=\sum a_x\sigma_x$。写 $Z(z)=\langle e^{zS}\rangle$，首个正虚零点为 $i\alpha$。下面给出将多个这样的块用**原最近邻接缝**相连时，原重根分裂的首项，并给出任意格距有效的一次有限强度试验。最后的目标是原无限自由态的方差归一磁化。

## 固定格块上的重根分裂

设各块相同且均在相同原耦合，各块上的磁源也在相同坐标取值。设 $Z$ 在 $i\alpha$ 单根，记
$$
 \rho_u=\frac{\langle\sigma_u e^{i\alpha S}\rangle}{Z'(i\alpha)}>0 .
$$
非负源的单根性和逐站正留数来自有限连通铁磁体；零场有翻转对称性。[首磁零点及留数 (2)–(3)](../../critical-3d-ising-lorentzian/work/dominant-magnetic-zero.md)

将 $m$ 个格块并放，块内耦合保持原值，仅将各条真实块间键 $e=(u,v)$ 从零调到 $sJ_e$，$0\le s\le1$。对粗邻接图 $G$ 中每一对块 $i,j$ 定义
$$
 w_{ij}=\sum_{e=(u,v):\ u\in i,v\in j}J_e\rho_u\rho_v,
 \qquad
 P_G(x)=\sum_{M\text{ 为 }G\text{ 的匹配}}
 (-1)^{|M|}x^{m-2|M|}\prod_{ij\in M}w_{ij}.
$$
记 $r_G$ 为 $P_G$ 的最大实根。对每组固定格块，随 $s\downarrow0$，总磁源 $\sum_i S_i$ 的首正虚零点高度满足
$$
             \alpha_{\rm join}(s)=\alpha-\sqrt{s}\,r_G+o(\sqrt{s}).       \tag{1}
$$
例如将八个同边长自由立方块拼成 $2\times2\times2$ 阵列，用完全立方对称的体源时，各面 $w_{ij}=w$ 相同。此时 $P_G(x)=x^8-12wx^6+42w^2x^4-44w^3x^2+9w^4$，各系数是立方图上相应大小匹配的直接计数。

单块配分函数在互不相连时相乘，原首根有 $m$ 重。证明取 $z=i(\alpha+\sqrt{s}\,x)$。对每个物理接缝使用
$$
 e^{sJ_e\sigma_u\sigma_v}=\cosh(sJ_e)[1+\tanh(sJ_e)\sigma_u\sigma_v].
$$
去掉不依赖 $z$ 的正因子，由独立块得到一个物理接缝子集 $E'$ 的有限和。若其中有 $k$ 条键，触及 $l$ 个不同格块，它的贡献为 $O(s^{k+(m-l)/2})$，因为其余 $m-l$ 个块各给 $Z(z)=i\sqrt{s}\,xZ'(i\alpha)+O(s)$。达到最低阶 $s^{m/2}$ 只可能有 $l=2k$。此时粗块两两匹配，每条键贡献的两端函数分别为 $Z'(i\alpha)\rho_u+O(\sqrt{s})$ 及 $Z'(i\alpha)\rho_v+O(\sqrt{s})$。除以 $(i\sqrt{s}\, Z'(i\alpha))^m$ 后的极限正是 $P_G(x)$，在复 $x$ 的紧集上一致。有限正耦合的 Lee–Yang 性使所有 $x$ 极限根实。用 Rouché 定理先在 $i\alpha$ 的固定小邻域计数，再在包含 $P_G$ 全部根的 $x$ 圆内计数，均为 $m$；在 $0$ 与该邻域之间没有额外零点。多项式关于原点根对称，给出 (1)。由次高系数，粗图所有根平方和为 $2\sum_{ij}w_{ij}$，故 $r_G\ge(2\sum_{ij}w_{ij}/m)^{1/2}$。两块时恰为 $\sqrt{w_{12}}$。

式 (1) 同时读取整张面的留数平方和。它适用于固定数量的小块，但其 $o(\sqrt{s})$ 逐格块成立。单物理键的一般零点速度上界已见[旧稿式 (5a)](../../critical-3d-ising-lorentzian/work/dominant-magnetic-zero.md)；两个独立块在 $s=0$ 的重根须用上述平方根坐标。

## 单桥的有限强度上界

现在仅在两块间加一条强度 $J>0$ 的真实键，$t=\tanh J$。对 $0<y<\alpha$ 令
$$
 H_u(y)=\frac{\langle\sigma_u e^{iyS}\rangle}{i Z(iy)} .
$$
正的混合磁谱给 $H_u(y)\ge2y\rho_u/(\alpha^2-y^2)$。这可由有号虚轴极点 $(\pm i\alpha,\rho_u)$ 的配对展开得到，其余各对极点与可能的非负线性项在该区间同号。[单点混合正谱](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md)

忽略正的归一化因子，两块实特征函数等于 $Z(iy)^2[1-tH_u(y)H_v(y)]$。于是物理首零点有不含高阶余量的上盖
$$
 \alpha_{\rm one}\le \sqrt{\alpha^2+t\rho_u\rho_v}-\sqrt{t\rho_u\rho_v}.   \tag{2}
$$
其他同向物理键接回时，负四阶累积量还可用铁磁耦合单调性下传。单站桥在 (2) 中只付一对留数，多个平行端口在固定正强度一般相互关联，不能将 (1) 的系数直接代替 (2) 的 $\rho_u\rho_v$。

## 两镜块整条接缝在有限强度的判据

在两枚反射对称块之间取一组原法向接缝，端点 $u$ 与其镜像相连。块磁源亦镜面对称。可先只用该面上的任意子集 $I$；参数 $t$ 为保留键的共同高温权。给定 $0<y<\alpha$，写
$$
 \varphi=Z(iy)>0,\quad b_A=\langle\sigma_A e^{iyS}\rangle,\quad
 M_1=\sum_{u\in I}|b_{\{u\}}|^2,
 \quad Z_I(q)=\Big\langle\prod_{u\in I}(1+q\sigma_u\sigma'_u)\Big\rangle,
$$
其中 $\sigma,\sigma'$ 为两份独立的单块原自旋，$0<q\le\tanh\beta_c$。若
$$
                        q M_1 > 2\varphi\sqrt{Z_I(q)},               \tag{3}
$$
则存在 $0<t<q$，使两块在真实减弱键 $\operatorname{arctanh} t$ 下的首零点不高于 $y$。所需数据为一个格块的虚场单点响应与一个**零场**面重叠配分和，规则也允许不规则的端口集合。

证明中，镜块同向虚场的未归一化特征函数为
$$
 N_t(y)=\sum_{A\subset I}(-1)^{|A|}t^{|A|}|b_A|^2 .
$$
这是由于 $b_A$ 在 $|A|$ 偶时为实，在奇时为纯虚数。去掉所有负的三次及以上项，再用
$$
 \sum_{A\subset I}q^{|A|}|b_A|^2
 =\Big\langle e^{iy(S-S')}\prod_{u\in I}(1+q\sigma_u\sigma'_u)\Big\rangle
 \le Z_I(q)
$$
来支付所有二次及以上项，便得 $N_t(y)\le\varphi^2-tM_1+(t/q)^2 Z_I(q)$。在 (3) 下 $t=2\varphi^2/M_1$ 可取，因为 $Z_I(q)\ge1$ 且 $\varphi\le1$。此时 $N_t(y)<0$，而 $N_t(0)>0$，由连续性得根。若玻尔兹曼因子统一用 $t_e$，同样可先以任一给定 $q_e$ 加权再作相同的一参数缩放。

面压强还有仅用零场非对角二点的上盖。对每条保留键任选 $0\le q_u\le\tanh\beta_c$，定义
$$
 L_{uv}=\mathbf1_{u\ne v}\sqrt{q_u q_v}\,G_{\rm block}(u,v),\qquad E=\operatorname{tr}L^2 .
$$
若 $E<1$，则
$$
 Z_I(\mathbf q)\le\det(I-L^2)^{-1/2}\le (1-E)^{-1/2}.
$$
确实，展开 $Z_I$ 后在偶集合 $A$ 上出现 $\langle\sigma_A\rangle^2$；两次用零场 Wick 上盖，得到 $A$ 上两份有色完全匹配。叠加两份匹配只产生交替偶圈，包括对同一条边来回一次的二圈。全部端点互异的项恰出现在 $\exp(\sum_{k\ge1}\operatorname{tr}(L^{2k})/(2k))$ 的展开中，一枚长度 $2k$ 的交替圈以起点及方向的重数计算，二圈给 $L_{uv}^2$。允许同圈重访和不同圈共享顶点只会增加非负项。这证明第一个界；第二个界对 $L^2$ 的非负本征值展开对数，使用 $\operatorname{tr}(L^{2k})\le E^k$。所得有限格试验为
$$
    E<1,\qquad \sum_{u\in I}q_u|b_{\{u\}}|^2>2\varphi (1-E)^{-1/4}.    \tag{4}
$$
满足 (4) 时，把原匹配键的高温权同时调为 $t_u=\lambda q_u$，取 $\lambda=2\varphi^2/\sum q_u|b_{\{u\}}|^2<1$，前述同向虚场和式给出真正的磁零点。式 (4) 的 $E$ 没有 $u=v$ 的格距接触项；按真实的单点响应与格块二点共同选择稀疏面端口，可直接比较多个不同接缝方案。

在边长 $R$ 的两块用体窗总磁源，若 (3) 沿无界尺度在 $y\sqrt{R^3\chi_R}\le C$ 下成立，可在无限临界自由态取得固定光滑宽包络的 Binder 下界。确实，任一零场 Lee–Yang 磁源的负四阶累积量至少为 $12/y^4$，只需一个高度不超过 $y$ 的零点。把弱接缝和删边恢复到原耦合，再耗尽自由外盒，物理四点按铁磁有号 Ursell 单调性保留下界；随后用非负的光滑宽包络逐项支配测试，方差上盖为 $C'R^3\chi_R$。[四阶谱与方差单位](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/lee-yang-route.md) · [Ursell 单调性及修正](https://arxiv.org/abs/2611.09151)

单次判据存在可量化的极限。仍设 $y<\alpha$，$V=\langle S^2\rangle$，$F_u=\langle S\sigma_u\rangle$。混合磁谱的每个正极点高度都至少为 $\alpha$，故
$$
 H_u(y)\le\frac{yF_u}{1-(y/\alpha)^2},\qquad
 \varphi\le e^{-Vy^2/2}.
$$
后一式逐个对 Lee–Yang 乘积使用 $\log(1-t)\le-t$。记 $q_{\max}=\max q_u$。由协方差 Cauchy–Schwarz，
$\sum q_uF_u^2/V\le\|\operatorname{diag}(q)+L\|\le q_{\max}+\sqrt E$。只取 $Z_I$ 中常数和两站项又给 $Z_I(\mathbf q)\ge1+E/2$。于是对 (3) 的相对读数，含 $E\ge1$ 的情况也有
$$
 \frac{\sum q_u |b_{\{u\}}|^2}{2\varphi\sqrt{Z_I(\mathbf q)}}
 \le\frac{\sqrt{2+q_{\max}^2}}{e[1-(y/\alpha)^2]^2}.                 \tag{5}
$$
这里 $(q_{\max}+\sqrt E)/\sqrt{1+E/2}\le\sqrt{q_{\max}^2+2}$，且 $t e^{-t/2}\le2/e$。要让 (3) 通过，必须有
$y/\alpha>\sqrt{1-[(2+q_{\max}^2)^{1/2}/e]^{1/2}}$。因此若子块的首根在所需物理单位中已经逃到无穷，单次用单站奇项的试验不能直接把它拉回有界区。接缝机制若要发挥作用，需跨多个尺度保住**可反复使用的有限比例下降**，或把用 $Z_I$ 一并上盖掉的高阶奇端口读回来。

有两个尚缺的尺度估计。一是 (1) 若用来归纳，须在以原块方差规范的有限相对位移上控制重复触块项；另一个可直接使用的入口是 (3)，它要求端口虚场响应在可承受的面压强下集体增大。在固定有限格块，$y\uparrow\alpha$ 时 $\varphi\downarrow0$ 且 $M_1$ 有正极限，所以 (3) 总能从原首零点取得严格下降。然而下降的**相对幅度**与 $R^3\chi_R$ 的匹配仍无统一下界。单凭零点分裂存在，不能推出非高斯子列。
