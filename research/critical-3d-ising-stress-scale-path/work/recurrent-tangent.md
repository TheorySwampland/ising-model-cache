# 从原格选取双向回归的磁切线与通量

在原临界自由 Ising 态的磁化率归一化下，存在一条**确定的实际磁切线** $\mu_*$ 及 $3/2\le p\le2$，其盒协方差 $M_*(r)$ 在 $r\to0,\infty$ 都为 $r^{p+o(1)}$。两个方向各有一串回归尺度 $r_j$，使场经纯幂归一 $r_j^{-(3+p)/2}\Phi(f(\cdot/r_j))$ 回归同一条 $\mu_*$、同时 $M_*(r_j)/r_j^p\to1$。固定相对分裂的原通量和真正平移接触之差也按明确纯幂回归。

对原应力问题，若任一实际切线为 Gaussian，[按质量分辨的同层原格构造][stress]已给出该子列上一切固定磁阶的一次平移 Ward。若无此分支，则以下每个结论都约束**实际**切线。所有实际切线在每个正尺度有定量非零的分离四点累积量。存在统一的 $A>1$，使它们的质量谱在每段 $[m,Am]$ 内，都有与该尺度磁化率可比的真实权重。最大增长切线 $\mu_*$ 的谱在质量零端和无穷端有同一对数增长指数 $2-p$。在这一分支，未经补偿的原分裂通量要在两个固定磁窗上满足接触，全部主量必须由真实的连通四点提供。

## 选取实际尺度与回归振幅

用[原格紧尺度流][flow]的 $\mathcal K$、$Q=[-1,1]^3$、$M_\mu(r)=K_\mu(rQ)$、$M_\mu(1)=1$ 及归一化伸缩 $\mathcal D_r$。写 $T=\mathcal D_2$，$b(\mu)=\log M_\mu(2)$，则 $\log M_\mu(2^n)=\sum_{j=0}^{n-1}b(T^j\mu)$。定义
$$
 A_n=\max_{\mu\in\mathcal K}\log M_\mu(2^n)
     =\limsup_{R\to\infty}\log\frac{\chi_{2^nR}}{\chi_R},\qquad
 p=\lim_{n\to\infty}\frac{A_n}{n\log2}.
$$
等号由每个固定 $n$ 的原格盒质量收敛和紧性给出。$A_n$ 次可加，故极限为下确界。由正 Yukawa 表示 $M_\mu(2)\le4$，给 $p\le2$。若 $p<3/2$，某一固定步长 $2^n$ 上，所有足够大 $R$ 有 $\chi_{2^nR}/\chi_R\le2^{n\beta}$、$\beta<3/2$。迭代和单调性给 $\chi_R\le CR^\beta$。设 $q(R)=G(Re_1)$，用 MMS 的 $q(|x|_1)\le G(x)\le q(|x|_\infty)$，原格小立方体中求和即有 $q(R)\le C\chi_R/R^3$。如此按环相加会给 $\sum_xG(x)^2<\infty$，与[三维临界泡图发散定理 1.8][bubble]矛盾。所以 $p\ge3/2$。

取最大化 $A_n$ 的 $\mu_n$，其 $n$ 个轨道点的平均占据测度有 $T$-不变极限 $\pi$，且 $\int b\,d\pi=p\log2$。任一不变概率的平均都不超过此值（对其积分 $n$ 步和再除以 $n$），故可取实现最大值的遍历分量。选其一个双向典型点 $\mu_*$。Birkhoff 定理对 $T$ 及 $T^{-1}$ 给 $\log M_*(2^n)/(n\log2)\to p$ 于 $n\to\pm\infty$。盒质量单调性填满 dyadic 间隔，得两端的 $r^{p+o(1)}$。

