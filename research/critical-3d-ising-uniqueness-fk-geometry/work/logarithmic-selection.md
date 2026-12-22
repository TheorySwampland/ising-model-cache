# 对数尺度上的 FK 方差与切线选择

固定 [单元设定](../input/foundation.md)。写 $R=1/a$，$G(x)=\langle\sigma_0\sigma_x\rangle$，$\chi_R=\sum_{|x|_\infty\le R}G(x)$。沿所有 dyadic 尺度取等权，在半径的对数上就是等距取样。以下结论也覆盖连续对数取样。

**原模型的无条件结论。** 给定 $0<\eta<1$。令 $R_j=2^j$，把光滑窗磁化的方差归一到一。令 $e_j(\varepsilon)$ 为直径至多 $\varepsilon R_j$ 的全部 FK 簇颜色贡献的方差。则
\[
 \lim_{\varepsilon\downarrow0}\liminf_{N\to\infty}
 \frac1N\#\{0\le j<N:e_j(\varepsilon)\le\eta\}\ \ge\ \frac23.
 \tag{1}
\]
因此在式 (1) 计数的尺度，直径大于 $\varepsilon R_j$ 的簇携带至少 $1-\eta$ 的方差。取样的全部尺度上，这些簇的平均方差在同一迭代极限中也至少为 $2/3$。这里的直径是原无限体积 FK 簇的全直径。方差对真实 FK 几何与簇颜色均已取期望。

还有场律结论。每个对数经验分布的极限都集中在无接触项的切线与归一化高斯白噪声上，后者的权重至多 $1/3$。在实现磁化率上增长指数的前缀子列上，白噪声权重至多 $1/4$。若上增长指数达到二，则在这样的前缀上，**场律经验分布趋于单个 Coulomb 高斯场的点质量**。当全序列增长指数等于二，这给出全实格距的对数密度一收敛。一般情形下，未识别余下切线之间的高阶几何。

## 经验分布与方差增长

记 $\mu_j=\mu_{2^{-j}}$，$T=\mathcal R_2$，$\Pi_N=N^{-1}\sum_{j=0}^{N-1}\delta_{\mu_j}$。这里的点是场的概率律。紧性与共同矩控制使这些律的紧闭包可由可数判别测试度量化。$T$ 在其上连续，$T\mu_j=\mu_{j+1}$。任一 $\Pi_{N_k}\Rightarrow\Pi$ 集中于切线集，且 $T_\#\Pi=\Pi$，后者由经验和的首尾相消得到。对 $\lambda>0$ 写
\[
 A_\mu(\lambda)=\lambda^{-3}\,\mathbb E_\mu X(\psi_\lambda)^2,
 \quad \psi_\lambda(x)=\psi(x/\lambda),
 \qquad \Phi(\mu)=\log_2 A_\mu(2).
\]
$A_\mu(1)=1$，已知的正下界与共同矩控制使 $\Phi$ 连续有界。精确归一化给出
\[
 \int\Phi\,d\Pi_N
 =\frac{\log_2[V(2^{-N})/(2^{3N}V(1))]}N
 =\frac{\log_2\chi_{2^N}}{N}+O(N^{-1}).
 \tag{2}
\]
最后一步用 $V(1/R)\asymp R^3\chi_R$，比较常数仅出现在端点。令 $L=\int\Phi\,d\Pi$，则对应前缀指数收敛到 $L$。全尺度下界 $\chi_R\gtrsim R^{4/3}$ 给出 $L\ge4/3$。令 $\rho=\limsup_{R\to\infty}\log\chi_R/\log R$。由临界 bubble 发散与 MMS 界，$3/2\le\rho\le2$。磁化率单调，其上指数可在 dyadic 端点实现。

## 接触项与 Coulomb 端点

若 $\mu$ 是切线，协方差位移测度为 $C=c\delta_0+C_0(z)\,dz$。设 $H(z)=\int\psi(x)\psi(x+z)\,dx$。$H$ 径向非增，如将 $\psi$ 写成同心球指示函数的层积分，再比较球的交叠体积即可。$H(0)=\|\psi\|_2^2>0$。于是
\[
 A_\mu(\lambda)=cH(0)+\int H(z/\lambda)C_0(z)\,dz,
 \qquad c(\mathcal R_\lambda\mu)=c/A_\mu(\lambda).
 \tag{3}
\]
$\lambda>1$ 时 $A_\mu(\lambda)\ge1$。只要 $C_0\ne0$，已有正 Yukawa 质量表示给出 $C_0(z)>0$ 对所有 $z\ne0$ 成立。$H(z/\lambda)>H(z)$ 在一段正体积环带上成立，由紧支性和 $H$ 在其支撑球内部为正即得。因此等号恰在纯接触协方差处取得。

