# 三维磁化的 FK 簇质量谱与普通白场中的图信息

2026-11-30。对原三维临界磁化，记 \(A_C=\sum_{i\in C}a_i\) 为零场 FK 簇在方差一正探针中的质量。下式探测在质量 \(1/\lambda\) 两侧的不同簇，

\[
       F_\omega(\lambda)=\sum_C\min\{\lambda^2 A_C^2,\lambda A_C\} .
\]

三维空间细分给 \(\mathbb P_0(F_\omega(\lambda)\ge c\lambda^{6/5})\ge c\)，在 \(1\ll\lambda\le cR^{5/2}\) 上一致。若原 \(D_R\to0\)，固定 \(\lambda\) 后取尺度极限，则该事件的失败概率至多 \(2e^{-c\lambda^{2/5}}\)，可减小门限常数。这个质量谱给真正普通 iid 白场及其实际无色键图的互信息下界 \(c_t(R^3/\chi_R)^{3/5}\)，覆盖有限平方迹的严格记录以及已有共场换律的端点记录。另一方面，完全图上真正的近临界 Ising–FK 模型可以只有一枚巨簇承担几乎全部磁化方差，均匀磁化仍为渐近高斯。三维估计排除了这种具体抵消机制。

## 空间细分要求的质量谱

用题面的固定非负光滑探针及零场归一系数 \(a_i\)，或用立方窗中的均匀磁化及其自身方差归一。其正平台中取固定小立方，划为 \(N\asymp m^3\) 个不交小包，格点边长 \(r\asymp R/m\)，其中 \(1\le m\le cR\)。在每包取同一小常数乘 \((R^3\chi_R)^{-1/2}\) 的指示源 \(a^{(j)}\)，使 \(\sum_j a^{(j)}\le a\)。记 \(X_j=a^{(j)}\cdot\sigma\)，\(H=\sum_j|X_j|\)。可取同形平移格盒，舍弃边缘余条。方差比较、零场四矩 Wick 上界及 Paley–Zygmund 给

\[
 \operatorname{Var}X_j\asymp\tau^2:=m^{-3}\chi_r/\chi_R,
 \quad E H\ge cN\tau,
 \quad E H^2\le C(N\tau)^2,
 \quad N\tau\ge c\sqrt m .                                           \tag{1}
\]

方差的下界可只对格盒中心一半的起点求 \(\chi_{cr}\)。最后一项使用已建立的滑动磁化率比较 \(\chi_r/\chi_R\ge c(r/R)^2\)。固定正比半径取整只改常数。所有零场簇等式可先在有限自由盒中使用，然后固定 \(R\) 穷竭。[题面与磁化归一化](../input/problem.md) · [滑动尺度比较与磁化率](coulomb-rate.md)

给定原无色图，簇符号独立公平。令 \(A_{Cj}=\sum_{i\in C}a_i^{(j)}\)，则 \(\sum_j A_{Cj}\le A_C\)。大簇 \(\lambda A_C\ge1\) 对 \(H\) 的贡献逐颜色至多 \(\sum_{\rm large}A_C\)。小簇先按独立符号算每包二阶矩，再在包间用 Cauchy–Schwarz。于是逐图成立

\[
 E(H\mid\omega)\le \frac{F_\omega(\lambda)+\sqrt{N F_\omega(\lambda)}}{\lambda}.
                                                                         \tag{2}
\]

式 (1) 给 \(\mathbb P(H\ge cN\tau)\ge c_0\)。若图上 \(F_\omega\le c_1\min\{\lambda N\tau,\lambda^2N\tau^2\}\)，则由 (2) 在该图上的条件概率至多 \(c_0/2\)，其中 \(c_1\) 充分小。故对所有可选分辨率都有

\[
 \mathbb P\!\left(F_\omega(\lambda)\ge c
     \min\!\left\{\lambda m^{3/2}\sqrt{\chi_r/\chi_R},\,
                            \lambda^2\chi_r/\chi_R\right\}\right)\ge c'.       \tag{3}
\]

取 \(m\asymp\lambda^{2/5}\) 得指数 \(6/5\)。若在可用区间有更强的实际易感率下界 \(\chi_{R/m}/\chi_R\ge c m^{-\gamma}\)，\(0<\gamma<3\)，则可取 \(m\asymp\lambda^{2/(3+\gamma)}\)，得到 \(F_\omega(\lambda)\gtrsim\lambda^{6/(3+\gamma)}\) 的正概率下界。