再用 [Atkinson 的实值零均值余循环回归定理][atk]于 $g=b-p\log2$。对非原子遍历分量，偏积 $(x,u)\mapsto(Tx,u+g(x))$ 保守。对基空间的可数细球与纵向有理短区间作同时回归（偏积保守使每个这样的柱内几乎处处反复回来），得到同一典型 $\mu_*$ 以及 $n_j\to+\infty$，使
$$
 T^{n_j}\mu_*\longrightarrow\mu_*,
 \qquad\sum_{k=0}^{n_j-1}g(T^k\mu_*)\longrightarrow0 .
$$
在逆变换上同理得到 $n_j\to-\infty$。原子遍历分量为有限周期轨道，完整周期的中心化和恰为零。令 $r_j=2^{n_j}$，上述第二式正是 $M_*(r_j)/r_j^p\to1$。第一个式子给归一化场律、全部固定阶磁矩的同切线回归。遍历概率只用于选取一条实际切线。若 $p=2$，$b\le\log4$ 的等号在最大分量上几乎处处成立，[单比饱和定理][flow]直接给实际 Coulomb Gaussian 切线。

这些多重尺度可在同一批原格样本尺度实现。先固定第 $j$ 档的两个回归比 $r_j^\pm$，从定义 $\mu_*$ 的原格收敛序列选足够大的 $R_j$，保证 $\lfloor r_j^-R_j\rfloor\to\infty$，并同时逼近这三个截止的磁矩、两个盒比和所选有限个固定分裂检验。用增长的测试有限网慢对角便得 $R_j,\lfloor r_j^-R_j\rfloor,\lfloor r_j^+R_j\rfloor$ 三处均趋于同一实际场律。单一连续幂律、任意尺度比的精确不变性以及预定的原格振幅均未由此推出。

## 没有 Gaussian 分支时每条切线的谱填充

用 $K_\mu=c_0\delta_0+\int Y_m\rho_\mu(dm)$、$S_\mu(r)=4\pi rK_{\mu,\rm reg}(r)$。精确伸缩为
$$
 \rho_{\mathcal D_r\mu}=\frac{r^2}{M_\mu(r)}(m\mapsto rm)_*\rho_\mu .
$$
若 $c_0>0$，放小 $r$ 将协方差归一成纯接触，[白噪声判据][white]给实际白噪声切线。故没有任何 Gaussian 切线时所有 $c_0=0$。同样，若某个质量谱全支撑于 $\{0\}$，单质量判定直接给 Gaussian；各实际切线必在 $(0,\infty)$ 有正质量。

单位尺度上 $\int(1+m^2)^{-1}\rho_\mu(dm)$ 一致有界（在单位球对 $Y_m$ 积分并使用归一化）。正距离 $S_\mu(t)$ 随切线连续，可用薄球壳平滑读数和此加权谱界证明。$e^{-m}\rho_\mu(dm)$ 经 $v=e^{-m}$ 映到 $[0,1]$ 的有限测度，其所有多项式矩为 $S_\mu(k+1)$，故随切线弱连续。在任一给定切线上找支撑于 $(0,\infty)$ 的一个非负光滑谱窗，使其积分严格正；在附近切线保持半数下界。$\mathcal K$ 紧，取有限覆盖的并集，可取同一组 $0<a<b<\infty,\ c>0$ 使 $\rho_\mu([a,b])\ge c$ 对全实际族成立。对全部 $\mathcal D_r\mu$ 使用，得到固定 $A=b/a>1$ 与常数 $c_1,C_1>0$，对**所有** $m>0$ 同时有
$$
 c_1m^2 M_\mu(1/m)\le\rho_\mu([m,Am])\le C_1m^2M_\mu(1/m),
 \qquad \rho_\mu([0,m])\asymp m^2 M_\mu(1/m).                         \tag{1}
