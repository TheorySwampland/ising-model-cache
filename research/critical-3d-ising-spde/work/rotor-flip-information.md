# 瞬时恢复力的互补测量与棋盘温移

在最近邻零场 Ising 的平方根 Gibbs 态中测量黑棋盘的全部横向翻转 \(X_i\)，白棋盘仍读真实磁符号。将 Born 概率乘以 \(\prod_{i\ {\rm 黑}}(1+\gamma X_i)\) 并归一。任一固定正 \(\gamma\) 使原精确临界点的白棋盘磁两点指数衰减，任一充分小的固定负 \(\gamma\) 使它保有长程有序。两侧的实际磁矩都由显式的真温度夹逼。撤去制备后再用同一原热浴演化，正制备的磁方差在一段发散时窗中仍是小量，负制备的长程磁方差有显式的时间下界。这是对特定横向资料的重加权。典型的未加权资料能预测多少磁平方，另由式 (5) 给出下界。

## 横向翻转与原生成元

在有限自由图 \(G=(V,E)\) 写 \(\mu(q)=Z^{-1}e^{\beta\sum_{ij\in E}q_iq_j}\)，\(\Omega(q)=\sqrt{\mu(q)}\)。用 \(Z_i\) 表示乘 \(q_i\)，\(X_i\) 表示翻号，\(P_i=\sigma_i^y=iX_iZ_i\)。取真实可逆单自旋跳率 \(r_i(q)=\exp[-\beta q_i\sum_{j\sim i}q_j]\)。负生成元经 \(\sqrt\mu\) 共轭后是 \(H=\sum_i(r_i-X_i)\)。因而 \([H,Z_i]=2iP_i\)，且 \(P_i\Omega=-i q_i r_i\Omega\)。原无漂移旋子瞬时恢复力在硬符号上的投影正比于 \(K_i=q_i r_i\)。以下归一取该常数为一。[原旋子与磁恢复力](rotor-spin-diffusion.md) · [平衡恢复力的时空尺度](rotor-force-limit.md)

若 \(T\subset Q\subset V\)，而 \(F\) 为 \(Q\) 外任意可积磁观测，则

$$
 \left\langle X_{Q\setminus T}P_T F\right\rangle_\Omega
   =i^{|T|}{Z_{G[Q]}Z_{G[V\setminus Q]}\over Z_G}
          \,\mu_{G[Q]}(q_T)\,\mu_{G[V\setminus Q]}(F).                 \tag{1}
$$

同类算子的下标集表示乘积，\(q_T=\prod_{i\in T}q_i\)。两个平方根振幅相乘时跨 \(Q\) 的键精确消掉，\(Q\) 内外为独立自由域。任一连通分量含奇数枚 \(P\) 即使该项为零。特别地，任一独立点集上的**全部**横向动量结果是独立公平位，严格独立于区外的整份硬磁记录。对于两个相邻点，\(P_iP_j\) 与外磁观测的混合矩恰为 \(X_iX_j\) 相应混合矩的 \(-\tanh\beta\) 倍。

## 完整横向资料的奇边表示

全图 \(X\) 结果用负号集 \(S\) 标记。令 \(z=\tanh(\beta/2)\)，\(A(S)=\sum_{\partial F=S}z^{|F|}\)。在 \(X\) 基的振幅是 \(A(S)\) 乘一项共同的正常数，因此全资料概率正比于 \(A(S)^2\)。可从一份真 \(\beta\) 高温奇边图 \(\Gamma\) 生成它。取 \(\partial\Gamma=\varnothing\)，权重 \((\tanh\beta)^{|\Gamma|}\)。在 \(\Gamma\) 的边上以概率 \(1/2\) 开币，在其余边上以概率 \(z^2/(1+z^2)\) 开币，彼此独立，开币图 \(F\) 的边界便是 \(S\)。确实，两份半温图的对称差是 \(\Gamma\)，每条边的权分别为 \(2z\) 或 \(1+z^2\)。若只在 \(A\) 测 \(X\)，而在区外插入偶磁积 \(Z_B\)，则 \(\langle\mathbf1_{\{S\cap A=s\}} Z_B\rangle/\mu(q_B)\) 是将上式的 \(\Gamma\) 改为 \(\partial\Gamma=B\) 后的同一输出律。在 \(X\) 基 \(Z_B\) 翻转 \(B\) 的结果，故两份半温边界此时相差 \(B\)。