按质量从大到小排序，令 \(T_k=\sum_{j>k}A_{(j)}^2\) 和 \(J=\sum_C A_C^2\)，\(E J=1\)。同一给定图的颜色估计也给 \(E(H\mid\omega)\le\sum_{j\le k}A_{(j)}+\sqrt{N T_k}\)。令 \(m\asymp K(k+1)\)，取足够大的固定 \(K\)，用 \(E\sum_{j\le k}A_{(j)}\le\sqrt k\)。因此

\[
                   E T_k\ge c(k+1)^{-2},\qquad k+1\le c'R .            \tag{4}
\]

尤其 \(E\sum_C A_C^4\le3-D_R-c''\)，因为 \(E Y^4=E\sum A_C^4+3E[J^2-\sum A_C^4]\)，括号逐图至少为 \(J T_1\ge T_1^2\)。这项严格余量独立于 Binder，排除了零场几何方差的最大可能极限二。它仍允许较小的正方差补偿四点。

## 高斯化时极稀质量谱的概率

如果 \(D_R\to0\)，每个固定 \(m\) 的上述 \(N\) 个包在任何协方差收敛子列上共同收敛到相应的中心高斯向量。小包源可取指示，因为每个组合的四点正核误差由原非负源上盖。更具体地，Wick 矩与原零场偶矩逐项之差非负，对任一有符号线性组合的绝对系数用 \(C a\) 上盖，再用 \(Y\) 的 Lee–Yang 四点判别即可得到所有固定阶的矩收敛。

