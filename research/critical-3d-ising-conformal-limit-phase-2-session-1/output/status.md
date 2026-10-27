# 研究状态

日期：2026-10-27（Asia/Shanghai）。研究单元：`critical-3d-ising-conformal-limit-phase-2-session-1`。

**原题仍开放。** 本单元已完成两个自然研究批次：真实铁磁 Ising 的比较定理和全阶推论，以及有限强度 transfer 的实际模型反例和原格点 Poisson 源尺度恒等式。一项明确的 Phase 1 有限分支缺口已有完整推导；宏观非高斯下界、指定纯幂归一化、全序列极限和完整 Möbius 协变仍未证明。

## 起点

已完整读取本单元 `ENTRY.md`、`input/problem.md`、`input/README.md` 和根目录 `AGENTS.md`。开始时远端 `main` 为 `5b2252df6a749e69eb1236098d55866b6faebc68`。按照输入说明，Phase 1 原文只读固定在 `ACACIA0047/ising-model@ad44e35149b82033b1705c47aabe30227b469c73`。缓存 `INDEX.md` 与 `FRONTIER.md` 用于导航，采用的数学输入返回具体原稿定位；导航的检查标签没有作为额外证明。

完整目标仍是 `input/problem.md` 的联合命题：指定临界自由 Gibbs 态、某个固定 \(\Delta_\sigma\in(1/2,1)\) 和常数 \(c>0\)、全部实格距的 \(\mathcal S'\) 分布收敛、全部 Schwartz 混合矩、非高斯性、完整标量 OS 性质、分离点光滑关联及包含 SCT 的 Möbius 协变。当前结果没有改变模型或这些量词。

团队分别推进条件边界比较、signed 源 Hessian 和共形/尺度机制，并继续追踪新比较定理的有限强度应用。依照入口的探索优先要求，没有再组织独立复核轮次。新稿保留完整推导和适用范围，状态为作者层面证明，尚待另行复核；未声称文献优先权。第一批已发布为 `fa18be4b6ee7096073d967495a6c09f69abc4eb5`。发布保留了并行新增的 session-2，全部写入只限本单元。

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

## 已有结果的衔接

缓存中仍列为开放的 `u332-e-gap-weaker-one-leg-propagation`，已经由 Phase 1 unit 3.3.3 的 `work/exact-singleton-product-transport.md` Theorem 1 覆盖，包括任意奇数 occurrence list 及临界自由态传递。本次记录这个跨 unit 衔接，不把该不等式重新计作新定理，也不修改只读缓存。

## 下一项真正需要的估计

* 两端分支：普遍系数一有限强度比较已被实际有限模型反例排除。继续走这条路线须保留生成能量项与主响应的真实交叉项，或证明较大常数、源依赖余项或特殊临界几何的估计。一般三维 exterior 还有更多连接端点，不能直接套用两端消元。
* Signed Hessian：四个不同基源站点开始出现 \(E[Z^2\sigma_1\sigma_2\sigma_3\sigma_4]\) 的 exterior parity 项。三对第四阶正半定形式的共同平方完成尚未控制此项，宏观支持仍未覆盖。
* 归一化：即使扩大 raw Hessian 符号范围，实际尺度流的方差补偿与有符号尾积分仍须另行证明。尚未选出指数、固定振幅或唯一的非高斯尺度极限。
* 共形/尺度路线：优先研究精确 Poisson 权下的正背景 quadrupole 磁化或其原 current 表示，以及尺度平衡中 \((\partial_\ell^2-3\partial_\ell)F\) 的真正控制。能量迹的正性和解析小余项已支付；再次估计这些量不能代替有符号角向响应或尺度尾。

## 失败尝试与接续方式

本批还探索了一般 \(G^{-1}\) 非对角符号及一腿 amputated 四点 cone。有限图计算没有找到反例，也没有产生新符号证明；不据此改善任何宏观结论。原有至多五个总自旋、平行路径和受限局部 DLR 结论保持各自范围。高阶接触残余路线的既有全 \(L^p\) 界也未在本批升级为所需的真实 tilted-pressure 控制。

接续时先完整重读 `ENTRY.md`，再读本状态文件及相关新稿，按实际需要回到固定 Phase 1 原文。不必重演已完成且未变化的检查。下一批优先推进上面列出的实际源/实际概率律估计，并保留自然批次之间新增的并行 unit 内容。
