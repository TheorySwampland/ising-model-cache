# 由趋零磁场选出的原点无限簇

在三维最近邻临界自由 FK 模型中，记 $\nu$ 为条件 $0\leftrightarrow y$、再令 $y$ 远去的 Panis 初生无限簇律。给 Ising 模型加非负外场 $H_x$ 时，用一枚外点 $g$ 表示它，$xg$ 的 Ising 耦合为 $H_x$，物理键的耦合为 $\beta$。在这张图上抽真实的 $q=2$ 随机簇，条件为 $0\leftrightarrow g$，最终只读固定窗内的物理键。外场已经改变物理键的边际。

**温度与外场可同时趋于临界。** 对任意 $\beta_n\to\beta_c$、均匀外场 $h_n>0$ 趋零，上述条件物理键律在每个固定窗上以全变差趋于 $\nu$。温度可以从两侧趋近，且 $h_n$ 与 $|\beta_n-\beta_c|$ 的相对大小任意。另在 $h=0$ 的有序侧，以 $0\leftrightarrow\infty$ 取条件仍有同一极限。这给出 [Panis §1.4.1，公开问题 2](https://arxiv.org/html/2406.15243v2#S1.SS4.SSS1) 在本单元维数下的一个证明；独立于外场表示的推导见[超临界二点源缓冲估计](rooted-limit-selection.md)。

同一极限覆盖缓慢变化的外场。设 $0<H_{n,x}\le h_n\to0$，对每个固定 $u$ 有
$$
       \sup_x |\log H_{n,x+u}-\log H_{n,x}|\longrightarrow0 .                 \tag{1}
$$
取无限格上的正边界态，或取平移协变地定义的自由耗尽态，且两边比较采用同类态。一个允许的例子是 $H_{n,x}=a_n\exp(-\sqrt{1+|x/R_n|^2})$，$a_n\to0$、$R_n\to\infty$，外场对整窗的总作用可以发散。在 $\beta=\beta_c$ 时，固定强度的**紧支**磁化源 $H_{R,x}=t b_R h(x/R)$ 亦适用，只须 $t>0$，$h$ 非负光滑紧支且 $h(0)>0$。

## 固定窗的换源估计

在有限铁磁图上记 $G_n(u,v)=\langle\sigma_u\sigma_v\rangle_n$，$m_n(u)=G_n(u,g)>0$。等价地钉正外点，此时 $m_n$ 为物理自旋均值。有限图可以包含重复边、边界识别，或正边界到外点的键。下述充分条件只涉及每个固定的有限物理区域：

1. 它的物理键耦合趋于 $\beta_c$，固定物理点的偶自旋矩趋于无限格的零场临界值。
2. 对每个固定格点 $u$，$m_n(u)/m_n(0)\to1$。

记 $G(v)=\langle\sigma_0\sigma_v\rangle_c$，$\chi(r)=\sum_{v\in B_r}G(v)$。临界时 $G(v)\to0$、$\chi(r)\to\infty$、$\chi(2r)\lesssim\chi(r)$，关于最后一个滑动尺度界见[原格点二点比较](fk-response-law.md)。这里给出缓冲估计，说明条件 2 怎样代替对有序侧或非均匀磁场的长程混合假设。

在该图上取独立随机流 $(n_1,n_2)$，源分别为 $0g,\varnothing$。记 $I_u$ 为 $u$ 属于总流 $n_1+n_2$ 的根分量的指标。换源引理和按两种顺序通过 $u,v$ 的链图上界给
$$
\begin{split}
 \mathbb E I_u&=G_n(0,u)m_n(u)/m_n(0),\\
 \mathbb E I_u I_v &\le G_n(0,u)G_n(u,v)m_n(v)/m_n(0)
                      +G_n(0,v)G_n(v,u)m_n(u)/m_n(0).
\end{split}                                                                   \tag{2}
$$
这是 [Aizenman–Duminil-Copin，附录 A，式 (A.10)–(A.11)](https://www.ihes.fr/~duminil/publi/20194dising.pdf) 的有限图不等式。它们的换流、删边单调性及串联估计均允许任意非负边权，包括与 $g$ 相接的边。

固定局部物理边集 $K$，用 $K_0$ 表示其端点集。先取大的 $l$ 包含 $K_0$。对 $H_j=B_{r_j}\setminus B_l$，记 $a_j=\sum_{u\in H_j}G(u)$、$W_j=a_j^{-1}\sum_{u\in H_j}I_u$。先固定这些半径，再取模型极限。由 (2)，$\mathbb E W_j\to1$。对角二阶矩的上极限至多 $2\chi(2r_j)/a_j\le C$，选取半径时要求 $\chi(r_j)\ge2\chi(l)$。对固定 $r_i$ 可以选任意大的 $r_j$ 使得
$$
         \chi(r_j+r_i)/a_j\le1+\epsilon.
$$
确实 $\chi(r)\le |B_r|$，固定步长 $r_i$ 的比值在全部充分大半径上严格超出 $1+\epsilon/2$ 会给指数增长；同时 $\chi(l)/\chi(r)\to0$。于是在 $i<j$ 的混合矩中，(2) 的第一项的上极限至多 $1+\epsilon$。第二项对固定 $u\in H_i$ 涉及 $a_j^{-1}\sum_{v\in H_j}G(v)G(v-u)\to0$，由 $G(v-u)\to0$。逐次取半径使全部先前的混合矩至多 $1+2\epsilon$。对 $W=k^{-1}\sum_{j=1}^k W_j$，有
$$
            \limsup_n\mathbb E(W-1)^2\le C/k+2\epsilon .                       \tag{3}
$$
因而加权 $W$ 只会使模至多一的测试的期望改变至多该上界的平方根。

具体看一项 $I_u$ 的换源。给定总流的带标签多重图，令 $D$ 为其中存在一条避开 $K$ 中各边的 $u$ 到 $g$ 的路。对 $D$ 上的总流，沿确定选择的这条路交换两份流的边副本，得到 $0u,ug$ 源，且第一份流在 $K$ 上的读数不动。事件 $D$ 只看总流。在 $I_u=1$ 上对全部路作通常的换源，故原加权律中 $D^c$ 的质量恰是换源后 $D^c$ 的概率乘 $\mathbb E I_u$。换源后第二份 $ug$ 流本身已有从 $u$ 到 $g$ 的路。若 $D^c$ 成立，该分量必碰 $K_0$。再添一份独立无源流，上盖碰到指定 $z\in K_0$ 的概率，并用 (2) 的一阶式，得到
$$
 \left|\mathbb E[F(n_1)I_u]-(\mathbb E I_u)\,\mathbb E_n^{0u} F\right|
    \le 2(\mathbb E I_u)\sum_{z\in K_0}G_n(u,z)m_n(z)/m_n(u) .                \tag{4}
$$
对取值在 $[-1,1]$ 的任意 $K$ 内有界测试均成立。先传 $n\to\infty$，再用 $|u|_\infty>l$；最后一项的相对误差至多 $2|K_0|\sup_{u\notin B_l,z\in K_0}G(u-z)$。

每个已选定的 $u$ 所对应 $0u$ 流在 $K$ 上趋于临界有限端点流。对 $0<t_e\le1$，其概率母函数是
$$
  \frac{\left\langle\sigma_0\sigma_u
    \exp\!\left(\sum_{e=ij\in K}J_e(t_e-1)\sigma_i\sigma_j\right)
                \right\rangle_n}{G_n(0,u)} .
$$
只用条件 1 即传到临界值，极限母函数在 $t_e=1$ 连续，故有限组非负整数流在全变差下收敛。重合端点的情形由 $l$ 的选择排除。由 (3)–(4)，原 $0g$ 流的局部律逼近一份临界 $0u$ 流的混合，权为 $G(u)/(k a_j)$，$u\in H_j$。全部端点都在 $B_l$ 外；在临界点，有限端点流随端点远去收敛到同一 Panis 流律。按目标误差先取 $l$、$k$、$\epsilon$，再选有限半径并传模型极限即可。[Panis，定理 3.1](https://arxiv.org/html/2406.15243v2#S3.SS1)

在流支撑上逐边独立以 $1-e^{-J_e}$ 添边，得到 FK 条件 $0\leftrightarrow g$ 的律。有限图的这一步对非匀边权也成立：给定最终开边集，按各边的奇偶性求流权；开边上允许的任一奇偶赋值具有相同权重，只有源的每个分量内奇偶一致这一约束。求和即为通常的 $q=2$ 权重乘同分量指示。物理内窗的添边概率趋于 $1-e^{-\beta_c}$，因此条件物理键局部极限为 $\nu$。[流与 FK 的耦合，命题 2.6](https://arxiv.org/html/2406.15243v2#S2.SS2)

## 应用于真实外场与有序相

有限环面上的均匀外场准确给 $m_n(u)/m_n(0)=1$。让环面边长增大可得无限体积正场律。对固定正场，局部条件 FK 物理键律由局部自旋矩给出：在正外点着色下，任何局部键函数 $F$ 有
$$
       \mathbb E_{\rm FK}[F\mid0\leftrightarrow g]
                     =\mathbb E_{\rm ES}[F\sigma_0]/m_n(0).                 \tag{5}
$$
对 $F$ 取规定一组物理键全开的指标，右边是 $p^{|T|}\langle\sigma_0\prod_{ij\in T}\mathbf1_{\sigma_i=\sigma_j}\rangle/m_n(0)$，$p=1-e^{-2\beta}$；此类读数经容斥决定全部有限窗概率。固定模型取热力学极限后，因 $m_n(0)>0$，每个模型的这些有限读数可在大到足够的有限图上任意精确地逼近，包括相对小量 $m_n(u)$ 的误差。选对角序列便可使用上节估计。对一般非均匀场可取自由或正边界的有限盒，后者用连向 $g$ 的边实现。只要外场一致趋零且 $\beta_n\to\beta_c$，自旋 DLR 方程的任何局部极限都是零场临界 Gibbs 态，三维临界自发磁化为零保证该态唯一。这给条件 1。[临界自发磁化连续性](https://arxiv.org/abs/1311.1937)

对 (1)，平移 $u$ 使场在处处介于 $e^{-\delta_n}H_n$ 与 $e^{\delta_n}H_n$ 之间，$\delta_n\to0$。GKS 单调性与 GHS 在正场射线上的凹性给 $m_{cH}(0)\le c\,m_H(0)$（$c\ge1$），其在零点的截距非负即可。热力学极限的平移协变遂给 $e^{-\delta_n}\le m_n(u)/m_n(0)\le e^{\delta_n}$。对紧支源例子，GHS 使非负场的截断两点函数不超过零场 $G$。平移源后在两份源间作凸插值，对其差逐点取绝对值，得到固定 $u$ 时
$$
     |m_R(u)-m_R(0)|\le C_{h,t}|u|\, b_R\chi_R/R .
$$
另一方面在原零场展开 $\langle\sigma_0\sinh(tX_R(h))\rangle$，所有项非负，线性项至少为 $c_{h,t} b_R\chi_R$，使用 $h$ 在原点邻域有正下界和固定倍率磁化率比较。分母 $\langle\cosh(tX_R(h))\rangle$ 由配对矩上盖一致有界。因此条件 2 对紧支源也成立。这一应用读取被磁化源选中的同一根簇在微观窗内的键律。

另固定 $\beta>\beta_c$，让均匀正场先趋零，(5) 的自旋边际趋于真正的正相。正相的 Edwards–Sokal 着色把唯一无限簇钉正，有限簇独立公平着色，故右侧极限恰为零场 $\phi_\beta(F\mid0\leftrightarrow\infty)$。在任一 $\beta_j\downarrow\beta_c$ 序列上，可逐 $j$ 选 $h_j\downarrow0$ 使固定窗的误差小于 $1/j$，而同时趋临界的正场定理对这条序列成立。由此也给出有序侧结论。

对于任意固定奇数点集 $U$，这组联合极限决定局部磁化对原点磁化的比值。取有限物理边集 $P$，奇度点集为 $U\mathbin\triangle\{0\}$，并置 $B_P=\prod_{e\in P}(2\omega_e/p-1)$。若 $P$ 为空取一。由 (5)，给定自旋再对满意键取期望，得
$$
   \frac{\langle\prod_{u\in U}\sigma_u\rangle_{\beta_n,H_n}}
        {\langle\sigma_0\rangle_{\beta_n,H_n}}
       =\mathbb E[B_P\mid0\leftrightarrow g]
       \ \longrightarrow\ \mathbb E_\nu
                 \prod_{e\in P}(2\omega_e/p_c-1) .                             \tag{6}
$$
因此极限与有限路径的选择无关。给定 $U$ 中一点并对其余点配对，GKS 给出的正下界是各固定临界二点值之积；各点磁化与原点的比趋一。相同常数适用于均匀磁场的所有趋临界路径及上面的光滑源，且等于[纯相与临界远点的振幅](rooted-limit-selection.md)。从无序侧对均匀场先取零场线性响应，还得到相应奇算符的混合磁化率与普通磁化率之比趋于 (6)：固定 $\beta<\beta_c$ 时对均匀场求导即为相应的协方差之和，且此时指数聚类使其绝对收敛。

## 临界接线盒中的半径选择

取 $B_N$ 全正边界，将边界视为外点，$a_N$ 为盒中心磁化，也就是临界接线单臂概率。此序列单调下降并有多项式下界，例如由自由单臂下界及域边界支配（自由全图条件于盒外后的边界不强于全接线）。固定 $d$，若 $|u|_\infty\le d$，盒子嵌套给 $a_{N+d}\le m_N(u)\le a_{N-d}$。置 $L_N=-\log a_N=O(1+\log N)$，则
$$
   \sum_{N=d+1}^M (L_{N+d}-L_{N-d})\le 2d L_{M+d}.
$$
存在自然密度一的半径集，使每个固定 $d$ 上的差趋零。例如去掉 $[2^j,2^{j+1})$ 中宽度取 $d=j$ 的差超出 $1/j$ 的半径，所去个数为 $O(j^3)$。沿留下的半径满足条件 2，且临界局部自旋律唯一给条件 1。故在这组半径上，接线 FK 盒按根点连到边界取条件，得到的也是 $\nu$。自由全空间原图在 $0\leftrightarrow\partial B_N$ 下的条件律仍有独立的[严格半径条件问题](radius-conditioned-cluster.md)。
