# 单位磁场下的逐点协方差损失与随机电流删域

2026-11-30。以下是本单元的作者推导。目标量为原零场、固定非负紧支撑探针的四阶缺口。两个结论可在单位归一化外场直接使用。其一，每对根点的协方差损失与这对根点的零场四阶累积量可用与格距无关的常数双向比较，且删域后每条记录都有正权。其二，普通 FK 簇几何的重加权在确定的稀疏根对上至多贡献根对所占的体积分数。下面给出已能支付的短程部分和仍待证的宏观删域估计。

## 有限场与零场的逐根比较

在有限自由图 \(\Lambda\) 上取非负对耦合和零场。记 \(Y=\sum_i a_i\sigma_i\)，\(a_i\ge0\)，\(\mathbb E_0Y^2=1\)。下标 \(s\) 表示指数中增加 \(sY\)，固定 \(s>0\)。令 \(G_{xy}=\mathbb E_0\sigma_x\sigma_y\)，\(T_{xy}(s)=G_{xy}-\operatorname{Cov}_s(\sigma_x,\sigma_y)\)，\(H_{xy}=-\kappa_0(\sigma_x,\sigma_y,Y,Y)/2\)。以下比较包括 \(x=y\)。

\[
c(s)H_{xy}\ \le\ T_{xy}(s)\ \le\ C(s)H_{xy},\qquad
c(s)=\frac{s^2}{2}e^{-s^2/2}(1+e^{-s^2/2}),\qquad C(s)=s^2e^{s^2/2}.
\tag{1}
\]

对于任意确定的非负根对权重，两边均可直接加权求和。取权重 \(a_xa_y\)，有 \(\sum a_xa_y T_{xy}(s)=1-\operatorname{Var}_sY\)，\(\sum a_xa_y H_{xy}=(3-\mathbb E_0Y^4)/2\)。已有 Lee–Yang 乘积给出更锋利的标量常数。式 (1) 的用途是保留根点的空间分辨率。[有限强度的标量比较](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/magnetic-inverse-02.md) · [原场外场响应 CA9](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/cubic-amplitude.md)

以下 (2) 的平方配分函数比沿用 [WR5](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/weighted-root-deletion-kernel-obstructions.md)，对 (3) 取源平均的恒等式已见[删域电荷原稿 (1)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/deleted-charge-trace-boundary-layer.md)。本稿复写这两步以固定归一化；随后用有序 Wick 增量作有限场的逐记录双边估计。

在零场取两路独立随机电流，源分别是 \(\{x\}\triangle\{y\}\) 和空集。令 \(C_x\) 为并支撑中包含 \(x\) 的顶点分量，保留孤立根。对 \(D\subset\Lambda\) 定义
\[
M_D(s)=\mathbb E_{D,0}\exp\!\left(s\sum_{i\in D}a_i\sigma_i\right),\qquad
v_D=\operatorname{Var}_{D,0}\sum_{i\in D}a_i\sigma_i,\qquad \ell_D=1-v_D .
\]
\(D\) 始终取自由诱导子图，保留原 \(a_i\) 的归一化。对于 \(G_{xy}>0\)，有
\[
\operatorname{Cov}_s(\sigma_x,\sigma_y)
=G_{xy}\,\mathbb E^{xy,\varnothing}_{0}
\left(\frac{M_{\Lambda\setminus C_x}(s)}{M_\Lambda(s)}\right)^2 .
\tag{2}
\]
若 \(x,y\) 分属原图的两个互不作用的连通分量，两项协方差以及混合四阶累积量均为零，可直接略去该根对。