$$
下界取 $r=a/m$，固定倍数的盒比在实际紧族一致可比。上界由 $\rho([0,Am])\le e^A S(1/m)$、$S(t)\le C M(t)/t^2$（用 $Q$ 内的球积分单调径向核）给出。累积量的下界用上一环 $[m/A,m]$。因 $e^{-tm}$ 在归一化环的固定区间有正下界，(1) 同时给
$$
 S_\mu(t)\asymp M_\mu(t)/t^2,\qquad
 K_\mu(t)\asymp M_\mu(t)/t^3.
$$
每个等比例缩放的预定环 $[A^{2k}m,A^{2k+1}m]$ 都可用 (1)，它们相互分离。对于上节 $\mu_*$，若没有 Gaussian 分支，则 $p<2$，其 $\rho_*([m,Am])$ 与 $\rho_*([0,m])$ 在 $m\downarrow0$ 和 $m\uparrow\infty$ 都具有指数 $2-p$，即对数除以 $\log m$ 的极限为 $2-p$。这还给 $K_*(r)=r^{p-3+o(1)}$ 在两端成立。

## 用固定磁窗识别实际分支

令 $f_1,\ldots,f_4$ 是**事先任意给定**的非零非负紧支光滑窗，可完全分离。$-\kappa_4$ 非负，碰撞面无质量，并在连通的互异构形空间有[实解析密度][analytic]。因此若它在 $f_1\otimes\cdots\otimes f_4$ 上取零，则密度在一个开集上为零，进而在全互异构形为零。Ising 高阶 Wick 缺口界遂给完整 Gaussian 律。反之，在没有任何 Gaussian 切线时，紧性给出
$$
 \inf_{\mu\in\mathcal K}
  -\kappa_{4,\mu}\big(\Phi(f_1),\ldots,\Phi(f_4)\big)>0.               \tag{2}
$$
于是**同一组固定分离窗**在原格尺度上的归一化缺口若有趋零子列，就有给出完整一次应力的实际 Gaussian 分支；若无 Gaussian 分支，(2) 还给所有原格充分大尺度上的正下界。将 (2) 用于 $\mathcal D_r\mu$，对所有 $r>0$ 有
$$
 -\kappa_{4,\mu}\big(\Phi(f_1(\cdot/r)),\ldots,\Phi(f_4(\cdot/r))\big)
       \asymp_{(f_i)}[r^3M_\mu(r)]^2 .
$$
上界由原磁矩统一包络。对 $\mu_*$，两端的连通四磁量因此具有同一对数标度指数 $6+2p$；按测试体积还原的磁标度维数为 $(3-p)/2\in(1/2,3/4]$，不要求存在与尺度无关的四点形状函数。

## 原分裂通量的有限分辨率与回归

先给一个适用于**每条正则传播非零的实际切线**的分辨率估计，不要求 Gaussian 分支不存在。固定分裂比 $0<s\le1$，取两非负单位积分光滑磁窗，支撑半径 $d/20$、中心为 $0,de_1$。用一个紧支无散度 $h_d$ 只平移第一窗，在其邻域等于 $e_1$，第二窗附近恒为零；例如对 $\tfrac12\varphi(x/d)(e_1\times x)$ 取旋度，其中 $\varphi$ 在原点一个小球为一、支撑于半径 $1/3$ 的球。其 $k$ 阶导数是 $O(d^{-k})$。真实接触为 $W=-\iint f(y)g(z)\partial_1K_{\rm reg}(y-z)\,dy\,dz$，固定符号。任一正则谱均在某个有界质量段有正权，故 $-K'_{\rm reg}(u)\ge c_\mu/u^2$，$0<u\le2$。于是 $|W|\ge c_\mu d^{-2}$。