另一方面将 Yukawa 表示写成 $C_0(z)=|z|^{-1}\int e^{-m|z|}\,d\nu(m)$，把固定傅里叶常数吸收进正测度 $\nu$。变量代换给出
\[
 A_\mu(\lambda)=cH(0)+\lambda^2\int
 \left(\int H(u)|u|^{-1}e^{-\lambda m|u|}\,du\right)d\nu(m)
 \le \lambda^2\quad(\lambda\ge1).
 \tag{4}
\]
对 $\lambda>1$，上端等号要求 $c=0$ 且 $\nu$ 集中在 $m=0$。由既有 Ising 端点识别，$\Phi=0$ 恰为归一化白噪声 $\mathsf W_\psi$，$\Phi=2$ 恰为归一化 Coulomb 高斯场 $\mathsf G_\psi$。两个端点的归一化均由 $\mathbb E X(\psi)^2=1$ 确定。这里未假设任一端点属于切线集。

函数 $u(\mu)=cH(0)$ 在切线集上是 $[0,1]$ 值的 Borel 函数。具体地，用光滑截断 $h(z/\varepsilon)\downarrow\mathbf1_{z=0}$，将二阶矩测度作用在 $\psi(x)\psi(y)h((x-y)/\varepsilon)$ 上给出连续函数，其递减极限是 $u$。此连续性也可由共同 Schwartz 矩半范数与有限张量和逼近该固定光滑核得到。式 (3) 给出 $u(T\mu)\le u(\mu)$，而 $\Pi$ 的不变性使两边积分相等。故几乎处处 $u=0$ 或 $\Phi=0$。后者正是 $\mathsf W_\psi$，该点的 $u=1$。从式 (2) 和 $0\le\Phi\le2$ 随即有
\[
 \Pi(u=0)=1-\Pi(\{\mathsf W_\psi\})\ge L/2.
 \tag{5}
\]
当 $L=2$，只有上端点能承载概率。因此在所有满足端点指数趋于二的前缀上，整个 $\Pi_N$ 收敛至 $\delta_{\mathsf G_\psi}$。这也适用于每个固定 Schwartz 混合矩在这些前缀上的密度一收敛。式 (5) 的等号若取得，则余下的概率必须都在 $\mathsf G_\psi$ 上。

同一论证还限制了其余典型协方差。归一化 dilation 把 $\nu$ 变为 $(\lambda^2/A_\mu(\lambda))(m\mapsto\lambda m)_\#\nu$。所以质量零处的原子与 $\nu$ 的总质量均随 $T$ 单调增加。总空间磁化率 $C(\mathbb R^3)$ 随 $T$ 变为 $C(\mathbb R^3)/A_\mu(2)$，单调减少。这些量是扩展非负 Borel 函数。前两者可用 $r C_0(r)$ 在 $r\uparrow\infty$ 和 $r\downarrow0$ 的极限识别，后者由紧支截断取得。在不变律下取其有界严格单调变换，例如 $\arctan$，三者都几乎处处不变。因此在两个高斯端点之外，$\Pi$ 几乎处处满足
\[
 c=0,\qquad \nu(\{0\})=0,\qquad
 \nu([0,\infty))=\infty,\qquad C(\mathbb R^3)=\infty.
 \tag{6}
\]
这使用正 Yukawa 表示和精确归一化，未对高阶矩的形状施加假设。

## 回到原 FK 方差

取光滑径向非增紧支函数 $0\le h\le1$，在容纳单位无穷范数球的球上等于一。定义
\[
 D_\varepsilon(\mu)=
 \langle S_{2,\mu},\psi(x)\psi(y)h((x-y)/\varepsilon)\rangle .
\]
它在上述紧闭包上连续，且 $0\le D_\varepsilon\le1$。在切线上随 $\varepsilon\downarrow0$ 递减到 $u$。对每个原 FK 簇令 $w_{C,j}=b(2^{-j})\sum_{x\in C}\psi(2^{-j}x)$。由簇颜色正交与 $\psi\ge0$，
\[
 e_j(\varepsilon)=\mathbb E\sum_{\mathrm{diam}_\infty C\le\varepsilon R_j}w_{C,j}^2
 \le D_\varepsilon(\mu_j),
 \qquad \mathbb E\sum_C w_{C,j}^2=1.
 \tag{7}
\]
左边的每一对标记点相距至多 $\varepsilon R_j$，所以它在右边以原权重出现。右边还可能包含长簇内的近点对。