证明 (2)。增设鬼点 \(g\)，鬼边耦合为 \(sa_i\)。切换引理把正场截断二点函数写为正场有源、无源两路电流的未归一化权重，限制 \(x\) 与 \(g\) 不连通，再除以正场无源配分函数的平方。对于 \(x=y\)，这是无源、无源两路并支撑中根不接鬼点的概率。固定根分量的顶点集 \(C\)。跨 \(C\) 的所有边在两路电流中均为零，包含从 \(C\) 通向鬼点的边。\(C\) 内的电流权以及将全体 \(C\) 连到根的约束与零场相同。在 \(\Lambda\setminus C\) 加上鬼点后，两路电流各自无源，所以该外部总权相对于零场乘上 \(M_{\Lambda\setminus C}(s)^2\)。全图无源归一化乘上 \(M_\Lambda(s)^2\)。求和即得 (2)。这是有限图切换公式的分量分解，使用的组合切换对非均匀非负鬼边同样成立。[Ott 的正场协方差切换公式，§2.4](https://arxiv.org/abs/1810.06869)

右端在 \(s=0\) 的二阶展开给出
\[
H_{xy}=G_{xy}\,\mathbb E_0^{xy,\varnothing}\ell_{\Lambda\setminus C_x}.
\tag{3}
\]
式 (2)–(3) 使用同一零场记录。下面按每个 \(D\) 比较有限场损失和 \(\ell_D\)。GKS 以及探针的非负性保证
\[
\frac{s^2}{2}\ell_D\le M_\Lambda(s)-M_D(s)
\le e^{s^2/2}-e^{v_Ds^2/2}
\le \frac{s^2}{2}e^{s^2/2}\ell_D .
\tag{4}
\]
左界来自矩级数各系数的有序性及二次项。右界采用仓库的有序 Wick 增量比较。为处理被删顶点，将其作为孤点放回，起始探针在这些点取零。先在受限探针上将耦合加回，再在终图将探针恢复。第一步由有序 Wick 定理控制每个偶阶的矩增量。第二步用零场 Wick 上界，求和中新增的探针单项式系数均非负。第 \(2k\) 阶总增量至多为 \((2k-1)!!(1-v_D^k)\)，从而得到 (4)。这里采用的是仓库原稿的模型比较定理。[有序 Wick 增量，式 (3)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md)

现在 \(1\le M_D\le M_\Lambda\le e^{s^2/2}\)。将 (4) 乘上 \((1+M_D/M_\Lambda)/M_\Lambda\)，便得
\[
c(s)\ell_D\le 1-(M_D/M_\Lambda)^2\le C(s)\ell_D .
\tag{5}
\]
由 (2) 与 (3) 得 (1)。下界这一方向仅用 GKS、二阶项与零场 Gaussian 矩上界。

## 普通 FK 几何能占用的根对

记 \(\phi_s\) 为正场 Edwards–Sokal 测度的普通边边际，\(p_s(x,y)=\phi_s(x\leftrightarrow y)\)，连通仅计普通边。普通分量 \(B\) 的权重为 \(b_B=\sum_{i\in B}a_i\)，其条件颜色均值为 \(q_B=\tanh(sb_B)\)。记 \(m_x(s)=\langle\sigma_x\rangle_s\) 和 \(g_x=\langle\sigma_xY\rangle_0=(Ga)_x\)。逐根点有下列三项非负恒等式
\[
m_x(s)m_y(s)=
\big[p_s(x,y)-p_0(x,y)\big]
+\mathbb E_{\phi_s}\!\left[\mathbf1_{\{B_x\ne B_y\}}q_{B_x}q_{B_y}\right]
+T_{xy}(s).
\tag{6}
\]
第一项测量外场改变普通簇几何的效应。普通边分布服从正场随机簇倾斜，正场打开一条合并质量 \(b,b'\) 的边时，开闭比相对零场多乘 \(1+\tanh(sb)\tanh(sb')\)，由单调耦合得到 \(p_s\ge p_0\)。第二项是两个不同普通簇在正场下颜色同向的乘积响应。两项之和等于原始二点函数的增量，这给出 (6)。最后一项由 (2) 非负。已有仓库原稿给出物理边倾斜、标量方差/熵补偿及同场双电流鬼连接的校准。[普通边及条件颜色公式 MC3–MC8](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/magnetic-cluster.md) · [普通 FK 簇的磁响应](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/fk-magnetic-elasticity.md)