[原分裂通量的完整固定比散度][native]在两磁腿时可用完整中心化两槽响应乘 $s^2\Delta_z[h_d(z)\partial j_s(z'-z)]/M_\mu(s)$ 测试。GKS 与 Lebowitz 在完整测度上将这项响应夹在零与两个交叉二点配对之和之间。固定 $s$ 后，对 $z'$ 的紧支核积分只付一个有界协方差盒质量。$z$ 在第一磁窗附近的 $O(d)$ 球内。若 $z$ 腿来自正则二点，积分至多 $M_{\mu,\rm reg}(Cd)$ 乘核导数代价 $O_s(d^{-2})$。若 $z$ 腿来自 $c_0\delta$，带 $\nabla h_d$、$\Delta h_d$ 的项在两窗上皆为零，只付 $O_s(c_0)$。从而
$$
 \frac{|D_s^\mu(h_d;f,g)|}{|W_\mu(h_d;f,g)|}
 \le C_{s,\mu}\big[M_{\mu,\rm reg}(Cd)+c_0d^2\big]\longrightarrow0
 \quad(d\downarrow0).                                                    \tag{3}
$$
若没有实际 Gaussian 分支，则 $c_0=0$、(1) 给 $-K'_\mu(d)\ge K_\mu(d)/d\ge cM_\mu(d)/d^4$，固定倍数内的比较常数统一。在单位分裂比取 $d\ll1$，(3) 的比值至多 $C d^2$，常数对所有实际切线统一。按归一化伸缩改写即说明在分裂半径 $s$ 和磁窗中心间距 $d\ll s$ 时，比值至多 $C(d/s)^2$。这里两个磁窗的半径始终为其间距的 $1/20$，位移测试也同步缩放。

对于相反的尺度次序，取两个间距一的固定正磁窗（半径 $1/20$）及同样只平移一窗的位移 $h$。在没有任何 Gaussian 分支时，[无 Coulomb 给严格上倍增][flow]，故存在 $\beta<2$ 使 $M_\mu(s)\ge C^{-1}s^\beta$ 对全部实际切线与 $0<s<1$ 成立。跨槽二点通量前因子为 $s^2/M_\mu(s)$，其余是固定测试的二点卷积及空间导数，有统一界。因此
$$
 |W_\mu(h;f,g)|\ge c>0,\qquad |D_s^{\rm pair}(h;f,g)|\le C s^{2-\beta}.
$$
若候选在 $s_j\downarrow0$ 的慢对角真正满足平移 Ward，它的有符号四点项必须趋于这个完整非零接触。仅有 (2) 的标量正下界还不决定相应角投影。

最后写出应力路线的回归量。[原格按分裂磁化率定标的精确 zoom 恒等式][sus]（或在固定比双槽公式中直接换元）给每个固定磁阶 $n$
$$
 D^\mu_{rs}(h(\cdot/r);(f_i(\cdot/r)))=
 r^{-1}\,[r^3M_\mu(r)]^{n/2}D^{\mathcal D_r\mu}_s(h;(f_i)).
$$
对 $W$ 有同一变换律。取上文的 UV 回归比 $r_j\to0$。固定 $s$ 双槽响应随磁矩和盒质量连续（光滑紧支双槽核，原矩包络给一致逼近）。所以 $D_{r_js}^{\mu_*}-W_{\mu_*}$ 在这些同步缩小的磁窗和位移上，乘纯幂 $r_j^{1-n(3+p)/2}$ 后趋于原尺度 $D_s^{\mu_*}-W_{\mu_*}$。这同时回传真实连通响应和接触。式 (3) 从而可在同一实际切线的任意小物理磁尺度上重现。这个复现同时缩小磁窗与分裂半径；最终 Ward 对固定外窗要求的是另一种尺度次序，(3) 没有排除那个极限。

[flow]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md
[white]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-white-noise-criterion.md
[bubble]: https://arxiv.org/html/2404.05700v2#S1.Thmtheorem8
[atk]: https://doi.org/10.1112/jlms/s2-13.3.486
[analytic]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md
[stress]: https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc/research/critical-3d-ising-stress-renormalization/work/spectral-contact.md
[native]: https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc/research/critical-3d-ising-stress-renormalization/work/tangent-four-point.md
[sus]: https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc/research/critical-3d-ising-stress-renormalization/work/susceptibility-shear.md
