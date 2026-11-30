# 共享布朗噪声的两份格点磁化

2026-11-30，作者推导。把[局域 Langevin 方程](lattice-langevin.md)的每个布朗运动复制两份，使对应驱动的相关系数为同一个 \(0<\theta<1\)。在每份平稳连续场上再抽真实自旋。下面把这两份磁化的相关性从上控制在静态磁化率的一项局域估计内。在原电流选出的无界尺度上，保持半数驱动方差共享，仍可在两份**真实自旋**的和、差磁化之间读出 \((1+o(1))D_R\) 的平方反相关。另给出固定辅助参数的幂次条件与下界。静态下界的幅度取自已有电流估计。

## 以同一套过去噪声产生平稳场

保留前稿的 \(Q,B=Q^\mathsf TQ,b=s^2+12\beta_c,\ell_i=Q_{\cdot i}\)，写 \(L_h\) 为有限自由盒扩散生成元、\(P_t=e^{tL_h}\)。允许有界强度 \(h\) 的普通非负场 \(hw\)。写 \(F=C_a-\rho_h C_a\)，其中 \(a\ge0\) 是题面的固定归一化探针，\(c_a\) 在格点行取 \(a/s\)，在边行取零。记 \(V=\rho_h F^2\)、\(\tau=|c_a|^2=\sum_i a_i^2/s^2\)。在零场无限体积极限有 \(V=1+\tau\)。

在双边布朗运动上取平稳 OU 过程 \(G_t=\sqrt2\int_{-\infty}^t e^{-(t-u)}dW_u\)。自 \(r<t\) 的初态 \(G_r+h c_w\pm Q\mathbf1\) 出发，以相同布朗运动演化。两条解在每个时刻都在这两条随时移动的界之间，因为余漂移 \(Q\tanh(Q^\mathsf Tz)\) 逐坐标介于 \(\pm Q\mathbf1\) 之间。漂移导数的非对角元非负，故同噪声流保持初态偏序。令 \(r\downarrow-\infty\)，上界解向下、下界解向上，分别得到平稳解。有限盒扩散具有唯一平稳分布，两极限同分布、逐坐标有序且可积，因而几乎处处相等。于是平稳 \(z_t\) 是到 \(t\) 为止的布朗噪声的可测函数。

取两份这样的解，令 \(d[W^{1}_i,W^{2}_j]_t=\theta\delta_{ij}\,dt\)。在每份 \(z^j\) 上用各自独立的均匀数按 \(\Pr(\sigma_i^j=+\mid z^j)=[1+\tanh(\ell_i\cdot z^j)]/2\) 抽自旋。两份自旋各有指定格盒的真实 Gibbs 律。以 \(Y^j=a\cdot\sigma^j\) 记物理读数。此前的[副本乘积](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/replica-product-identification.md)使用独立物理副本。本稿耦合的是连续时间方程的驱动。

