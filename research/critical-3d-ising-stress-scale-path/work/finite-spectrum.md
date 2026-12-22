# 有限质量谱的原磁四点刚性

设原三维临界 Ising 的一条实际磁矩子列具有协方差
$$
 K=\gamma\delta_0+\sum_{a=1}^{N}c_aY_{m_a},\qquad
 Y_m(x)=e^{-m|x|}/(4\pi|x|),\qquad c_a>0,\quad m_a\ge0 .
$$
质量互异。则其完整四点累积量为零，整场具有协方差 $K$ 的 Gaussian 律。允许零质量与一个或多个正质量共存，也允许独立的原点接触。下面使用三个空间维度中的复二次多项式、Ising 交叉配对界和[分离构形实解析性][analytic]证明。高阶 Schwinger 函数的连续旋转与质量谱长程积分均不作假设。

## 有限阶方程及碰撞源

写 $F=-\kappa_4$。四点切换对每一种配对 $(ij)(kl)$ 都给全测度不等式 $0\le F\le2K_{ij}K_{kl}$。碰撞面 $x_i=x_j$ 的质量用把 $i,j$ 配给不同标号的上界估计。在该上界中 $x_i,x_j$ 可取为两个独立 Lebesgue 锚，故面上无质量，包括 $\gamma>0$ 的情形。于是 $F$ 由分离构形上的密度给出，那里由[有限镜面解析定理][analytic]有实解析代表。对所有互异点有
$$
 0\le F(x_1,x_2,x_3,x_4)\le
     2\min_{(ij)(kl)}K_{\mathrm{reg}}(x_i-x_j)K_{\mathrm{reg}}(x_k-x_l),
 \qquad K_{\rm reg}(u)\le(4\pi |u|)^{-1}\sum_a c_a .                  \tag{1}
$$
连续性将分离区域的几乎处处界推广至逐点。

令 $P(D)=\prod_a(-\Delta+m_a^2)$、$d=2N$。$P(D)K$ 是原点支撑的有限阶分布。选定第 $i$ 根，在一张坐标反射平面的一侧取测试 $f$，另三根在另一开侧。$\Phi(P(D)f)$ 的反射范数平方为零，因为 $P(D)K$ 的支撑使其与反射半空间的测试无配对。反射 Cauchy–Schwarz 消去四点矩相应导数，三项断开配对也分别为零。因此 $P(D_i)F=0$ 在该开构形成立。$F$ 在所有互异构形解析，这个构形空间连通，故
$$
 P(D_i)F=0\quad\text{于全部互异构形},\qquad i=1,2,3,4 .                 \tag{2}
$$
没有将 (2) 预先延拓过任何碰撞面。

先固定不同的 $x_3=y,x_4=w$。在仅有 $x_1=x_2$ 可能碰撞的邻域，取
$$
 r=x_1-x_2,\quad z=x_2,\qquad z\in O=\mathbb R^3\setminus\{y,w\}.
$$
对每个紧集 $E\Subset O$ 可取 $\epsilon_E>0$，使 $z\in E,|r|<\epsilon_E$ 时由 (1) 的交叉配对得到 $F(z+r,z,y,w)$ 的一致有界代表。将这个函数当作 $(r,z)$ 的局部分布。由 (2)，$P(D_1)F$ 和 $P(D_2)F$ 在该管中均由 $r=0$ 承载，分别记作
$$
 P(D_1)F=A(D_r,z)\delta_0(r),\qquad
 P(D_2)F=B(D_r,z)\delta_0(r).
$$
这里 $A(k,z)=\sum_{|\alpha|\le d-3}a_\alpha(z)k^\alpha$，$B$ 同样。系数无须预先具有任何光滑性。事实上，管内两个分布的阶至多为 $d$，由支撑在平面上的分布的局部结构定理，先得到最多 $d$ 阶的正常导数。为提取第 $\alpha$ 个系数，取 $r^\alpha\theta(r/\epsilon)\chi(z)/\alpha!$，其中 $\theta$ 在零的邻域等于一。它在 $r=0$ 处只有预定的 jet 非零。用分部积分把阶至多 $d$ 的算子移到这个测试，局部有界性给绝对值 $O_{\chi}(\epsilon^{3+|\alpha|-d})$。因此 $|\alpha|>d-3$ 的系数全为零。各管的系数由唯一性拼成 $O$ 上的分布。$d=2$ 时系数表为空，以下只需讨论 $d\ge4$。