令 $g_\eta(s)=\min(1,s/\eta)$。则 $\mathbf1_{e_j(\varepsilon)>\eta}\le g_\eta(D_\varepsilon(\mu_j))$。对任意 $\varepsilon_i\downarrow0$ 和 $N_i\to\infty$，取经验分布收敛的子列。固定 $\varepsilon_0>0$，尾部经验均值由 $g_\eta(D_{\varepsilon_0})$ 的经验均值控制。先取 $i\to\infty$ 再取 $\varepsilon_0\downarrow0$，上界为 $\int g_\eta(u)\,d\Pi=\Pi(\{\mathsf W_\psi\})$。由式 (5) 得 (1)。将 $g_\eta$ 替换为恒等函数，即获平均方差结论。若限定在指数趋于 $L$ 的前缀，式 (1) 的 $2/3$ 提升到 $L/2$，特别是 $L=\rho$ 时至少 $3/4$。

连续取样对应
\[
 \overline\Pi_N=\frac{1}{N}\int_0^N\delta_{\mu_{2^{-t}}}\,dt
 =\int_0^1 (\mathcal R_{2^s})_\#\Pi_N\,ds .
\]
对紧致尺度比区间，归一化流连续。故经验极限为相应的相位平均。任意有限相位保持无接触性质并固定两个高斯端点，式 (5)、(6)、(7) 的对数密度结论对连续取样相同。取非整数前缀长度仅改变 $O(1/N)$ 的比例。

## 可在格点直接选取的尺度

式 (1) 另有可计算的带速率版本。给定 $0<q<4/3$，置 $s_j=\log_2\chi_{2^j}$，保留 $s_j-qj$ 超过所有先前取值的记录时刻。每个记录时刻满足
\[
 \frac{\chi_{2^{j-k}}}{\chi_{2^j}}\le 2^{-qk}
 \qquad(0\le k\le j).
 \tag{8}
\]
由锐块质量比较 $\limsup_{R\to\infty}\chi_{2R}/\chi_R\le4$，每次抬高纪录的量在任意足够长的尾部上至多 $2-q+o(1)$。至第 $N$ 步，纪录共抬高至少 $(4/3-q)N-O(1)$。故记录时刻的下密度至少 $(4/3-q)/(2-q)$。在端点指数趋于 $L>q$ 的前缀，此下界为 $(L-q)/(2-q)$。

任取 $R_j^{-1}\le\varepsilon\le1$，在相邻两次幂之间向上取整，再用磁化率单调，由 (8) 得 $\chi_{\varepsilon R_j}/\chi_{R_j}\le2^q\varepsilon^q$。对每个固定实 Schwartz 源 $f$，用格点 Cauchy–Schwarz 估计位移为 $z$ 的 $\sum_x |f(x/R_j)f((x+z)/R_j)|$，得到
\[
 \mathbb E\sum_{\mathrm{diam}_\infty C\le\varepsilon R_j}
 \left(b(1/R_j)\sum_{x\in C}f(x/R_j)\right)^2
 \le C_f\frac{\chi_{\varepsilon R_j}}{\chi_{R_j}}
 \le 2^q C_f\varepsilon^q .
 \tag{9}
\]
因此同一批记录尺度控制所有固定有限源族，同时给出短簇场的平方 $L^2$ 删除率。取 $q\downarrow0$ 时记录下密度的下界趋于 $2/3$。固定 $q>0$ 时的幂次和显式选取是相对式 (1) 的附加信息。

## 一条切线上两端相同的对数指数

还有一个关于固定切线本身的结论。存在一个原临界模型的无接触场切线，其正的二点核 $C_0$ 满足
\[
 \lim_{r\downarrow0}\frac{\log C_0(re_1)}{\log r}
 =\lim_{r\to\infty}\frac{\log C_0(re_1)}{\log r}
 =d-3,\qquad \rho\le d\le2 .
 \tag{10}
\]
因此这个场的短距与长距二点核具有同一个对数衰减指数 $3-d\in[1,3/2]$。结论允许乘性振荡，对原格点两点函数的固定指数仍未作出选择。