以下所有界在固定 \(R\) 先做自由盒穷竭。上述同噪声构造本身也有此极限。为说明这一点，在自由盒内部取小盒 \(H\)，保留 \(H\) 的格点行及每条接触 \(H\) 的边行，把漂移中属于外部顶点的 \(\tanh\) 项分别换成常数 \(+1\) 或 \(-1\)。每个内部顶点的全部行均已保留。和前面一样按坐标比较、从过去启动，可用同一噪声把所有较大自由盒的内区解夹在这两份解之间。平方完成说明两端分别对应于把外邻居自旋全钉正、全钉负的 Ising 边际。故固定内区行坐标的两端平均差等于相应带权自旋均值差。临界态唯一性使它在 \(H\uparrow\mathbb Z^3\) 时趋零，有限支撑常场倾斜也保持唯一性。于是各有限组行在 \(L^1\) 中 Cauchy，此论证同时适用于两份驱动和私有的后验抽样。实外场在此指固定 \(R\) 的有限支撑场。[临界 Gibbs 态唯一性的来源](https://arxiv.org/abs/1311.1937)

## 部分共享噪声能解释的方差

记 \(K_\theta=\operatorname{Cov}(F(z^1_0),F(z^2_0))\)，\(A_1\) 为 \(F(z_0)\) 到全布朗过去的一阶 Wiener chaos 的投影方差。令 \(\delta=(1-\theta)/(1+\theta)\)，则
\[
  A_1=2\int_0^\infty|\mathbb E_{\rho_h}\nabla P_t F|^2dt,\qquad
  0\le K_\theta\le\theta A_1^\delta V^{1-\delta}.                    \tag{1}
\]
证明。给定到时刻 \(-t\) 的过去，终端读数的条件均值为 \(P_tF(z_{-t})\)。由 Itô 公式及远过去噪声的平凡尾，\(F(z_0)\) 的鞅表示被积向量为 \(\sqrt2\,\nabla P_tF(z_{-t})\)。在有限起点上计算再取 \(L^2\) 极限即可。均值被积向量就是一阶 chaos 的确定积分核。两份鞅的交叉等距式给
\[
 K_\theta=2\theta\int_0^\infty\sum_i
 \mathbb E[g_{t,i}(W^1)g_{t,i}(W^2)]\,dt,\qquad
 g_{t,i}(W)=\partial_iP_tF(z_{-t})\ge0.
\]
最后的非负性来自流的非负 Jacobian 和 \(c_a\ge0\)。对任一 \(g=g_{t,i}\)，Gaussian 超可积性给相关噪声乘积均值至多 \(\|g\|_{1+\theta}^2\)，因为 Mehler 算子 \(U_{\sqrt\theta}\) 从 \(L^{1+\theta}\) 压缩到 \(L^2\)。再由插值 \(\|g\|_{1+\theta}^2\le[(\mathbb E g)^2]^\delta(\mathbb E g^2)^{1-\delta}\)。在 \((t,i)\) 上用 Hölder 并代入鞅等距式 \(2\int\sum_i\mathbb E g_{t,i}^2=V\)，得到 (1)。有限维超可积性可逐个高斯柱函数逼近到整个白噪声空间。[Gross 的高斯超可积性](https://doi.org/10.2307/2373688)

同一证明还给
\[
 |\operatorname{Cov}(f(F^1),g(F^2))|
 \le {\rm Lip}(f){\rm Lip}(g)K_\theta .                              \tag{2}
\]
确实，\(|\partial_iP_tf(F)|\le{\rm Lip}(f)\partial_iP_tF\)，先对光滑函数用 Jacobian 求导，再逼近。对任意平方可积的同一个可测实函数（可作用在全部场上），两个读数的协方差总非负，因为它是 \(\sum_{k\ge1}\theta^k\) 乘各阶 Wiener chaos 方差的和。对带私有后验抽样的相同自旋函数，先条件期望到各自的布朗过去，即得同一正性。

## 空间局域化的能量界

设 \(A=-L_h\)，令 \(T c=A^{1/2}(c\cdot z)\)。由扩散 Dirichlet 型，\(T\) 是常向量空间到 \(L^2(\rho_h)\) 的等距嵌入。记
\[
 M(t)=T^*e^{-tA}T.
\]
其矩阵元为 \(\rho_h(\partial_iP_t z_j)\)，由分部积分即得，因而 \(0\preceq M(t)\preceq I\)。对 \(t_0>0\)，(1) 的第一式给
\[
 A_1\le 2t_0\tau+\|M(2t_0)\|V.                                      \tag{3}
\]
当 \(t\ge t_0\)，\(|M(t)c|^2\le\|M(2t_0)\|\,c^\mathsf TM(2t-2t_0)c\)，这是把左右半群在 \(t_0\) 处分开并用等距嵌入。积分后利用 \(2\int_0^\infty c_a^\mathsf TM(2t)c_a\,dt=V\)。

在任意自由盒、任意普通非负场、任意 \(\ell\ge1,t>0\)，下式对空间中所有常向量成立，
\[
 \|M(t)\|\le C_s\chi_\ell(t^{-1}+\ell^{-2}),\qquad
 A_1\le C_{\varphi,s}\inf_{\ell\ge1}
       \left(\frac{\ell^2}{\chi_R}+\frac{\chi_\ell}{\ell^2}\right).
                                                                         \tag{4}
\]
这里 \(\chi_r\) 始终为原无限体积零场立方磁化率。第二式取 \(t_0=\ell^2\)，使用 \(V\le1+\tau\)、\(\sum a_i^2\le C_\varphi/\chi_R\)。这些比较沿用[静态空间估计](spatial-field-screen.md)。

证明第一式。令 \(U=-\log\rho_h\)，在随机向量场上使用算子 \(A_1^{\rm form}=A I+\nabla^2 U\)，下文在此证明内简记为 \(H\)。它的二次型 \(E_1(v)\) 控制加权散度的平方，
\[
 E_1(v)=\sum_i\mathbb E|\nabla v_i|^2+
       \mathbb E[v^\mathsf T\nabla^2U\,v]
 =\|d^*v\|_2^2+\tfrac12\sum_{i,j}\|\partial_i v_j-\partial_jv_i\|_2^2 ,
 \quad d^*v=\sum_i[-\partial_i v_i+(\partial_i U)v_i].
\]
这是两次分部积分。先取紧支光滑函数，再闭合该非负型。又因 \(\nabla A=H\nabla\)，梯度半群给 \(\langle c,e^{-tH}c\rangle_{\rho_h}=c^\mathsf TM(t)c\)（先作用于线性读数）。用边的正向起点作为它的空间位置。在行标集上取二次分割 \(\sum_j\eta_j(i)^2=1\)，各 \(\eta_j\) 支撑直径 \(O(\ell)\)，且相距有界的行 \(i,k\) 满足 \(\sum_j(\eta_j(i)-\eta_j(k))^2\le C/\ell^2\)。可把边长 \(\ell\) 的平移格上重叠帐篷函数除以平方和的平方根，再限制到有限图。

对确定的 \(c\)，每个局域线性量 \((\eta_j c)\cdot z\) 的方差至多 \(C_s\chi_\ell|\eta_j c|^2\)。由给定自旋后的独立加性高斯表示，连续场的静态协方差为 \(I+Q\operatorname{Cov}_h(\sigma)Q^\mathsf T\)。自旋协方差元介于零和无限零场 \(G(x-y)\) 之间，在 \(O(\ell)\) 直径集上按行求和受 \(C\chi_\ell\) 控制。固定倍比较见[空间局域估计](source-geometry.md)。这些估计对有符号的 \(c\) 同样有效。另一方面，\(\nabla^2 U=I-Q\operatorname{diag}[\operatorname{sech}^2(\ell_i\cdot z)]Q^\mathsf T\) 的非对角元只跨有界格距，行绝对和有界。展开分割后的型，导数部分精确相加。矩阵第 \(i,k\) 项的差因子为 \(\sum_j\eta_j(i)\eta_j(k)-1=-\sum_j(\eta_j(i)-\eta_j(k))^2/2\)。故
\[
 \sum_j E_1(\eta_j v)\le E_1(v)+C_s\ell^{-2}\|v\|_2^2 .
\]
对每个块的线性量和局域向量场分部积分，逐项的配对 \(\langle\eta_j c,\eta_j v\rangle\) 由局域方差与 \(E_1(\eta_j v)\) 的平方根乘积控制。再对块用 Schwarz，
\[
 |\langle c,v\rangle|^2
 \le C_s\chi_\ell |c|^2\left[E_1(v)+C_s\ell^{-2}\|v\|_2^2\right].
\]
取 \(v=e^{-tH}c\)。由非负谱，\(E_1(v)\le C t^{-1}\langle c,v\rangle\)，且 \(\|v\|_2^2\le\langle c,v\rangle\)。约去一个配对即得 (4)。该论证按局部测量方差支付低频向量态的常向量投影，对外场和自由盒边缘都不需要空间平移不变性。

若 \(\inf_{\ell\ge1}\chi_\ell/\ell^2=0\)，则对每个固定的 \(s>1,\theta<1\)，共享读数的协方差在 \(R\to\infty\) 时趋零。先在 (4) 中固定足够大的 \(\ell\)，再用 \(\chi_R\to\infty\)。这个条件包括轴向指数 \(p_*=\liminf_{n\to\infty}[-\log G(ne_1)]/\log n>1\) 的分支，因为对 \(1<p<p_*\) 有 \(\chi_\ell\le C_p\ell^{3-p}\)。取 \(\ell\) 为 \(\chi_R^{1/(1+p)}\) 的整数近似，(4) 还给 \(A_1\le C_{p,s}\chi_R^{-(p-1)/(p+1)}\)。由混合矩的截断或有界 Lipschitz 检验 (2)，两个标量输出在该条件下沿任何各自收敛的子列都会趋于两份独立的相同边际。物理读数和连续读数的中心化差在 \(L^2\) 中至多 \(\sqrt{\tau}\)。[轴向指数及其三维相关上界](../../critical-3d-ising-lorentzian/work/plane-markov-spectrum.md)

## 原模型中依辅助参数而变的噪声敏感性

对 \(|h|\le H,\ 0\le w_i\le1\)，令 \(q_s=\sup_i\rho_h[\operatorname{sech}^2(\ell_i\cdot z)]\)。给定自旋，\(\ell_i\cdot z\) 为方差 \(s^2+\beta\deg(i)\) 的正态，均值距零至少 \(s^2-6\beta-H\)。分开 \(|\ell_i\cdot z|\le s^2/2\) 及其补集可得 \(q_s\le C_H e^{-c s^2}\)。对任意 \(c\) 的能量谱测度 \(d\lambda_c=\langle T c,\mathbf1_{d\lambda}(A)T c\rangle\) 有
\[
 \int(\lambda-1)^2d\lambda_c
 =\|\nabla(A-I)(c\cdot z)\|_2^2
 =\mathbb E|Q\operatorname{diag}(v)Q^\mathsf T c|^2
 \le b^2 q_s |c|^2,\qquad v_i=\operatorname{sech}^2(\ell_i\cdot z).
\]
因此 \(\|M(2t_0)\|\le e^{-t_0}+4b^2 q_s\)。结合 (3)，
\[
 A_1\le 2t_0\tau+(e^{-t_0}+4b^2q_s)V .                              \tag{5}
\]
例如先固定大的 \(s\) 取 \(t_0=s^2\)，沿 \(R\to\infty\) 共有的一阶驱动方差至多 \(C_H(1+s)^8e^{-c s^2}\)，且由 (1)，任一固定共享比例的相关性也可随 \(s\) 变得任意小。

在既有电流估计 (64) 的尺度上 \(\chi_R\gtrsim R^{3/2}\)。取 \(s_R^2=K\log(2+R)\) 与 \(t_0=K'\log(2+R)\)，固定常数足够大，(5) 给 \(A_1=O(R^{-3/2})\)。取 \(\theta=1/2\) 则 \(K_\theta=O(R^{-1/2})\)。该界对上述有界归一化正场均成立。对每个 \(R\) 的真实自旋边际都保持原 \(\beta_c\)，这次随 \(R\) 改变的是辅助扩散的时钟与漂移。[尺度及静态下界 (64)](../../critical-3d-ising-non-gaussian-tangent/work/ope-current.md#combined-lower-bound-without-a-bounded-height-hypothesis)

## 和、差磁化的平方反相关

现在取零场，\(U=(Y^1+Y^2)/\sqrt2,\ Z=(Y^1-Y^2)/\sqrt2\)，令 \(k=\mathbb E Y^1Y^2,\ b_2=\operatorname{Cov}((Y^1)^2,(Y^2)^2)\ge0\)。以 \(D_{R,\Lambda}=-\kappa_4(Y)\) 保留有限盒实际方差，代数给
\[
 -2\operatorname{Cov}(U^2,Z^2)=D_{R,\Lambda}+b_2-2k^2.              \tag{6}
\]
底层两套布朗驱动的和、差彼此独立，具有方差率 \(1+\theta,1-\theta\)。非线性漂移和后验自旋将两组磁化的平方耦合起来。式 (6) 的 \(b_2\) 非负性用的是私有读出后同一条件函数的 Mehler 展开。

对上节 \(\theta=1/2,\ s_R^2=K\log(2+R)\)，在原电流 (64) 的子列，
\[
 \lim_{\Lambda\uparrow\mathbb Z^3}[-2\operatorname{Cov}(U^2,Z^2)]
  =D_R+O_\varphi(R^{-1/2}\log(2+R))=(1+o(1))D_R,\qquad
 D_R\ge c_\varphi R^{-2/5}[\log(2+R)]^{-7/5}.                       \tag{7}
\]
事实上，零场 \(Y,C_a\) 的次高斯常数一致。将 \(x^2\) 在 \(|x|\ge B_0\) 处截成常数，(2) 给两份连续读数的平方协方差绝对值至多 \(4B_0^2 K_\theta+C e^{-c B_0^2}\)。取 \(B_0^2\asymp\log R\)。按静态联合律，\(C_a-Y\) 是方差 \(\tau\) 的高斯噪声且与本份自旋独立，由此 \(\|C_a^2-Y^2\|_2=O(\sqrt{\tau})\)、\(|k-K_\theta|=O(\sqrt{\tau})\)。这些比较只用本份边际。自 (1)、(5) 和 (6) 即得 (7)。同样，\(V-K_\theta=\tfrac12\mathbb E[(F^1-F^2)^2]\)，故在半共享时零场与稀疏面普通场的此项均方差之差，恢复[稀疏面方差损失](spatial-field-screen.md)至 \(O(R^{-1/2})\) 误差。

还有一个固定 \(s\) 的有符号下界。记 \(x_R=\chi_R/R^2\)。当相同 SQ 尺度上 \(x_R\le C R^{-\epsilon}\) 对某个 \(\epsilon>0\) 成立时，对于任意固定 \(s>1\) 与 \(0<\theta<1/11\)，(6) 满足
\[
 \liminf_{\Lambda\uparrow\mathbb Z^3}[-2\operatorname{Cov}(U^2,Z^2)]
       \ \ge\ (1-o(1))D_R .                                         \tag{8}
\]
这个条件包括所有 \(p_*>1\)。在 SQ 轴向记录上，\(1\le\ell\le R\) 时 \(\chi_\ell\le C\chi_R(\ell/R)^{3/2}\)。在 (4) 中取 \(\ell\asymp(\chi_R^2/R^{3/2})^{2/5}\)（超出端点时截回 \(R\)，定倍改变可吸收），得 \(A_1\le C_s x_R^{3/5}\)。同一电流扇区的原式 (60) 经固定探针转移给 \(D_R\ge c\,x_R/\log(2+R)\)。因此 \(k^2\le C_s(x_R^{(6/5)\delta}+\tau)=o(D_R)\)，其中 \((6/5)\delta>1\)，\(\tau=O_s(R^{-3/2})\) 且 (64) 可用。保留 (6) 的 \(b_2\ge0\) 即得 (8)。此处只对净负信号给单侧界。[SQ 相关包络](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md) · [同扇区的 (60) 与 (64)](../../critical-3d-ising-non-gaussian-tangent/work/ope-current.md#combined-lower-bound-without-a-bounded-height-hypothesis) · [固定探针转移](slow-force-response.md)

若要用两副本独立证明非高斯，可在 (7) 的选参下寻找和、差平方协方差的固定负上界。反方向的误差已按原物理尺度控制。部分共享噪声导致读数失相关本身允许高斯标度极限，例如用同样的扩散程序对 \(\beta=0\) 的 \(N\) 枚独立自旋作 \(N^{-1/2}\) 归一化，取 \(s_N^2=K\log(2+N)\)，(5) 也使任意固定共享比例的相关性趋零，而物理第四缺口恰为 \(2/N\)。三维真正需要补上的是 (6) 中扣除普通副本相关以后仍然存在尺度一致的平方反相关。