记该高斯向量的协方差为 \(\Sigma\)。其算子范数至多 \(C m^{-3}\)，因为 \(\Sigma\) 的元素非负，每一行和至多 \(\mu(X_j Y)\le C r^3/R^3\)。在标准高斯上，\(\sum_j|X_j|\) 的 Lipschitz 常数因而至多 \(\sqrt{N\|\Sigma\|}\le C\)。高斯均值至少 \(cN\tau\)，故在尺度极限下 \(H\le c'N\tau\) 的概率至多 \(e^{-c(N\tau)^2}\le e^{-c m}\)。常数对各固定 \(m\) 一致。将 (2) 用在 \(F_\omega\) 小的图上，Markov 不等式使其至少半数着色落在这个低值区间，得到

\[
 \limsup_{R\to\infty}\mathbb P_0(F_\omega(\lambda)<c\lambda^{6/5})
               \le 2e^{-c'\lambda^{2/5}},\qquad \lambda\ge\lambda_0 .           \tag{5}
\]

也可直接量化按名次截断的后果。将每图最大的 \(k\) 枚簇着正色，其它保持独立公平，若不足 \(k\) 枚则补无质量独立符号。这个条件在每图上的概率恰为 \(2^{-k}\)，并保持图的原边际。记 \(H_-^2=\sum_j((X_j)_-)^2\)。此时 \(E(H_-^2\mid\omega,\text{前 }k\text{ 枚为正})\le T_k\)。在高斯极限中 \(E H_-^2\asymp N\tau^2\)，且由高斯 Poincaré 有 \(\operatorname{Var}H_-\le\|\Sigma\|\le C m^{-3}\)。当 \(m\) 足够大，\(E H_-\ge c\sqrt{N}\tau\)，同样的 Lipschitz 集中给 \(\mathbb P(H_-^2\le c N\tau^2)\le e^{-cm}\)，因为 \(N\tau^2/\|\Sigma\|\gtrsim m\)。固定 \(A>0\)，取 \(m=\lceil C_A(k+1)\rceil\)，使此尾界足以支付 \(2^k\)。在 \(T_k\le cN\tau^2/2\) 的图上对留余颜色再用 Markov，便有

\[
 \limsup_{R\to\infty}\mathbb P_0\{T_k<c_A/(k+1)^2\}
                                      \le 2e^{-A(k+1)} .                      \tag{6}
\]

式 (5)–(6) 的顺序是先固定强度或名次，再取高斯化子列的尺度极限。它们给原场上的分布检验；(3)–(4) 本身已可在增长分辨率下使用。

还能把 (5) 还原为实际质量阈值。定义随机有限测度 \(\mu_\omega=\sum_C A_C^2\delta_{A_C}\)。其总量及大质量尾由 \(J\) 的一致固定矩控制。若原场高斯化，在这份随机测度的**每个**子列分布极限 \(\mu\) 中几乎必然有

\[
                  \limsup_{a\downarrow0}\frac{\mu([0,a])}{a^{4/5}}
                            \ge c>0 .                                      \tag{6c}
\]

确实 \(\lambda^{-2}F_\omega(\lambda)=\int\min(1,1/(\lambda x))\,d\mu_\omega(x)\)，在零点的核取一。以 \(\lambda=2^j\) 将 (5) 转到极限，门限可减半。概率上界关于 \(j\) 可和，故 Borel–Cantelli 和单调性给 \(H(a):=\int\min(1,a/x)d\mu(x)\ge c'a^{4/5}\) 对所有充分小 \(a\) 几乎必然成立。逐样本有 \(H(a)=a\int_a^\infty\mu([0,y])y^{-2}\,dy\)。对任意固定 \(y_0>0\)，大于 \(y_0\) 的积分为 \(O_\mu(a/y_0)\)；若其余所有小阈值的比值均小于 \(c'/6\)，则积分小于 \((5c'/6+o(1))a^{4/5}\)，矛盾。这证明 (6c)。对期望谱的任一极限，同样结论直接由无条件的 (3) 得到。

原首次更新观测在给定图后的未解释磁化方差是 \(\int e^{-s x}\,d\mu_\omega(x)\)。故在上述随机极限，\(\limsup_{s\to\infty}s^{4/5}\int e^{-s x}d\mu(x)\ge c/e\) 几乎必然。零点原子对应由趋零质量的簇承担的剩余方差。若没有该原子，且极限中的非零簇质量排序满足 \(A_{(j)}=j^{-\rho+o(1)}\)、\(\rho>1/2\)，那么 \(\mu([0,a])=a^{2-1/\rho+o(1)}\)，(6c) 强制 \(\rho\le5/6\)。这里没有预设原模型的簇谱具有幂律。[给定实际初图后的首次更新未解释方差 (3)](cluster-information.md)

## 原逐点热浴两次短时探查见到的簇

从同一原平衡自旋和初始 FK 图出发，独立运行两份逐点率一热浴。在每个位置 \(i\)，两次分别记录该点在实际时间 \(\lambda a_i\) 以前的首次提议及更新前的自旋。这个符号仍是该点初值。均匀磁化使所有位置共用同一个时间截止。记 \(N_2\) 为两份记录**都见到的不同初始簇数**，每簇至多计一。给定初图，相应指标各簇独立，单簇概率为 \((1-e^{-\lambda A_C})^2\)。因此

\[
       E(N_2\mid\omega)\asymp \sum_C\min\{(\lambda A_C)^2,1\}
                   \ \ge\ \frac{F_\omega(\lambda)^2}{\lambda^2 J}              \tag{6a}
\]

末个下界至固定因子，来自 \(\min(x^2,x)=x\min(x,1)\) 和 Cauchy–Schwarz。由 (3) 及 \(EJ=1\)，在固定正概率的原图上 \(E(N_2\mid\omega)\ge c\lambda^{2/5}\)，对独立伯努利和用下尾界得到 \(\mathbb P(N_2\ge c'\lambda^{2/5})\ge c''\)。这适用于 (3) 的增长范围。若 \(D_R\to0\)，\(EJ^l\le EY^{2l}\le(2l-1)!!\) 给 \(\mathbb P(J>u)\le Ce^{-cu}\)。在 (5) 使用 \(u=\lambda^{1/5}\)，再对 (6a) 的条件计数用相同的尾界，有

\[
     \limsup_{R\to\infty}\mathbb P(N_2<c\lambda^{1/5})
                                \le C e^{-c'\lambda^{1/5}} .                    \tag{6b}
\]

两次时钟命中同一格点也能发现这一簇。若要求不同格点，候选损失期望至多 \(\sum_i(1-e^{-\lambda a_i})^2\le\lambda^2\sum_i a_i^2\le C\lambda^2/\chi_R\)，对 (6b) 的极限顺序趋零。这一计数可同时从实际提议钟和初始键图读出；固定 \(\lambda\) 的先前实验给出的是被两次发现的簇承担的磁化方差。[首次更新的物理读取 (3)–(5)](cluster-information.md)

## 真实普通白场中的可读信息

取固定 \(t>0\)，在一枚固定缩放立方窗内施加真正 iid 普通磁场 \(h_i=\sqrt{tq_R}\,g_i\)，\(q_R\asymp1/\chi_R\)，\(g_i\) 独立标准高斯。记 \(S_0=\sum_iq_R\asymp R^3/\chi_R\)。取前述非负探针支撑在此窗，\(\max a_i\le C/\sqrt{R^3\chi_R}\)。真实联合律 \(\mathsf Q\) 先抽白场，再按场抽平衡自旋及其原水平 FK 键图。若满足已建立的严格记录或端点记录参考换律，则

\[
              c_t S_0^{3/5}\le I_{\mathsf Q}(\omega;g)=o(S_0).                 \tag{7}
\]

下面的检测器只需每簇在受场窗中的质量和磁场和。令 \(x_C=tq_R|C\cap\mathrm{window}|\)，\(v_C\) 为该窗内簇指示除以其 \(\ell^2\) 范数，去掉空交集。置

\[
 d_C=\frac{x_C}{1+x_C},\qquad W=\sum_C\frac{x_C^2}{1+x_C},\qquad
 T=\sum_Cd_C\big[(v_C\cdot g)^2-1\big].                                  \tag{8}
\]

由 \(x_C\ge c_t\sqrt{S_0}A_C\)，(3) 给原零场图上 \(W\ge c_t S_0^{3/5}\) 的概率至少 \(c_t'>0\)。在把真实边际图和独立白标签配对的乘积律下，给定任何图，\(v_C\cdot g\) 独立标准正态。用 \(d_C\le1,\ \sum d_C^2\le W\) 和一维平方的矩母函数，得到 \(\mathbb P(T\ge W/2\mid\omega)\le e^{-cW}\)。

在严格记录上，可用先抽原零场自旋与图、再取 \(g=\sqrt t X+n\) 的植入参考，\(X_i=\sqrt{q_R}\sigma_i\)。端点记录容许发散平方迹。此时用给定原零场自旋与图后 \(g=\sqrt t X+S^{1/2}n\) 的有界参考，其中 \(I/2\preceq S\preceq I\)；取已证的固定格内补偿 \(S=I-tK_{\rm block}\)，\(K=E_0 XX^{\mathsf T}\)。此参考相对真实 \(\mathsf Q\) 有一致的某个 \(1+\eta_t\) 阶密度矩。严格记录相同论证取 \(S=I\)。端点还有

\[
    \|I-S\|_{\rm HS}^2\le t^2\operatorname{tr}K^2
       \le t^2\sqrt{\operatorname{tr}K\,\operatorname{tr}K^3}
       \le C_t S_0^{1/2} .                                                \tag{9}
\]

给定图和公平簇色，\((v_C\cdot g)_C\) 的高斯均值为 \(\sqrt{x_C}\,\varepsilon_C\)，协方差是 \(S\) 在这组正交方向的压缩。故 \(ET\ge W-\sqrt W\|I-S\|_{\rm HS}\)，而 \(\operatorname{Var}T\le 2\sum d_C^2+4\sum d_C^2x_C\le6W\)。在上述 \(W\) 的事件上，(9) 的误差为 \(o(W)\)。由此 \(E=\{W\ge c_t S_0^{3/5},\ T\ge W/2\}\) 有固定正的参考概率；Hölder 换回真实 \(\mathsf Q\) 后仍有正下界。独立图与白标签下该事件的概率至多 \(\exp[-c_t' S_0^{3/5}]\)。二元相对熵的数据处理给出 (7) 的下界，原有次线性上界沿用。标量二元高斯通道的每簇信息 \(x/2-I(\varepsilon;\sqrt{x}\varepsilon+N)\asymp x^2/(1+x)\)，所以 (8) 也给可在真实联合律中检验的同一质量权重。[标量信息分解 (1)–(2)](cluster-information.md) · [端点的双向换律 (4)–(5) 与信息上界 (8)](endpoint-color.md) · [严格记录的真实 FK 图](cluster-color-clock.md)

若进一步采用 \(\chi_l=l^{3/2+o(1)}\) 的全尺度端点输入，(7) 的下界可升至 \(R^{1-o(1)}=S_0^{2/3-o(1)}\)。直接在 (3) 取 \(m=\lfloor R^{1/3}\rfloor\)，此时 \(r\asymp R^{2/3}\)、\(\chi_r/\chi_R=R^{-1/2+o(1)}\)、\(\lambda\asymp\sqrt{S_0}=R^{3/4+o(1)}\)，最小值两项都为 \(R^{1+o(1)}\)。再用同一检验 (8)–(9) 即可。在相同的实际时钟强度下，(6a) 还给两份原热浴以固定正概率共同见到 \(R^{1/2-o(1)}\) 枚不同簇。[本单元使用的全尺度端点二点输入](disorder-boundary.md)

## 完全图上实现最大四点抵消的真实 Ising 实验

选均匀耦合 \(\beta_n/n\) 的零场 Curie–Weiss 模型，\(\beta_n=1-\epsilon_n\)，其中 \(n^{-1/2}\ll\epsilon_n\ll n^{-1/3}\)。令 \(M_n=\sum_i\sigma_i\)、\(b_n=\sqrt{n/\epsilon_n}\)。由二项磁化权乘 \(e^{\beta_n M_n^2/(2n)}\)，在 \(M_n/b_n\) 的有界区间上 Stirling 展开给标准高斯密度，因为四次项为 \(O(1/(n\epsilon_n^2))=o(1)\)。尾部和各固定矩也收敛。一个直接的控制是 Hubbard–Stratonovich 表示：混合场 \(z\) 的密度正比于 \(e^{-n[z^2/(2\beta_n)-\log\cosh z]}\)，其势至少为 \(n\epsilon_n z^2/(2\beta_n)\)。缩放 \(z\sqrt{n\epsilon_n}\) 后有固定高斯包络与局部高斯极限。给定 \(z\) 时自旋独立，条件均值 \(n\tanh z\)，中心误差在 \(b_n\) 尺度为 \(O_{L^p}(\sqrt{\epsilon_n})\)。这就证明 \(M_n/b_n\Rightarrow Z\sim N(0,1)\)，以及全部固定矩收敛。

给定磁化后，分别在两色内按 \(1-e^{-2\beta_n/n}\) 开边，各自是 Erdős–Rényi 图。在 \(a\le |M_n|/b_n\le A\) 的固定截断上，多数色的平均度超出一的量 \(\delta_n\sim |M_n|/n\)，满足 \(n\delta_n^3\to\infty\)。超临界巨分量定理给其大小为 \((1+o_P(1))2\delta_n(n+|M_n|)/2=(1+o_P(1))|M_n|\)，该结论在截断上可用序列判据取一致。先取极限再放开 \(a,A\)。把该多数色巨簇质量除以 \(b_n\)，其平方的期望下极限至少为一。另一方面，零场 Edwards–Sokal 独立颜色给所有簇的平方质量期望恰为 \(E(M_n/b_n)^2\to1\)。故最大簇以外的全部平方质量趋零于均值，无须另外估计剩余子图的易感率。由 \(J^k\le E[(M_n/b_n)^{2k}\mid\omega]\) 的一致矩控制，恢复精确方差归一后得到

\[
    A_{(1)}\Rightarrow |Z|,\quad T_1\longrightarrow0,
    \quad E\sum_C A_C^4\longrightarrow3,
    \quad\operatorname{Var}_\omega J\longrightarrow2,
    \quad D_n\longrightarrow0 .                                          \tag{10}
\]

在这个真正的铁磁模型中，独立簇符号和原均匀磁化的四点两项正好在极限中完全抵消。平衡的零场 Swendsen–Wang 更新每步重新抽键再按独立公平颜色重抽自旋。因最大簇外的条件方差为 \(o(1)\)，一次完整更新前后的绝对磁化之差趋零于 \(L^2\)；新巨大簇的符号是新的公平比特。平稳性和固定步数分步估计给有限维极限 \((\varepsilon_0|Z|,\ldots,\varepsilon_k|Z|)\)，其中各 \(\varepsilon_j\) 独立公平、与 \(|Z|\) 独立。零场每一步线性磁化相关为零，平方相关却在这些固定步数保留全部高斯平方方差。[Bollobás–Riordan，临界窗外的巨分量定理](https://arxiv.org/abs/1207.6209) · [Łuczak–Łuczak，完全图 FK 的近临界结构](https://doi.org/10.1002/rsa.20088)

式 (4) 与 (10) 提供了均匀磁化及实际簇更新即可区分的两种几何。原三维中仍可能有多枚宏观簇和大量小簇同时存在，并用非零的 \(\operatorname{Var}J\) 补偿四阶质量。式 (3)–(7) 已给这种情况必须满足的空间谱和共场信息量，尚未给原 Binder 的固定正下界。