这也识别了整份互补测量所作的预测。给定 \(X_A\)，以 \(\pi\) 表示未测点在 \(X\) 基中的条件完成律。任一未测偶积 \(Z_B\) 的条件均值恰是 \(\sum_u\sqrt{\pi(u)\pi(u\triangle B)}\)。若只剩 \(x,y\) 未测，全图的 \(X\) 奇偶守恒使完成只有两个选择。令 \(c\) 为这两点的条件磁二点，则对于用全外部 \(X\) 资料猜测任一缺失 \(X\) 符号的最优错误率 \(e_{xy}\)，有

$$
           G_\beta(x,y)^2/4\ \le\ e_{xy}\ \le\ G_\beta(x,y)/2 .         \tag{2}
$$

确实，条件错误概率为 \((1-\sqrt{1-c^2})/2\)，而 \(Ec=G_\beta(x,y)\)。所以在精确临界把两个缺失点拉远，会使各点自身的横向符号得到几乎无误的预测。对一般未测点集 \(W\)，最大后验完成的误差至多为 \(\frac12\sum_{\varnothing\ne B\subset W,\ |B|\ {\rm 偶}}\mu(q_B)\)。这是把每对相异完成的较小概率以上述几何平均上盖。Wick 的磁矩上界进一步给 \(\frac12[\exp(\sum_{x<y\in W}G_\beta(x,y))-1]\)，允许联合预测许多相隔很远的缺失点。

## 棋盘资料的双侧温度比较

令 \(I\) 为黑棋盘或其中任一确定子集，\(A=V\setminus I\)。在 \(I\) 测全部 \(X_i\)，已测点在图上不相邻。给定白侧磁构形 \(\eta\) 后各横向结果独立，均值为 \(\operatorname{sech}(\beta\sum_{j\sim i}\eta_j)\)。将资料按 \(\prod_{i\in I}(1+\gamma X_i)\) 倾斜后，\(A\) 上实际磁律的未归一权为

$$
     e^{\beta\sum_{e\subset A}\eta_e}
          \prod_{i\in I}\left[\cosh\!\left(\beta\sum_{j\sim i}\eta_j\right)+\gamma\right].
$$

记最大度 \(\Delta=6,\ v=e^{2\beta}-1,\ p=1-e^{-2\beta}\)。令

$$
 b_1(\gamma)=\tfrac12\log\!\left(1+{v\over1+e^{\beta\Delta}\gamma}\right),
 \qquad
 b_\Delta(\gamma)=\tfrac12\log\!\left(1+
                    {v\over(1+e^{-\beta\Delta}\gamma)^{1/\Delta}}\right).
$$

对于 \(-e^{-\beta\Delta}<\gamma\le1\)，令 \(b_{\rm lo},b_{\rm hi}\) 为这两个数的较小、较大者。在所有入射于 \(I\) 的边上改用指定的 \(b\)，其余边保持 \(\beta\)。对任一只含 \(A\) 上真实自旋的正系数偶磁矩 \(F\)，实际倾斜律满足

$$
                       \mu_{b_{\rm lo}} F
                \ \le\ \langle F\rangle_\gamma
                \ \le\ \mu_{b_{\rm hi}} F .                             \tag{3}
$$

为证 (3)，用通常的 Ising 单边权 \(e^{-\beta}(1+v\,\mathbf1_{\{q_i=q_j\}})\) 展开。增添一颗星的常数项 \(\gamma\) 等价于把原 FK 律的密度乘
\(1+\lambda_i\mathbf1_{\{\text{整颗星闭合}\}}\)，其中 \(\lambda_i=\gamma e^{d_i\beta}\)，\(d_i\le\Delta\) 为其度。不同黑星的边不重叠。未测点的颜色仍由 FK 分量独立赋号，偶磁积是“每个分量含偶数枚源”的递增事件。上述 \(\gamma\) 区间保证 FK 权严格为正。

