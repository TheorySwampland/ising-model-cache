# 研究状态

日期：2026-10-27（Asia/Shanghai）。研究单元：`critical-3d-ising-conformal-limit-phase-2-session-1`。

**原题仍开放。** 本单元已完成三个自然研究批次。最新一批把非负包络下的协方差比较提升为完整 signed Loewner 序，给出保留真实残项的全观察强度 transfer 预算，并将原 Poisson 源的尺度漂移和 quadrupole 响应写成两个明确的正缺陷测度问题。另有实际 tetrahedral quartet 的全偶数阶 signed Hessian 推论。宏观非高斯下界、指定纯幂归一化、全序列极限和完整 Möbius 协变仍未证明。

## 起点

已完整读取本单元 `ENTRY.md`、`input/problem.md`、`input/README.md` 和根目录 `AGENTS.md`。开始时远端 `main` 为 `5b2252df6a749e69eb1236098d55866b6faebc68`。按照输入说明，Phase 1 原文只读固定在 `ACACIA0047/ising-model@ad44e35149b82033b1705c47aabe30227b469c73`。缓存 `INDEX.md` 与 `FRONTIER.md` 用于导航，采用的数学输入返回具体原稿定位；导航的检查标签没有作为额外证明。

完整目标仍是 `input/problem.md` 的联合命题：指定临界自由 Gibbs 态、某个固定 \(\Delta_\sigma\in(1/2,1)\) 和常数 \(c>0\)、全部实格距的 \(\mathcal S'\) 分布收敛、全部 Schwartz 混合矩、非高斯性、完整标量 OS 性质、分离点光滑关联及包含 SCT 的 Möbius 协变。当前结果没有改变模型或这些量词。

团队分别推进条件边界比较、signed 源 Hessian 和共形/尺度机制，并继续追踪新比较定理的有限强度应用。依照入口的探索优先要求，没有再组织独立复核轮次。新稿保留完整推导和适用范围，状态为作者层面证明，尚待另行复核；未声称文献优先权。前两批已发布为 `fa18be4b6ee7096073d967495a6c09f69abc4eb5` 和 `040c1bb4da2e5085d836131ab23f3c59710d6625`。本次继续时完整重读入口，远端起点为后一提交；发布前发现 session-2 新增提交 `b3219edd59dd20d99f217498b63801de0d3044fd`，其改动全部保留。本单元全部写入仍限于 session-1。

## 已完成的有限模型结果

### 外场包络与两端条件方差

完整证明：[non-gaussian-01.md](../work/non-gaussian-01.md)。

对任意有限零场背景的 pairwise Ising 铁磁图，任意实外场 \(g\) 和非负包络 \(H\geq|g|\)，证明

\[
\operatorname{Cov}_H(\sigma_i,\sigma_j)
\leq\operatorname{Cov}_g(\sigma_i,\sigma_j).
\]

更基本的结果是两个独立副本的不同号集合 \(D_H\) 被 \(D_g\) 随机支配。证明保留精确权重

\[
\pi_h(D)\propto Z_D(2J,0)Z_{D^c}(2J,2h),
\]

在非负包络一侧建立 FKG，再用两个自由辅助自旋把似然比写成 \((1-r_{D^c})/(1+r_{D^c})\)，由 GKS 删域单调性证明其递增。

对于 Phase 1 的两端附着分支和非负线性源，得到

\[
\operatorname{Var}(X_B\mid++)\leq\operatorname{Var}(X_B\mid+-),
\qquad -2\eta_a\eta_b\leq\nu_1\leq0.
\]

由此关闭缓存条目 `u336-o-two-terminal-variance-sign-gap` 的明确有限图问题，并将同一实际 retained-source 的界改进为

\[
0\leq\Lambda_{ab}\leq2v_av_b
\]

（原上界为 \(4v_av_b\)）。对应 allocation character 系数由 \(2\alpha\) 降为 \(\alpha\)，零强度 source-Hessian 平方范数系数由 \(4\alpha^2\) 降为 \(\alpha^2\)。原源、原方差分母和生成的能量插入均保留。

### 全部偶数阶副本差矩

完整推论：[replica-boundary-moment.md](../work/replica-boundary-moment.md)。

对每个允许重复的偶数 occurrence list，证明

\[
0\leq E_H\prod_{r=1}^{2k}(\sigma_{i_r}-\tau_{i_r})
\leq E_g\prod_{r=1}^{2k}(\sigma_{i_r}-\tau_{i_r}).
\]

这给任意非负线性源 \(w\) 的对称化磁压比较

\[
P(H+tw)+P(H-tw)-2P(H)
\leq P(g+tw)+P(g-tw)-2P(g),\qquad t\in\mathbb R.
\]

稿件还给出指定临界自由态中有限 pin 的实际条件律极限，以及固定绝对可和源的所有矩和固定指数矩传递。该结果不提供 signed 源的 Loewner 比较，也不提供宏观第四缺陷的正下界。

### 三站点虚场与全阶 signed cumulant

完整证明：[normalization-01.md](../work/normalization-01.md)。

令 \(u_i=\tan\theta_i\geq0\)、\(0\leq\theta_i<\pi/2\)，且

\[
A=\sum_{i<j}G_{ij}u_iu_j<1.
\]

对任意遍及全图的实有符号线性源 \(Z\)，证明代数虚倾斜协方差

\[
\operatorname{Cov}_{i\theta}(Z,Z)\geq E Z^2.
\]

虚倾斜期望由非零特征函数分母定义，不当作正概率测度。关键已有输入为固定标记对的第四阶正半定形式 \(-\kappa_4(Z,Z,\sigma_i,\sigma_j)\geq0\)，来自 DSS 逐项比较沿任意实场方向的二阶导数；没有把 DSS 升级为任意实场的矩阵序。

对等权源 \(H=\sigma_1+\sigma_2+\sigma_3\)，给出一个三个正半定二次型组成的精确有理生成函数，继而对全部 \(n\geq2\) 证明

\[
(-1)^{n-1}\kappa_{2n}(Z,Z,H,\ldots,H)
\geq\frac{r_n}{2}\big[-\kappa_4(Z,Z,H,H)\big]\geq0,
\]

其中 \(r_n\) 是单个对称自旋的交替偶累积量（\(2,16,272,\ldots\)）。比较常数在独立自旋例子中达到等号。有限自由穷竭将结论传入原临界自由态；基源支持仍为三个站点，不能直接替代宏观源。

## 有限强度延伸的实际反例

完整证明与可复现的有理证书：[retained-response-01.md](../work/retained-response-01.md)。

在完成上述系数一比较后，继续尝试其有限 Gaussian 观察强度推广。结果是：普遍命题

\[
\operatorname{Var}(m_Y)\leq\alpha^2\operatorname{Var}(m_{*,Y})
\]

在真实五自旋铁磁树上失败。取边 transmission

\[
t_{01}=\tfrac12,\quad t_{03}=\tfrac9{10},\quad
t_{0z}=\tfrac{249}{250},\quad t_{z2}=\tfrac{125}{249},
\]

原正源 \(X=\sigma_z+\sigma_1\)，消去 \(z\)，只观察保留叶子的 overlap
\(Y_i=\sqrt{48}\,\sigma_i\tau_i+N_i\)，\(i=1,2,3\)。若 \(X_*=E(X\mid\sigma_R)\)、\(C=EX^2\)、\(C_*=EX_*^2\)、\(\alpha=C_*/C\)，则精确证明

\[
\operatorname{Var}(m_Y)-\alpha^2\operatorname{Var}(m_{*,Y})
>\frac{40115}{42018013184}>0.
\]

共同输出密度完整保留；有限强度结论由精确完整观察差和 Gaussian 解码误差上界得到。关键是两个实际能量预测通道的 Gram 交叉项可以为负。这个反例直接排除一般两端条件下的系数一 all-strength transfer，不影响已证明的 \(\nu_1\leq0\)、系数序及零强度 Hessian 结论；也没有否定指定的均匀临界三维模型。

## 原格点尺度恒等式

完整推导：[symmetry-01.md](../work/symmetry-01.md)。

对任意事先选定的 \(1/2<\Delta<1\)、\(c>0\)，设 \(s=3-\Delta\)、\(\lambda=\Delta(3-\Delta)\)，在原自旋 law 中构造

\[
X_a(z,r)=ca^s\sum_{x\in\mathbb Z^3}
\left(\frac{2r}{r^2+|ax-z|^2}\right)^s\sigma_x.
\]

在双曲四空间上有精确随机变量恒等式 \(\Delta_HX_a=-\lambda X_a\)。令 \(\ell=\log(1/a)\)、\(F(\ell,t)=Ee^{tX_a(0,1)}\)，得到原 law、未作中心平均的尺度平衡

\[
t^2E\bigl[|\nabla_HX_a|^2e^{tX_a}\bigr]
=(\partial_\ell^2-3\partial_\ell)F
+\lambda t\partial_tF+R_a(t),
\qquad |R_a(t)|\leq C_Te^{-\gamma/a}.
\]

余项界只用自旋有界、格点平移不变性、固定复中心解析带及 \(\Delta<1\)。没有使用未知的点态临界幂律。

此外，原有球面源尾部构造的全局点态协方差包络，可替换为一个正紧支 bump 在所有充分小实格距上的一致方差界。精确重标度与 Ising pairing bound 支付 \(R^{-3+\Delta}\) 的 \(L^2\) 尾、全部固定矩和全部固定参数导数。这个一致方差界仍是前提；完整题面的矩收敛若成立，自会满足它。

在额外给定完整纯幂极限（或稿中精确限定的完整单源 MGF 收敛）后，平衡式产生 Stein 恒等式和正源倾斜能量损失。设 \(V=EX^2\)、\(K=3V^2-EX^4\)，则

\[
\frac{\lambda Kt^2}{6(1+Vt^2/2)}
\leq\lambda V-E_t|\nabla_HX|^2
\leq\frac{\lambda Kt^2}{6}.
\]

这是带明确前提的极限推论，没有独立证明 \(K>0\)。各向异性尚未由能量迹决定；在空间旋转不变的极限下，其余径向—空间差精确化为同一正背景中的球面 quadrupole 磁化

\[
\mathcal A(t)=-\frac{s(s+1)}t E_t\Psi\left(\frac{4u_4^2-1}{3}\right).
\]

该量为一个有限的共形必要检验。即使证明其消失，仍不能省略完整高阶球面 Ward 层次。

## 第三批：signed 比较与实际响应预算

### 完整外场包络矩阵序

完整推导：[normalization-02.md](../work/normalization-02.md)，(G7)–(G18)。

对任意有限 pairwise Ising 铁磁图、任意实外场 \(g\) 与 \(H\geq|g|\)，现在证明

\[
\boxed{\operatorname{Cov}_H\preceq\operatorname{Cov}_g.}
\]

这里是允许任意实 signed 线性测试源的完整 Loewner 序。证明在真实零场铁磁图上加入两个自由辅助自旋 \(a,b\)，并对线性源作精确条件投影 \(RZ=Z-E(Z\mid a,b)\)。两个 binary 端点的 odd 条件均值仍为线性源，因此固定对第四形式的 PSD 可以直接用于 \(RZ\)。若 \(r=Eab\)，有

\[
\operatorname{Cov}_g(Z,W)-\operatorname{Cov}_H(Z,W)
=\frac{2}{1-r^2}[-\kappa_4(RZ,RW,a,b)].
\]

所有 tilted mean 项均在投影中支付。一个辅助自旋还给正场下的精确耗散式

\[
-\kappa_{3,h}(Z,W,\sigma_i)
=D^{i\tau}(Z-E_hZ\,\tau,\;W-E_hW\,\tau),
\qquad h\geq0.
\]

于是正场逐坐标增加时，任意 signed 源的协方差矩阵均下降；两端条件协方差的 \(\sigma_a\sigma_b\) 系数为负半定矩阵。自由穷竭与确定性 \(\ell^1\) 截断把结果传入指定临界自由态中的实际 summable 倾斜。该结果不比较任意混号外场与零场的 Loewner 序，也不改变已找到的 posterior energy-channel 反例。

### 实际 tetrahedral quartet 的全部偶数阶

同稿 §7 对原立方格上的

\[
T_R=\{(R,R,R),(R,-R,-R),(-R,R,-R),(-R,-R,R)\}
\]

使用其实际 exchangeable marginal，证明等权 \(H=\sum_{i\in T_R}\sigma_i\) 与任意 **支持在该 quartet 上** 的 signed \(Z\) 满足

\[
(-1)^{n-1}\kappa_{2n}(Z,Z,H,\ldots,H)
\geq\frac{r_n}{2}[-\kappa_4(Z,Z,H,H)]
\geq r_n EZ^2,\qquad n\geq2.
\]

这是在 Phase 1 六阶结果上的全阶延伸。完整证明把 radial 与 transverse sector 的虚场协方差写成具有非负系数的有理函数；四站点 marginal 没有被假定为 pairwise Ising。一般 exterior signed \(Z\) 仍未覆盖，正实场单调性也未被当作 squared-strength complete monotonicity。

### 全观察强度的残余条件方差预算

完整推导：[retained-response-02.md](../work/retained-response-02.md)。

保留真实 spin record \(\mathscr R\)，令

\[
P=E(X\mid\mathscr R),\quad V_R=\operatorname{Var}(X\mid\mathscr R),
\quad C=EX^2,\quad \alpha=EP^2/C,\quad\epsilon=1-\alpha.
\]

对两个独立副本 retained overlap 的任意共同 Markov 观察 \(Y\)，原与 predictor 的归一化 even response 有精确式

\[
m_Y-1=\alpha(m_{*,Y}-1)+e_Y,
\qquad e_Y=E(V_R/C\mid Y)-\epsilon.
\]

若确定性 \(L_R\leq V_R\leq K_R\)，则

\[
\boxed{Ee_Y^2
\leq\frac{(EV_R-L_R)(K_R-EV_R)}{C^2}
\leq\frac{(K_R-L_R)^2}{4C^2}.}
\]

上端可取已知 DSS free-complement variance；本单元外场包络比较使下端可取实际 all-plus pins 下的 discarded variance。允许任意数量的附着端点和非线性 predictor。恒定条件方差给精确 transfer，即使其均值很大。

在原 Gaussian overlap 观察中，同一预算还控制整个强度轴上 first-response kernel 的平方积分和 residual martingale 的最大值；second-response kernel 有保留实际 posterior covariance 的矩阵夹界。嵌套消元按最终真实 \(V_R\) 一次计费，未丢弃各层残项的交叉相关。

与 Phase 1 已支付的原临界 cubic grid ceiling 合成后，得到新的实际模型结果：对方差归一化的正紧支源和 \(r(L)\leq L^{2/3-\eta}\)，任意固定 \(0<\eta<2/3\)，全部 Gaussian 强度下的 even-response \(L^2\) 误差为 \(O(L^{-2\eta})\)，整个强度轴的 first-kernel 平方积分误差为 \(O(L^{-4\eta})\)。该应用明确保留原网格 marginal 与非线性 predictor；旧 susceptibility 界和 conditional-variance ceiling 均按来源署名，没有重复计作新结果。方差归一化用于比较定理，未替换原题要求的纯幂归一化。

同稿 §9 只读衔接了并行 session-2 在 `b3219edd59dd20d99f217498b63801de0d3044fd` 的 block-record 结果：若实际记录的条件预测误差满足 \(\|X-E(X\mid\mathscr R)\|_4\leq h\)，共同记录观察的 even-response \(L^2\) 误差至多 \(h^2/C\)，全强度 first-kernel 平方积分至多 \(h^4/C^2\)。该衔接保留实际方差 \(C\)；一般 microscopic overlap 不是 block magnetization record 的函数，因此没有替换观察。session-2 的 plus-boundary/free scalar entropy 与空间谱尾缺口仍然开放。

## 第三批：正缺陷测度与尺度选择

### 有限强度的原尺度方程

完整推导：[scale-pressure-02.md](../work/scale-pressure-02.md)。令

\[
\mathscr H_a(q,t)=\tfrac12t^2EX_a(q)^2-\log Ee^{tX_a(q)},
\quad
K_t(x,y)=\operatorname{Cov}_0(\sigma_x,\sigma_y)
-\operatorname{Cov}_{tX_a}(\sigma_x,\sigma_y).
\]

\(K_t\) 同时逐项非负及 PSD。以 \(w_xw_yK_t(x,y)\) 归一化成真实正 pair law \(\Pi_{a,q,t}\)，取球面方向平均
\(\eta_a=E_\Pi(u_x\cdot u_y)\)。完整 signed 比较支付

\[
0\leq\eta_a\leq1,\qquad
(\Delta_H+\lambda t\partial_t)\mathscr H_a
=s^2\eta_a t^2\partial_t^2\mathscr H_a.
\]

Lee–Yang 给 \(\vartheta=t\mathscr H_{tt}/\mathscr H_t\in[1,3]\)。在原中心、原实格距 \(a=e^{-\ell}\) 上，得到

\[
\mathscr H_{\ell\ell}-3\mathscr H_\ell
=t\mathscr H_t(s^2\eta_a\vartheta-\lambda)
+O(e^{-\gamma/a}).
\]

未知 signed 量现在精确为原 pair angle 相对
\(\eta_* =\Delta/(s\vartheta)\) 的偏差。单 bump 前提下的未来指数核 resolvent 把 \(\mathscr H_\ell\) 写成该偏差的实际尺度积分；一侧符号或绝对可积性足以给单源 pressure-deficit 收敛。这些角度估计本身尚未获得，且 variance 的收敛仍须另付。

四阶时令 \(\mathcal K_a=-\kappa_4(X_a,X_a,X_a,X_a)>0\)，其正四点缺陷测度的 pair angle 为 \(\eta_0\)。精确式为

\[
\mathcal K''-3\mathcal K'
=12s^2\mathcal K\left(\eta_0-\frac{\Delta}{3s}\right)
+O(e^{-\gamma/a}).
\]

对角项下界 \(\mathcal K_a\geq c_1a^{4s-3}\) 支付相对误差，仍不足以给非高斯正 floor。在单 bump 界下，该式证明：\(\eta_0\) 不可能在整个尾部严格低于 \(\Delta/(3s)\)；如果它在整个尾部严格高于这个值，则 \(\mathcal K_a\) 按明确正幂趋零，该正源接近自身 matched Gaussian。没有声称真实临界角度满足后一个假设。

### Quadrupole 的正角向测度

完整推导：[symmetry-02.md](../work/symmetry-02.md)。另一个真实 pair law 使用
\(w_xw_y\int_0^tK_u(x,y)du\)，其边际记为 \(\nu_t\)。两种 pair law 的归一化不同。令
\(\mathcal D=\mathscr H/t^2\)、\(d=V-m/t\)、\(\Gamma_t=\operatorname{Cov}_t(\nabla_HX)\)，有限 mesh 有

\[
\nabla_H\mathcal D=sd\,\nu_t(u),
\qquad
\nabla_H^2\mathcal D
=\Gamma_0-\Gamma_t-sd[I-(s+1)\nu_t(uu^T)].
\]

这给含完整尺度漂移的 Riccati 型矩阵下界及全强度 \(|\nabla_H\log\mathcal D|\leq4s\)，均不需要极限或未知临界幂律。

只有在另给纯幂/Riesz 与所需矩极限后，才得到

\[
\mathcal A(t)=s(s+1)d(t)\nu_t(Q),\qquad
-\lambda\min\{d,L/3\}\leq\mathcal A(t)
\leq\lambda\min\{d/3,L\},\quad L=m/t.
\]

特别是 \(-\lambda Kt^2/6\leq\mathcal A(t)\leq\lambda Kt^2/18\)。这是同一非高斯缺陷对共形各向异性的定量控制；\(\nu_t(Q)=0\) 仍是尚未支付的 signed cancellation，不能由区间界推得。

## 已有结果的衔接

缓存中仍列为开放的 `u332-e-gap-weaker-one-leg-propagation`，已经由 Phase 1 unit 3.3.3 的 `work/exact-singleton-product-transport.md` Theorem 1 覆盖，包括任意奇数 occurrence list 及临界自由态传递。本次记录这个跨 unit 衔接，不把该不等式重新计作新定理，也不修改只读缓存。

## 下一项真正需要的估计

* Retained response：在原临界 grid regime，discarded even-source contribution 已有全观察强度的小预算。下一项是同一实际输出 law 下 retained 非线性 predictor 的 even response，需达到 (RB31) 对信号量 \(A\) 的依赖，并仍需正 \(A\) floor。再次估计已小的 conditional variance 不能支付 surviving predictor。
* Signed Hessian：正实场已有完整 signed 矩阵单调性，实际 tetrahedral quartet 的 quartet-supported 方向已有全阶结果。四个基源站点而 signed 方向遍及一般 exterior 时的 parity 项仍未控制；一般宏观源的全阶 alternating Hessian 仍开放。
* 归一化：优先估计真实 \(\Pi_{a,t}\) 中 \(\eta_a-\Delta/(s\vartheta_a)\) 的一侧符号或尺度尾积分，或者四阶 \(\eta_0-\Delta/(3s)\)。它们已通过精确原尺度方程与幅度连接，当前正性只给区间。仍未选出指数、固定振幅或唯一尺度 law。
* 共形：在真实 integrated-deficit measure 中控制 \(\nu_t(Q)\)，并在有限 mesh 保留其第一矩所代表的尺度漂移。局部第二梯度检验即使关闭，完整高阶 spherical Ward 层次仍需证明。现有矩阵界没有把角向矩强制成圆球矩。

## 失败尝试与接续方式

本批还探索了一般 \(G^{-1}\) 非对角符号及一腿 amputated 四点 cone。有限图计算没有找到反例，也没有产生新符号证明；不据此改善任何宏观结论。原有至多五个总自旋、平行路径和受限局部 DLR 结论保持各自范围。高阶接触残余路线的既有全 \(L^p\) 界也未在本批升级为所需的真实 tilted-pressure 控制。

第三批还停止了两个容易丢项的尝试：把 real-field Loewner 单调性反复微分以直接推出全部 alternating Hessian，和把嵌套消元各层的数值平方预算当作实际 response 的正交平方和。前者没有付高阶符号，后者会丢掉真实交叉相关；稿件保留了分别有效的有限强度积分与最终条件方差预算。

接续时先完整重读 `ENTRY.md`，再读本状态文件及相关新稿，按实际需要回到固定 Phase 1 原文。不必重演已完成且未变化的检查。下一批优先推进上面列出的实际源/实际概率律估计，并保留自然批次之间新增的并行 unit 内容。
