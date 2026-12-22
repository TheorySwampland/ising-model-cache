# 从径向二点的谱判据到原磁场与剪切检验

设原磁矩子列的协方差为 $\gamma\delta_0+\int Y_m\,\rho(dm)$，$Y_m(x)=e^{-m|x|}/(4\pi|x|)$。若 $\rho$ 支撑于 $[m_-,m_+]$，$0<m_-\le m_+<\infty$，则原磁场的联合矩是该协方差的完整 Gaussian 配对。这包括有限多个严格正质量，也包括上述区间中的连续谱。它是已有重建与广义自由场判据在本子列的推论。无需对各质量分量的相互独立性作假设。

平行单元也得到了同一刚性定理，并给出了 OS 重构及单质量解析延拓的证明。这里进一步用固定磁窗的实空间旋度给出候选误差的显式正下界。[平行单元的谱刚性证明](https://github.com/TheorySwampland/ising-model-cache/blob/0493a4221af26dc1d43e3e91373d399f5172f41c/research/critical-3d-ising-stress-renormalization/work/spectral-rigidity.md)

**同一二点的两个可测条件。** 更一般地，设正则部分写成上述正 Yukawa 混合，仅假设协方差的局部有限性，等价于 $\int(1+m^2)^{-1}\rho(dm)<\infty$（在单位球积分 $Y_m$ 即可）。置 $F(r)=4\pi r C_{\rm reg}(r)=\int e^{-mr}\rho(dm)$。对这条实际子列，只要
$$
 \int_1^\infty C_{\rm reg}(r)\,dr<\infty,\qquad
 \sum_{k=0}^\infty\frac{(1+a)^k}{k!}(-1)^k F^{(k)}(1)<\infty
 \quad\text{对某个 }a>0,                                          \tag{1}
$$
便得相同的全磁场高斯性及下述候选判别。两项仅读取 $r>0$ 的欧氏二点。任意正质量隙、紧支上界给出 (1)，而 (1) 还允许连续谱逼近零及指数衰减的无界谱。这里第一条件用于建立高阶旋转，第二条件用于 Lorentz 二点的质量尾控制。

令 $E_1(u)=\int_u^\infty e^{-v}\,dv/v$，取 $E_1(0)=+\infty$。第一项等于 $(4\pi)^{-1}\int E_1(m)\rho(dm)$。由 $E_1(m)=\log(1/m)+O(1)$（$0<m\le1$）及 $E_1(m)\le e^{-m}/m$（$m\ge1$），第一条件恰等价于 $\rho(\{0\})=0$ 且 $\int_{(0,1)}\log(1/m)\rho(dm)<\infty$。在 $r=1$ 处可逐阶微分 Laplace 表示。由正项 Tonelli 求和，(1) 的级数恰等于 $\int e^{am}\rho(dm)$，该恒等式也在值为无穷时成立。特别地，(1) 给出有限总谱质量。

**重建的输入。** [原接触分解][split]将极限磁场分为独立白噪声和有普通随机场律的正则部分。正则部分的矩密度不携带碰撞对角质量，并由非接触协方差的 Wick 配对支配。[接触与旋转定理][rotation]的条件 $\int_1^\infty(\int Y_m(r)\rho(dm))\,dr<\infty$ 由 (1) 的第一项保证，故所有正则 Schwinger 分布完全欧氏不变。[接触矩分解][moments]中正规的反射内积等于全场在接触正规序多项式上的反射内积，故正则层级本身具有多项式反射正性，包括半空间内时间坐标彼此相等的测试。根据[原仓重建条件核对][regular]，温和性、置换对称、平移不变及强化的反射正性分别给 Eckmann–Epstein 条件 S1–S4。S5 是上面已付的完整欧氏不变性。S6 需要固定 Schwartz 半范数 $|\cdot|_k$ 的乘积估计 $|S_n(\otimes f_j)|\le C^n n!\prod_j|f_j|_k$；正则层级的 Wick 配对界直接给出。具体地以 $p(f)=\sup_x(1+|x|)^N|f(x)|$（$N$ 足够大）包住测试，各两点绝对值积分不超过 $C p(f_i)p(f_j)$，偶阶配对数 $(n-1)!!\le n!$，奇阶为零。这也控制复测试。原[聚类证明][compact]由磁二点衰减得到高阶聚类；也可从完整磁矩聚类中逐阶减去独立白噪声的 Wick 配对，得到正则层级聚类。

[Eckmann–Epstein 定理 2 与推论 3][ee]从上述 S1–S6 重建带 Poincaré 协变的时序乘积。单场是温和的实标量算符值分布，取由单场多项式作用于真空生成的闭子空间。时间生成元非负配合 Lorentz 协变给正向谱锥。T5 的时间因子分解在空间样分离点可在两个相反排序的 Lorentz 坐标系使用，T4、T8 因而给局部交换。唯一真空可在欧氏 OS 空间直接核验。相隔大空间平移的两组半空间多项式由上述聚类给出矩阵元极限 $U(\mathbf b)\rightharpoonup |\Omega\rangle\langle\Omega|$，先在稠密多项式上，再由酉性推广；因此平移不变向量全为真空的倍数。这样满足 Wightman 理论的输入。对应 Wightman 二点的 Källén–Lehmann 测度正是 $\rho$，因为正 Euclidean 时间的 Schwinger 二点给各壳的 Laplace 表示，非接触二点无额外项。

**对整个场的判据。** [Baumann 定理 1（J. Math. Phys. 27, 828–831, 1986, DOI 10.1063/1.527188）][baumann]断言，在时空维数至少三的全 Wightman 理论中，若某 $a>0$ 使 $e^{a\sqrt{p^2}}\widehat W_2(p)$ 为温和分布，则场是广义自由场。$p^2=(p^0)^2-|\mathbf p|^2$，这里只在正向谱上按质量乘该权；[Fernández–Fröhlich–Sokal 命题 15.14][ffs]也给出该维数及条件。这个条件可在三维显式核验。令 $\omega_m(k)=\sqrt{m^2+|k|^2}$。正质量壳上的欧氏动量多项式权与 $(1+\omega_m)^{-N}$ 等价，且对 $N>1$，
$$
 \int_{\mathbb R^2}\frac{d^2k}{2\omega_m(k)}(1+\omega_m(k))^{-N}
   =\frac{\pi}{N-1}(1+m)^{1-N}.
$$
正测度温和当且仅当某一这样的多项式加权总质量有限。故 (1) 第二项直接给 Baumann 条件。反过来，若某 $a>0$ 的指数权温和，则它给出 $\int e^{am}(1+m)^{1-N}\rho(dm)<\infty$；将 $a$ 换为任意 $0<b<a$ 即得 $\int e^{bm}\rho(dm)<\infty$。两种存在性条件等价。紧支谱时也可直接用有界乘子 $e^{am_+}$ 支配。这一结论针对同一个完整场的全部 Wightman 函数，故它的所有四阶及以上截断 Schwinger 函数在严格有序 Euclidean 时间上为零。由全旋转与置换协变，任意互异点可在某个时间轴上严格排序；因而所有互异点均得到 Wick 配对。正则层级无对角质量，配对也是局部可积密度，故相等作为完整分布成立。加入独立白噪声后得到所述全磁矩结论。

## 同一组紧支磁窗与有符号失败

设 $\gamma=0$，$c=\rho([0,\infty))>0$，且 $\rho$ 不集中在一个质量。记 $K(r)=C_{\rm reg}(r)$，$A(r)=\int m^2Y_m(r)\rho(dm)$。在上面已经证明为 Gaussian 的实际切线上，[原候选的完整散度式 (1)][sus]取原标定 $\lambda=-\bar w_* I_Q$ 和同一慢对角 $b/R\downarrow0$。对 $U=K*f,V=K*g$，它的两磁窗读数为
$$
 L(h)=c^{-1}\int h\cdot J\,dx,\qquad J=(\Delta U)\nabla V+(\Delta V)\nabla U .
$$
在磁窗外有 $\Delta U=A*f,\ \Delta V=A*g$。对点源 $y,z$ 和外部点 $x$ 写 $r=|x-y|,t=|x-z|$，$n_r=(x-y)/r,n_t=(x-z)/t$。逐项求导得
$$
 \nabla\times J_{y,z}(x)
 =K'(r)K'(t)[D(r)-D(t)]\,n_r\times n_t,\qquad D(r)=A'(r)/K'(r).
$$
在每个固定 $r>0$ 上，$K'(r)<0$，$D(r)=\mathbb E_{\mu_r}m^2$，其中 $d\mu_r\propto(1+mr)e^{-mr}d\rho$。于是
$$
 D'(r)=-r\operatorname{Cov}_{\mu_r}\left(m^2,\frac{m^2}{1+mr}\right)<0 .
$$
两个被取协方差的函数都在 $m\ge0$ 上严格递增。写成两独立质量的差乘差取一半期望，便得严格号。该式只需在 $r>0$ 微分，且 $A=K''+2K'/r$，全部数值都由原二点确定。

取任意非负、单位积分的 $C_c^\infty$ 测试 $f,g,\psi$，分别支撑在以 $-e_1,-2e_2,0$ 为中心、半径 $1/20$ 的开球。令 $h_*=\nabla\times(\psi e_3)$。三个支撑两两分离，真正 Ward 接触 $W(h_*)=0$。对全部支撑三元组，$9/10\le r\le11/10$、$19/10\le t\le21/10$，且 $e_3\cdot(n_r\times n_t)>1/2$。后一界由 $((x-y)\times(x-z))_3\ge0.9\cdot1.9-0.1^2$ 和 $rt\le1.1\cdot2.1$ 得到。分部积分、对 $f(y)g(z)$ 平均及每个 Yukawa 核的 $-Y'_m$ 单调递减，给出实际格点慢对角极限的固定符号下界
$$
 L(h_*)\ \ge\ B_K:=
 \frac{|K'(11/10)K'(21/10)|}{2c}
 \left[D(11/10)-D(19/10)\right]>0 .                         \tag{2}
$$
因此同一组正磁窗、同一个无散度位移即可区分任意非单质量的上述谱和单质量。单质量时 $D$ 恒定，此三窗的响应恰为零。梯度型标量迹改进对 $h_*$ 同样给零。

还可让两项检验都真正平移第一磁窗。取 $\varphi\in C_c^\infty(B(-e_1,1/3))$，在 $B(-e_1,1/10)$ 等于一，设
$$
 h_0=\nabla\times\left[\tfrac12\varphi(x)\, e_1\times(x+e_1)\right],
 \qquad h_1=h_0+h_* .
$$
二者均无散度，在第一窗附近同为 $e_1$、第二窗附近同为零。$W(h_0)=W(h_1)=-\int f(y)g(z)\partial_1K(y-z)\,dy\,dz\ne0$，因为 $y_1-z_1<0$ 且 $K'<0$。两次实际读数相差 $L(h_*)\ge B_K$，故其中至少一个满足 $|L(h_j)-W(h_j)|\ge B_K/2$。所有测试可在看到实际谱前固定，右端精度依该谱而定。用 (1) 证明 Gaussian 的步骤不能省略；若已另知 Gaussian，则 (2) 仅需有限非零总谱质量、无接触和上述原候选慢对角。这里的检验没有取新的磁场子列或给预定幂次 $b=R^a$ 规定速率。

上述配对部分也给一般实际子列一个必要条件。仅设无原点接触、$0<c<\infty$ 且质量谱不集中于一点。以相同慢对角控制原格协方差、$\chi_b/\chi_R$、固定分裂比下的两磁槽累积量测试和短程误差，[原四点分解][four]把真实读数拆为两条跨槽二点配对及同一原场的带符号四点累积量 $N_R(h)$（此处取其直接加到读数上的符号）。固定分裂比可逐段从协方差计算配对并对角，故只对配对部分就有极限 $L(h_*)\ge B_K$。若原候选能在此三窗实现 Ward，则必有 $N_R(h_*)\to-L(h_*)\le-B_K$。对上述真正平移的两次检验，若同时匹配，其四点差 $N_R(h_1)-N_R(h_0)$ 也必须趋于同一严格负值。这一条件不宣称一般累积量已经收敛。在 (1) 的分支才由全场刚性及固定分裂比后慢对角直接消去真实连通贡献。

在已证为 Gaussian 的分支，若 $\gamma>0$ 且有非零正则谱，则原候选在该慢对角的全部散度为零。无散度测试还可直接用[中点反射估计](midpoint-reflection.md)去掉 Gaussian 前提。上面的 $h_0$ 及两外窗仍给非零相对平移 Ward；两磁窗互不相交，白噪声二点在这里贡献零。另一方面，[按质量分辨的原格构造][stress]在上述 Gaussian 子列满足一次应力插入的完整平移 Ward，覆盖重叠源与各固定磁阶。连续谱分支的结论限于一次插入。

若高阶完全欧氏不变性另有证明，(1) 第一项可以去掉。对于同时含零质量原子与另一质量的谱，该长程积分发散；仅凭已引的旋转定理不能消去完整欧氏不变这一前提。[单质量四点证明](single-mass.md)另行处理零质量及其白噪声叠加。没有断言原临界模型必有任何所列子列。

[moments]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-moment-decomposition.md
[split]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gibbs-contact-splitting.md
[rotation]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-rotation-extension.md
[regular]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/os-regularity-reduction.md
[compact]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/compactness-route.md
[ee]: https://fiteoweb.unige.ch/~eckmannj/ps_files/Eckmann-Epstein1979_Article_Time-orderedProductsAndSchwing.pdf
[baumann]: https://electronicsandbooks.com/edt/manual/Magazine/J/Journal%20of%20Mathematical%20Physics/PDF/V27/JMP1986V27N03.pdf#page=168
[ffs]: https://webspace.science.uu.nl/~ferna107/papers/root.pdf#page=408
[four]: https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/tangent-four-point.md
[sus]: https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/susceptibility-shear.md
[stress]: https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/spectral-contact.md