固定一颗星外的 FK 边，邻点的外部连接划分记为 \(\xi\)。原条件测度为 \(\phi_\beta^\xi\)，其中全闭概率 \(a_\xi\ge e^{-2\beta d_i}\)，因为任一原边在任意背景中闭率至少 \(1-p\)。倾斜后，对于不含全闭构形的任何递增事件 \(E\)，其条件概率恰为 \(\phi_\beta^\xi(E)/(1+\lambda_i a_\xi)\)。当 \(\gamma>0\) 时，此数至多为 \(\phi_\beta^\xi(E)/(1+\gamma e^{-\beta\Delta})\)。把每条星边的赔率 \(v\) 改为 \(v(1+\gamma e^{-\beta\Delta})^{-1/\Delta}\) 时，整星每份构形的未归一权至少保留 \(1/(1+\gamma e^{-\beta\Delta})\)，规范和只会下降。故新普通星条件测度给 \(E\) 至少这么大的概率。当 \(\gamma<0\) 时两个方向同时反转。含全闭构形的递增事件是整个空间。单边条件还有另一侧的界，只有同星的其它边全闭时，原开赔率才乘 \(1/(1+\lambda_i)\)。于是逐单边条件被 \(b_1(\gamma)\) 的相应普通 FK 赔率从另一侧控制。

用整星热浴耦合第一种比较，用单边热浴耦合第二种。普通 FK 的条件开边律随外连接边界增大，因此两条链可以随比较方向保持包含。对未被任何黑星覆盖的边使用普通单边热浴。先取有限自由图的平稳极限即得 (3)，然后可穷竭外图。本证明只需对照的普通 FK 的单调性，也适用于上述负 \(\gamma\)。