## 两条场方程强迫接触系数为多项式

把 $P(k)=\prod_a(m_a^2-k\cdot k)$ 当作三个复变量的普通多项式。由于 $D_1=D_r,D_2=D_z-D_r$，交换两个常系数算子并比较 $\delta_0(r)$ 的各阶导数，给出 $O$ 上的完整分布方程
$$
              P(D_z-k)A(k,z)=P(k)B(k,z).                              \tag{3}
$$
取次数不大于 $d-3$ 的多项式空间 $V$。等式左边减右边，在单项式基中由一个有限多项式矩阵 $T(q)$ 表示，即
$$
 (A,B)\in V\oplus V\longmapsto P(q-k)A(k)-P(k)B(k).
$$
当 $q\in\mathbb C^3\setminus\{0\}$ 时，此矩阵具有满列秩。每个 $m_a^2-k\cdot k$ 都在 $\mathbb C[k_1,k_2,k_3]$ 不可约：若能分解成两个一次因子，二次齐次部分的矩阵秩至多二，而 $k\cdot k$ 的秩为三。这也涵盖零质量。平移后的因子不可能与原因子相伴，其二次齐次项已固定比例为一，而一次项为 $2q\cdot k\ne0$；这里 $q\cdot q=0$ 的非零复向量同样没有例外。因此 $P(q-k)$ 与 $P(k)$ 互素。$T(q)(A,B)=0$ 使 $P(k)$ 整除 $A(k)$；$\deg A<d=\deg P$，故 $A=B=0$。

令 $I$ 为全部满列阶子式生成的理想。其复公共零点包含于 $\{0\}$。由 Hilbert 零点定理，对每个坐标 $j$ 有某个 $L$ 使 $q_j^L\in I$，有限地增大可共用同一个 $L$。对每个这样的方子矩阵，由 (3) 和其伴随矩阵公式，其行列式在 $q=D_z$ 时消去 $A,B$ 的**每一个**系数。代入理想恒等式便有
$$
             \partial_{z_j}^L a_\alpha=0\quad(j=1,2,3)
$$
在 $O$ 的分布意义成立。局部矩形中反复应用一维分布导数的多项式核，得 $a_\alpha$ 在各坐标次数至多 $L-1$ 的多项式。重合开集上的多项式恒等，且 $O$ 连通，因此每个 $a_\alpha$ 在整个 $O$ 是同一个多项式。

固定 $y,w$ 并令 $|z|\to\infty$，$|r|\le1$。由 (1) 把 $z+r,z$ 分别与 $y,w$ 配对，得 $F(z+r,z,y,w)=O_{y,w}(|z|^{-2})$，在该管内一致。选固定 $\theta_\alpha\in C_c^\infty(B(0,1))$ 提取相应的正常导数系数。因 $P(D_1)=P(D_r)$ 中没有 $z$ 导数，
$$
 a_\alpha(z)=\pm\int F(z+r,z,y,w)P(D_r)\theta_\alpha(r)\,dr
             =O_{\alpha,y,w}(|z|^{-2})
$$
对几乎处处的大 $z$ 成立。多项式只好恒为零。于是 $P(D_1)F$ 在一个单碰撞 $x_1=x_2$ 的整个开层附近为零。同理处理 $x_1=x_3$、$x_1=x_4$。

## 消去四点及回到原格