GHS 给 \(m_x(s)\le sg_x\)，另由 \(\langle \sigma_x\sinh(sY)\rangle_0\) 的非负 Taylor 系数得到 \(m_x(s)\ge s e^{-s^2/2}g_x\)。所以 \(\rho_x=a_xg_x\) 是总质量一的零场源分布，并且 (6) 每项乘 \(a_xa_y\) 后至多为 \(s^2\rho_x\rho_y\)。特别地，对任意确定的根对集合 \(E\)，单位强度外场中 \(E\) 能承担的几何补偿至多为 \((\rho\otimes\rho)(E)\)。该界付的是完整带源簇测度变化，且 \(E\) 以外没有负的 \(T_{xy}\) 能抵消 \(E\) 内的协方差损失。[GHS](https://doi.org/10.1063/1.1665211)

在题面的紧支撑探针下，原无限体积律满足
\[
\max_x\rho_x\le C_\varphi R^{-3},\qquad
(\rho\otimes\rho)(|x-y|_\infty\le r)\le C_\varphi(1+r)^3/R^3 .
\tag{7}
\]
一个仅用二阶矩的推导如下。记 \(w_x=\varphi(x/R)\)，\(V_R=\operatorname{Var}\sum w_x\sigma_x\)。其支撑直径为 \(O_\varphi(R)\)，且在一个边长 \(c_\varphi R\) 的内部立方盒中 \(w\) 有正下界。对 \(\chi_r=\sum_{|u|_\infty\le r}G(0,u)\)，盒内重叠计数给 \(V_R\ge cR^3\chi_{\epsilon R}\)。对任一固定 \(A>\epsilon\)，有 \(\chi_{AR}\le C_{A,\epsilon}\chi_{\epsilon R}\)。取边长小于 \(\epsilon R/2\)、与 \(R\) 同阶的格盒 \(B\)，并取含 \(B+[-AR,AR]^3\) 的较大盒。由非负性和对 \(u\in B\) 平均，\(\chi_{AR}\) 至多为这两个盒的总自旋协方差除以 \(|B|\)。较大盒可由有界个 \(B\) 的平移覆盖，每个协方差由 Schwarz 界至多为 \(\operatorname{Var}(\sum_B\sigma)\le |B|\chi_{\epsilon R}\)。因此在支撑内 \(w_x(Gw)_x/V_R\le C\chi_{AR}/V_R\)，即得 (7)。整数舍入可吸收进常数。

不仅几何补偿，净恢复力来自上述近对的份额也只有同阶。因为 \(h-\langle Y\rangle_h=\int_0^h\sum_{xy}a_xa_yT_{xy}(s)\,ds\)，短对份额至多为 \(C_\varphi h^3(1+r)^3/(3R^3)\)。对角项本身有 \(T_{xx}(s)=m_x(s)^2\)，故固定 \(h>0\) 时，它至少贡献
\[
\left(\int_0^h s^2e^{-s^2}\,ds\right)\sum_x\rho_x^2
\ge c_{\varphi,h} R^{-3}
\tag{8}
\]
（Schwarz 与支撑点数）。这是实际的正恢复力，明确给出其消失速率。先取固定 \(R\) 的自由盒穷竭，紧支撑保证各带源期望收敛；有限盒可用其本身方差归一化，再取极限。式 (1)、(6)–(8) 的自旋量无需假设一个无限体积带源电流律。仅在有限图使用的删域条件应对盒极限保持相应的下界。

## 宏观缺口与有限校准

在有限盒中先以 \(\mathbb P(X=x,X'=y)=a_xa_yG_{xy}\) 抽根，再抽出 (2) 的零场 \(C_X\)。此根对律与上节 \(\rho\otimes\rho\) 分工不同。若能在无界探针尺度、其自由盒穷竭下，以固定正概率使 \(\ell_{\Lambda\setminus C_X}\ge\epsilon>0\)，(3) 就给原场非高斯子列。一个可验证的下界是：给定 \(C_X\)，从同一零场根对分布**独立**再抽一对 \(u,v\)。若任一端被删，或二者在剩余格图中物理断开，其 \(a_ua_vG_{uv}\) 权重全数计入 \(\ell_{\Lambda\setminus C_X}\)，由删域后两点函数为零及 GKS 得证。更广的事件可使用 \(G_{\Lambda\setminus C_X}(u,v)\le(1-\eta)G_{uv}\)。目前没有证明该独立对在宏观删域中以正概率遭受固定比例损失。式 (7)–(8) 已经定量排除了仅靠同点或固定距离根对支付单位外场缺口的尝试。

在四边形 \(0,1,2,3,0\) 依次取 \(\tanh J_e=(1/3,2/5,1/2,1/4)\)，探针先取 \(b=(1,2,1,0)\)，令 \(a=b/\sqrt v\)，\(v=595/61\)，选择 \(s=\sqrt v\log(3/2)\)。有限枚举给 \(M_\Lambda(s)=23087/11712\)，\(G_{02}=31/122\)，\(T_{02}(s)=33118246525/195081502254\)。校准方法为按 \(\prod_{e\in A}\tanh J_e\) 枚举两路奇边集 \(A\)，在两路均偶的边上独立按 \(\tanh^2J_e\) 补全占用，随后对补图直接枚举自旋。全部 16 个有序根对在式 (2) 两侧的有理数差均为零。此校准检验的是删域平方和含重根的约定。