取 \(\beta=\beta_c\)，把整张黑棋盘都作为 \(I\)，每条边恰被覆盖一次。固定正 \(\gamma\) 时 \(b_{\rm hi}<\beta_c\)，故白棋盘磁两点有指数衰减。固定负 \(\gamma\) 在上述区间时 \(b_{\rm lo}>\beta_c\)，白棋盘远距离两点有下界 \(m(b_{\rm lo})^2>0\)。这两个结论均在有限自由盒中比较后取热力学极限，适用于所取的所有极限态。宏观白棋盘磁化按原临界方差归一时，前者方差为 \(O_\gamma(1/\chi_R)\)，后者为 \(\Omega_\gamma(R^3/\chi_R)\)。对趋零的 \(\gamma_R\) 可直接使用 (3) 的两项真正温度。此构造只在一层棋盘施加 \(X\) 倾斜。[Duminil-Copin 与 Tassion 的亚临界指数衰减](https://arxiv.org/abs/1502.03050) · [Raoufi 的无限自由态与正负纯态比较](https://arxiv.org/abs/1710.07608)

## 典型资料中的温度响应

令 \(E_I=\sum_{e:\ e\cap I\ne\varnothing}q_e\)，磁源 \(Y=a\cdot q\) 支撑于 \(A\)，\(T=\operatorname{Cov}_\mu(Y^2,E_I)\)。在同一起点 \(\gamma=0\) 对 (3) 作右微分，得到

$$
 {p e^{-\beta\Delta}\over2\Delta}\,T
   \ \le\ -\operatorname{Cov}_\Omega\!\left(Y^2,\sum_{i\in I}X_i\right)
   \ \le\ {p e^{\beta\Delta}\over2}\,T .                                \tag{4}
$$

由 (1) 中的单点截断，中央项也等于 \(\sum_{i\in I}\langle X_i\rangle_\Omega[\mu Y^2-\mu_{G-i}Y^2]\)。每一项是原可逆跳率的平均值乘上删去一颗真实星后的磁方差损失。

设 \(A_i^0\) 为 FK 星全闭事件。不同 \(i,j\in I\) 的横向协方差恰为 \(e^{(d_i+d_j)\beta}\operatorname{Cov}_{\rm FK}(\mathbf1_{A_i^0},\mathbf1_{A_j^0})\)，可由 (1) 联合删去这两颗星得到。对“至少一条开边”的两个递增指示，协方差至多为两颗星间每对边指示协方差之和。确实，条件于第一个递增事件，FK 图可从原图向上耦合。第二个指示的增量至多为其各边增量之和，交换两星再用一次相同论证即可。对不同边，给定自旋后开边独立，故边指示协方差为 \(p^2\operatorname{Cov}_\mu(q_e,q_{e'})/4\)。对角项用 \(\operatorname{Var}X_i\le1\)。把 (4) 投影到一枚实际可读的横向总和，得**原未加权**完整资料的判据

$$
 \operatorname{Var}_\Omega E[Y^2\mid (X_i)_{i\in I}]
 \ \ge\
 { [p e^{-\beta\Delta}/(2\Delta)]^2 T^2
   \over |I|+(p^2/4)e^{2\beta\Delta}\operatorname{Var}_\mu E_I}.        \tag{5}
$$

温移、删点、热容与左边的完整条件平方都在同一原图上。右侧是否在原临界记录上有固定正下界，仍取决于原热协方差与键涨落的比例。

在三维严格记录上还有直接的原 Binder 标度。取 \(I\) 在固定倍 \(R\) 的测量窗中，\(Y_{\rm white}\) 为题面原归一磁源在未测棋盘上的限制。GKS 将 \(\operatorname{Cov}(Y_{\rm white}^2,E_I)\) 上盖为整枚正磁源和固定倍盒全部原键的热协方差，必要时用有限个平移的正包络。已有原格估计给该热协方差至多为 \(C\chi_R\sqrt{D_R}\)。由 (4)，

$$
       D_R\ \ge\ c\,\chi_R^{-2}
             \operatorname{Cov}_\Omega\!\left(Y_{\rm white}^2,
                                       \sum_{i\in I}X_i\right)^2 .       \tag{5b}
$$

式 (5b) 使用精确临界、未倾斜、同一次可联合测量的磁平方与翻转总数。后文的正负软场分裂位于不同的移温尺度，尚未给出此协方差的 \(c\chi_R\) 下界。[原键与远磁平方的热响应 (6a)](dynamic-wick-square.md)

软制备的数据代价也能逐尺度计算。置 \(S=\sum_{i\in I}X_i\)，\(u=\operatorname{atanh}\gamma\)，则整个资料的似然为 \(e^{uS}/E e^{uS}\)，一枚横向总和已足以执行重加权。写 \(\psi(u)=\log E e^{uS}\)。在固定小区间 \(|u|\le u_0\) 中，\(\psi''(u)=\operatorname{Var}_u S\ge c|I|\)，这里计入度数非零的原站点。确实，给白侧磁符号后，各横向位独立，其条件方差为 \((1-\gamma^2)(1-b_i^2)/(1+\gamma b_i)^2\)，\(b_i=\operatorname{sech}(\beta\sum_{j\sim i}\eta_j)\)。白侧密度中每个 \(\cosh+\gamma\) 因子上下有一致正界，每站只进入有界多个因子，故全部邻点为正的概率有一致正下界。在该事件上 \(1-b_i^2\) 有正下界。若 \(\mathsf P_u\) 表示软倾斜后的资料律，其 Hellinger 亲和度于是满足

$$
 {\cal H}(\mathsf P_u,\mathsf P_v)
    =\exp\{\psi((u+v)/2)-[\psi(u)+\psi(v)]/2\}
    \le e^{-c|I|(u-v)^2/8}.                                             \tag{5a}
$$

因此即使每个站点的制备强度趋零，跨相位的资料仍可能集中在与原资料可分辨的事件上。

## 撤去制备后的原热浴

在整张黑棋盘制备完毕后保留全部白棋盘硬自旋，再给定这些白色邻点，按原 \(\beta_c\) 的单点热浴独立填回黑点。这是一整次真实棋盘更新，白侧 (3) 在此步精确保留。随后在全图用原速率一单点热浴演化，此时取 \(\varkappa=1\)。也可用原平方根跳率 \(r_i\)，将每点提议钟速率取 \(\varkappa=2\cosh(\Delta\beta_c)\)。平方根跳率在当前自旋为正负时的下次正号概率分别为 \(1-r_i(+,\eta)/\varkappa\) 和 \(r_i(-,\eta)/\varkappa\)，两者均随邻点增大，前者也不小于后者。

固定 \(\gamma>0\)。初始白棋盘的两个不交区域上，任一对有界的翻号奇函数在没有 FK 分量跨两区时，其条件颜色乘积均值为零。由 (3) 所证的整图 FK 支配，初始配对绝对值至多为两区域间所有亚临界二点之和，乘上两个函数的无穷范数。黑点的填回只把区域各增宽一格，使用独立热浴随机数。若 \(d=|x-y|_1\)，可把两处后续更新限制在各自半径 \(\lfloor d/4\rfloor\) 的球内，以翻号对称的自由截取作比较。实际钟图越出球的概率至多为 \(\sum_{\ell\ge\lfloor d/4\rfloor}(6\varkappa t)^\ell/\ell!\)。两球内的更新噪声独立，取噪声平均后仍为翻号奇函数。故在 \(d\ge C_\beta(1+t)\) 有

$$
     |E_\gamma[q_x(t)q_y(t)]|
          \le C_\gamma(1+d)^6 e^{-c_\gamma d}.
$$

近处用一，再按行求和，原方差归一化的固定光滑磁化在真实退场时刻 \(t\) 的方差至多为 \(C_\gamma(1+t)^3/\chi_R\)。因此 \(t_R=o(\chi_R^{1/3})\) 的所有时刻仍有方差趋零。

固定 \(-e^{-\beta_c\Delta}<\gamma<0\)。给定初始 FK 图和整份提议钟时刻，后来的各磁符号是独立簇色和更新均匀数的递增函数，取统一方向编码均匀数。全体输入联合翻号对称，所以任意两磁符号在这个条件下的均值为零、协方差非负。在两个不同白点均未响钟时，初始 FK 连接使二者的乘积为一，不同分量给零。于是

$$
 E_\gamma[q_x(t)q_y(t)]\ge e^{-2\varkappa t}G_{b_{\rm lo}}(x,y),
 \qquad
 E_\gamma Y_{\rm white}(t)^2\ge
        c_\gamma e^{-2\varkappa t}R^3/\chi_R .                          \tag{6}
$$

后一式取自由热力学极限与固定非零非负的白棋盘宏观源。任取 \(\epsilon>0\) 且 \(t_R\le (1/(2\varkappa)-\epsilon)\log(R^3/\chi_R)\)，若时窗非空，该临界归一方差仍发散。两种初态使用相同的原 \(\beta_c\) 跳率。

两端强度可同时降为 \(\gamma_R=\pm L_R/\sqrt{\chi_R}\)，其中 \(L_R\to\infty,\ L_R=o(\sqrt{\chi_R})\)。普通三维红外界给 \(\chi_R\le CR^2\)，热泡的普通界给 \(\chi(\beta_c-s)\le Cs^{-2}\)，超临界锐性给 \(m(\beta_c+s)^2\ge cs\)。因两有效温度在零强度有严格的线性斜率，时刻零的正、负制备磁方差分别至多 \(C/L_R^2\)、至少 \(cL_R R^3/\chi_R^{3/2}\ge c'L_R\)。普通热泡界也可由 \(G_c(x)\le C/(1+|x|)\) 将泡截在 \(\sqrt{\chi(\beta)}\)，用 \(B_\beta\le C\sqrt{\chi(\beta)}\) 积分原易感率微分不等式得到。[原模型热泡微分界 (5)](thermal-window.md) · [Ising 锐性定理 2.1](https://arxiv.org/abs/1502.03050)

为了将这两侧传经过同一段发散时钟，正侧有对 \(\gamma\) 一致的行和界 \(C e^{C_\beta t}[1+\chi(b_{\rm hi}(\gamma))]\)。沿两只互不相交的截断球向后追踪实际提议钟。给定钟时刻，取更新均匀数平均后的奇磁函数只依赖确实可达的初始站点，再加一圈填回黑点所需的白邻居。任一位移 \(z\) 可达的概率至多为所有到 \(z\) 的最近邻路的 \((\varkappa t)^\ell/\ell!\) 之和，该核的 \(\ell^1\) 范数至多 \(e^{6\varkappa t}\)。两个球内的钟独立，故初态每对磁腿的费用是两份此核与 \(G_{b_{\rm hi}}\) 的卷积。上文截球误差对 \(y\) 求和至多为 \(C\sum_{\ell\ge0}(1+\ell)^3(6\varkappa t)^\ell/\ell!\le Ce^{C_\beta t}\)。这就证明行和界。由此对充分小固定 \(c>0\)，在 \(0\le t\le c\log L_R\) 内，正侧归一方差一致趋零、负侧一致发散。

若采用本单元相对四点尾和所给的 \(\chi_R\le CR^2(\log R)^{-\epsilon}\) 与 \(\chi(\beta_c-s)\le C s^{-2}[\log(1/s)]^{-3\epsilon}\)，甚至可取 \(L_R=1\)。因原 \(\chi_R\) 有多项式下界，此时正侧时刻零是 \(O((\log R)^{-3\epsilon})\)，负侧至少 \(c(\log R)^{3\epsilon/2}\)。前述退场夹逼在 \(t\le c_1\log\log R\) 仍成立。另一方面，只要有限自由盒的整份制备资料含有一座边长 \(R\) 的棋盘窗，就有 \(|I|\,|\gamma_R|^2\to\infty\)，式 (5a) 给这份完整资料的定量分辨成本。相位分裂本身因而还不能确定原未倾斜的 Binder 缺口。[相对尾和及全尺度红外改进](coulomb-rate.md)

## 横向动量和硬符号恢复力的逐环境比较

式 (1) 也使两种瞬时读数可以在同一真实空位域上校准。取任一自由子图 \(D\) 及其任一读数集 \(B\)，\(n\) 为容纳它的窗体积，实系数 \(c_i\) 支撑在 \(B\)，\(u=\max_i|c_i|\)，\(nu^2\le C\)。给定 \(D\setminus B\) 的全部硬磁符号 \(\eta\)。写 \(\phi_P(t\mid\eta)\) 为量子测量 \(\sum c_i P_i\) 的条件特征函数，\(\phi_K(t\mid\eta)\) 为实际瞬时硬力 \(\sum c_i K_i\) 的条件特征函数。若 \(e=ij\) 为 \(D\) 的原键，记

$$
 D_e(q)={4\sinh\beta\over
       \sum_{s,t=\pm1}\exp\{\beta(st+s h_i'+t h_j')\}},\quad
 h_i'=\sum_{k\sim_D i,\ k\ne j}q_k,\quad
 h_j'=\sum_{k\sim_D j,\ k\ne i}q_k .
$$

这是两站重抽时只读星外的有界量。对 \(L=P,K\)，在固定 \(t\) 下有

$$
 \sup_\eta\left|\phi_L(t\mid\eta)-
  E_{\mu_D}\!\left[\left.
   \exp\!\left\{-{t^2\over2}
        \left(\sum_{i\in D}c_i^2-2\sum_{ij\in E(D)}c_ic_jD_{ij}\right)\right\}
                       \right|\eta\right]\right|
       \le C_{\beta,t,C}\,nu^3 .                                        \tag{7}
$$

局部括号允许依赖构形。此式特别给两种实际条件读数之间一致的特征函数差界，无需先知道原磁场的极限。

证明对量子端展开 \(\prod_i(\cos(tc_i)+i\sin(tc_i)P_i)\)。由 (1)，每一激活集拆成互不相邻的连通分量 \(J\)，给定其外部后，各分量可独立积分。单点活动为零，二点活动在提取 \(\prod_i\cos(tc_i)\) 后恰为 \(\tan(tc_i)\tan(tc_j)D_{ij}(q)\)。一般分量的活动为
\((-1)^{|J|}\prod_{i\in J}\tan(tc_i)\,\mu_{G[J]}q_J\,Z_{G[J]}/Z_J(q_{\partial J})\)，这里 \(Z_J(q_{\partial J})\) 保留实际外场，奇数分量为零。比值至多 \(e^{\Delta\beta|J|}\)。这些活动在外图的实际构形上求值。

对硬力端展开 \(\prod_i[1+(e^{it c_i K_i}-1)]\)。每个激活连通分量 \(J\) 的活动是其乘积在给定 \(\partial J\) 后的条件期望，同一激活集的不同分量仍可独立积分。原单点定律给 \(E[K_i\mid q_{\ne i}]=0,\ E[K_i^2\mid q_{\ne i}]=1\)。两相邻站点的实际权乘 \(K_iK_j\) 后，两颗星的外键全部消去，内部留下 \(q_iq_j e^{-\beta q_iq_j}\)，故 \(E[K_iK_j\mid q_{\ne i,j}]=-D_{ij}\)。单双点活动分别为 \(-t^2c_i^2/2+O_t(u^3)\) 与 \(t^2c_ic_jD_{ij}+O_t(u^3)\)。

在两端，大小 \(j\ge3\) 的连通分量活动绝对值至多 \((C_{\beta,t}u)^j\)，格上含指定根的连通集数至多 \(\Delta^{2j}\)。因此舍去它们总共花 \(O(nu^3)e^{O(nu^2)}\)。把余下的单双点活动和取指数，重新引入的重叠或相邻对总权为 \(O(nu^4)e^{O(nu^2)}\)。量子端的 \(\prod_i\cos(tc_i)\) 给相同的单点指数。这些误差对外部构形和被删域逐一一致，得到 (7)。

在原临界无限自由态取 \(c_i=R^{-3/2}g(i/R)\)，其中 \(g\) 为固定光滑紧支测试。平移遍历给 (7) 的括号在 \(L^2\) 中趋于 \(v_\beta\int g^2\)，\(v_\beta=1-6\mu D_{0,e_1}>0\)。严格正性也直接来自原硬符号。给定所有奇棋盘自旋后，偶点独立且条件方差至少 \(\operatorname{sech}^2(6\beta)\)。在 \(\sum c_iK_i\) 的条件中心化乘积展开中，对每个奇点 \(i\)，六枚邻点的最高次项系数恰为 \(c_i q_i(\sinh\beta)^6\)，不同奇点的完整六邻集互不相同。条件正交给总方差至少为 \((\sinh\beta)^{12}\operatorname{sech}^{12}(6\beta)\sum_{i\ {\rm 奇}}c_i^2\)。另一方面前述一站二站恒等式给其方差恰为 (7) 中括号的均值，故极限严格为正。

同一极限在真正源根 \(C\) 的余图 \(D\) 中保持。设 \(\chi=\chi_R,\ h=\chi/R^3\to0\)，读数窗及其有限余量内 \(F_i\le C\sqrt h\)。按 \(a_xa_yG(x,y)\) 所选的有源、无源双电流根满足 \(P(i\in C)=F_i^2\) 和 \(E_C[G(i,j)-G_D(i,j)]\le F_iF_j\)，被删站的二点取零。固定有限标记集 \(J\) 避开根时，把 \(D\) 和原图的 FK 单调耦合。若两张图在 \(J\) 的分量划分相同，可以令 \(J\) 上全部簇色相同。两种划分的差异概率至多为 \(\sum_{i<j\in J}(G(i,j)-G_D(i,j))\)。把触根事件加回，任取一颗或两颗近邻键的完整外星，相关局部有界矩的平均误差为 \(O(h)\)，两星的距离任意。因而 (7) 的括号在根与自由外浴的联合 \(L^2\) 中仍趋于同一常数。[真源根的删域二点 (2)](rotor-root-bath.md) · [真实穿孔旋子的平稳时窗](rotor-punctured-clock.md)

所以给出**整个根及所有未测磁符号**时，两种条件特征函数在这些资料的 \(L^1\) 中仍趋于 \(\exp[-t^2v_\beta\int g^2/2]\)。任一随尺度改变的有界外部磁测试均可与之相乘。若按原旋子高温规范保留随度改变的有界投影因子，远离根的完整星上该因子是共同常数。只在残缺星上的系数误差有 \(O(h)\) 的联合均方，因为对固定 \(D\) 硬力协方差在非邻点精确为零，而被触及的一圈站点平均权重平方为 \(O(h)\)。这里比较的是宏观瞬时力和横向动量。完整微观 \(X\) 资料对磁态的温度作用则由 (3)–(5b) 保留。

## 一张横向快照分辨真正的穿孔热浴

取 \(1<p_*<3/2\) 的严格记录，假设 \(D_R\to0\)。远窗 \(W\) 及其固定余量离源为宏观距离，\(F_i\asymp\sqrt h\)。给定真源根，随机公平选择一种棋盘色，只将 \(I_C=\{i\in W:\operatorname{dist}_\infty(i,C)>\ell\}\) 中该颜色的站点交给仪器，\(\ell\ge2\) 固定。对照实验使用相同分布的保护遮罩及未穿孔自由态。每处只读一次 \(X_i\)，接收者知道遮罩。存在常数 \(a_\ell,c_\ell>0\)，使阈值事件

$$
    \sum_{i\in I_C}\big[X_i-\langle X_i\rangle_{\Lambda}\big]>
                           a_\ell\chi_R                                  \tag{8}
$$

在对照实验的概率趋零，在真穿孔自由态的概率下极限至少为 \(c_\ell\)。这里 \(I_C\) 已包含颜色限制。

记 (8) 左端在删域中的条件均值为 \(b_C\)。对完整星，\(\langle X_i\rangle_D\) 等于原高温规范配分比 \(Z^{\rm HT}_{D-i}/Z^{\rm HT}_{D}\) 乘 \((\cosh\beta)^{-6}\)。故真根的远域速度下界给 \(E b_C\ge c\chi_R\)。由 FK 星全闭耦合，\(0\le b_C\le C\sum_{e\subset W^+}[G_\Lambda(e)-G_D(e)]\)，其中 \(W^+\) 包住所有星。这个均值族除以 \(\chi_R\) 后一致可积。为见此，令 \(H=\sum_{e=ij\subset W^+}(O_i O_j-G_\Lambda(e)^2)\)，\(O_i=\sigma_i\tau_i\)。真实根的正标记下 \(O=1\) 于根上，根外是两份独立删域自旋的乘积。因此

$$
 \sum_{e\subset W^+}\big(G_\Lambda(e)^2-G_D(e)^2\big)
     = \#\{e\subset W^+:e\subset C\}-E_{\rm mark}(H\mid C).
$$

左侧逐项至少为 \((\tanh\beta)[G_\Lambda(e)-G_D(e)]\)。根内键数至多 \(6|C\cap W^+|\)，其二阶矩为 \(O(\chi_R^2)\)，由真根二访上界 \(2G_{ij}F_iF_j\) 求和得到。正标记密度 \((Y_\sigma+Y_\tau)^2/2\) 有界于 \(L^2\)，而纯态的 \(\operatorname{Var}H\le2\operatorname{Var}\sum_{e\subset W^+}q_e=o(\chi_R^2)\)。最后一项的条件均值除以 \(\chi_R\) 后在 \(L^1\) 趋零，这证明一致可积。于是 \(b_C>2a_\ell\chi_R\) 在正概率的根与颜色上成立。[远域速度、二访及正标记 (1)、(8)–(9)](rotor-root-bath.md) · [严格记录的原热容界 (6)](dynamic-wick-square.md)

在对照态给定任一遮罩，(5) 证明中的星方差上界为 \(|W|+C\operatorname{Var}_\Lambda\sum_{e\subset W^+}q_e=o(\chi_R^2)\)。在任意真实删域，同一上界为 \(O(\chi_R^2)\)，因为零场 Lebowitz 不等式与 \(G_D\le G_\Lambda\) 将删域热容上盖为 \(C\sum_{i,j\in W^+}G_\Lambda(i,j)^2=O(\chi_R^2)\)。在上述正概率环境中用单侧 Chebyshev 即得 (8)。这项检验保留的是同一真根产生的保护遮罩，独立未穿孔样本也按同一遮罩读数。