取只要求 $x_2,x_3,x_4$ 彼此不同的开集。其每个点或无碰撞，或只有上面已处理的一个碰撞。前述固定 $y,w$ 的证明也给这里的联合分布恒等式：在紧支小邻域上按那两个固定坐标 Fubini 积分即可，因为 $P(D_1)$ 不作用于它们且交叉配对界在该邻域一致。由此对几乎所有互异的外部三元组，$P(D_1)F=0$ 在 $\mathbb R^3$ 上成立（用一组可数稠密的 $x_1$ 测试）。该截面有界，在 $|x_1|\to\infty$ 由 (1) 趋零。其关于实变量的 Fourier 变换支撑于 $\{k:\prod_a(|k|^2+m_a^2)=0\}$。没有零质量时该集为空；有零质量时仅含 $k=0$，因而截面为多项式，衰减同样迫使它为零。四点在互异构形消失，(1) 前的完整测度结论消去剩余接触。原格高阶 Wick 缺口由 [Aizenman 命题 7.2][aiz] 用四阶缺口控制，[原库的高阶推导][endpoint]给所有固定阶矩以及由矩确定的 Gaussian 律。

因此[原格分裂通量][sus]及其慢对角在同含零、正质量的有限谱上也有已计算的真实 Gaussian 两窗读数。无原点接触时，三个分离窗的严格正环流以及两次同非零接触平移中至少一次的误差下界均适用。若 $\gamma>0$，同一原候选遗漏分离两磁窗的整个非零相对平移。按质量分辨的[原格局部应力][stress]在这些分支给出含重叠接触的完整一次平移 Ward。没有假定此类子列存在。这里利用了 $P$ 的有限阶性，论证没有延伸至含零原子的任意连续谱。

## 有限谱附近的可测方程误差

对任意实际混合谱 $\rho$，先固定拟合质量 $m_1,\ldots,m_N$ 和 $P(D)$，置 $p(m)=\prod_a(m_a^2-m^2)$。若 $f$ 支撑在距坐标反射面至少 $t>0$ 的同一侧，反射内积给出
$$
 \|[\Phi(P(D)f)]\|_{\rm OS}^2
 =\int p(m)^2\,\langle\Theta f,Y_m*f\rangle\,\rho(dm)
 \le \frac{\|f\|_1^2}{8\pi t}\int p(m)^2e^{-2tm}\rho(dm).              \tag{4}
$$
两次分部积分的接触项均因反射分离而消失。单个 Yukawa 壳的反射内积非负，且反射两点相距至少 $2t$。因此对任意同侧多项式 $Q$，
$$
 |\langle\Theta\Phi(P(D)f)\,Q\rangle|
 \le\|Q\|_{\rm OS}\,\|f\|_1(8\pi t)^{-1/2}
      \Big(\int p(m)^2e^{-2tm}\rho(dm)\Big)^{1/2}.
$$
取 $Q$ 为三磁腿之积再减去三个单腿乘相应另两腿协方差，即得到分离反射几何中同一 $P(D_i)\kappa_4$ 的显式误差。$\|Q\|_{\rm OS}$ 只用至多六阶矩，Wick 配对上界可由实际二点估计。右端用 $F_K(r)=4\pi rK_{\rm reg}(r)$ 的有限个导数在 $r=2t$ 算出，因为积分等于 $p(-\partial_r)^2F_K(2t)$（这里 $p$ 是质量变量的多项式）。这给定量局部判据，不能直接当作慢对角放大后的四点误差界。

还有一个固定磁测试的结论。令 $\mu_j$ 为同一紧致归一化族中的实际切线，并使其完整二点分布趋于上述某个有限谱 $K$。任一子极限仍为实际磁场切线，既有统一矩界保证混合矩及二点都通过该极限。有限谱定理将该协方差纤维中的每一个子极限都识别为同一 Gaussian 律。因此 $\mu_j$ 的所有固定光滑磁腿矩均趋于 $K$ 的 Wick 值。在固定紧支的光滑测试球上，统一矩包络和较低范数有限网还给一致收敛。这里的紧致性推论没有给出关于谱误差的收敛速率；式 (4) 的局部分离测试才有写出的常数。

[analytic]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md
[endpoint]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md
[aiz]: https://arxiv.org/html/2112.04248
[sus]: https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/susceptibility-shear.md
[stress]: https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/spectral-contact.md

[等距球壳的有限秩检验](spectral-window.md)中的 Hankel 矩阵一旦退化，本定理即适用，包括首一核多项式在 $t=1$ 有根且有其它根的情形。