证明用双向点态遍历定理。$T$ 在切线集上可逆且保 $\Pi$，故 $\Pi$ 几乎处处，沿向前和向后的轨道平均 $\Phi$ 均收敛至同一个 $d(\mu)=\mathbb E_\Pi[\Phi\mid\mathcal I_T](\mu)$，且 $\int d(\mu)\,d\Pi=L$。$A$ 的乘法 cocycle 把两个平均分别写为 $\log_2 A_\mu(2^n)/n$ 与 $\log_2 A_\mu(2^{-n})/(-n)$。由式 (3)，$A_\mu(r)$ 对 $r$ 单调，故可在相邻两次幂间夹逼并换成所有实 $r$。于是同一个 $d(\mu)$ 给出 $r\downarrow0$ 与 $r\to\infty$ 时 $\log A_\mu(r)/\log r$ 的极限。由端点识别及 $\Phi\in[0,2]$，$d(\mu)=0$ 的不变事件上几乎处处是白噪声，$d(\mu)=2$ 的不变事件上几乎处处是 Coulomb 场。这只用到在该事件上取条件期望的积分。

设 $d(\mu)>0$，并略去上述零测例外。切线无接触，$C_0$ 正且随半径非增。写 $M(r)=\int_{|z|\le r}C_0(z)\,dz$。$H$ 有紧支撑，且在原点邻域有正下界，故对正常数 $h_1,h_2,b_1,b_2$ 有 $h_1M(b_1r)\le A_\mu(r)\le h_2M(b_2r)$。在两端分别用常数倍半径夹逼，得 $M(r)=r^{d(\mu)+o(1)}$。对 $s>r>0$，径向单调性给出
\[
 \frac{M(s)-M(r)}{|B_s|}\le C_0(re_1)\le\frac{M(r)}{|B_r|}.
\]
在无穷端取 $s=r^{1+\delta}$，在零端取 $s=r^{1-\delta}$，其中 $0<\delta<1$。两端均有 $M(r)/M(s)\to0$，因为 $d(\mu)>0$。代入后令 $\delta\downarrow0$ 即得两端指数 $d(\mu)-3$。最后在实现 $L=\rho$ 的经验分布里，$\int d(\mu)\,d\Pi=\rho$ 保证存在满足以上结论且 $d(\mu)\ge\rho$ 的切线，证明 (10)。

对同一切线，(10) 还同时决定全部偶阶分离点矩的对数指数。任意 $m\ge1$、任意 $K\Subset\operatorname{Conf}_{2m}(\mathbb R^3)$，在 $r\downarrow0$ 和 $r\to\infty$ 两端均有
\[
 \sup_{y\in K}\left|
 \frac{\log s_{2m}(r y_1,\dots,r y_{2m})}{\log r}
 -m(d-3)\right|\longrightarrow0.
 \tag{11}
\]
事实上，格点 GKS 下界把任意固定配对的二点函数乘积压在 $2m$ 点函数之下，Wick 配对和给出上界。沿构造这条场切线的同一格距子列，已有[分离点局部一致收敛](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md)将两界传给点值。若 $a\le|y_i-y_l|\le b$ 对 $K$ 中所有不同标记成立，则
\[
 C_0(br e_1)^m\le s_{2m}(r y_1,\dots,r y_{2m})
 \le(2m-1)!!\, C_0(ar e_1)^m .
\]
代入 (10) 得 (11)。在格点 FK 表示中，完整关联等于每个簇容纳偶数个标记点的概率；式 (11) 描述其按场插入归一化、先取该连续极限后的密度。配对项的相消仍可能改变连通函数的指数。

## 来源与剩余问题

* [精确光滑窗尺度流与方差比较](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/normalization-flow.md)。
* [正 Yukawa 表示与锐块加倍率上界](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/radial-mass-representation.md)。
* [白噪声识别与全尺度无接触的严格加倍条件](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-white-noise-criterion.md)、[Coulomb 识别、标量比饱和与极小不变族](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md)。
* [$\rho\ge3/2$ 与选定的无接触切线](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md)、[原 FK 短簇方差与有限簇近似](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/block-mechanism.md)。

旧结果给出单条切线的端点识别、极小不变族的拓扑结论与短簇删除的磁化率界。本文在原格距轨道上求取不变概率，控制接触项所占的尺度比例，并把这个比例传回原 FK 簇的方差。仍须比较这些尺度上宏观簇质量的联合分布，并控制两次选定尺度之间的漂移。式 (1) 容许无限多例外尺度，式 (6) 容许不同的无接触场律。
