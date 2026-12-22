# 研究状态

日期：2026-10-31（Asia/Shanghai）。研究单元：`critical-3d-ising-conformal-limit-phase-2-session-1`。

**原题仍开放。** 本单元已完成第二十七批。新的严格星图障碍表明：即使原信号保持正值、观测源弥散且观察强度不退化，RS 的互异支持绝对求和也可能没有统一正半径，而实际完整偶响应仍趋零；RS11 的有限通道定理保持有效。另以完整似然证明星图隐藏符号与临界 Curie–Weiss quartic 幅值的集体通道极限，后者保留非零偶响应并取得显式正时间物理窗口。原四点互异 tensor 的路径项及全部源接触项已支付，临界网中接触项有趋零相对预算，剩余集中到六个互异原点的源插入。全部新增结论为作者层面探索推导。固定临界 cubic 的完整响应、全尺度正信号、固定纯幂场极限与完整共形命题仍未完成。

**来源更正。** 第四批完整读取冻结 Phase 1 unit 3.3.2 原稿后，确认 full signed field-envelope Loewner 序、两端条件协方差序、定量 rooted 第四形式和 fourth-root Minkowski 均已在那里证明。第三批把核心 Loewner 序记为新增强化的归属已撤回；数学结论保持有效。早期两端符号“新关闭缺口”也改记为跨 unit 衔接。具体定位与保留增量见 [provenance-01.md](../work/provenance-01.md)，相关五份旧稿已同步更正。

## 起点

已完整读取本单元 `ENTRY.md`、`input/problem.md`、`input/README.md` 和根目录 `AGENTS.md`。开始时远端 `main` 为 `5b2252df6a749e69eb1236098d55866b6faebc68`。按照输入说明，Phase 1 原文只读固定在 `TheorySwampland/ising-model@ad44e35149b82033b1705c47aabe30227b469c73`。缓存 `INDEX.md` 与 `FRONTIER.md` 用于导航，采用的数学输入返回具体原稿定位；导航的检查标签没有作为额外证明。

完整目标仍是 `input/problem.md` 的联合命题：指定临界自由 Gibbs 态、某个固定 \(\Delta_\sigma\in(1/2,1)\) 和常数 \(c>0\)、全部实格距的 \(\mathcal S'\) 分布收敛、全部 Schwartz 混合矩、非高斯性、完整标量 OS 性质、分离点光滑关联及包含 SCT 的 Möbius 协变。当前结果没有改变模型或这些量词。

团队继续并行推进实际 retained response、源泛函和共形/尺度机制。依照入口的探索优先要求，没有组织独立复核轮次。新稿保留完整推导、源对象、适用范围和未支付假设，状态为作者层面证明，尚待另行委托复核；未声称文献优先权。

前三批已发布为 `fa18be4b6ee7096073d967495a6c09f69abc4eb5`、`040c1bb4da2e5085d836131ab23f3c59710d6625` 和 `4c5e2dde76579b79e0cc926dbc13b7c40d3bd166`。第三批发布时保留了 session-2 直至 `669f471ef4ad4ad8e336b5ae7449b3077b67608b` 的并行内容。第四批发布为 `1bc5894f22379c43ea5795c3c6f18dda48166b16`。第五批从远端 `49f1c565df74194b36742e46d1d820b2b6409726` 继续，完整重读远端入口与当前状态，只读衔接 session-2 新状态及其 pressure-dilation 结果。发布前又读取其并行提交 `5e7de51cf399f88fe37e7fe1cbe8df2a60bc04ef` 的完整 magnetic-scale 原稿，并在最新树上保留该批全部内容。第五批随后发布为 `9511aeb7d09e57e4bb755330e9caa0b088659833`，保留 session-2 至 `51cc9777d90c571a2efb25c272ad47d7ab92e4ff`。第六批从该发布继续，完整重读入口与当前状态，并只读衔接 session-2 的 current-pressure、collective-response、conditional-nonlinearity、retained-flow 及本批实际采用的 block-flow / susceptibility 推导。发布前继续完整读取并行提交 `9935bd98d1aa26489af94be5e428729115ac0a9b` 的 separator-flow 与 separator-observables，将本轮全强度源传递接入其既有精确局部记录；以保留该并行提交的最新树为发布基础。所有写入仍限于 session-1。

第六批随后发布为 `df84fb4f9a4c238aff8594eac0f2bca520cc3ebe`。第七批从该提交继续，完整重读根指南、入口与输入文档，读取并采用同一固定 snapshot 的 pressure-length 和 local-pressure-response；后续为实际 profile 迁移回到冻结 Phase 1 的 Gaussian 增长及四标记尾原稿。发布前保留 session-2 新提交 `c2e894f5e02b5b57601a2571180929ef1dd008fd`，未修改其他 unit。

第七批发布为 `e6ef4ca8908ab62ccd4ea3d8b1d43c5f9724740e`，保留上述 session-2 并行提交。第八批从该 main 接续，完整重读入口及输入文档，并只读采用 session-2 新的 interface、pin-density 和 source-channel 结果以选择新推进点。发布准备阶段又完整读取并行提交 `f307c1393ebfc9eb2462b236aa8788f599befbc0` 的 interface-gradient 与 interface-current，将其公开 switching 和 near-insertion 结果接到本批实际 dyadic 切割路径；在包含该提交的 main 树上保留全部并行内容。所有新推导仍写入 session-1。

第八批发布为 `c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9`。第九批从该 main 接续，完整重读根指南、入口及两份输入文档。先完整读取 session-2 的 checkerboard-noise 与 retained-entropy-flow；研究过程中又完整读取其并行提交 `6dac6b3e2dbe314e1fee6ca8ca0a2b71496d0434` 的 interface-allocation、interface-survival 与 uniform-fiber-source。新旧结果的重合、增量和采用关系均在新稿署名，其他 unit 保持只读，发布树保留并行内容。

第九批发布为 `938e0e7dfd1dc2bce65dcb9296a7456289573e51`。第十批从该 main 接续，完整重读根指南、入口和两份输入文档，完整读取此前未采用的 session-2 `retained-interaction-response.md`。本批把其实际正 plane source 的 offset 结构接到本单元旧 covariance-deficit Hessian，补上双侧相对上界；同时继续界面薄片、真实 cell contact 与角向尺度输运。发布前 main 前进到并行提交 `58b12d3b25572803c33f49fb7b82b34e779b5f4b`；root 完整读取其中的 `plane-defect-transfer.md`，明确署名与本批独立推导重合的 offset 压力结果。发布基于新的 main 并保留其全部内容。其他 unit 及冻结 Phase 1 保持只读。

第十批发布为 `f3af2a10360d98855dff441eec50ba8e9c18fbc2`。第十一批从该 main 继续，完整重读根指南、本入口及两份输入文档，沿本单元现有三条实际模型缺口并行探索。root 另发展线/点的原源流，并与 predictor 路线通过真实 tilt 的 reverse-KL 恒等式接合。冻结 Phase 1 的既有 Schwartz tensor compactness 及 scale identity 重新定位并明确归属，没有重记为本批发现。全部写入限于本单元；本批没有独立复核轮次，也没有复算未变化的旧整数证书。

发布准备时 main 前进到并行提交 c394e0d3b62d4cf01af7377e8dff2867598377a1。团队完整读取其四份 Bałaban 新稿，明确署名其中与 EA 局部 exterior-action/pressure/law 替换重合的结论，保留自己的 intrinsic parity 与 matched-source 增量。其消去 intersecting separator network 的 massive 几何与本批的普通 separator/孤立点 record 不同，没有相互移植条件 covariance 界。发布在新的 main 树上进行，并保留并行单元的全部内容。

第十一批发布为 c57b8aa9f61e0632805d176b9c71d14f48c480ec。第十二批从该 main 继续，完整重读远端入口和根指南，组织三个子智能体分别探索 exterior 集体响应、实际 retained response 和 nonradial/尺度机制。新的周期删点质量隙路线由团队讨论提出，root 返回 Aizenman–Grimmett 的局部 current 比较原文、公开 quasi-transitive sharpness 及 DSS 的任意实场范围，补出周期边族的求和和正耦合温度路径；其他路线随即接入真正局部作用、物理 score 和统一稀疏随机场。研究中 main 前进到 fd62b48907fbcbc72783b9afb44e9f99c03d83a7，新增九份非权威 sidecar 路线文档。相关入口及构造 RG、可观测 RG、归一化方向只读接入，未作为新的数学定理；发布保留其全部内容。没有组织独立复核轮次。

第十二批发布为 `0ef13b7c3419f74fa6b3cfbb9fa748ffe1b8fa8f`。第十三批从该远端 main 接续，完整重读入口、根指南和两份输入文档，组织三条子路线推进定量隐藏质量、实际 overlap 偶响应和局部核心/尺度机制；root 发展局部复合场及热扰动。增长核心的行列式界、临界边界负载和观测分母在团队间交叉接合，形成同一原模型下的约束与可行范围。期间 main 前进到 `9445dbf4a3770ca71967905a4138dee24d1b91f6`，新增 session-2 的 Bałaban 批次；只读读取其入口表、相关新稿部分及既有 association-clustering、checkerboard-noise 完整原稿，区分重合机制与本批增量。发布保留全部并行内容，未组织独立数学复核或数值例子。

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

该符号由 frozen unit 3.3.2 已有定理覆盖，缓存条目 `u336-o-two-terminal-variance-sign-gap` 据此作跨 unit 衔接。本单元保留 disagreement-set 推导，并将同一实际 retained-source 的界明确改进为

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

### 完整外场包络矩阵序的本地表述（核心定理已有）

完整推导：[normalization-02.md](../work/normalization-02.md)，(G7)–(G18)。

对任意有限 pairwise Ising 铁磁图、任意实外场 \(g\) 与 \(H\geq|g|\)，本地条件投影重新导出 frozen Phase 1 unit 3.3.2 已有比较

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

上端可取已知 DSS free-complement variance；Phase 1 已有外场包络比较使下端可取实际 all-plus pins 下的 discarded variance。允许任意数量的附着端点和非线性 predictor。恒定条件方差给精确 transfer，即使其均值很大。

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
\(\eta_a=E_\Pi(u_x\cdot u_y)\)。Phase 1 已有完整 signed 比较支付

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

## 第四批：有限强度定量化与实际模型障碍

### 正磁场的逆协方差增量

完整推导：[magnetic-inverse-01.md](../work/magnetic-inverse-01.md)。

有限零场背景的铁磁图上，记 \(G=C_0\)、\(C_h=\operatorname{Cov}_h(\sigma)\)、\(m_i=E_h\sigma_i\)、\(v_i=1-m_i^2\)，\(\Sigma_i^\pm\) 为条件在 \(\sigma_i=\pm1\) 时其余记录坐标的真实协方差。得到精确式

\[
\partial_{h_i}C_h^{-1}
=\frac{2m_i}{v_i}e_ie_i^{\mathsf T}
+\frac{v_i}{2}C_h^{-1}
\widetilde{(\Sigma_i^--\Sigma_i^+)}C_h^{-1}.
\]

第二项由已有绝对场比较为 PSD。沿任意逐坐标增加的正场路径积分，并用 \(m_i\geq\tanh h_i\)，得到

\[
\boxed{C_h\preceq
\left(G^{-1}+\operatorname{diag}(\sinh^2h_i)\right)^{-1}.}
\]

独立自旋和任意相互作用图上的单站点场均达到等号。无限临界自由态仅使用包含改场站点的有限 record 逆矩阵；未引入整个临界协方差的逆。

对非负源 \(w\)、\(V=w^{\mathsf T}Gw>0\) 和任意 signed 测试 \(Z=z\cdot\sigma\)，正源矩展开给
\(m_i(tw)\geq t(Gw)_i e^{-Vt^2/2}\)，从而得到实际 all-strength 下界

\[
\boxed{\operatorname{Var}_0Z-\operatorname{Var}_{tw}Z
\geq\frac{t^2}{1+\frac32Vt^2}
\sum_iw_i(Gw)_i(Gz)_i^2.}
\]

小强度端点是 **已有** rooted 第四形式；本轮增量是全强度定量化与实际条件余项。标量式传入指定临界自由态的绝对可和源。稿件还积分得到原 pressure deficit 的显式下界。

### \(2<p<4\) 的分数阶源泛函与 smoothing 预算

完整推导：[normalization-03.md](../work/normalization-03.md)。对非负源 \(W_w\)，定义

\[
F_p(w)=\frac1{c_p}\int_0^\infty
\left\{\frac{t^2V(w)}2-\log Ee^{tW_w}\right\}t^{-p-1}dt,
\quad c_p=-\frac{\pi}{p\sin(\pi p/2)}>0,\quad 2<p<4.
\]

该式等于正源 Lee–Yang 逆平方零点参数的 \(\sum_j\lambda_j^{p/2}\)。它去除极限中可能出现的 Gaussian factor，并具有适用于任意、包括宏观 support 的 signed Hessian：

\[
D^2F_p(w)[z,z]
=\frac1{c_p}\int_0^\infty t^{1-p}
[\operatorname{Var}_0Z-\operatorname{Var}_{tw}Z]\,dt\geq0.
\]

结合本轮磁场估计，进一步付出显式部分：

\[
\boxed{
D^2F_p(w)[z,z]\geq
\frac p2\left(\frac{3V}{2}\right)^{(p-4)/2}
\sum_iw_i(Gw)_i(Gz)_i^2.}
\]

\(N_p=F_p^{1/p}\) 在正源 cone 上有 Minkowski、单调性与
\(|N_p(f)-N_p(g)|\leq\sqrt{\operatorname{Var}W_{|f-g|}/2}\)。
平移 smoothing 的损失精确等于实际磁场 covariance deficit 的正积分，以上下界可插入得到定量 production。所有强度两端均有显式预算：

\[
\int_0^\varepsilon R(t)t^{-p-1}\frac{dt}{c_p}
\leq\frac{K\varepsilon^{4-p}}{24c_p(4-p)},\qquad
\int_A^\infty R(t)t^{-p-1}\frac{dt}{c_p}
\leq\frac{VA^{2-p}}{2c_p(p-2)}.
\]

并有

\[
(K/12)^{1/4}\leq N_p
\leq(V/2)^{(4-p)/(2p)}(K/12)^{(p-2)/(2p)}.
\]

因此有界方差下 \(N_p\to0\) 与 \(K\to0\) 等价。固定 mesh 的 Poisson 源满足
\((\Delta_H+\lambda)N_p\geq0\)；该应用没有选出临界指数或证明正极限。

来源区别已明确：Phase 1 的 fourth-root Minkowski 和 \(1<p<2\) 未减 pressure Mellin 为已有结果，本轮构造的是 \(2<p<4\) 减方差 pressure 家族及其全强度 signed Hessian。未证明一般高阶 alternating cumulant Hessian。

### 树上单边源的真实 Gaussian even response

完整推导：[retained-response-03.md](../work/retained-response-03.md)。

自由零场有限树上，原正源支持于一条边的端点；观察站点可位于树上任意位置，观察强度仍满足原条件

\[
\|D_u(G_I\circ G_I)D_u\|_{\rm op}\leq1.
\]

保留原 \(C=EX^2\)、\(a_i=(EX\sigma_i)^2/C\) 和
\(A=\sum_i u_i^2a_i^2\)，则实际 Gaussian overlap 实验在每个 \(t\geq0\) 满足

\[
\boxed{\operatorname{Var}(m_t)\leq t^2A/8,\qquad
\delta_X=\frac{3C^2-EX^4}{2C^2}\geq3A/8.}
\]

证明使用树 overlap 的真实 pair-Ising 表示。切断源边后两个 endpoint predictor \(r_a,r_b\) 独立，实际未切 output density 相对乘积 law 精确为
\(1+\rho^2 r_a r_b\)。其 reciprocal normalization 全程保留，再用 DSS 与 filtering 支付两侧 reconstruction variance。

允许任意有环 one-terminal source decorations，只观察树 core 的 overlaps，且 exact predictor 仍支持于一条 core 边时，同一原信号界无损传递。一般跨多个树顶点的源会产生共享观察的路径交叉项；原 critical grid 的 retained marginal 和 predictor 也仍不在该定理范围。 第五批对来源作一项补充：Phase 1 unit 3.3.4 已对任意非负 forest 源证明更强的物理缺陷界 \(\delta_X\geq A/2\)；上面的 \(3A/8\) 是本地 finite-strength 定理的较弱推论，旧稿已附注。本单元新增的是实际观察响应预算。

### 缺陷核的 RP 障碍与选择符号翻转

完整推导：[symmetry-03.md](../work/symmetry-03.md)。

真实反射对称四自旋链在正对称场下，反射 covariance-loss block 精确为

\[
K_h^\theta
=\rho_c(\rho,1)^{\mathsf T}(\rho,1)
-c_h(a,1)^{\mathsf T}(a,1),\qquad
\det K_h^\theta=-\rho_c c_h(\rho-a)^2<0.
\]

这里 \(a<\rho\) 是实际倾斜叶子条件均值的斜率。强度积分仍有固定负方向，初始第四缺陷反射块也有严格负行列式。均匀耦合和真正 Poisson 权的情形均已包含；另给完整有理证书。因此原测度 RP 与普通 PSD 不足以把 RP 传给即时、积分或第四 defect kernel。

同一固定二自旋 Poisson 模型，取 \(\tanh J=3/5,\Delta=3/4\)，其选择误差
\(\eta\vartheta-\Delta/s\) 的符号等于

\[
5\sinh(2t)-2t[\cosh(2t)+4].
\]

它在 \(t=\log2\) 时正，在 \(t=3\) 时负。故单凭一般铁磁性与 Poisson 源几何，不能得到普遍的选择符号。有限链不具备原无限临界立方格的平移结构；该障碍没有反驳原题。

普通 PSD 仍给 reversible Markov kernel 的 centered 正性和
\(\eta\geq|b|^2\)。已有 one-leg transport 给有限 support minorization，常数随 support 增长退化。更具体地，原临界态中两个远隔自旋的 fourth-defect Markov kernel 有
\(\lambda_2=(1-G)/(1+3G)\to1\)，排除了对所有有限正源统一的 spectral gap。

## 第五批：控制整个单点算子，保留有限强度的集体余项

### 相对协方差的统一下界与原条件余项

完整推导：[magnetic-inverse-02.md](../work/magnetic-inverse-02.md)，辅助两副本下界同时见 [normalization-04.md](../work/normalization-04.md)。

在原零场线性自旋 Hilbert 空间
\(\mathcal H=\overline{\operatorname{span}\{\sigma_i\}}^{L^2(\mu_0)}\)
上，用
\(\operatorname{Cov}_{tX}(Z,W)=\langle Z,\mathsf C_tW\rangle_0\)
定义 relative covariance。对实际正源 \(EX^2=1\)，两个独立原副本的 simultaneous flip 给

\[
\operatorname{Var}_{tX}Z
=\frac{E[(Z-Z')^2\cosh(t(X+X'))]}{2M_X(t)^2},
\]

因此对所有 signed 方向

\[
\boxed{e^{-t^2}I\preceq\mathsf C_t\preceq I,\qquad
I\preceq\mathsf C_t^{-1}\preceq e^{t^2}I.}
\]

这是相对于原 covariance 内积的有界逆，未引入全临界格点协方差在系数空间上的逆。

前批的精确 magnetic identity 在该空间给

\[
\mathsf C_t^{-1}=I+\mathsf D_t+\mathsf R_t,
\quad
\mathsf D_t=\sum_i d_i(t)|\sigma_i\rangle\langle\sigma_i|,
\quad
d_i(t)=\int_0^t\frac{2w_im_i(u)}{1-m_i(u)^2}\,du,
\]

\[
\mathsf R_t=\int_0^t\sum_i\frac{w_i(1-m_i(u)^2)}2
\mathsf C_u^{-1}\mathsf S_i(u)\mathsf C_u^{-1}\,du\succeq0.
\]

\(\mathsf S_i\) 是同一实际倾斜下，条件在 \(\sigma_i=-1\) 与 \(+1\) 的 covariance difference，已有场包络序给其 PSD。所有 tilted means 与 covariance transport 均保留。

令 \(g_i=EX\sigma_i,\ \eta=\sup_i g_i^2\)。新的 Schur 权估计为

\[
\left\|\sum_iw_ig_i|\sigma_i\rangle\langle\sigma_i|\right\|_{\rm op}
\leq\eta,
\]

继而

\[
\boxed{\|\mathsf D_t\|_{\rm op}\leq-\log(1-t^2\eta)
\quad(t^2\eta<1).}
\]

因此，令 \(\mathsf A_t=(I+\mathsf R_t)^{-1}\)，得到
\(0\preceq\mathsf A_t-\mathsf C_t\) 且其算子范数至多同一个对数。这个误差控制全部 signed 线性方向。

### 原临界 Gaussian/Poisson 源的定量后果

对原完整 Gaussian 空间源按实际方差归一化，已有 Gaussian susceptibility 比较与 critical IR 给 \(\eta_R\leq C/R\)。第五批进一步用正 Gaussian mixture 证明，Poisson 源的任意 fractional center 均有

\[
\eta_{a,z,r}\leq C a/r.
\]

该部分与 [symmetry-04.md](../work/symmetry-04.md) §9 联合完成。没有假定未知点态幂律或 bump 方差界。

所以固定归一化强度窗口中，整个单点逆协方差贡献以 \(O(R^{-1})\) 或 \(O(a/r)\) 退去。令
\(r_X(t)=\langle X,\mathsf R_tX\rangle_0\)、
\(K_X=3-EX^4\)，还得到

\[
\boxed{\frac2e r_X(1)\leq K_X
\leq\frac{27}{7}\{r_X(1)-\log(1-\eta)\}.}
\]

这是同一实际临界源的 finite-strength 条件余项与第四缺陷的双边比较，附加项为已支付的 \(O(R^{-1})\)。单 pin 事件的概率也保持接近 \(1/2\)，没有 rare simultaneous pin 费用。仍缺 \(r_X(1)\) 的尺度一致正下界。

pressure deficit 有两个非负部分，条件余项以外的部分在固定 t 下至多
\(\eta t^4/[12(1-\eta t^2)]\)。对应分数 Mellin 泛函满足

\[
0\leq F_p(w_R)-F_p^{\rm cond}(w_R)
\leq C_pR^{-(p-2)/2},\qquad 2<p<4.
\]

原 **未作方差归一化** 的纯幂 Poisson 源也有独立结论：
\(\sup_i|EX_a\sigma_i|\leq C(a/r)^{1-\Delta}\)，所以固定原强度下的单点 relative-operator 误差为 \(O((a/r)^{2-2\Delta})\)，适用于所有候选 \(1/2<\Delta<1\)。其 scalar 绝对误差仍须乘实际方差；未用这个 relative bound 偷换有界方差前提。

并行来源衔接：session-2 在 `5e7de51cf399f88fe37e7fe1cbe8df2a60bc04ef` 的 [magnetic-scale.md](https://github.com/TheorySwampland/ising-model-cache/blob/5e7de51cf399f88fe37e7fe1cbe8df2a60bc04ef/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/magnetic-scale.md) (MS20)--(MS40) 也从本单元前批逆协方差恒等式得到“显式项退去、集体余项保留”的结论。其对象是热力学均匀磁场及 pressure normalization；全 Schwartz 测试升级另采用已署名的 tangent clustering。这里的对象是同一零场 law 的实际绝对可和空间源 tilt，给出完整 relative-operator 范数速度、固定强度第四缺陷双边比较和 Mellin 误差。两条路线的相近结构明确并列，不把均匀无限源与有限连续源 tilt 等同，也不将并行结果另计为本单元增量。

### 分数阶泛函的上端预算、归一化漂移与谱分离

完整推导：[normalization-04.md](../work/normalization-04.md)。对 \(2<p<4,\ q=p/2\)，两副本下界支付

\[
0\leq D^2F_p(w)[z,z]
\leq\frac{p}{2\Gamma(p/2)}V(w)^{q-1}\operatorname{Var}_0Z.
\]

于是
\(J_p=V^q/[2\Gamma(q)]-F_p\) 也凸。对同一平移不变 law 中的正卷积 \(g=\pi*f\)，

\[
\boxed{0\leq F_p(f)-F_p(g)
\leq\frac{V(f)^q-V(g)^q}{2\Gamma(q)}.}
\]

源稳定性同时改进为真实 signed 随机差的 \(L^2\) 控制：

\[
|\sqrt{F_p(f)}-\sqrt{F_p(g)}|
\leq B_p\max(V_f,V_g)^{(p-2)/4}
\sqrt{\operatorname{Var}_0(W_f-W_g)}.
\]

非线性 predictor 或不具 Lee–Yang 结构的残余变量不自动适用。

令平移 smoothing 的实际 production 为
\(\mathcal P_p=-\partial_\tau F_p\)、\(\mathcal E=-\partial_\tau V\)。
在方差时钟 \(u=\log(V_0/V)\) 中，归一形状
\(S_p=F_p/V^q\) 精确满足

\[
\partial_uS_p=qS_p-j_p,\quad
j_p=\frac{\mathcal P_p}{\mathcal E V^{q-1}},
\quad 0\leq j_p\leq\frac{q}{2\Gamma(q)}.
\]

若该 smoothing 轨道有 \(V\to0\)，则

\[
S_p(u)=\int_0^\infty e^{-qv}j_p(u+v)\,dv.
\]

有限终点公式保留 terminal term。所需的新估计是实际 \(j_p\) 的未来平均；其有界非负性没有证明收敛或正 floor。归一化 smoothing 的普遍单调性已由同一实际五自旋 law 的两组正源排除：标准 \(C_5\) heat 下，\(p=3\) 的对数导数分别为 \(8/51\) 与 \(-2/5\)。

另建立 Gaussian atom 被保留的标准化 root probability：
\(\rho=(2b/V)\delta_0+\sum_jr_j\delta_{r_j}\)，
\(r_j=2\lambda_j/V\)。
分数观测 \(Q_p=(2/V)^{p/2}F_p\) 是
\(\int r^{p/2-1}\rho(dr)\)。一列在 \((2,4)\) 内点积聚的指数（如 \(p_j=3+1/(j+2)\)）已经唯一确定完整标准化 scalar law。对足够的正测试源，若这些量与同一归一化的方差沿全实格距收敛，就能支付高阶 tangent 唯一性。这里的收敛输入仍未证明，整体幅度仍须独立控制。并行 session-2 的三标量方差 criterion 按已有条件结果只读衔接，没有重计其 regular-variation 推导。

### 原 Poisson dilation 的正混合与全部强度的平移响应

完整推导：[symmetry-04.md](../work/symmetry-04.md)。

令 \(s=3-\Delta,\ \alpha=s-3/2\)。归一 Poisson 空间核是独立三维 Brownian motion 在维度 \(2-2\alpha\) 的 Bessel 首达零时的位置 law。强 Markov 性给真实概率核 \(Q_{R,r}\)，从而

\[
P_R=Q_{R,r}*P_r,\qquad
B_R=(R/r)^\Delta Q_{R,r}*B_r.
\]

这只混合确定性源的平移。原 Ising law 保持不变。原格点平移不变性让一个中心 cell 的平均精确满足

\[
\overline{\mathcal F}_a(R)
\leq(R/r)^{d\Delta}\overline{\mathcal F}_a(r)
\]

（\(\mathcal F\) 为相应凸、d-homogeneous 源泛函），且差值等于实际 signed Hessian 的 Bregman 正积分。新的分数 Hessian 上界再将该损失控制在实际 variance production 以内。

multivariate Lee–Yang 在固定复中心 tube 内对 **所有 \(t>0\)** 保证无零。真实 logarithm branch 的界线性依赖 t，因而全部强度的中心误差可控制为
\(|\partial_z^\beta\partial_r^j(P-\bar P)|\leq C_{\beta,j}t e^{-\gamma/a}\)。
特别是原正 Poisson 背景有

\[
E_{tX_a}\partial_{z_i}X_a=O(e^{-\gamma/a}),
\]

\[
E_{tX_a}\partial_{z_i}\partial_{z_j}X_a
+t\operatorname{Cov}_{tX_a}(\partial_{z_i}X_a,\partial_{z_j}X_a)
=O(e^{-\gamma/a}),
\]

对全部正强度统一。第二源插入与真实 covariance 未被拆掉。

完整 Mellin 积分也因此有指数小中心误差；付回原中心后，全部小实格距满足

\[
\partial_\ell\log N_p\leq\Delta+O(e^{-\gamma/a}),
\qquad
\partial_\ell\log\mathcal K\leq4\Delta+O(e^{-\gamma/a}).
\]

相应角向边际的径向 first moment 至多 \(\Delta/s\) 加已支付误差。真实补偿项仍在：\(f_p'=p\Delta f_p-\mathcal P_{F_p}+\text{误差}\)。两项相对大小、零漂移、pair-angle target 与 quadrupole cancellation 尚未证明。

### 任意大小星形源的 all-strength even response

完整推导：[retained-response-04.md](../work/retained-response-04.md)。

在任意有限自由零场铁磁树上，正源支持在一个中心及任意多个相邻顶点，观察可位于整棵树任意站点。原
\(M=D_u(G_I\circ G_I)D_u\)、\(C=EX^2\)、
\(A=C^{-2}\sum_{j\in I}u_j^2(EX\sigma_j)^4\)
均不变。若 \(\|M\|_{\rm op}\leq1\)，则

\[
\boxed{\operatorname{Var}(m_t)\leq8t^2A\qquad(t\geq0).}
\]

常数与叶子数、观察数和外侧分支大小无关。每个分支压缩为实际对称 binary endpoint channel；原 output density 的 reciprocal 完整保留。弱强度通过带偶权的多线性展开支付共享路径交叉项；强强度仅在上界侧额外透露中心，得到
\(\operatorname{Var}(m_t)\leq(t/4+2t^2)A\)，再于 \(t=1/16\) 拼接。原单边 \(1/8\) 常数保留。

允许原记录条件下的 one-terminal source decorations、合法未观察 corridor 和独立 forest 求和。一般多层树源与 critical grid 的 nonlinear predictor 尚未覆盖。已有一般 forest 物理缺陷界 \(\delta_X\geq A/2\) 已明确署名，未重新计作本轮增量。

## 第六批：原纯幂源的非线性投影与真实响应的空间定位

### 原归一化下的全强度 source transfer 与完整 Mellin 误差

完整推导：[normalization-05.md](../work/normalization-05.md)。

在原概率空间中令 \(Y=E[X\mid\mathcal Q]\)、\(R=X-Y\)。保留真实 conditional centering \(E[R\mid\mathcal Q]=0\)，并设 X 有 sub-Gaussian proxy A、R 有 proxy \(\varepsilon^2\)。Y 不必是线性自旋源，其 law 不必有 Lee–Yang 性质。沿实际插值 \(H_s=Y+sR\) 得到精确关系

\[
d(t):=\log E e^{tX}-\log E e^{tY}
=t^2\int_0^1(1-s)\operatorname{Var}_{tH_s}(R)\,ds.
\]

熵变分控制实际 tilted residual，因而 d(t) 与两种 full-spin source tilts 的双向相对熵都有全强度预算，由
\(\varepsilon\sqrt A\,t^2\) 和
\(\varepsilon^2t^2(1+At^2)\) 的较小者控制。真实 retained marginal 还保留精确条件密度比，其双向熵在
\(h=\varepsilon^2t^2(1+At^2)\to0\) 时为 \(O(h^2)\)。

对 spin-flip equivariant 的真实记录，variance-subtracted even Mellin 差在近零端有 \(O(\varepsilon^2At^4)\)，全轴有 \(O(\varepsilon\sqrt A\,t^2)\)。将两端在同一积分中拼接得到

\[
\boxed{
|F_p(X)-\widetilde F_p(Y)|
\le C_p(A\varepsilon^2)^{p/4},\qquad 2<p<4.
}
\]

这里 \(\widetilde F_p(Y)\) 是带符号的 variance-subtracted Mellin 泛函；没有给非线性 predictor 加上 Lee–Yang 根谱、正性或凸性。该结果超出旧稿的固定强度 Taylor 误差，支付整个半轴的积分。

对原题原封不动的
\(X_a=c a^{3-\Delta}\sum_i f(ai)\sigma_i\)，实际 IR 给
\(A_a\le C a^{1-2\Delta}\)，允许该 proxy 发散。采用已署名的实际 degree-k block 记录、物理块长 \(\ell\asymp a^\theta\)，其 exact conditional prediction 满足

\[
\varepsilon_a^2\le C a^{1-2\Delta+(2k+4)\theta}.
\]

因此只要
\(\gamma=(2k+4)\theta+2-4\Delta>0\)，
固定强度的 log-MGF 与 full-spin 熵误差为 \(O(a^\gamma)\)，retained 熵为 \(O(a^{2\gamma})\)，完整 Mellin 误差为 \(O(a^{\gamma p/4})\)。具体选 \(k=0,\ \ell\asymp a^{1/2}\)，便对原题整个候选区间 \(1/2<\Delta<1\) 得到

\[
\boxed{
|F_p(X_a)-\widetilde F_p(Y_a)|
\le C_p a^{p(1-\Delta)}.
}
\]

相应 source-transfer 窗口可增长到
\(t=o(a^{-(1-\Delta)})\)。这不假定 bump 方差一致有界，也没有证明原场的方差、pressure 或极限存在。

该结论现可具体实现于 **block sums 加 separator spins 的精确局部记录**。session-2 在固定提交 `9935bd9` 的 SF9、SF10、SF14--SF19 已证明真实 posterior 的逐块条件独立、有限范围 retained Gibbs specification、局部 predictor 与 backward kernels；SF22 已证明扩大记录后同一 Taylor--Neumann flow 的误差界保持。本稿 (T55)--(T57) 将上述全强度、完整 Mellin 及 finite-radius production 预算直接传递到该记录，原误差常数不增。保留 separator 的完整源贡献，未把正线性 retained vector 的 Lee--Yang 性质赋给非线性 predictor；界面状态数和相互作用仍随块长增长，尚未得到统一有效势控制。

另对按实际方差归一化的正空间源，采用 session-2 从 reflected-current 不等式导出的无条件
\(\chi_R\ge cR^{4/3}\)，得到
\(\varepsilon_a^2\le C a^{-2/3}\ell^{2k+4}\)。
取 \(k=0,\ell\asymp a^{1/3}\)，完整 fractional-shape 误差为 \(O(a^{p/6})\)，无需再假定 noncollapse。该稿还将有限步正 source-mixture 的已知 Jensen 预算转移到原 nonlinear predictor，并保留相应加性误差。

### 逐 pin 的实际条件响应与不依赖 floor 的 normalized mark 空间界

完整推导：[magnetic-localization-03.md](../work/magnetic-localization-03.md)。

令 \(E_0X^2=1\)、\(g_i=E_0X\sigma_i\)、
\(\nu_i=w_i g_i\)，所以 \(\sum_i\nu_i=1\)。
对 \(|z_i|\le Lw_i\) 的任意 signed 线性测试 Z，本轮用保留 distinguished pin 的 mixed pairing/cumulant 估计证明

\[
\boxed{
0\le Q_i(t;Z,Z)
=\frac{w_i(1-m_i(t)^2)}2
 [\operatorname{Var}_t(Z\mid\sigma_i=-)
 -\operatorname{Var}_t(Z\mid\sigma_i=+)]
\le C_TtL^2\nu_i,\quad0\le t\le T.
}
\]

该界覆盖完整有限 signed 测试矩阵。Poisson 源支配每个固定 Schwartz 测试；Gaussian 源支配每个固定 compact smooth 测试。原 Gaussian/Poisson comparison 给
\(\nu_i\le CR^{-3}\mathrm{profile}(i/R)\)，于是 integrated pin measure 有均匀空间密度和尾界，\(o(R^3)\) 个 pins 不能承载非消失的绝对响应。显式 predictor 部分仍以 \(O(R^{-1})\) 退去。

更强的 normalized 结论针对 Poisson 源
\(w_i=(1+|i-c|^2/R^2)^{-s}\)，\(s=3-\Delta\)，以及
\(\mathcal F=V,\mathcal K,F_p\)，其 degree 分别为 \(d=2,4,p\)。
定义真正的正 source-mark 概率

\[
\omega_i^{\mathcal F}
=\frac{w_iD\mathcal F(w)[e_i]}{d\mathcal F(w)}.
\]

坐标 gradient 的 order preservation、原 integer stationarity 和 Poisson log-Lipschitz 给

\[
e^{-ds|h|/R}\omega_i^{\mathcal F}
\le\omega_{i+h}^{\mathcal F}
\le e^{ds|h|/R}\omega_i^{\mathcal F},
\qquad
\sup_i\omega_i^{\mathcal F}\le C_sR^{-3}.
\]

再以真实 positive radius mixture、positive-cone Minkowski 及连续中心到整数中心的显式权比较，证明

\[
\boxed{
\omega^{\mathcal F}(|x|>L)
\le C_s L^{-2\alpha},
\qquad
\alpha=s-\tfrac32\in(\tfrac12,1).
}
\]

这些 normalized bounds 没有未知 defect floor 或
\(V^{d/2}/\mathcal F\) 因子，允许 \(\mathcal F\to0\)。
极限 mark density 在局部一致收敛的子列上严格正、log-Lipschitz，物理一阶矩一致可积，且原离散 mark 熵满足
\(H(\omega)=3\log R+O(1)\)。

旧 positive pin remainder
\(P_X=\sum_iw_i[-\kappa_3(X\mid\sigma_i=+)]\)
的归一 marks 也有相同 volume density 上界；其尾界仍须保留 \(K_X/P_X\)。两自旋解析式说明 \(P_X^{1/4}\) 不具有所需 Minkowski 性，故不能把上面的 tail proof 无条件复制给它。所有 single-mark 空间界均不意味着两个 marks 宏观分离，也不提供 total defect 正下界。

### 原 Poisson dilation 的显式正 Lévy 核与宏观跳预算

完整推导：[symmetry-05.md](../work/symmetry-05.md)。

本轮从 Bessel quotient 的 slit-plane resolvent 推出显式正核

\[
\boxed{
n_\alpha(y)=\frac1{\pi^3|y|}
\int_0^\infty
\frac{v e^{-v|y|}}{J_\alpha(v)^2+Y_\alpha(v)^2}\,dv>0.
}
\]

它在短距离为 \(\asymp |y|^{-4}\)，在远距离为
\(\asymp |y|^{-3-2\alpha}\)，log-radius 的核为
\(n_{\alpha,r}(y)=r^{-3}n_\alpha(y/r)\)。
有限 radius mixture 同时得到完整无限可分表示，没有把 Fourier quotient 的正值当作概率核证明。

原 lattice source 的中心 cell 平均满足精确空间 Dirichlet 公式

\[
\mathcal P_{\mathcal F}
=d\Delta\overline{\mathcal F}
-r\partial_r\overline{\mathcal F}
=\int \mathfrak e_{\mathcal F}(y)n_{\alpha,r}(y)\,dy,
\]

其中 \(\mathfrak e_{\mathcal F}\) 是真实正插值源下的 symmetrized Bregman energy，signed source difference、中心积分和 symmetric compensation 均保留。
Poisson source 的点态对数梯度控制与非负坐标 Hessian 支付

\[
\boxed{
\mathcal P_{\mathcal F}^{|y|<\varepsilon r}
\le C\varepsilon\overline{\mathcal F},\qquad
\mathcal P_{\mathcal F}^{|y|>Lr}
\le C L^{-2\alpha}\overline{\mathcal F}.
}
\]

这里归一的是原 \(\mathcal F\)，不是未知的 total production；因此不隐藏正 floor。原 nearest-neighbor DLR 还给每个固定 mesh、每个非空宏观 annulus 上的严格正 production，但该证明的强度可以随 mesh 增长，未给 uniform coercivity。

将第五批 conditional relative resolvent 插入每个正 source segment 后，完整 signed spatial production 分解为正条件余项与已支付误差：

\[
0\le\mathcal P_{F_p}^{A}
-\mathcal P_{p}^{\mathrm{cond},A}
\le
C_p(a/r)^{(p-2)/2}\overline V^{p/2-1}
\mathcal P_V^{A}.
\]

原固定纯幂参数下还可使用
\(C_p(a/r)^{(1-\Delta)(p-2)}\mathcal P_V^A\)。
实际磁场随插值参数改变，未替换成端点场。新的 mark 空间界与这里的 jump-length 空间界控制不同变量，合并使用时仍需真正的 collective lower response。

### 双中心树源的全强度预算与一个严格的深度障碍

完整推导：[retained-response-05.md](../work/retained-response-05.md)。

在有限自由零场铁磁树上，允许正源支持在两个相邻中心及各自任意多个相邻叶子，观察遍及原整棵树。原 \(M,A,C\) 保持不变。在 \(\|M\|_{\rm op}\le1\) 下，

\[
\boxed{\operatorname{Var}(m_t)\le64t^2A\qquad(t\ge0).}
\]

弱段保留两个相关中心的真实 output mixture 和 reciprocal density，全部共享坐标项均纳入。强段把中央源项独立保留，仅在其上界侧透露一个中心；另一侧的 biased output density 由中央边系数支付。最终保留
\(\operatorname{Var}(m_t)\le(t+12t^2)A\)，与弱段在 \(t=1/16\) 拼接。常数不随两侧叶子数、观察数或外侧树大小增长。

另一方面，拟将特殊 odd root-to-source 线性预算直接迭代到任意树深度的做法，已有严格反例：每边 \(\rho=1/2\) 的原路径、\(u_j^2=3/5\)、固定 \(t=20/3\)，仍满足原 \(M\le I\)，但实际 odd response 与拟议 root-weighted budget 的比至少为

\[
\frac9{64(n+1)}\left(\frac{49}{40}\right)^n\to\infty.
\]

此例的原源是单自旋，故 even response 恒为 1；它没有反驳目标 even \(A\)-bound。它精确排除了证明中一条无法跨深度照搬的辅助估计。

### 并行来源的地位

只读采用 session-2 的实际 block-flow residual bound 与无条件
\(\chi_R\ge cR^{4/3}\)，具体原稿及 theorem/formula 位置已在 normalization-05 列出。旧 pinned-GHS decomposition 继续署名冻结 Phase 1，未将 session-2 的重新表达再计作新结论。

session-2 的 current-pressure 作者推导还排除了有界 \(h^{4/3}\) pressure amplitude，并把原题若成立时的候选指数限制为
\(1/2<\Delta<3/4\)。本轮完整读其证明与输入边界作路线衔接；本批新 source-transfer 与 spatial-localization 估计不依赖该排除，仍在原题整个 \(1/2<\Delta<1\) 区间成立。其限制不构成对原存在性命题的否定。


## 第七批：真实 pin 响应捕获、正块源传递与完整联合几何

### 实际 pin 余项与总四阶缺陷的相对关系

完整推导：[magnetic-localization-04.md](../work/magnetic-localization-04.md)，(PC1)–(PC55)；强增长的 profile transfer 见 [normalization-06.md](../work/normalization-06.md) §10。

对实际正源 \(X=\sum_iw_i\sigma_i\)，记
\[
V=EX^2,\qquad K=-\kappa_4(X),\qquad
g_i=E[X\sigma_i],\qquad S=\sum_iw_i g_i^3,
\]
\[
P_{\rm pin}=\sum_iw_i[-\kappa_3(X\mid\sigma_i=+1)].
\]
继承的精确正分解为 \(K=2S+P_{\rm pin}\)。本批把两个输入层次分开：

* **仅用已采用的两点输入。** 旧的 conditional Schur 不等式给
  \(P_{\rm pin}\ge2S-4\mathcal T\)，其中
  \(\mathcal T=\sum_{ij}w_iw_jg_i g_jG_{ij}^2\)。
  原临界 infrared bound、\(\chi_R\ge cR^{4/3}\) 和 MMS 固定倍数比较给
  \(\mathcal T/S\le C\chi_R^{-1/2}\le CR^{-2/3}\)。
  对完整 Poisson 源与固定紧支撑正 profile，因此有
  \[
  \boxed{P_{\rm pin}/K\ge\tfrac12-CR^{-2/3},}
  \]
  覆盖全部充分大实尺度、fractional centers 和任意正幅度。
* **再采用冻结 Phase 1 已有四阶增长。** Gaussian 原稿早已证明
  \(R^{3/4}\log(2+R)B_G(R)\to\infty\)。
  本批通过 Gaussian mixture、正 tensor 比较、Gaussian 四标记尾与乘法相位误差，将其迁移到上述 Poisson 和 compact profiles：
  \[
  R^{3/4}\log(2+R)B_R\to\infty,\qquad B_R=K_R/V_R^2.
  \]
  结合已付的 \(\sup_i g_i^2/V_R\le C/R\)，得到更强结论
  \[
  \boxed{
  \delta_R:=2S_R/K_R
  \le C/(RB_R)
  =o(R^{-1/4}\log(2+R)),
  \qquad P_{{\rm pin},R}/K_R=1-\delta_R\to1.
  }
  \]
  原 Gaussian 增长是旧输入，本批新增的是明确的 profile 迁移和实际响应推论；没有把旧下界重新计作成果。

由此，完整 symmetric 四标记概率与实际 ordinary-pin 四标记概率满足精确正混合
\[
\Pi_R=(1-\delta_R)\Pi_R^{\rm pin}+\delta_R\mathsf G_R,
\]
其中 \(\mathsf G_R\) 是归一化的 regression tensor。因此
\[
\boxed{d_{\rm TV}(\Pi_R,\Pi_R^{\rm pin})\le\delta_R\to0.}
\]
两者具有相同的联合及相对坐标子序列极限；pinned law 的四标记置换对称性在极限恢复。有限尺度仍区分 root 与 leaves，未声称 root–leaf PSD。

### 固定强度窗口中的实际条件预算与空间定位

仍见 magnetic-localization-04，(PC4)–(PC5)、(PC32)–(PC46)、(PC54)–(PC55)。

先将实际 broad source 按其方差归一化。对原条件协方差余项 \(Q_i(t;X,X)\) 和原相对逆协方差余项 \(\mathsf R_t\)，在全部充分大实尺度有
\[
\boxed{
Kt/32\le\sum_iQ_i(t;X,X)\le Kt,\qquad 0<t\le1/2,
}
\]
\[
\boxed{
Kt^2/16\le\langle X,\mathsf R_tX\rangle_0
\le e^{t^2}Kt^2/2.
}
\]
第一项测试原 \(X\)，第二项的积分仍测试 covariance-transported
\(\mathsf C_t^{-1}X\)，二者未混同。任意固定 \(T>0\) 都有
\(\langle X,\mathsf R_TX\rangle_0\asymp_T K\)。

新增的正源 mixed-deficit 估计为
\[
\operatorname{Var}_0X_v-\operatorname{Var}_{tu}X_v
\le\tfrac43t^2\sqrt{K(u)K(v)},\qquad u,v\ge0.
\]
结合正 semidefinite covariance deficit 和旧 \(K^{1/4}\) Minkowski，可对真正的 strength-integrated \(Q_i\) 作相对空间估计。设
\[
N_T=\int_0^T\sum_iQ_i(t)\,dt,\qquad
\Xi_{R,T}(dt,dx)=N_T^{-1}\sum_iQ_i(t)\,dt\,
\delta_{(i-c)/R}(dx).
\]
则 \(N_T\asymp KT^2\)，且对 Poisson profile
\[
\Xi_{R,T}(|x|>L)\le C_sL^{-2\alpha},
\qquad
\Xi_{R,T}(E/R)\le C_s\min\{1,(|E|/R^3)^{1/4}\}.
\]
把空间原子铺到各自小格后，空间边缘满足
\[
\widehat\Xi_{R,T}(A)\le C_s|A|^{1/4}.
\]
其子序列空间极限绝对连续；这没有宣称整个 space–strength 联合律绝对连续。强度边缘密度与 \(t/T^2\) 双边可比。因此固定比例的实际响应位于一个固定宏观区域与一个离开零的固定强度窗口中，所需空间和强度 cutoff 均不依赖 \(K\) 的大小。

采用上节的更强旧增长后，regression 部分的相对质量还趋零：
\[
\sum_iQ_i(t)/[-p'''(t)]\to1
\]
在任意固定 \(0<t\le T<\sqrt6\) 上一致；对任意固定 \(T>0\)，
\[
N_T/[1-p''(T)]\to1,\qquad
\frac{\langle X,\mathsf R_TX\rangle_0}
{\langle X,(\mathsf C_T^{-1}-I)X\rangle_0}\to1.
\]
这些是分别对应原 conditional response 与 transported response 的比较，没有将两种预算相等化。

对 session-2 的 pressure-length bump
\[
R(h)=P(h)^{-1/3},\quad
A(h)=P(h)/h^{4/3},\quad A_*(h)=\sup_{s\ge h}P(s)/s^{4/3},
\]
采用其已经证明的 \(v_h\le C_\psi\) 与
\(K_h\ge cA(h)^{-5}A_*(h)^{-7}\)，本批得到
\[
P_{{\rm pin},h}\ge cA(h)^{-5}A_*(h)^{-7},
\]
\[
\boxed{
\int_{T_\psi/2}^{T_\psi}\sum_iQ_i(t;X_h,X_h)\,dt
\ge c_\psi A(h)^{-5}A_*(h)^{-7}.
}
\]
源的物理支撑和强度区间都固定。精确 global records \(A=A_*=L\) 上的下界是 \(c_\psi L^{-12}\)，不再需要先前 regression subtraction 的额外 \(R(h)\ge CL^3\) 条件。此删除既可由本批两点推导实现，也可在 profile transfer 后用更强旧增长实现。它仍随 amplitude 退化，不是宏观非高斯 floor。

### 完整正块源、分数阶 production 与实际 Lee–Yang 根谱

完整推导：[normalization-06.md](../work/normalization-06.md)，(L1)–(L60)。

一般 centered sub-Gaussian 变量 \(X,Z\) 的共同 variance proxy 为 \(A\)，差的 proxy 为 \(\varepsilon^2\) 时，完整 even Mellin 泛函满足
\[
|\mathfrak F_p(X)-\mathfrak F_p(Z)|
\le C_p\varepsilon A^{(p-1)/2},\qquad 2<p<4.
\]
近零四阶界与大强度二阶界同时支付方差补偿与全部积分尾。一般情形对 \(\varepsilon\) 的一次依赖由单自旋缩放例子达到；没有假定 conditional centering。两个正 Ising 源之间的同阶估计已由旧 N19 蕴含，稿件明确保留这一归属。

本批应用采用 session-2 已有的 **完整正线性 block average**
\[
Z_{a,m}(f)
=ca^{3-\Delta}\sum_B\bar f_B\sum_{x\in B}\sigma_x,
\]
保留 separator 自旋的源贡献。既有 Neumann flow 给出
\[
\boxed{
|\mathfrak F_p(X_a(f))-\mathfrak F_p(Z_{a,m}(f))|
\le C_p\ell^2a^{p(1/2-\Delta)}.
}
\]
取 \(\ell\asymp a^\theta\)、\(2\Delta-1<\theta<1\)，覆盖原题全部 \(1/2<\Delta<1\) 和全部固定 \(2<p<4\)，不改变固定 \(c,\Delta\)，也不需要先假设 variance proxy 有界。选择 \(\theta=\Delta\) 时误差指数为
\(p/2-(p-2)\Delta>2(1-\Delta)>0\)。

完整 block map 保持正 source cone，并与既有 Poisson 概率混合核严格交换。因此原源与块源的 finite-radius Jensen productions 都非负，其差具有上述趋零误差。没有将 translated block sources 变成同一个 aligned source，也没有对有限 radius 加性误差求导。

各自按真实方差归一化后，既有 \(\chi_R\ge cR^{4/3}\) 给
\[
|\mathfrak F_p(X)/V_X^{p/2}-\mathfrak F_p(Z)/V_Z^{p/2}|
\le C_pa^{-1/3}\ell^2.
\]
实际 normalized Lee–Yang 根概率进一步满足
\[
\boxed{
W_1(\rho_{X_a},\rho_{Z_{a,m}})
\le C[\log(1/a)]^{-1/2},
\qquad \theta>1/6.
}
\]
证明由真实 MGF 的复圆盘比较、Cauchy 系数估计与 Bernstein 多项式给出，属于两个有限 mesh 实际根谱的定量比较。两者仍可一起趋向 Gaussian 根谱 \(\delta_0\)，且根谱不含绝对幅度。

删除 separator 源会额外产生 \(a/\ell\) 误差，即
\[
C_pa^{p(1/2-\Delta)}(\ell^2+a/\ell),
\]
现有界不足以支持整个候选区间的同一结论。主结果保留完整正源。

### 完整四标记几何、共同中心核与 record-scale 相对分离

完整推导：[symmetry-06.md](../work/symmetry-06.md)，(J3)–(J57)。

固定对 PSD 的 mixed-source Cauchy–Schwarz 与旧 Poisson norm-tail 给任意指定标记集合 \(I\) 的联合尾：
\[
\Pi_R(|x_j|>L_j\ \forall j\in I)
\le A_s^{|I|}\prod_{j\in I}L_j^{-2\alpha}.
\]
因此每坐标指数 \(q_j<2\alpha\) 的全部 product moments 一致有界且一致可积；球面无穷远极点的多标记 simultaneous contact 也有相应乘积代价。以上覆盖全部实尺度，无需 \(B_R\) floor。

条件于相对位移 \(d_j=(i_j-i_1)/R\)，共同中心具有明确密度
\[
q_d(a)=
\frac{\prod_{j=1}^4(1+|a+d_j|^2)^{-s}}
{\int_{\mathbb R^3}\prod_{j=1}^4(1+|b+d_j|^2)^{-s}\,db}.
\]
离散 normalizer 与连续值的误差为 \(1+O(e^{-b_sR})\)，对所有相对位移统一；这是归一化前的乘法控制。每个完整联合子序列极限因此分解为
\[
\pi(dd_2\,dd_3\,dd_4)\,q_d(a)\,da.
\]
新增的 Dirichlet–Student 正混合给
\[
\operatorname{Cov}_{q_d}(a)\succeq(8s-5)^{-1}I_3,
\qquad
H(\Pi_R)=H(\text{relative tuple})+3\log R+O_s(1).
\]
已支付的是三维共同中心；九维相对律仍待控制，不能据此声称十二维联合绝对连续。共同中心的任意固定阶 translation Ward 公式还允许任意 bounded relative insertion，误差保持指数小；没有升级为 dilation 或 SCT Ward 公式。

另一方面，冻结 Phase 1 已有 Gaussian record theorem 与 finite-block contraction，经本批明确迁移后，在同一正 logarithmic-density 的尺度集合上，对任意 \(0<\gamma<59/12\) 得
\[
\Pi_R^P\!\left(\min_{m<n}|x_m-x_n|\le\varepsilon\right)
\le C_{s,\gamma}\varepsilon^{\gamma/3}.
\]
由此原四阶球面角平均在这些 record scales 上满足
\(0\le\eta_R\le1-c_{s,\gamma}\)。没有得到相对于
\(\Delta/(3s)\) 的选角符号，也没有把 record-scale 分离改写成全尺度分离。

本批 \(d_{\rm TV}(\Pi_R,\Pi_R^{\rm pin})\to0\) 把全部 bounded joint、relative、angle 测试及已经支付一致可积的 subcritical product moments 接到真实 pin law；二者极限的置换对称性一致。有限尺度 root–leaf 角只有
\(-2\delta_R\) 的下界，非负叶–叶角仍由 pinned graph 的已有 PSD 支付。

### 真实局部条件律的面积阶信息与 moment fiber 符号障碍

完整推导：[retained-response-06.md](../work/retained-response-06.md)，(BI3)–(BI39)。

对原临界 cubic interior \(I=\{1,\ldots,m-1\}^3\)，相邻 separator \(S\) 有 \(N=6(m-1)^2\) 个自旋。令 \(T\) 是固定次数以下的内部 polynomial moments，则
\[
\boxed{
I(\sigma_S;\sigma_I\mid T)\ge\kappa_\beta N-H(T)
\ge\kappa_\beta N-C_k-c_k\log m,
}
\]
\[
\kappa_\beta=\tfrac18e^{-44\beta}\sinh^2(2\beta)>0.
\]
证明在 ordinary spin pins 下用两自旋 DLR、有限能与 FKG 得统一的相邻 covariance 下界，再用互信息链式法则累计；矩条件之后只扣除 \(H(T)\)，没有错误地继续调用 FKG。

对任意可能随机化的边界编码 \(R\)，满足
\(\sigma_I-(\sigma_S,T)-R\)，设
\[
L_m=[\kappa_\beta N-H(T)-I(\sigma_S;R\mid T)]_+.
\]
任何完整 interior posterior decoder \(Q_{R,T}\) 都满足
\[
E D(\pi_{S,T}\Vert Q_{R,T})\ge L_m,\qquad
E\|\pi_{S,T}-Q_{R,T}\|_{\rm TV}\ge L_m/(16\beta N).
\]
所以固定次数块矩加 \(o(m^2)\) 信息成本不能准确重建完整微观 posterior。TV 下界先对真实 mixture posterior 使用边界 Hamiltonian 的 bounded likelihood ratio，再以凸性和 triangle inequality 转给任意 decoder；没有从 KL 下界直接反推 TV。

同一组 source approximation 中，separator 场贡献可以趋零，而剩余完整 posterior 信息仍按面积增长。这不排除只保留指定连续观测的有效描述。

此外，实际 \(2^3\) interior cube、全 plus separator、固定内部磁化 \(T=-6\) 给一个完全解析的 constrained-fiber 反例：唯一 plus 的位置均匀，对任意选定 one-site 正源，
\[
\boxed{\kappa_3=21/32>0,\qquad \kappa_4=77/128>0.}
\]
稿中还给 \(m=4\) dyadic 版本。故即使全 plus 边界也不能把 GHS/负四阶符号直接分配给 exact moment fibers。原 ordinary plus pin 与未条件化正线性 block source 的不等式保持有效。

### 本批来源与完成边界

本批完整采用的新增并行输入是 session-2 在固定 \(\texttt{df84fb4}\) 的 pressure-length、local-pressure-response，以及 agent 所用的完整 separator-flow / separator-observables 原稿；具体 blob 和公式在各新稿列明。Frozen Gaussian growth、record theorem、projection/Loewner 序均保持既有归属。本批完成的是原模型中的新推导与应用，没有开展独立复核或数值搜索，也未声称文献优先权。

发布准备期间远端还新增了 session-2 的 \(\texttt{c2e894f}\)。本批在包含该提交的树上保留其全部内容；其中新稿未被当作本批定理的未经读取输入。全部写入继续限于 session-1。

## 第八批：反射切面的边界代价与实际非高斯预算的相对保留

### 反射 odd covariance 支付显式边界项

完整推导：[magnetic-interface-01.md](../work/magnetic-interface-01.md)，(RC1)–(RC42)。

本批只读接入 session-2 的 bond-response，针对其尚未支付的边界代价换用一个精确的切割路径：自由矩形盒子逐坐标沿中间反射面切开，再对 dyadic 盒子层级求和。每一步保留真实 weakened graph。

令 \(G_s\) 是桥键耦合为 \(s\beta_c\) 的零场协方差，\(q_e=\mathbf e_x-\mathbf e_{\theta x}\) 是跨切面的差源。对反射 odd 源 \(Z\)，协方差满足 \(g_{\theta x}=-g_x\)。旧的任意 signed 第四形式投影不等式因此给
\[
-\partial_s(G_s|_{\rm odd})
\succeq\frac{\beta_c}{2}
\sum_{e\ {\rm crossing}}|G_sq_e\rangle\langle G_sq_e|.
\]
在 odd 子空间上取 trace 后，右侧积分被
\(\sum_{x\in H}G_1(x,\theta x)\) 控制。恢复后的自由盒子可以用原齐次临界 \(G_\infty(x)\le C/(1+|x|)\) 支配；按到切面的深度求和得到
\[
\boxed{
\int_0^1\sum_{e\ {\rm crossing}}\|G_sq_e\|_2^2\,ds
\le C\,|\text{face}|\,\log(2+\text{width}).
}
\]
没有对 weakened covariance 直接赋予齐次 Fourier infrared multiplier。稿件还给出 odd covariance 的真实 surface-resolvent 上界，以及非负反射对称外场的 ghost-spin 版本。

有限图磁场 inverse decomposition 随后给显式切面代价
\[
a_\Lambda(h)\le C P(h)\,|\text{face}|\log(2+\text{width}).
\]
逐坐标切割每个 dyadic parent cube 后，各项严格正且 free energies 精确 telescope，得到
\[
\boxed{
P(h)-\frac{F_L^{\rm f}(h)}{L^3}
=\mathcal A_L(h)+\mathcal K_L(h),\qquad
0\le\mathcal A_L(h)\le C P(h)\frac{\log(2+L)}L.
}
\]
两部分都是单独收敛的真实有限盒子正和。在压力长度 \(L\asymp P(h)^{-1/3}\) 上，显式项相对 \(P(h)\) 消失。剩下的是指定反射切割图上的 collective term \(\mathcal K_L\)，不是另一个未命名的边界误差。

发布前读取的并行 interface-gradient 已用公开 switching 证明逐点反射平方界。将其用于这里的有限单平面切割，也能导出完整的 scalar gradient budget；无需为该标量结果采用 signed projection。更强的 odd operator/resolvent 与正 inverse 分解继续保留原 signed 输入。这个衔接不声称解决了并行周期多平面路径自身的远 normal tail。

并行 interface-current 的 near-insertion 定理同样适用于这些有限矩形图。以 \(r(t)=\lceil P(t)^{-1/6}\rceil\) 分开磁插入后，本批 dyadic 求和给另一精确正分解
\[
P(h)-F_L^{\rm f}(h)/L^3=\mathcal N_L(h)+\mathcal T_L(h),
\qquad \mathcal N_L(h)\le C P(h)^{2/3}/L.
\]
因此
\[
|\mathcal K_L-\mathcal T_L|
\le CP(h)^{2/3}/L+CP(h)\log(2+L)/L.
\]
在 \(L\asymp rP(h)^{-1/3}\) 上，剩余 collective 与 far-insertion 预算相差至多 \(C/r+o(1)\) 倍压力。RC41–RC42 将远处项写成具体的 dyadic、field-integrated current-deletion survival 预算，保留 weakened-interface 的磁化衰减与 ghost-free cluster 的删除条件。其所需上界仍未证明。

一个尚未证明、但足够推进的目标是
\[
\sum_{j\ge1}2^{-j}\overline K_{2^jL}(h)
\le C_*P(h)^{2/3},
\qquad L\ge P(h)^{-1/3},
\]
其中 \(\overline K_\ell\) 是稿中定义的三组矩形切面的 collective response 平均。它比逐尺度统一界更弱；若成立，则固定大物理盒子有压力和方差正下界，并在既有 endpoint records 上经 Lee–Yang 下界得到非高斯 tangent。**这一 collective 假设仍未支付。**

另将 base free-box pressure 与各 dyadic 增量归一化，得到精确概率 \(\omega_{h,L}\)，其累积分布为
\[
\omega_{h,L}(\{0,\ldots,J\})
=\frac{F_{2^JL}^{\rm f}(h)}{(2^JL)^3P(h)}.
\]
若原 pressure-normalized 场在所有固定正 bump 上坍缩，则该概率必逃向无穷大的 dyadic index；显式项总质量趋零，逃逸只能由 collective 部分承担。旧长度 \(M(h)^2/P(h)\) 仍控制其远尾，但未被变为固定物理长度。这准确定位了剩余尺度问题。

### 完整正块源相对保留整个非高斯预算

完整推导：[normalization-07.md](../work/normalization-07.md)，(RS1)–(RS46)。

对固定非零非负 \(C^1\) profile，若
\[
|f(u)|+|\nabla f(u)|\le C_f(1+|u|)^{-\eta},\qquad\eta>3,
\]
令 \(w_i=bf((i-c)/R)\)，\(v=B_mw\) 为完整正块平均，\(\ell=m/R\)。本批构造真正的整数平移概率 \(\pi_R\)，逐项证明
\[
\boxed{|v-w|\le C_f\ell\,(\pi_R*w).}
\]
固定 positive core 覆盖可和导数包络，支付了 compact support 边界和整数取整；对实中心、正幅度和任意整数 block alignment 一致。这覆盖 Gaussian、Poisson 与所有非零非负 Schwartz profiles。

因此，对任意具有单调性、次可加性和整数平移不变性的正源 degree-one gauge，
\[
|N(v)-N(w)|\le N(|v-w|)\le C_f\ell N(w).
\]
应用旧的 \(V^{1/2},K^{1/4},F_p^{1/p}\) 定理后，方差、四阶缺陷及全部 \(2<p<4\) fractional functionals 的**相对误差**均为 \(O_f(\ell)\)，各自实际方差归一化后仍成立。主结果不需要 Binder 下界；原纯幂 mesh 中任意 \(\ell\asymp a^\theta\)、\(0<\theta<1\) 都可用。

对非齐次磁压缺陷
\[
\mathscr H_w(t)=t^2V(w)/2-\log Ee^{tW_w},
\]
本批使用真实 convex sublevel gauge，再以 Lee–Yang 径向弹性
\(2\le t\mathscr H'/\mathscr H\le4\) 支付强度变化，得到
\[
\boxed{
\sup_{t>0}\left|\mathscr H_v(t)/\mathscr H_w(t)-1\right|
\le C_f\ell.
}
\]
额外证明标量四阶导数界后，以中心二阶差分得到整个强度轴上的
\[
\boxed{
\sup_{t>0}\left|
\frac{V(v)-\operatorname{Var}_{tW_v}W_v}
     {V(w)-\operatorname{Var}_{tW_w}W_w}-1
\right|\le C_f\sqrt\ell.
}
\]
没有直接微分误差不等式，也没有把 scalar covariance deficit 等同于 inverse-remainder action。

完整四标记 law 和 \(V,K,F_p\) 的 normalized Euler marks 也有 \(O_f(\ell)\) 总变差误差。按 \(\lambda_j^2\) 而非 variance mass 归一化的 Lee–Yang 根概率
\[
\nu=\frac{\sum_j\lambda_j^2\delta_{2\lambda_j}}{\sum_j\lambda_j^2}
\]
在显式、确定概率弱收敛的 pressure-kernel metric 下同样有 \(O_f(\ell)\) 误差。这比较了小缺陷内部的完整概率质量。

再采用上批已署名的旧 Binder 增长，卷积包络支付变化中的 block profile 的 \(\eta_v\le C/R\)。原源与块源各自方差归一化后的真正 integrated ordinary-pin budgets 满足
\[
\boxed{
\sup_{0<T\le T_0}
\left|\mathcal N_{\rm block}(T)/\mathcal N_{\rm original}(T)-1\right|
\le C_{f,T_0}\left[\sqrt\ell+\frac1{RB_R}\right]\to0.
}
\]
fine-spin pinning 仍是原模型条件律；没有改成 block-moment fiber 上的 GHS。

稿件还保留通用 signed \(L^2\) 估计
\[
|\sqrt{K(Z)}-\sqrt{K(X)}|
\le\sqrt2\,\|Z-X\|_2(\sqrt{V(X)}+\sqrt{V(Z)}).
\]
仅用旧 Neumann 误差与 Binder 增长时它给 \(\theta>17/48\)；固定 profile 的上述卷积法更强，不受该阈值限制。有限 radius production 的误差仍相对于总 \(F_p\) 预算，未除以未知的小 production。

### 真正有限强度响应的三个空间标记与角度

完整推导：[symmetry-07.md](../work/symmetry-07.md)，(FJ1)–(FJ42)。

本批展开实际 \(Q_i(t;X,X)\) 的两条源腿，构造非负
\(q_{i;jk}(t)\,dt\) 联合测度，保留 pin、两条 source leaves 和 strength。其精确分解是
\[
c_{ijk}(t):=-w_iw_jw_k\kappa_t(\sigma_i,\sigma_j,\sigma_k)
=q_{i;jk}(t)+a_{i;jk}(t),
\]
三者逐项非负，\(c\) 完全 \(S_3\) 对称。积分后 \(c\) 的任意两个标记边缘恰为
\[
w_iw_j[G_{ij}-C_T(i,j)].
\]
上批 scalar capture 因此升级为完整联合总变差比较
\[
d_{\rm TV}(\mathbb Q_{R,T},\mathbb C_{R,T})
\le C\delta_R\to0.
\]
这恢复了有限强度联合极限的三个空间标记对称性；没有等同于零强度四标记 law。

正源 mixed covariance deficit 给任意两个标记限制集的乘积控制，继而得到所有空间边缘的 tightness、weak \(L^{4/3}\) 界和 pair-tail
\[
\mathbb Q(|\xi_a|>L,\ |\xi_b|>M)
\le C L^{-2\alpha}M^{-2\alpha}.
\]
加入 \(t/T\le b\) 时上界有额外 \(b^2\)。这些归一化空间界无需非高斯 floor。

利用已有四点 record set 的“全部四点在同一小块”估计，直接结合有限场 restricted-source square roots，本批得到
\[
\boxed{
\mathbb Q_{R,T}
\left(\min_{a<b}|\xi_a-\xi_b|\le\varepsilon\right)
\le C_{s,\gamma}\varepsilon^{\,2\alpha(\gamma-3)/(4\alpha+3)}.
}
\]
范围为 \(3<\gamma<59/12\)、\(R\in\mathcal E_\gamma\)、
\(0<T\le1/2\)、\(\varepsilon R\) 大于固定阈值，且对 fractional centers 一致。取 \(\gamma=4\) 时，既有 record set 的下对数密度至少 \(11/60\)。其联合极限由三个不同的宏观空间点承载。

因此原 scale-pressure-02 的**实际有限场 covariance-deficit angle** 满足
\[
\boxed{0\le\eta_R(T)\le1-c_{s,\gamma}}
\]
在这些记录尺度和强度范围上一致成立。实际 \(Q\) 的 leaf–leaf 角有限 mesh 精确非负；root–leaf 仅有 \(-O(\delta_R)\) 下界。没有达到临界选择阈值 \(\Delta/(3s)\)。

全部实尺度另有细尺度 collision 界：
\[
\mathbb Q(\min_{a<b}|x_a-x_b|\le h_R)\to0
\quad\text{if}\quad
h_R=O\!\left(R^{3/4}/[\log(2+R)]^{1/3}\right).
\]
这来自显式带 \(B_R^{-1}\) 的 GKS pair bound 和旧 Binder 增长，不是全尺度固定物理距离上的 no-contact。

### 真实条件预测器的连续观测误差降为二次残差

完整推导：[retained-response-07.md](../work/retained-response-07.md)，(TC1)–(TC53)。

取原源 \(X\)、实际 separator record \(Q\)，以及真实零源预测
\(P=E[X\mid Q]\)、残差 \(r=X-P\)。只假设整体次高斯界
\[
Ee^{sX}\le e^{s^2/2},\qquad
Ee^{sr}\le e^{\epsilon^2s^2/2}.
\]
不假设任何 moment fiber 的 GHS 或统一条件次高斯 proxy。

在原源实验 \(d\mu_\theta\propto e^{\theta X}d\mu\)、\(|\theta|\le T\) 下，观察 \(Y=X+\tau Z\)，其中 \(Z\) 为独立标准 Gaussian。使用同一个与未知 \(\theta\) 无关的 decoder
\[
Q\longmapsto N(P(Q),\tau^2),
\]
且保留真实 \(\mu_\theta^Q\) 边缘。原 joint law 与解码 joint law 的误差满足
\[
\boxed{
\chi^2
\le81T^2e^{9T^2}\frac{\epsilon^4}{\tau^2}
+32\sqrt2e^{T^2}\frac{\epsilon^4}{\tau^4},
\qquad \tau^2\ge8\epsilon^2.
}
\]
因此在 \(\tau^2\le1\) 时，KL 为 \(O_T(\epsilon^4/\tau^4)\)，总变差与 Hellinger 为 \(O_T(\epsilon^2/\tau^2)\)。这也控制观察 \(Q\) 与观察 \((Q,Y)\) 两实验的 Le Cam 距离；从后者投影到前者精确，从 \(Y\) 单独重建 \(Q\) 未被声称。

关键是先积分掉未观测细残差，再展开 Gaussian mixture 的 \(\chi^2\)。零源下 \(k=1\) 项由 \(E[r\mid Q]=0\) 精确消失；倾斜下完整保留
\[
A_Q=E[e^{\theta r}\mid Q],\qquad
d\mu_\theta^Q/d\mu^Q=e^{\theta P}A_Q/Z_\theta,
\]
并单独支付条件均值偏移。若保留完整 fine spins，Gaussian componentwise KL 仍只是 \(Er^2/(2\tau^2)\)，不会获得本批的二次总变差精度。

在原临界模型中，按真实方差归一化、取 \(m\asymp R^{1/2}\)，既有 flow/projection 输入给
\[
\epsilon_R^2=O(R^{-4/3}).
\]
选择明确消失的噪声方差
\[
\tau_R^2=R^{-7/12}\log(2+R)
\]
得到
\[
\mathrm{TV},\ \mathsf H,\ \Delta
=O_T(R^{-3/4}/\log(2+R))=o(B_R),
\]
\[
\chi^2,\ D=O_T(R^{-3/2}/\log^2(2+R)).
\]
范围是全部充分大实尺度，且对已知设计中心一致。最后的相对小量采用已署名的旧 Binder 增长；未把 variance normalization 当作原题所需固定纯幂 normalizer。

第四 Hermite 见证还给
\[
\mathsf H(\mathcal L(X+\tau Z),N(0,1+\tau^2))
\ge B_R/512.
\]
原 noisy source 与真实 noisy predictor 各自比较其准确匹配方差的 Gaussian 时，两种 Hellinger 缺陷之差至多 \(5\epsilon_R^2/\tau_R^2\)，故距离之比和平方距离之比均趋于 \(1\)。噪声与 mesh 同时消失是结论的一部分；这不推出未平滑 law 的 TV 比较，也不自动给 Gaussian TV 缺陷的相对等价。

### 本批来源、衔接与边界

root 完整读取 session-2 的 bond-response 与 pressure-adaptive-scale；两个并行分支分别完整读取 pin-response-density 与 separator-response。发布前又完整读取其新 interface-gradient 与 interface-current，采用的公开 reflected-square inequality 和 near-insertion bound 均明确署名并行单元。采用公式、blob、原概率对象及适用范围均列入新稿。已有 signed projection、inverse decomposition、positive-cone gauges、Gaussian Binder growth 和 record theorem 保持原归属；本批没有组织独立复核或数值搜索。

显式边界项已得到实际图上的控制；正块源与真实条件预测器则分别在其适用的观测层相对保留非高斯预算。它们尚未产生 collective interface 的上界或缺陷总量的正 floor。特别是标量连续观测的小总变差不能直接控制数量随尺度增长的全部 susceptibility modes；有限强度联合几何也不能代替相应概率质量。

## 第九批：终端场 current 时钟、正角向尺度预算与实际消元

### 界面生产的磁场方向不再需要未知的零端点控制

完整推导：[magnetic-interface-02.md](../work/magnetic-interface-02.md)，(TF1)–(TF42)。

令 \(\gamma_j(h)=f_{2^jL}(h)-f_{2^{j-1}L}(h)\) 为原反射路径的完整压力增量。GKS 给 \(\gamma_j'(h)\ge0\)，据此构造真实的联合概率 \(\mathbb W_{h,L}\)：其尺度边缘仍是上轮的正 dyadic 预算，而磁场边缘精确为
\[
\boxed{
\mathbb W_{h,L}([0,u]\times\mathbb N_0)=\frac{P(uh)}{P(h)},
\quad
u^2\le\frac{P(uh)}{P(h)}\le u,
\quad
u\le\frac{hM(uh)}{P(h)}\le2.
}
\]
由此，整个 \(0<t<\lambda h\) 区间在全部切割尺度上的边界生产至多为 \(\lambda P(h)\)。非塌缩的充分判据可以只要求控制某个固定 \(0<\lambda<1\) 下的最后一段场 \([\lambda h,h]\)。该区间所有压力长度均与 \(R_P(h)=P(h)^{-1/3}\) 可比，无需再把很小中间场的巨大压力长度塞入当前盒子。

若压力归一化场沿某序列对所有固定紧支正源塌缩，则对每个固定尺度索引 \(J\)，至少 \(1-\lambda\) 的联合生产质量必须留在 \(t/h\in[\lambda,1]\)，同时逃向 \(j>J\)。这支付的是**磁场方向的紧性**；未支付空间尺度方向的紧性。

对一个实际反射桥键 \(e=\{x,y\}\)，两端均值相等，记为 \(m_e(t)\)。用实际 connected susceptibility 定义
\[
\pi_{x,t}(z)=\frac{C_t(x,z)}{\partial_t m_x(t)}.
\]
把 session-2 已有的精确 current-deletion identity 对 \(z\) 用该概率平均，得到
\[
\boxed{
\sum_{z\notin N_e(\rho)}
\operatorname{Cov}_t(\sigma_x\sigma_y,\sigma_z)
=\overline d_e(\rho,t)\,\partial_t[m_e(t)^2].
}
\]
其中 \(\overline d_e\in[0,1]\) 同时保留 far insertion 的真实概率和 fresh deleted-graph magnetization ratio。新的时钟为 \(d[m_e^2]\)，积分自带有限总质量；未再以 \(dt/t\) 上界替代，也未取 insertion site 的 supremum。

令 \(\mathcal B_L^\partial(h)\) 是明确 dyadic 切面平均的 endpoint 磁化平方，\(p_{h,L}^{\lambda,\rho}\) 是相应真实 clock/current 概率下的终端场远端存活事件。则有精确等式
\[
\boxed{
\mathcal T_L^{\lambda,\rho}(h)
=\frac{3\beta_c}{L}\mathcal B_L^\partial(h)
                              p_{h,L}^{\lambda,\rho},
\qquad \mathcal B_L^\partial(h)\le M(h)^2.
}
\]
\(\mathcal B_L^\partial\) 是边界磁化平方预算，不是 Binder 缺陷。near insertions 在固定 \(\rho\) 下的代价为
\[
\mathcal N_L^{\lambda,\rho}(h)
\le C\frac{\rho^2}{L}[P(h)-P(\lambda h)].
\]
因此取 \(\rho=\lceil P(\lambda h)^{-1/6}\rceil\) 后，尚未证明的具体充分目标变为
\[
\boxed{
\mathcal B_L^\partial(h)p_{h,L}^{\lambda,\rho}
\le C_*P(h)^{2/3},
\qquad L\ge\lambda^{-2/3}P(h)^{-1/3}.
}
\]
它只要求一个实际联合平均。若支付，则固定充分大的 \(r\) 下，\(L=\lceil rR_P(h)\rceil\) 的 free-box pressure 占 bulk pressure 的正比例；旧 endpoint records 随后给非高斯 tangent。这个 survival 上界仍开放。

此外，大 dyadic 尺度和 \(s\) 接近 \(1\) 的窄区间均有明确误差。接入并行 session-2 的已付 weak-coupling budget 后，剩余积分可以限制到有限个盒子、\([\lambda h,h]\)、\(s\in[\kappa/\ell_j,1-\delta_h]\)，而删去部分的总压力误差至多
\[
\left[\lambda+C\rho^2/L+2\varepsilon+C'\kappa\right]P(h).
\]
\(\delta_h\) 可以趋零，最大盒长仍可达到旧的 \(M(h)^2/P(h)\) 长度；没有把它们改称固定 subcritical gap 或压力尺度 tightness。

来源关系已明确：并行 `interface-survival.md` 同时支付了按尺度选取的小场区间、weak band、strong strip 和 large-scale tail，并保留 covariance-weighted far integral。本稿不重计这些共同结论；其增量是联合 field marginal、固定场比例截断、精确 \(m_e^2\) clock 及与并行 weak-band 支付的结合。

### Even 反射反馈：把半边界磁化传到完整切面响应

完整推导：[interface-boundary-01.md](../work/interface-boundary-01.md)，(HB1)–(HB30)。

上批 odd sector 控制反射差源；本批对均匀磁场所属的 even sector 给出不同方向的比较。令 \(C_{H,h}\) 为实际孤立半图在场 \(h\) 的 connected covariance，桥耦合为 \(sJ\)，\(F\) 为半图的桥端点集合。自由 ghost 中采用中心化 signed linear source \(\widetilde Z=Z-\langle Z\rangle_h\tau\)，旧 two-pin projection 得
\[
\partial_s C_{s,h}^+
\preceq C_{s,h}^+
\operatorname{diag}_F\!\left[J\frac{1-\rho_x(s,h)}{1+\rho_x(s,h)}\right]
C_{s,h}^+,
\]
\[
\boxed{
(C_{s,h}^+)^{-1}
\succeq C_{H,h}^{-1}-\frac{1-e^{-2Js}}2P_F.
}
\]
\(\rho_x\) 是实际桥两端的 raw correlation。所有逆矩阵均为有限图对象；只有右侧正定时才取逆上界。

定义
\[
q_h=J\|C_{H,h}|_{F\times F}\|_{\rm op},\qquad
B_0(h)=J\sum_{x\in F}m_{H,h}(x)^2,
\qquad Q_J=\frac{2J}{1-e^{-2J}}.
\]
GHS 的逐项磁化导数与非负向量点乘后，给出边界平方磁化的闭合反馈界，从而证明
\[
\boxed{
q_h\le\bar q<Q_J
\quad\Longrightarrow\quad
\Delta_1(h)\le C(J,\bar q)B_0(h).
}
\]
这里 \(\Delta_1\) 是完整恢复切面的磁压增量，保留实际半图的场 \(h\) 磁化。没有把 Loewner 序用成逐项序。

仅有 \(q_h\le Q_J\) 而无固定 gap 时，还得到
\[
B_s\le B_0(1-s)^{-\gamma_J},\qquad \gamma_J=2e^{2J}.
\]
将其与末端 strip 的原 \(JA M(h)^2\) 界优化，若 \(b_H^2=|F|^{-1}\sum_Fm_{H,h}^2\)，则
\[
\Delta_1(h)
\le\frac{J|F|}{\gamma_J-1}
\left[\gamma_J M^{2-2/\gamma_J}b_H^{2/\gamma_J}-b_H^2\right].
\]
这提供了 \(s\uparrow1\) 的明确退化率，以及可接入上一节 cutoff 的半边界衰减机制。

该谱条件不能普遍忽略：对每个 \(\bar q>Q_J\)，稿中构造两个配对的有限 Curie–Weiss 半图，使全部实际 \(q_{N,h}<\bar q\)，但 \(\Delta_{N,1}(h)/B_{0,N}(h)\) 随 \(N\) 无界。Hubbard 积分给出完整证明，没有数值扫描。另有确切四自旋例子显示 \(\log\) bridge ratio 对 \(\tanh(sJ)\) 可局部严格凸，不能用未经证明的凹性外推初始响应。这些是普遍有限铁磁图的机制边界，未被当作原临界三维模型的反例。

对真正临界半盒，\(q_h\) 的尺度一致谱界和 \(b_H(h)\) 的衰减仍开放。若额外支付 \(q_h\le\bar q<Q_{\beta_c}\) 及 \(b_H^2\le CP(h)^{2/3}\)，则 HB20–21 会控制整个 cut pressure 及其 far-current 部分；当前没有假定这些条件已成立。

### 正角向尺度预算：未来窗口现在有已付尾界

完整推导：[symmetry-08.md](../work/symmetry-08.md)，(AB1)–(AB43)。

保留原固定幂源 \(w_{R,\zeta}=c2^sR^{-s}p((i-\zeta)/R)\)、\(s=3-\Delta\)，以及已有 \(2<p<4\) 的 \(F_p\) 与 \(N_p=F_p^{1/p}\)。本批构造全强度正联合律
\[
d\mathbb C_{p,w}(t,i,j,k)
\propto t^{2-p}[-w_iw_jw_k\kappa_{tw}(\sigma_i,\sigma_j,\sigma_k)]\,dt.
\]
总质量精确为 \(c_p p(p-1)(p-2)F_p\)，pair marginal 为归一化 \(F_p\) Hessian，one-mark marginal 为已有的 \(\nu_p\)。pair PSD 给
\[
e_p=E_{\Pi_p}(U_i\!\cdot U_j)-|E_{\nu_p}U_i|^2\ge0.
\]
这是中心化的 pair energy，与原固定场角 \(\eta_R(T)\) 不同。

已有 hyperbolic subsolution 恒等式右端可精确解释为
\[
(\Delta_H+s\Delta)N_p=s^2(p-1)N_pe_p.
\]
旧 Hessian/Schur 和 hyperbolic inequality 保留原归属。本批新推导从该原等式得到正的一阶尺度预算。令 \(\ell=\log R\)，\(\bar n_p\) 为 \(N_p\) 的分数中心平均，\(\bar e_p\) 为 \(N_p\)-加权的中心平均角能量，
\[
\mathcal P_p=\Delta\bar n_p-\bar n_p',\qquad
b_p=\mathcal P_p/\bar n_p.
\]
则
\[
\mathcal P_p'-s\mathcal P_p=-s^2(p-1)\bar n_p\bar e_p,
\]
\[
\boxed{
b_p(\ell)=s^2(p-1)\int_0^\infty e^{-sv}
\frac{\bar n_p(\ell+v)}{\bar n_p(\ell)}\bar e_p(\ell+v)\,dv.
}
\]
实际有界自旋给 \(\bar n_p\le CR^\Delta\)，因此未来端点已付，无需 P17 或非高斯 floor。截到固定未来 log-scale 窗口 \([0,L]\) 的余项至多
\[
\boxed{\frac{s^2(p-1)}{s-\Delta}e^{-(s-\Delta)L}.}
\]
该界不含未知 \(F_p\) 或 \(K\) 分母。原 lattice center 通过已有全 Mellin alias 和微观多项式下界恢复，只有指数小误差；没有把 center averaging 或 variance normalization 换成新的目标。

#### 接到真正的全强度 pin 响应

实际 regression 分量满足新的全强度估计
\[
\int_0^\infty t^{2-p}A_i(t)\,dt
\le\frac{2}{4-p}w_i g_i^{p-1}.
\]
证明使用真实 conditional contrast \(r_i=m_i'/(1-m_i^2)\) 的旧单调性，随后积分 \(m_i\,dm_i\)。结合 \(\eta_{\rm inf}\le C/R\) 与已署名的旧 Binder 增长，对
\[
\boxed{16/5<p<4}
\]
有
\[
\|\mathbb Q_{p,w}-\mathbb C_{p,w}\|_{\rm TV}
\le C_{p,s}R^{-\kappa_p}(\log R)^{p/4},
\qquad\kappa_p=5p/16-1>0.
\]
误差在 \(dR/R\) 下可积。真实 \(Q\) 的两 leaf 矩阵仍精确 PSD，因此其中心化角能量 \(e_p^Q\ge0\)。主尺度预算可把 \(e_p\) 换成这个真实非负 pin-leaf 能量，只增加可积误差；未使用 root–leaf PSD。

#### 强度逃逸仍等价于 Binder 问题

全强度相对 capture 不意味着固定强度窗口 capture。用 \(\tau=t\sqrt V\) 标准化后，本批证明
\[
\boxed{
B_R\to0
\quad\Longleftrightarrow\quad
\mathbb C_{p,w_R}\{\tau\le T\}\to0
\quad\text{对每个固定 }T>0.
}
\]
\(p>16/5\) 时同样传到 \(\mathbb Q\)。因此这些 law 可以空间紧、彼此 TV 接近，却把响应质量送往无穷强度。尚未支付的选择问题是 \(b_p\) 的实际正积分是否选中非零目标 \(\Delta\)，而不是仅证明正性。

#### 相对半径公式和两条被排除的捷径

原 fourth tensor 与 Dirichlet dispersion 给正的 Stieltjes 表示。稿件逐项核对幅度：height-one profile 的前因子为 \(R^{8s}\)，原 fixed-power fourth defect 的前因子为 \(R^{4s}\)。设 \(\beta=4s-3/2\)，相应后验变量 \(Z_R=R^2/(R^2+x)\)，则
\[
\bar\eta_0
=1-\frac{\beta(\beta+1)}{3s^2}E[Z_R(1-Z_R)].
\]
角选择因此变成实际 relative dispersion 位于 \(x\asymp R^2\) 的明确 annulus moment 目标，仍未得到其目标值。

其 scale Fisher information 满足
\[
I_R=4\beta^2\operatorname{Var}Z_R
=\partial_\ell^2\log\bar K
 +\frac{12s^2}{\beta+1}(1-\bar\eta_0).
\]
旧 record gap 强制它有正的 logarithmic-scale 平均，不能将这个尚未扣除 dilation transport 的 Fisher 量当作可积耗散。另两个有限耦合铁磁图的实际 Poisson 源分别给有限场角的严格上升、严格下降，排除了只凭现有正性断言普遍 strength-angle 单调性的路线。

### 实际消元：接触误差、任意嵌套深度与完整强度轴

完整推导：[retained-response-08.md](../work/retained-response-08.md)，(DT1)–(DT83)。

令 \(X=\sum_iw_i\sigma_i\)、\(w_i\ge0\)，\(M=E[X\mid\mathcal O]\) 是保留 odd sublattice 后的真实条件预测器。条件 Bernoulli product 已由并行单元支付，本批保留其全部条件累积量，得到
\[
\kappa_4(X)-\kappa_4(M)
=6\operatorname{Cov}(M^2,V)+4E[MT]+EC+3\operatorname{Var}V,
\]
其中 \(V,T,C\) 分别是被消元残差的条件二、三、四阶累积量。最后的 variance-mixture 项没有被省去，其余项也没有被赋予未经证明的共同符号。

保留 double-current 分解中的补集相关，得到局部偶观测的两条跨区相关界；结合实际六邻居函数的 Walsh 展开，证明
\[
\boxed{
|\kappa_4(X)-\kappa_4(M)|
\le C_{\beta_c}\sum_i(w_ig_i)^2,
\qquad g_i=E[X\sigma_i].
}
\]
这是同一原概率律下的估计，不要求 retained marginal 仍是 pair Ising law。对按实际方差标准化的 Poisson 源，已有 one-mark envelope 给 \(O(R^{-3})\)；对固定正 compact profile，基础 IR 与方差输入给 \(O(R^{-7/3})\)。二者相对原 Binder 缺陷均消失，使用的仍是已署名的旧增长输入
\[
\inf_c R^{3/4}\log(2+R)B_{R,c}\longrightarrow\infty.
\]
这些更强的误差率采用原源归一化；若再将预测器按自身方差归一化，会另增加 \(O(R^{-4/3})\) 的相对改变量。

局部偶观测界还给条件方差密度的定量平均。令 \(H_Y(t)=\operatorname{Var}(Y)t^2/2-\log Ee^{tY}\)，得到固定强度窗口上的相对保留，并支付 \(|t|\le\sqrt{\alpha\log R}\)、任意固定 \(\alpha<19/12\)。被去除的残差 \(r=X-M\) 自身则满足整个强度轴的一侧界
\[
H_r(t)\le\bar v\sum_{i\in E}
\left[\tfrac12t^2w_i^2-\log\cosh(tw_i)\right].
\]
因此其正压力及正 Mellin 缺陷，相对原正预算均消失；没有把依赖的 \(M\) 与 \(r\) 当作独立源相加。UV 白噪声分离另得到 \(O(R^{-1})=o(B_R)\) 的 characteristic-functional 与固定高阶混合累积量精度；实际 \((X,\mathrm{UV})\) 联合式保留准确 Gaussian 交叉协方差，未删去目前仅知为 \(O(R^{-2/3})\) 的该项。

对任意 \(1=m_0\mid m_1\mid\cdots\mid m_J=m\) 的实际 separator-only 记录，定义 \(\phi_x^{(m_j)}=E[\sigma_x\mid\mathcal S_{m_j}]\)。若每个终端 interior 至多含一个插入，则任取不同中间层 \(j_1,\ldots,j_n\) 都有
\[
\boxed{
\kappa(\phi_{x_1}^{(m_{j_1})},\ldots,\phi_{x_n}^{(m_{j_n})})
=\kappa(\sigma_{x_1},\ldots,\sigma_{x_n}).
}
\]
证明来自终端条件独立、实际局部后验和 tower property，不累加层数误差。四阶张量在这一非碰撞区域逐点继承原非负缺陷。原近碰撞预算至多 \(C(1+m)^3\sup_i(w_ig_i)\)，因此该区域保留 \(1-o(1)\) 的原正第四质量。这里控制的是明确的正标记部分；完整预测器仍有终端单元内可能带符号的接触项。

采用并行 `uniform-fiber-source.md` 的普通 separator interior 全记录 sub-Gaussian 上界后，还可对完整预测器使用旧 T28 与原标量 Lee–Yang 下界。若条件残差 proxy 为 \(D\le S=\operatorname{Var}X\)，\(K=-\kappa_4(X)>0\)，则
\[
\boxed{
\sup_{t\ne0}\left|\frac{H_M(t)}{H_X(t)}-1\right|
\le(12288e+6)\frac{DS}{K}.
}
\]
同一个相对误差同时控制全部 \(2<p<4\) 的完整 Mellin 预算。它是源幅度不变的比值；不向非线性预测器赋予 Lee–Yang 性质。真实 checkerboard 自然满足误差趋零条件；separator-only 的适用尺度要与正标记结论分开：

| 实际对象 | 已付终端块边范围 | 结论范围 |
|---|---|---|
| 完整预测器的全强度压力及全部 Mellin 预算 | \(m=O(R^{7/24}/\sqrt{\log(2+R)})\) | 全部标量源缺陷相对保留 |
| Poisson 源的非碰撞第四标记 | \(m=O(R^{3/4}/[\log(2+R)]^{1/3})\) | 任意中间层选择下精确张量等式，保留 \(1-o(1)\) 原正质量 |
| Compact 源的非碰撞第四标记 | \(m=O(R^{19/36}/[\log(2+R)]^{1/3})\) | 同一精确标记结论，采用较弱空间包络 |

较大的两种非碰撞窗口未被用来宣称完整预测器预算已受控。普通 separator interior 的 arbitrary boundary field 比较也不适用于 exact moment fibers。

### 本批来源与完成边界

root 完整读取了四份新稿，并只读衔接上述五份 session-2 原稿；新稿列有固定 commit、精确 blob 与实际采用公式。retained-response-08 的标准有限 current 分解采用 Duminil-Copin–Goswami–Raoufi 原文 §2.2，两条跨区因子的应用在稿内推导，未采用 ordered-phase 衰减定理。uniform-fiber-source 所用 Ding–Song–Sun Corollary 1.3 由 root 返回原文核对：其 arbitrary-field 结论是逐项 connected covariance 比较，未扩大成 signed Loewner 序。已有 signed projection、positive-cone gauge、Binder 增长、near-collision 机制与 hyperbolic subsolution 均保留原归属。

本批未组织独立复核或数值搜索。原题的模型、固定幂归一化和全部实格距量词保持不变；新稿是作者层面的完整推导，待另行委托数学复核。联合 current 时钟、正角向尾界和相对消元预算各自缩小了具体估计的范围，但它们尚未产生正的宏观缺陷总量，也未证明完整共形极限。

## 第十批：条件薄片、完整接触预算与实际尺度输运

### 稀疏正平面源：offset 抵消补上双侧响应控制

完整推导：[normalization-08.md](../work/normalization-08.md)，(OC1)–(OC44)。

发布前读取的并行 `plane-defect-transfer.md`（commit `58b12d3b25572803c33f49fb7b82b34e779b5f4b`，blob `198a3641782aa678358311e61a5fb1d2f12169ef`）已独立给出同一 offset variance 抵消、双侧全强度压力、改进方差及 scalar covariance-deficit 比较，且另有 root probability 与 ordinary-pin 传递。下列重合结论署名为并行进展，不重复主张新颖性。本稿另行给出的细化包括显式有限族 Mellin Jensen gap、较大固定 \(p\) 窗口，以及直接的二次概率律、矩与固定实强度 connected-response 比较。

并行 session-2 的实际 column aggregation \(v=A_mw\) 是原 spins 的正线性源，保持原 Lee–Yang 和正源结构，并已有一侧相对下界。其 \(|v-w|\) 很大，不能套用完整 block average 的小系数包络。本批保留全部 \(m\) 个平面偏置 \(v^{(r)}\)，利用旧精确等式
\[
\bar v=\frac1m\sum_rv^{(r)}
=\frac1m\sum_{k=0}^{m-1}T_{-ke_1}w.
\]
令 \(z_r=v^{(r)}-\bar v\)、\(D=m^{-1}\sum_r\operatorname{Var}(W_{z_r})\)，则线性 Taylor 项逐配置精确抵消。采用旧 N11 的 signed covariance-deficit 上界后，实际压力 Jensen gap 满足
\[
\boxed{
0\le J_H(t):=\frac1m\sum_rH_{v^{(r)}}(t)-H_{\bar v}(t)
\le\frac{Dt^2}{2}(1-e^{-S_*t^2}),
}
\]
其中 \(S_*\) 是这些正源及插值源的实际方差上界。原 Lee–Yang 正分母进一步给
\[
\boxed{\sup_{t>0}\frac{J_H(t)}{H_w(t)}
\le\frac{12DS_*}{K(w)}.}
\]
这同时控制零强度的第四阶端点与大强度二次尾，未将粗略压力误差直接求导。

原 edge-flow 给
\[
D\le D_0=Cm^2\sum_xw_x^2,
\qquad S_*=(\sqrt{V(w)}+\sqrt{D_0})^2.
\]
结合已署名的 offset 正包络，得到稀疏 plane source 此前缺少的上界。对固定正 profile，设 \(B_R=K(w)/V(w)^2\)，则
\[
\left|\frac{V(v)}{V(w)}-1\right|
\le C_f\left(\frac mR+m^2R^{-4/3}\right),
\]
\[
\boxed{
\sup_{t>0}\left|\frac{H_v(t)}{H_w(t)}-1\right|
\le C_f\left(\frac mR+\frac{m^2R^{-4/3}}{B_R}\right).
}
\]
同一个误差控制第四缺陷及全部 \(2<p<4\) Mellin 预算；两边改用各自实际方差归一化后仍成立。两者都是正线性源，因此旧 RS20–22 的 Lee–Yang 导数控制还支付整个强度轴上 scalar covariance deficit 的相对误差，阶为上述误差的平方根。

完整强度轴的充分窗口为
\[
m=O\left(R^{7/24}/\sqrt{\log(2+R)}\right).
\]
对单个固定 \(p\)，更细的 Jensen gap
\[
0\le J_p\le\frac{p}{4\Gamma(p/2)}D S_*^{p/2-1}
\]
则支付较大的参数依赖窗口
\[
m=O\left(R^{2/3-3p/32}/[\log(2+R)]^{p/8}\right).
\]
该较大窗口仅控制所选 \(F_p\)，未扩大完整强度轴的适用范围。

同一 offset 抵消也直接作用于实际概率律。对有界一、二阶导数的 \(\phi\)，
\[
\begin{split}
|E\phi(W_v/\sqrt S)-E\phi(W_w/\sqrt S)|
\le{}&\epsilon(1+\sqrt{V(v)/S})\|\phi'\|_\infty\\
&+\frac{D}{2S}\|\phi''\|_\infty,
\qquad \epsilon=C_fm/R.
\end{split}
\]
利用已有 source flow 的高矩与指数界，所有固定标准化混合矩和固定实强度窗口内的 connected responses 都改进到
\[
O_{f,n,T}(m/R+m^2R^{-4/3}),
\]
无需 Binder 分母，适用于 \(m=o(R^{2/3})\)。有消失 Gaussian 观测噪声时另有明确的 TV 版本。所有嵌套层直接比较同一原源与终端源，不累计层数。

这里的抵消来自平移偏置平均，不是条件期望中心化。最终输出仍是固定 separator record 上的 \(W_v\)；未把它与真正条件预测器等同，也未把标量预算比较升级为 fine-lattice 四标记 law 的 TV 比较。原固定幂幅度始终未改，宏观非零总量与 retained law 的尺度稳定仍开放。

### 完整 cell contact：真正预测器的第四缺陷窗口扩大

完整推导：[retained-response-09.md](../work/retained-response-09.md)，(CC1)–(CC38)。

上批 checkerboard 的固定六邻点 Walsh 展开，不能直接用于依赖 \(O(m^2)\) 个边界自旋的整块条件方差。本批用原零场 pair Ising 的两复制构造，按 agreement/disagreement 站点集合分成两个实际耦合 \(2J\) 的自由 Ising 图。给定各自 FK 簇后，偶函数协方差只有在两类簇都跨越两个支撑时才可能非零。原四点 Lebowitz 界支付其交叉事件，得到对任意有界偶局部函数的估计
\[
\boxed{
|\operatorname{Cov}(F,H)|
\le\operatorname{osc}F\,\operatorname{osc}H
\min\left\{\frac14,
\frac18\left(\sum_{a\in A,b\in B}G_{ab}\right)^2\right\}.
}
\]
重叠支撑和重复标记均被包括，常数不含指数 Walsh 系数计数。针对两个源叶另保留更精细的乘积
\[
|\operatorname{Cov}(F,\sigma_j\sigma_k)|
\le\frac{\operatorname{osc}F}{2}
\left(\sum_{a\in A}G_{aj}\right)
\left(\sum_{a\in A}G_{ak}\right).
\]

对真实 separator predictor \(M=E[X\mid\mathcal S_m]\)，把既有精确总累积量公式改写为
\[
\kappa_4(X)-\kappa_4(M)
=6\operatorname{Cov}(X^2,V)+4E[XT]+EC-3\operatorname{Var}V.
\]
这使两源叶估计直接作用于原线性源 \(X\)，并保留全部条件三阶、四阶和 variance-mixture 项。CC24 给出一般的原协方差预算
\[
|\kappa_4(X)-\kappa_4(M)|
\le3\mathcal A+16\mathcal T+19\mathcal C+3\mathcal E,
\]
其中 \(\mathcal A=\sum_I D_I(\sum_{a\in\partial I}(Gw)_a)^2\)，\(D_I\) 是同一原 interior 的自由零场源方差；其余三项分别控制条件偏度、条件四阶和不同 cell 条件方差的相关性。没有将 retained boundary 当作独立变量。

对按实际方差标准化的 Poisson 源，旧 FJ3 恰好给 \((Gw)_a\le C/(bR^3)\)，于是本批完整支付
\[
\boxed{
|\kappa_4(X)-\kappa_4(M_m)|
\le C_s\left[
m^6R^{-3}
+m^{13/2}R^{-13/3}
+m^7R^{-17/3}
+m^4R^{-8/3}\right].
}
\]
结合已有全实尺度 Binder 增长，得到
\[
\boxed{
m=O\left(R^{3/8}/[\log(2+R)]^{1/6}\right)
\quad\Longrightarrow\quad
\frac{-\kappa_4(M_m)}{B_{R,c}}\longrightarrow1.
}
\]
它对实中心一致，预测器改按自身方差标准化后也成立。这次包含终端 interior 内部的全部接触项。每个固定普通 cell 还得到 \(O_{s,m}(R^{-3})\) 的 Poisson 第四误差，扩展了此前 checkerboard 的固定局部阶。

| 真正条件预测器的对象 | 已付终端块边 | 本批地位 |
|---|---|---|
| 完整全强度压力及全部 Mellin 预算 | \(R^{7/24}/\sqrt{\log(2+R)}\) 阶 | 保留旧范围 |
| 完整标量第四缺陷，含全部终端接触 | \(R^{3/8}/[\log(2+R)]^{1/6}\) 阶 | 本批扩大 |
| 任意中间层的正非碰撞第四标记 | \(R^{3/4}/[\log(2+R)]^{1/3}\) 阶 | 保留旧范围，仍排除接触部分 |

任意嵌套深度通过真实 tower identity 直接归到终端，未累积层数误差。一般有界直径、面积阶边界的确定性 interior 集合也适用；周期性不是必要前提。Compact 源保留一般 CC24，但没有采用 Poisson 全空间包络得到的新窗口。扩大完整第四预算的范围仍未产生 Binder 正极限，也未把全强度结论扩大到同一窗口。

### 条件双层薄片：局部响应与整个切割压力的预测器替换

完整推导：[interface-boundary-02.md](../work/interface-boundary-02.md)，(FL1)–(FL40)；可复算证书：[film-integral-bound.py](../work/film-integral-bound.py)。

固定实际反射切面两层之外的全部 spins 后，剩余图每个顶点至多有四条 tangential 边和一条 bridge。条件场可有任意符号。采用经典 Fröhlich–Simon–Spencer homogeneous IR 上界
\[
\beta_c\le W_3/6
\]
后，本批以解析处理奇异原点的有理上和证明
\[
W_3\le
\frac{401285634619467897}{262144000000000000}
<\frac{1531}{1000},
\qquad 4\tanh\beta_c<\rho:=\frac{1199}{1200}<1.
\]
证书的判定全部使用整数、有理数和整数平方根；显示的小数不参与证明，没有采用经验临界温度。degree-five 图的 self-avoiding path 展开，再结合 Ding–Song–Sun 的 arbitrary-field entrywise covariance 比较，给对所有实际 exterior records、bridge strengths 和矩形一致的
\[
0\le C^{\mathrm{film}}_b(x,y)\le G^{\mathrm{film}}_0(x,y),
\qquad
\sup_x\sum_y C^{\mathrm{film}}_b(x,y)<1500,
\]
\[
\sup_x\sum_{y:d(x,y)\ge r}C^{\mathrm{film}}_b(x,y)
\le1500\rho^r.
\]
这里并未采用任意混号场相对于零场的 signed Loewner 序。由逐项非负和 row bound 得到的是 \(C_b^{\mathrm{film}}\preceq1500I\)，足以支付任意 signed 线性源在任意背景下的统一中心次高斯界。

FKG 的四个单调函数比较另给任意局部函数的 bounded-difference 协方差估计。令 \(E_B\) 为 bridge spin-product 总和、\(S_B\) 为两层 spin 总和、\(A\) 为桥数，则
\[
|\operatorname{Cov}_{\mathrm{film}}(E_B,S_B)|,
\quad\operatorname{Var}_{\mathrm{film}}E_B
\le3000A.
\]
真实全图的 field derivative 因而精确分为
\[
\operatorname{Cov}_{D,s,t}(E_B,S)
=E_{\nu_{s,t}}\operatorname{Cov}_{\mathrm{film}}(E_B,S_B)
+\operatorname{Cov}_{\nu_{s,t}}(e_{s,t},S_U+g_{s,t}),
\]
其中 \(\nu_{s,t}\) 是同一图的实际 exterior marginal，\(e\)、\(g\) 是实际条件均值。积分全部场、coupling 和 dyadic scales 后，内在薄片项满足
\[
D_L(h)=\mathcal I_L(h)+\mathcal B_L(h),
\qquad |\mathcal I_L(h)|\le9000\beta_c h/L.
\]
在 \(L=\lceil rP(h)^{-1/3}\rceil\) 取已有原磁压下界 \(P(h)\ge ch^{4/3}\)，便有
\[
|\mathcal I_L(h)|/P(h)\le C_rh^{1/9}\longrightarrow0.
\]
两部分允许有符号，未将其分别声明为正 current production measure。

第二种表示直接替换整个 source pressure。每个 coupling 端点保留它自己的 \(\nu_{s,0}\)，把 \(S_B\) 替换为零场实际条件均值 \(g_s\)。设
\[
F_{D,s}(h)=\log E_{D,s,0}e^{hS},
\qquad
\widehat F_{D,s}(h)
=\log E_{\nu_{s,0}}e^{h(S_U+g_s)}.
\]
逐 exterior record 的 Jensen 与次高斯界给
\[
0\le F_{D,s}(h)-\widehat F_{D,s}(h)\le1500Ah^2.
\]
两个端点误差位于同一区间，故切割差误差仍是该区间长度。完整 dyadic 求和得到
\[
\boxed{|D_L(h)-\widehat D_L(h)|\le4500h^2/L,}
\qquad
\frac{|D_L-\widehat D_L|}{P(h)}\le C_rh^{10/9}.
\]
每个条件 spin mean 还可换成 film ball 上的 free-boundary predictor，逐 site 一致误差为 \(C\rho^{r_0}\)。取 \(r_0=\lceil\log(1/h)/(-\log\rho)\rceil\vee1\)，得到同阶 \(O(h^2/L)\) 的完整局部版本。这个依赖半径相对压力长度趋零，但其 exterior marginal 未被改为独立或小耦合的 law。

完整半边界 covariance 仍含
\[
C^{\mathrm{full}}_{B,B}
=E_{\nu}C^{\mathrm{film}}_{b(\eta)}
+\operatorname{Cov}_{\nu}(m(\eta)).
\]
后一项正是尚未支付的 bulk-mediated 集体相关，不能由条件薄片的有界 susceptibility 删除。因此新估计不证明 HB 的半边界谱条件，不控制整体 far-current 存活，也不产生压力 noncollapse。附录另保留原 inverse-mean energy 的有限压力界与未闭合原因，未把其旧 thermal inverse theorem 重新计作发现。

### 原四点权重的尺度输运与固定振幅判据

完整推导：[symmetry-09.md](../work/symmetry-09.md)，(TR1)–(TR35)。保留原固定幂 Poisson 源，\(s=3-\Delta\)、\(1/2<\Delta<1\)。横线表示原中心平均；不同 Mellin、四阶和 pin 角能量继续使用各自真实权重。

原尺度方程与精确对数导数范围给出不依赖非高斯 floor 的窗口下界：每个长度为 \(8\) 的对数尺度窗口都有
\[
\boxed{
\frac18\int_{\ell}^{\ell+8}\overline\eta_0(e^u)\,du
\ge\frac{13}{600}.
}
\]
全强度 Mellin 角能量有对应界；结合上批可积的真实 pin capture 误差，对 \(p>16/5\) 得
\[
\liminf_{\ell\to\infty}\frac18
\int_{\ell}^{\ell+8}\overline\eta_p^{Q,F}(e^u)\,du
\ge\frac1{80}.
\]
再用原红外界 \(\overline N_p(R)\le CR^{\Delta-1/2}\)，得到真正 centered pin 能量的全尾平均
\[
\liminf_{U\to\infty}\frac1{U-L}
\int_L^U\overline e_p^{Q,N}(e^u)\,du
\ge\frac{7/4-\Delta}{s^2(p-1)}>0.
\]
这还给能量承载尺度的正对数密度。结论没有先假设 P17 上界、宏观缺陷 floor 或原场的收敛；但全强度权重仍可能向无穷标准化磁强度逃逸。

原四点张量 \(-\kappa_4(0,v_2,v_3,v_4)\) 结合精确 Dirichlet dispersion
\[
d(v,\theta)=\sum_j\theta_j|v_j|^2
-\left|\sum_j\theta_jv_j\right|^2
\]
定义一个实际正测度 \(\mu_s(dx)\)。设 \(\beta=4s-3/2\)，已知常数为 \(A_s\)，则
\[
\overline K(R)=A_sR^{4s}
\int_0^\infty(R^2+x)^{-\beta}\mu_s(dx).
\]
这里的 \(\beta\) 只是 Stieltjes 指数，与 Ising 逆温度无关。令实际 posterior 的尺度化变量 \(Z=R^2/(R^2+x)\)，其概率律为 \(\nu_R\)。同一原测度给任意 \(L>0\) 的精确尺度映射
\[
\frac{\overline K(LR)}{\overline K(R)}
=L^{4s}E_{\nu_R}[1+(L^2-1)Z]^{-\beta},
\]
\[
\nu_{LR}=
\left(z\mapsto\frac{L^2z}{1+(L^2-1)z}\right)_*
\frac{[1+(L^2-1)z]^{-\beta}\nu_R(dz)}
{E_{\nu_R}[1+(L^2-1)Z]^{-\beta}}.
\]
稿件给出其有界速率 Markov coupling，并提升到原完整四标记 law。结合已有 record 分离，该 coupling 必须发生无穷多次被接受的构型跳变，绝对 dispersion 趋于无穷；这不预设尺度化 dispersion 有极限，也不等于原 spins 的 RG 动力学。

对这条实际轨道，以下三项等价：\(\overline K(LR)/\overline K(R)\to L^\kappa\) 对所有 \(L>0\)；\(\nu_R\) 收敛到
\[
\operatorname{Beta}\bigl(2s-\kappa/2,\;2s-3/2+\kappa/2\bigr);
\]
以及 \(\partial_{\log R}\log\overline K\to\kappa\)。原红外上界限制 \(\kappa\le4\Delta-2\)。目标角值的精确意义因而变成
\[
\boxed{
\overline\eta_0(R)\to\frac{\Delta}{3s}
\quad\Longleftrightarrow\quad
\overline K\text{ 慢变}
\quad\Longleftrightarrow\quad
\nu_R\Rightarrow\operatorname{Beta}(2s,2s-3/2).
}
\]
原 IR 排除 Riccati 方程的另一个增长分支；无需先有非高斯振幅带。慢变仍允许缺陷趋零、趋无穷或保持有界振荡。

令 \(M_s(x)=\mu_s([0,x])\)、\(a_0=2s\)、\(b_0=2s-3/2\)。固定非零振幅被精确转为同一原相对四点张量的累计增长：
\[
\boxed{
\overline K(R)\longrightarrow K_*\in(0,\infty)
\quad\Longleftrightarrow\quad
M_s(x)\sim
\frac{K_*}{A_sb_0B(b_0,a_0)}\,x^{b_0}.
}
\]
稿件同时构造正 Stieltjes 测度的持续振荡和慢变振幅例子，精确分开 posterior 选择与固定幅度；没有声称这些例子满足原 Ising 四张量的全部约束。尚待证明的是实际 \(\mu_s\) 的增长性质，而不是抽象正变换的选择原理。

### 本批来源、复算与完成边界

root 完整读取本批四份研究稿及整数证书，返回 Fröhlich–Simon–Spencer 原文 Theorem 3.1 与 Ding–Song–Sun Corollary 1.3 核对本次使用的温度常数及 arbitrary-field 范围。FL 另完整读取 session-2 的 `pressure-record-selection.md` 及相应原磁化下界证明；其来源和 blob 在稿内保留。CC 的低阶 fiber 大小控制继续归属已有 uniform-fiber source 输入，新增是原零场 agreement/disagreement 偶函数界与完整 contact 应用。TR 的正张量、Student 表示和 record 分离继续归属旧稿，新增实际输运、角窗口、选择等价及累计增长判据。

发布前的并行 `58b12d3b25572803c33f49fb7b82b34e779b5f4b` 全部保留。root 完整读取其 plane-defect-transfer，并已在 OC 中标出重合；协作者完整读取 fiber-counterterm、interface-depth 和 surface-mode-response，区分其全阶局部 counterterm、bulk-depth 限制和 odd surface-mode 分配。后三稿没有成为本批新证明的额外前提，也没有把它们的较大窗口或公共 odd 结论转移给裸 predictor、even 边界或条件薄片。精确来源分别在 OC、CC 及并行原稿中。

整数证书已实际运行并重现两项有理输出；其余推导没有另行组织独立审查或广泛数值扫描。发布前仅做新文件和状态文档的一次机械完整性检查。本文及四份新稿仍是作者层面的探索推导，非独立数学复核或形式化认证。它们没有改变原临界模型、固定纯幂归一化或完整共形量词。

## 第十一批：完整强度预测器、稀疏点记录与实际外部作用

### 真正条件预测器的完整强度窗口扩大

完整推导：[retained-response-10.md](../work/retained-response-10.md)，WS1–WS41。这里的对象始终是原 Poisson 正源 \(X\) 及真正条件预测器 \(M_m=E[X\mid\mathcal S_m]\)，没有给后者假定 Lee–Yang 表示。

本批先证明有限 pair Ising 图上任意有界偶局部函数的新应用估计：
\[
|\operatorname{Cov}_h(F,\sigma_j)|
\le\frac{\operatorname{osc}F}{2}
\sum_{\substack{a,b\in A\\a\ne b}}m_a(h)C_h(b,j),
\qquad h\ge0.
\]
一个 ghost mark 和真实两复制 agreement/disagreement 图给精确连接概率
\[
E[\eta_a\eta_g\omega_b\omega_j]
=\frac{\kappa_h(\sigma_a,\sigma_b,\sigma_j)+2m_aC_h(b,j)}8.
\]
GHS 支付符号后，沿原非负源积分得到
\[
|E_{tw}F-E_0F|
\le\frac{\operatorname{osc}F}{4}t^2
\left(\sum_{a\in A}(Gw)_a\right)^2.
\]
实际截断协方差被保留，没有产生多余的三次磁化项，也没有按局部 Fourier 系数绝对求和。

对每个真实条件 interior，DSS 适用于其混号边界场加任意实源，因此条件第四导数在整条实轴上有统一 \(19D_I^2\) 上界。设
\[
W_t=\log E[e^{t(X-M)}\mid\mathcal Q],\qquad
D=\sum_I D_I,
\]
则 \(0\le W_t\le Dt^2/2\)，而原物理源倾斜下的精确等式是
\[
P_X(t)-P_M(t)=-\log E_t e^{-W_t}.
\]
这保留了随机条件方差及其 mixture。偶局部响应、条件偏度的奇局部响应和 bounded log-mixture 共同给
\[
|H_X(t)-H_M(t)|\le
\min\{\Lambda t^4,Dt^2/2\},
\]
\[
\Lambda=\mathcal A/8+2\mathcal T/3+19\mathcal C/24+D^2/32.
\]
这里 \(\mathcal A=\sum_I D_I(\sum_{\partial I}Gw)^2\)，其余实际空间预算与 CC 中相同。

另一个关键是原源的第四尺度直接支付 Lee–Yang 分母。令 \(K=-\kappa_4(X)\)、\(q=\sqrt{K/12}\)，则
\[
H_X(t)\ge h(qt^2),\qquad h(u)=u-\log(1+u).
\]
这是对原正 root sequence 使用 \(h(u)/u^2\) 递减所得，没有断言某个 root 正好等于 \(q\)。两种误差的精确拼接给
\[
\boxed{\sup_{t\ne0}\left|\frac{H_M(t)}{H_X(t)}-1\right|
\le\frac{24\Lambda}{K}+\frac{\sqrt{12}D}{\sqrt K}.}
\]
因此大强度部分只需 \(D=o(\sqrt K)\)，不再要求旧的 \(D\operatorname{Var}X=o(K)\)。

采用已署名的 Poisson 空间支付和全实尺度 Binder 增长后，完整压力及所有 \(2<p<4\) Mellin 比值同时满足
\[
\boxed{
m=O\!\left(R^{3/8}/[\log(2+R)]^{1/6}\right)
\quad\Longrightarrow\quad
\sup_{t\ne0}|H_{M_m}(t)/H_X(t)-1|\to0.
}
\]
旧完整强度窗口是 \(R^{7/24}/\sqrt{\log R}\)。新窗口与此前完整第四 cumulant 的窗口相同，仍包括全部终端 contact。结论对实中心一致、保持原任意确定性幅度，并允许分别用自身实际方差标准化；嵌套层数不进入误差。没有把压力比值直接求导为预测器的未证全轴 covariance-deficit 比较。

### 线与孤立点：更稀疏的实际正源和真正预测器

完整构造：[normalization-09.md](../work/normalization-09.md)，SP1–SP38；真正预测器的衔接是 [retained-response-10.md](../work/retained-response-10.md)，WS42–WS49。

把 \(k\) 个横向坐标组成的 \(m^k\) cell 内的全部源系数，正地聚到其角点，得到原 spins 上
\[
Q_{m,k}=(m\mathbb Z)^k\times\mathbb Z^{3-k},
\qquad Z=W_{\mathcal A_{m,k}w}.
\]
\(k=2\) 是线记录，\(k=3\) 是孤立点记录。系数质量守恒、映射局部，且 \(m\mid M\) 时两种复合都等于终端 \(\mathcal A_{M,k}\)。

原 cell 的 Neumann Green 函数给确定性最小流的统一预算
\[
\sum_eF_e^2\le C\mathfrak e_k(m)\sum_{x\in C}w_x^2,
\qquad
\mathfrak e_1=m^2,\quad
\mathfrak e_2=m^2\log(2m),\quad
\mathfrak e_3=m^3.
\]
显式 path-Laplacian 谱与常源例子还给 matching order；其最优性只针对这里的统一 cell-confined 二次流估计。采用原 homogeneous Gaussian edge-flow 后，
\[
Ee^{t(X-Z)}\le e^{D_0t^2/2},\qquad
D_0\le C_f b^2R^3\mathfrak e_k(m).
\]
对全部 \(m^k\) offset 平均，仍有精确正 bulk convolution，第一阶 Taylor 项逐配置抵消；误差不乘 offset 个数。于是正线性源的完整非线性预算误差为
\[
O_f\!\left(\frac mR+
\frac{\mathfrak e_k(m)R^{-4/3}}{B_{R,c}}\right).
\]
原全 signed 正场 covariance 输入仍被明确采用；没有以 public DSS 逐项序替代。

同一正源插值还给全空间的实际 tilt 信息界。共同使用 \(X\) 的实际方差 \(S\) 归一化后，
\[
D(\mu_{tX/\sqrt S}\Vert\mu_{tZ/\sqrt S})
+D(\mu_{tZ/\sqrt S}\Vert\mu_{tX/\sqrt S})
\le t^2D_0/S.
\]
条件熵 chain rule 因而支付 actual sparse marginal 的误差，以及用其实际 tilted record 加原零场 backward kernel 重建原 source law 的平均信息损失。这里没有 uniform-record 混合性。

进一步，任意 record-measurable \(Z\) 与 \(M=E[X\mid\mathcal Q]\) 满足精确 Pythagorean 等式
\[
D(\mu_{tZ}\Vert\mu_{tX})
=D(\mu_{tZ}\Vert\mu_{tM})+P_X(t)-P_M(t).
\]
结合 unconditional residual proxy、既有 T28 第四抵消与本批 Lee–Yang 分母，就有
\[
\sup_{t\ne0}|H_M(t)/H_X(t)-1|
\le(49152e+\sqrt{24})D_0S/K.
\]
条件 \(4D_0\le S\) 在右端趋零时自动最终成立。真正稀疏预测器因此也保持完整强度及所有 Mellin 比值，且没有正线性源比较中的 \(m/R\) 项。这一推导只用平均源信息，不把 connected deleted graph 改为独立 cells。

已署名的 Binder 输入支付如下充分窗口：

| 实际保留记录 | 充分间距 \(m\) | 取同阶间距时，宏观 \(O(R)\) 立方体内的 spin 数 |
|---|---|---|
| 平面正源（旧范围） | \(R^{7/24}/\sqrt{\log R}\) | \(O(R^{65/24}\sqrt{\log R})\) |
| 线正源及真正线预测器 | \(R^{7/24}/\log R\) | \(O(R^{29/12}\log^2R)\) |
| 孤立点正源及真正点预测器 | \(R^{7/36}/\log^{1/3}R\) | \(O(R^{29/12}\log R)\) |

稀疏记录的后向条件核可能非局部。源预算与平均信息可以保留，仍未证明该实际 retained marginal 的尺度稳定或非零宏观总量。

### 实际外部作用与界面 intrinsic 项的 parity 改进

完整推导：[interface-boundary-03.md](../work/interface-boundary-03.md)，EA1–EA44。

固定同一实际反射切面，积分两层 film 后得到外部 marginal 的精确 Radon–Nikodym 作用
\[
K_{s,h}(\eta)=\log Z_s^{\rm film}(h,\eta)
-\log Z_0^{\rm film}(h,\eta),\qquad
\frac{d\nu_{s,h}}{d\nu_{0,h}}
=\frac{e^{K_{s,h}}}{E_{\nu_{0,h}}e^{K_{s,h}}}.
\]
\(K_{s,0}\) 为偶，\(\partial_hK_{s,h}=g_{s,h}-g_{0,h}\) 给匹配的奇源修正。两个 pressure 端点现可在同一个实际 cut exterior law 上表示，或用 induced exterior graph 的普通 pair Ising law 作为共同底层测度，并完整保留各自的 boundary action。

film 的旧指数相关尾支付这些作用项和源项的有限范围逼近。取
\[
r(h)=\left\lceil2\log(1/h)/[-\log\rho]\right\rceil\vee1,
\qquad \rho=1199/1200,
\]
即可对全部 dyadic cutting pressure 支付
\[
|D_L(h)-D_L^{[r(h)]}(h)|\le Ch^2/L.
\]
相对于旧的 source-only 替换，本次也逼近了实际 change of measure。每个固定 pressure-scale 倍数的 box 上，相应 exterior laws 的 TV 误差趋零；不宣称对任意远 dyadic box 有同一 law-level 小量。

发布前读到的并行 balaban-interface-locality.md（c394e0d3，blob ba0cc7b4dedd85a145ad9c03c12fd24c389021d1）BIL21–23、BIL34–40 已独立给出同一 complete-action 截断、\(O(h^2/L)\) 切割压力替换和 fixed-pressure-box exterior TV 结论。本段重合结果明确署名为并行进展；EA 保留的不同增量是同一 cut law 的匹配 odd source、force/strict cross-interaction 与下述 intrinsic parity 改进。该并行稿另有 fixed-network composition 和 strong local block core，不作为 EA 本批证明的新前提。

本批还对同一个旧 \(\mathcal I_L\) 改进为
\[
\boxed{|\mathcal I_L(h)|\le C P(h)/L,\qquad 0<h\le1.}
\]
证明没有直接求导旧 sup-norm 误差。先把 local mixed covariance 以 \(Cr^2\rho^r\) 误差截断，再通过 telescoping 支付所有 exterior coordinate oscillation 的和；条件次高斯矩与显式实轴插值支付其 field derivative。零场该函数为 odd，真实 \(\mu_h,\mu_{-h}\) 的单调 coupling 给单 bridge 的 \(C[M(h)+h]\) bound。积分并用 \(P(h)\ge\log\cosh h\) 得到上式，不需要 \(P(h)\ge ch^{4/3}\) 的磁化下界指数。

边界作用的 force influence 虽绝对可和，其 matching cross-side conditional pair interaction 在固定 \(s>0\) 时有明确正下界，不能因 \(h\downarrow0\) 而当作小相互作用。Fisher 分解进一步保留
\[
\beta_c^2\operatorname{Var}E_B
=\beta_c^2E_\nu\operatorname{Var}_{\rm film}E_B
+\beta_c^2\operatorname{Var}_\nu(E_{\rm film}E_B).
\]
第一项 \(O(A)\)，零场全体有既有 Lebowitz/IR 支付的 \(O(A\log\ell)\) bound；后一项的实际 collective source response 仍未关闭。

### 实际相对形状的尾控制，以及 radial 选择的精确边界

完整推导：[symmetry-10.md](../work/symmetry-10.md)，SH1–SH37。

仍使用原中心平均四点概率的精确 Dirichlet–Student lift。设 \(\alpha=s-3/2\in(1/2,1)\)、\(Y=d(v,\theta)/R^2\)、\(Z=(1+Y)^{-1}\)。给定全部四个 physical marks 后，\(\theta_j\) 恰为独立 \(\Gamma(s,\text{rate }1+|x_j|^2)\) 的归一化比值。旧 joint mark moment 由此支付
\[
\boxed{\sup_{R\ge1}E\prod_{j=1}^4\theta_j^{-q_j}<\infty,
\qquad 0\le q_j<\alpha.}
\]
各个及同时的 simplex face 都不能获得极限概率质量，无需非高斯 floor。

若 \(Y\ge M\)，独立 Student common center 以统一正概率把四个 physical marks 同时送到 \(\sqrt M\) 距离之外。采用旧完整四标记 tail，得到全部实尺度上的新估计
\[
\boxed{\sup_{R\ge1}\Pr(Y\ge M)\le C_sM^{-4\alpha},
\qquad \sup_RE(Y+Y^2)<\infty.}
\]
这个二阶矩结论属于相对 dispersion，不是单独 physical mark 的二阶矩。

在既有 \(\gamma=4\) record set \(\mathcal E_4\) 上，\(d(v,\theta)\ge\theta_{\min}\mathcal R(v)\) 再给
\[
\Pr(Y\le u)\le C_s(u^{2/5}+R^{-4}),
\qquad
\sup_{R\in\mathcal E_4}E(Y+R^{-2})^{-r}<\infty
\quad(0<r<2/5).
\]
有限 \(R\) 的 all-equal mark atom 仍使 \(EY^{-r}=\infty\)，所以正则化和 \(R^{-4}\) 项不可删除。结合已署名的原 record pair separation，可得到非退化的联合 radius/shape/Dirichlet 子列极限，且
\[
x_j^\infty=\sqrt{Y^\infty}\,B_j^\infty
+\sqrt{1+Y^\infty}\,W,
\]
\[
\theta_j^\infty>0,\quad0<Y^\infty<\infty,\quad
\sum_j\theta_j^\infty B_j^\infty=0,\quad
\sum_j\theta_j^\infty|B_j^\infty|^2=1.
\]
\(W\) 仍保持原独立 Student law。记录选择、基本 Schwartz tensor compactness 和其 exact projective scale identity 均归属已有结果；新增是面部、径向 endpoint 与 shape moment 的实际支付。

最后一节构造正的 anisotropic Gaussian rank-one mixture tensor。其 orientation density 为
\[
1+\epsilon\cos(\omega\log r)
(n_1^4+n_2^4+n_3^4-3/5).
\]
它保留正性、平移/立方/occurrence 对称、temperedness 和指定 fixed-pair PSD；全部同中心 radial mixed probes 的四阶纯幂幅度却完全看不到该项，而整个 tensor 的 blow-down 是没有 homogeneous tangent 的非恒定 log-periodic orbit。非零系数由精确 spherical moment \(16/1575\) 给出。这个例子不声称来自任何 Ising spin law，未满足原模型的完整 moment hierarchy、DLR 或 current switching；它只否定从列明 tensor 性质及 radial data 到 homogeneous tensor selection 的普遍推断。实际 Ising 的 nonradial mixed source 仍需新的物理估计。

### 本批来源、完整性与完成边界

root 完整读取四份新稿及新增 sparse-information 段落，保留其完整推导与实际 law。WS 直接使用原 nonnegative-field GHS 和同一真实有限图任意实场下的 DSS；SP 的 nonlinear gauge 与 source-tilt entropy 则另采用已署名的 frozen signed covariance 定理，两类输入没有混同。EA 采用旧 film 常数及证书，没有重新运行未变化的检查。SH 明确找到并署名 Phase 1 的旧 tensor compactness；本批没有把该结果或原 record density 再计为新发现。

本批四稿均为作者层面的探索推导，仍待另行委派的独立数学复核；没有数值拟合、重复审查或以 toy tensor 取代原模型。提交前只做新文件、引用和状态文档的一次机械完整性检查。所有新增 result 都保留原归一化与量词，且没有从“相对保留”推断宏观总量为正。

并行 c394e0d3 的 source-composition 属于 exact mixed Taylor jet、counterterm 和 source-dependent reconstruction；它不等于本批 bare predictor 的全轴相对压力。其 separator-mass 的 uniform conditional norm 属于被消去的 intersecting plane network，不能用于 SP 孤立点记录的 connected complement。其 retained-action 的 thick-block cubic spectral budget 也没有支付 EA 所需 actual exterior collective covariance。这些范围及精确 blob 均在新稿补充来源段中记录。

## 第十二批：隐藏质量隙、实际局部点律与完整随机场

### 周期删点严格产生隐藏质量

完整推导：[normalization-10.md](../work/normalization-10.md)，PM1–PM33。对每个固定整数 \(m\ge2\)，令
\[
Q_m=(m\mathbb Z)^3,\qquad H_m=\mathbb Z^3\setminus Q_m.
\]
本批证明
\[
\boxed{\beta_c(H_m)>\beta_c(\mathbb Z^3),\qquad
G_{H_m,\beta_c}(x,y)\le A_m e^{-|x-y|_1/\xi_m}.}
\]
隐藏图仍是连通的无限图。质量来自严格温度位移，没有把 connected complement 换成独立 cells。

证明使用 Aizenman–Grimmett 1991 Section 4 的局部两电流重接比较；其只对平移不变耦合陈述的 Theorem 2 没有直接套到周期删点图。局部重接仅删除占据数及在有限个最近邻键上插入 1 或 2，故在正耦合紧区间内，对不均匀耦合也有统一的局部权重比较。任意键可分配到距离 \(O(m)\) 内的指定周期键，有限重数求和给
\[
\partial_u F_\Lambda(u,v)\le\kappa_m\,\partial_vF_\Lambda(u,v),
\]
其中 \(u\) 是普通键耦合，\(v\) 是每个未来孔点的一条选定 incident bond 的耦合。

取 \(\varepsilon_m=\beta_c/[8(\kappa_m+1)]\)，从齐次 \(\beta_c-\varepsilon_m\) 沿
\[
u(t)=\beta_c-\varepsilon_m+t,\qquad
v(t)=\beta_c-\varepsilon_m-\kappa_m t,\qquad 0\le t\le2\varepsilon_m
\]
走到普通耦合 \(\beta_c+\varepsilon_m\)。有限盒 plus 磁化沿该路径不增，路径所有耦合保持严格正；最后才用 Griffiths 单调性删除孔点全部 incident bonds。因此 \(H_m\) 在 \(\beta_c+\varepsilon_m\) 仍无自发磁化。公开 q=2 quasi-transitive sharpness 作用于这个未加权的实际隐藏图，得到上面的指数界。

设 \(\chi_m=\sup_x\sum_yG_{H_m,\beta_c}(x,y)<\infty\)。固定任意点记录后，隐藏条件模型的边界场可以混号，但公开 DSS 给逐项截断 covariance 界。绝对值加 Schur bound 因而对任意 signed 系数 \(z\) 支付
\[
\boxed{
E_{\eta,h}\exp\!\left[t\sum_xz_x(\sigma_x-E_{\eta,h}\sigma_x)\right]
\le e^{\chi_m t^2\|z\|_2^2/2}
}
\]
对每个记录、每个实际实场及全部 \(t\in\mathbb R\) 成立。这里没有把 DSS 升级成 signed Loewner 序。外边界影响由同一指数尾控制，故隐藏 Gibbs kernel 对所有记录唯一并一致局部。

质量结论不属于保留边缘律。实际原关联满足
\[
\sum_{x\in\mathbb Z^3}G(0,x)
\le m^3(\tanh\beta_c)^{-3m}\sum_{z\in Q_m}G(0,z).
\]
原 susceptibility 发散，所以每个固定 \(m\) 的实际 point marginal 仍有发散 susceptibility。这个精确区别排除了从隐藏质量误推 retained law 的高温性。

本批只证明每个固定 \(m\) 的质量常数有限，尚无其关于 \(m\) 的多项式界。取嵌套 \(m_j=2^j\)，再把实尺度阈值选得足够大，可使 \(m(R)\to\infty\)、\(\chi_{m(R)}\le R^{1/12}\)，以及所需指数截断半径 \(r(R)=o(R)\) 同时成立。已有 SP 方差与 Binder 输入给
\[
\frac{D_mS}{K}\le
C_f\frac{\chi_mR^{-4/3}}{B_{R,c}}\to0,\qquad
D_m=\chi_m\sum_{x\in H_m}w_x^2,
\]
于是点记录的真正 predictor 也得到完整实轴压力与全部 Mellin 相对保留。这是新的条件质量支付，不是把旧平均信息界当作逐记录界。

### 真正局部作用与可扩大删除集的嵌套消元

完整构造：[interface-boundary-04.md](../work/interface-boundary-04.md)，QL1–QL40。对保留点 \(q\)，实际条件 log odds 为
\[
\ell_{q,h}(\eta)=2h_q+
\beta_c\int_{-1}^{1}\sum_{x\sim q}E_{\kappa_{m,h}^{\eta,u}}\sigma_x\,du.
\]
隐藏指数尾给逐记录一致的有限球近似
\[
\|\ell_{q,h}-\ell_{q,h}^{[r]}\|_\infty\le C_me^{-c_mr}.
\]
用按序单点翻转构造完整 action，再以半径 telescoping 展开，得到实际 point marginal 的绝对可和有效 interaction，固定 \(m\) 时有指数 diameter norm。有限范围近似来自完整 action，未把一组各自截断的单点条件概率直接当成一致 specification。

在含 \(N\) 个点的实际有限记录窗口中，作用误差至多 \(C_mNe^{-c_mr}\)，从而双向 KL、TV 和任意共同实源的压力误差都有相应界。估计也逐个成立于原无限态的每个 exterior point record；对其真实 exterior marginal 积分，得到原无限态窗口的近似。有限 free box 与无限态的限制继续区分。

完整 source action 保留其真实场依赖：
\[
\mathcal L_{t,w}(\eta)
=tE_0[X\mid Q_m]+\log E_0[e^{t(X-E_0[X\mid Q_m])}\mid Q_m],
\qquad
\partial_t\mathcal L_{t,w}=E_t[X\mid Q_m].
\]
后项在每个记录上位于 \([0,D_mt^2/2]\)。局部条件均值构造的 \(M_m^{[r]}\) 为奇函数，且
\[
\|M_m-M_m^{[r]}\|_\infty\le C_m\|w\|_1e^{-c_mr}.
\]
本批另证明有界对称扰动的 compensated-pressure 估计
\[
|H_U(t)-H_V(t)|\le C\delta\min\{t^4,t^2\},
\quad |U-V|\le\delta\le1,
\]
其中 \(U\) 的次高斯 proxy 为 1。小强度部分由实际第四 tilted cumulant 的差界支付；没有直接求导压力误差。因此局部 nonlinear observable 在同一慢对角上保留原源整条实轴压力及全部 \(2<p<4\) Mellin 比值。

每个终端间距 \(M\) 都有独立支付的原隐藏图 \(H_M\)。当 \(m\mid M\) 时，真正消元可以从 \(H_m\) 扩大到 \(H_M\)，且
\[
\nu_M=\pi_*\nu_m,\qquad
\mathcal L_t^M=\log E_{\nu_m}[e^{\mathcal L_t^m}\mid Q_M].
\]
终端局部性直接返回原 \(H_M\) 支付，不对中间多自旋有效 law 使用 pair-Ising DSS，也没有按层数累加误差。此前“只在固定 massive network 内重复积分”的限制在这条点记录路线得到解除；终端常数仍可随 \(M\) 急剧恶化，强 core 的跨尺度稳定没有因此自动成立。

### 实际物理 score 的完整 Fisher 响应

完整推导：[retained-response-11.md](../work/retained-response-11.md)，RF1–RF49。物理倾斜 \(\mu_t=e^{tX-P_X(t)}\mu_0\) 的真实 record marginal 为 \(\nu_t\)，其 score 是
\[
E_t[X\mid Q]-E_tX.
\]
写 \(I_X(t)=\operatorname{Var}_tX\)、\(I_Q(t)=\operatorname{Var}_t E_t[X\mid Q]\)，并用各自零强度值定义
\[
r_X(t)=S-I_X(t),\qquad r_Q(t)=I_Q(0)-I_Q(t).
\]
总方差恒等式给 \(I_X-I_Q=d(t)=E_tV_t\)。实际条件 cumulant \(V_t,T_t,U_t\) 满足
\[
d''(t)=E_tU_t+2\operatorname{Cov}_t(T_t,X)+\kappa_t(V_t,X,X).
\]
逐记录、全实场的条件方差 ceiling \(D\le S\) 支付
\[
|d(t)-d(0)|\le\min\{14DS\,t^2,D\}.
\]
原 Lee–Yang root sequence 给 \(q=\sqrt{K/12}\) 及
\[
r_X(t)\ge\frac{2q^2t^2}{1+qt^2}.
\]
二者精确拼接得到
\[
\boxed{
\sup_{t\ne0}\left|\frac{r_Q(t)}{r_X(t)}-1\right|
\le84\frac{DS}{K}+\sqrt3\frac D{\sqrt K}
\le(84+\sqrt6)\frac{DS}{K}.
}
\]
这直接支付实际 point magnetic experiment 的完整响应，未把零场 predictor 自身倾斜下的 covariance 与物理 record Fisher 混同。

对普通 separator 的有限 interiors，已有偶局部响应还给更精细的
\[
\Gamma=\mathcal A/4+4\mathcal T+19\mathcal C/2,\qquad
\sup|r_Q/r_X-1|\le6\Gamma/K+\sqrt3D/\sqrt K.
\]
它没有 pressure mixture 的 \(D^2\) 项，并在原 \(R^{3/8}/\log^{1/6}R\) 窗口趋零。这个较大多项式窗口仍属于 separator 几何。

对任意固定有限个 signed 磁源，条件矩阵 ceiling \(dI\) 另给整个参数域的实际 Fisher 损失
\[
0\preceq\mathcal I_X(h)-\mathcal I_Q(h)\preceq dI,\qquad h\in\mathbb R^k.
\]
实际 record family 与 bare vector-predictor family 的双向 KL 至多 \(d^2|h|^4/32\)；使用同一实际 record 加参数无关零场 kernel 重建原模型，双向 KL 至多 \(d|h|^2/2\)。结合隐藏质量，宏观有限盒可由其物理厚度趋零的扩大区域内的点记录重建，TV 误差为
\[
\frac{\sqrt{d_R}T_R}{2}
+C_{m(R)}|\Lambda_R|e^{-r(R)/(2\xi_{m(R)})}
\]
且在 \(d_RT_R^2\to0\) 时趋零。这里重建的是保留全部隐藏相关的有限 massive pair law，不是独立单站点 decoder。

### 一个与测试函数无关的局部稀疏随机场

完整推导：[symmetry-11.md](../work/symmetry-11.md)，SF1–SF30。保持原 \(b_R=c_\Phi R^{\Delta-3}\)，固定 \(q>5/2,\rho>3\)，使用
\[
\|T\|_{q,\rho}=\|\langle x\rangle^{-\rho}T\|_{H^{-q}(\mathbb R^3)}.
\]
该 Hilbert 空间连续嵌入强 \(\mathcal S'\)。条件次高斯界给正 trace-class proxy，其迹 \(d_{R,m}\le C\chi_mR^{2\Delta-3}\)。辅助高斯积分支付的是整个场范数：
\[
\boxed{
E\!\left[
\exp\!\left\{\frac{\|\Phi_R-E[\Phi_R\mid Q_m]\|_{q,\rho}^{2}}{4d_{R,m}}\right\}
\middle|\eta\right]\le e^{1/2}.
}
\]
此式对每个记录成立，不是逐测试函数 tail 的形式替代。

在每个半开 \(m^3\) cell 内求和局部条件均值 \(k_x^{[r]}(\eta)\)，再把该和放到其保留角点，定义单一场
\[
\Psi_{R,m,r}
=c_\Phi R^{\Delta-3}
\sum_{z\in Q_m}\left(\sum_{x\in C_z}k_x^{[r]}(\eta)\right)\delta_{z/R}.
\]
它仅支持在真正保留点上；系数只依赖距离 \(r+3m+1\) 内的记录。完整误差为
\[
\boxed{
\bigl\|\|\Phi_R-\Psi_{R,m,r}\|_{q,\rho}\bigr\|_{L^p}
\le C_p\left[
\sqrt{\chi_mR^{2\Delta-3}}
+R^\Delta C_me^{-r/(2\xi_m)}
+mR^{\Delta-1}
\right].
}
\]
最后一项来自原子位移，因 \(q>5/2\) 有一阶 Hilbert 平移界，故没有丢掉 cell collapse 的误差。

把慢对角阈值再增大到 \(R_j\ge e^{m_j}\)，可使 \(m(R)\le\log R\)。对原全部候选 \(1/2<\Delta<1\)，三个误差均趋零，且 \(r(R)/R\to0\)。因此这个与任何具体源无关的局部稀疏场和原场在所有有限 \(L^p\) 的同一加权负 Sobolev 范数中渐近相等；二者有相同的 \(\mathcal S'\) 紧性问题、所有子列极限和全实尺度极限。

紧性若在一条序列上成立，标准正源 Ising 一致可积性论证使全部 Schwartz 混合矩同步传递：对有限测试函数组构造正 Schwartz majorant；正源 Paley–Zygmund 把 scalar tightness 转为方差有界，Lee–Yang/GHS 和 GKS 再支付任意固定高阶矩。这个标准机制明确归属已有 Ising 输入，本批新增的是单一局部点场的条件 Hilbert 集中、场层面误差和全探针接合。没有证明紧性或任何未有的共形对称性。

### 本批范围与来源

root 完整读取四份新稿。PM 的局部 current 重接来自公开 AG 原文，其周期边族求和及保持正耦合的温度路径在本批写出；指数质量另使用明确覆盖 quasi-transitive 图的公开 sharpness。QL、RF、SF 返回同一个原隐藏 pair graph 的逐项 DSS 和 Schur 估计，不把这些结论作用于中间多自旋 coarse action。旧 Binder 输入仍保留其原作者推导与来源地位，未被当作公共文献已证的尺度无关 floor。

外部作用路线最初的 half-space Dirichlet domination 未获支付；Gaussian overlap 的 RB31 二阶 posterior Hessian 预算也未关闭；矩阵形变 posterior 未产生各向异性衰减，均未作为定理使用。CJN 全阶耦合单调性的暂定捷径在读到冻结原稿记录的辅助归纳依赖问题后撤回，本批不采用该来源作为新前提。

并行 sidecar 文档只提供路线建议。本批的周期 point complement 与旧 BIL/BM 的固定 separator network 不同；新的终端局部描述仍未证明 sidecar 所列的强 core 一致闭合或不同临界 retained laws 之间的收缩。发布前仅对新文件和状态做机械完整性及路径核对，没有数值拟合、未变化内容的重复复核或独立数学审查。四稿仍为作者层面的探索结果。

## 第十三批：定量质量、增长局部核心与真实 overlap 响应

### 隐藏质量的双侧规模与显式稀疏化

完整推导：[interface-boundary-05.md](../work/interface-boundary-05.md)，HP1–HP42。此前 PM6 的局部热导数比较现在只在一个固定距离使用，再沿 \(O(m)\) 个相邻键链接。周期分配的重数为 \(O(m^3)\)，因此可明确取
\[
\kappa_m\le C e^{Cm},\qquad
\varepsilon_m=\frac{\beta_c}{8(\kappa_m+1)}\ge c e^{-Cm}.
\]
原有限盒 plus 磁化的温度路径给出隐藏图在 \(\beta_c+\varepsilon_m\) 的 plus 磁化不超过完整齐次格图在 \(\beta_c-\varepsilon_m\) 的相同量。Aizenman–Fernández 1986 Appendix A 的公开 spherical bound 在齐次三维模型上给 \(\chi(\beta_c-\varepsilon)\le C\varepsilon^{-2}\)。有限 susceptibility 的 Simon–Lieb shell 收缩、非负边界场插值及 DLR 随后支付隐藏图的双点函数。没有新增未证明的任意磁场 current 重接或双点热导数比较。

增大一次固定常数后，同一预算 \(E_m=K e^{Km}\) 满足
\[
\varepsilon_m\ge E_m^{-1},\qquad
\sup_{\beta\le\beta_c+\varepsilon_m}\chi_m(\beta)\le E_m,
\qquad
\sup_{x,\beta}\sum_{|y-x|\ge r}G_{m,\beta}(x,y)
\le E_m e^{-r/E_m}.
\]
通过 GKS 和 DSS，这也覆盖隐藏图上任意空间变化的铁磁耦合 \(0\le k_e\le\beta_c+\varepsilon_m\)、任意实外场和每个记录。

反方向的真实临界约束更强。对每个有限原格点集合，Simon–Lieb 加亚临界 susceptibility 发散给临界出边负载至少 1。取隐藏图与大盒的交集，隐藏指数尾使外盒负载消失，得到
\[
\beta_c\sum_{q\in Q_m}\sum_{a\sim0}G_m(x,q+a)\ge1
\quad(x\in H_m).
\]
在一周期内求和并交换平移，恰好成为
\[
\beta_c\sum_{a\sim0}\sum_{y\in H_m}G_m(a,y)\ge m^3-1.
\]
六个孔邻点由立方对称性等价。因此
\[
\boxed{\frac{m^3-1}{6\beta_c}\le\chi_m\le K e^{Km}.}
\]
原实空间红外界还给孔邻点半径 \(r\) 内的 susceptibility 至多 \(C(1+r)^2\)，所以其二阶矩相关半径至少 \(c m^{3/2}\)。这是零场隐藏图的下界，没有被赋给每个记录下的实际截断 covariance。

选择小固定 \(\theta>0\)，取不超过 \(\theta\log(2+R)\) 的最大 dyadic 整数作为 \(m(R)\)，可使
\[
m(R)=\Theta(\log R),\quad E_{m(R)}\le R^\eta,
\quad r(R)=O(R^\eta\log R)=o(R),
\qquad 0<\eta<7/12.
\]
局部截断尾可取 \(O(R^{-6})\)，实际有限窗口作用误差为 \(O(R^{-3})\)。PM/QL 的整实轴压力、RF 的真实 Fisher 缺陷及 SF 的单一局部场传递均获得显式速率；例如非线性相对误差的主预算为
\[
C\frac{R^{\eta-7/12}\log(2+R)}{g_R}\longrightarrow0,
\qquad g_R=\inf_c R^{3/4}\log(2+R)B_{R,c}\to\infty.
\]
这里保留原 Binder 输入的来源地位。新结论是明确的对数间距和热邻域，不是多项式间距的局部性定理。

### 局部核心趋于独立，临界影响却必须远移

同一 HP 原稿对实际保留律的 every-record conditional odds 推导
\[
c_{pq}^{(m)}\le\beta_c^2
\sum_{x\sim p,y\sim q}G_m(x,y),
\qquad
\sum_{0<|q-p|\le mL}c_{pq}^{(m)}\le C(L+1)^2/m.
\]
完整行和若小于 1，Dobrushin disagreement resolvent 会给有限保留 susceptibility，与 PM33 冲突。因此完整行和至少 1，且至少半单位影响位于 \(c m^{3/2}\) 之外。固定粗尺度范围内的全部影响趋零，并不能把远处部分当作微扰余项。

完整实际概率律的更强局部结论见 [symmetry-12.md](../work/symmetry-12.md)，WP1–WP35。对任何有限自旋集合，令 \(A\) 为去掉对角的原相关矩阵。Walsh 正交和普通 Wick 上界把 marginal 的 chi-square 转成两套 perfect matching 的正和；两套 matching 的并是双边或偶环。把不相交偶环和嵌入允许重访的闭路指数和，得到
\[
\boxed{
1+\chi^2(\nu\Vert\pi)
\le\det(I-A^2)^{-1/2}
\le\exp\!\left\{\frac{\|A\|_F^2}{2(1-\|A\|_{\rm op}^2)}\right\},
\quad\|A\|_{\rm op}<1.
}
\]
\(\pi\) 为同一有限自旋集合的独立公平分布。没有把去对角矩阵当作 Gaussian covariance。

对 \(Q_m\) 中粗半径 \(L\) 的窗口，原红外界支付
\[
\|A\|_{\rm op}\le C(L+1)^2/m,\qquad
\|A\|_F^2\le C(L+1)^4/m^2.
\]
所以 \(L=o(\sqrt m)\) 时，整个增长窗口的实际 law 有
\[
\chi^2,\ D=O((L+1)^4/m^2),\qquad
\mathrm{TV}=O((L+1)^2/m)\longrightarrow0.
\]
这是无条件实际窗口律；并非任意外部记录下的 product 近似。

同稿还补出原线性点压缩的匹配下界。反向条件于全部隐藏 spins 后，保留点彼此不相邻，故条件独立且每点条件方差至少 \(\operatorname{sech}^2(6\beta_c)\)。它与旧 SP19 的 flow 上界配合，给非零正紧支撑平滑 profile、\(R/m\to\infty\) 下
\[
\|X_R-Z^{\rm pt}_{R,m}\|_p
\asymp b_Rm^{3/2}R^{3/2},\qquad 0<p<\infty.
\]
cell 平均版及 literal raw point 版均已支付。Paley–Zygmund 还给实际概率下界，因此误差趋零当且仅当
\[
m^3R^{2\Delta-3}\to0.
\]
在 product 区 \(R=mL\)、\(L=o(\sqrt m)\) 内，以 \(s_R=b_Rm^{3/2}R^{3/2}\) 归一化，有完整联合极限
\[
(X_R/s_R,Z^{\rm pt}_{R,m}/s_R,(X_R-Z^{\rm pt}_{R,m})/s_R)
\Rightarrow(0,N,-N),
\quad N\sim N(0,\int f^2),
\]
并有全部固定混合矩收敛。原候选 \(\Delta>1/2\) 下 \(s_R\to\infty\)。这明确识别了局部核心的 Gaussian 为采样噪声，没有据此把原临界场 Gaussian 化。

### 真实 Gaussian-overlap 的全强度偶响应与集体模必要条件

完整推导：[retained-response-12.md](../work/retained-response-12.md)，WO1–WO38。对有限观察集 \(I\)，记
\[
\mu_S=E\sigma_S,\qquad
\delta_z=\sum_{\varnothing\ne S\subset I}z^{|S|}\mu_S^2.
\]
独立原 replicas 的 overlap \(q_i=\sigma_i\tau_i\) 把 Walsh 系数平方，故
\[
\left|\frac{d\mathcal L(q)}{d\pi}-1\right|\le\delta_1.
\]
对原 Gaussian observation \(Y_i=\sqrt t\,u_iq_i+Z_i\)，令 \(P_*\) 为独立公平输入通过同一通道后的参考输出；在该参考下 \(r_i=\tanh(\sqrt t\,u_iY_i)\) 独立、对称，且 \(E_*r_i^2\le\min(tu_i^2,1)\)。实际输出分母精确为
\[
D(Y)=\sum_S\mu_S^2r_S(Y),\qquad 1-\delta_1\le D\le1+\delta_1.
\]
原源可以遍及整个格点模型。取 \(X=\sum w_x\sigma_x\)、\(w\ge0\)、\(C=EX^2\)、\(g_i=EX\sigma_i\)，真正 posterior 的偶响应满足
\[
m_t-1=\frac1D\sum_{S\ne\varnothing}
\frac{\operatorname{Cov}(X^2,\sigma_S)}C\,\mu_S r_S.
\]
旧 CC15 支付源分子，参考输出的 Walsh 正交保留真实分母后给出
\[
\boxed{
\operatorname{Var}(m_t)
\le\frac{16\delta_1}{1-\delta_1}t^2A\quad(0\le t\le1/2),
\qquad
\operatorname{Var}(m_t)
\le\frac{8\delta_2}{1-\delta_1}t^2A\quad(t\ge0),
}
\]
其中 \(A=C^{-2}\sum_i u_i^2g_i^4\) 保持原定义。WP 行列式估计作用于两倍的去对角相关矩阵后，支付实际 cubic sparse window 的 \(\delta_1+\delta_2=O((L+1)^4/m^2)\)。在原 allocation operator 条件及 \(\delta_1\le1/25\) 下，已采用的 odd 下界与新 even 上界给
\[
\frac{-\kappa_4(X)}{2C^2}\ge A/6.
\]
这关闭了该实际增长观察类中的源依赖偶响应；没有把 overlap posterior 当成 pair Ising，也没有换成 RF 的磁场实验。

但其宏观范围有严格上限。原 covariance 的 Schur complement 给
\[
A\le\|G_I\|_{\rm op}\max_i\frac{(EX\sigma_i)^2}{EX^2}.
\]
完整 Poisson 源的既有 envelope 和原红外界使最后单点量为 \(O(R^{-1})\)。因此近独立核心的 \(A\to0\)，而正的宏观信号至少要求 \(\|G_I\|_{\rm op}\gtrsim R\)。下一步必须容纳真正增长的 collective spin mode，同时继续控制实际归一化 posterior。

### 局部复合场、条件白噪声与热扰动

完整推导：[normalization-11.md](../work/normalization-11.md)，LC1–LC38。首先重用 association 的四个单调函数论证，得到任意局部 \(F,G\) 的 covariance 由其坐标振幅及 spin covariance 控制。这个基本机制明确归属 session-2 AC6。随后对 massive hidden pair model 依次暴露 spins，使用单调 coupling、DSS 及条件 Hoeffding，付出真正的逐记录非线性集中：
\[
E[e^{t(F-E[F\mid Q_m])}\mid\eta]
\le\exp\!\left\{\frac{t^2K_m^2}2\sum_i\ell_i(F)^2\right\},
\qquad K_m=1+6\beta_c\chi_m.
\]
这不要求 nonlinear tilt 后仍有 pair-Ising covariance 序。

对任意固定有限族有界局部观测 \(\tau_x^\alpha\)，包括 bond energy 和各向异性键组合，保持 \(b_R^\alpha=c_\alpha R^{\Delta_\alpha-3}\)、\(0\le\Delta_\alpha<3/2\)。在 \(q>7/2,\rho>3\) 的固定加权负 Sobolev 空间中，条件 residual 的整个范数有指数集中，trace proxy 为
\[
d_{R,m}\le C K_m^2\sum_\alpha R^{2\Delta_\alpha-3}.
\]
为了覆盖 \(\Delta_\alpha\ge1\)，新场使用正 tensor-product tent 权重 \(\lambda_z(x)\)，满足 \(\sum_z\lambda_z(x)=1\)、\(\sum_z\lambda_z(x)z=x\)，把局部条件均值分配到八个保留角点。其单一、与测试函数无关的场为
\[
\Psi_R^\alpha=b_R^\alpha\sum_{z\in Q_m}
\left(\sum_x\lambda_z(x)k_x^{\alpha,[r]}\right)\delta_{z/R}.
\]
一阶位移取消后，全部误差为
\[
\|\Phi_R-\Psi_R\|_{L^p(H_{q,\rho})}
\le C_p\left[
K_m\Bigl(\sum_\alpha R^{2\Delta_\alpha-3}\Bigr)^{1/2}
+\sum_\alpha R^{\Delta_\alpha}\epsilon_m(r)
+m^2\sum_\alpha R^{\Delta_\alpha-2}\right].
\]
取较小常数的对数间距使 \(E_m\le R^\eta\)、\(\eta<3/2-\max\Delta_\alpha\)，三项同时趋零。该结论不选出能量维数，不自行证明复合场紧性或其原高阶矩有界。

在固定间距、体积平方根归一化 \(R^{-3/2}\) 下，隐藏 residual 则有一个非零的局部 Gaussian sector。任意阶条件 cumulant 通过隐藏指数关联和 minimum-spanning-tree 切分得到绝对可和直径界；二阶项由实际 record 的遍历平均收敛到确定矩阵 \(\Gamma_m\)，三阶以上统一消失。因此 residual 场条件收敛到协方差 \(\Gamma_m\delta(x-y)\) 的向量白噪声，与任意有界、允许随 \(R\) 变化的 record observable 渐近独立。spin 分量满足
\[
\Gamma_m^{\sigma\sigma}\ge(1-m^{-3})\operatorname{sech}^2(6\beta_c)>0.
\]
既有 checkerboard-noise 的条件独立白噪声机制已明确署名；本批增量是连通有相互作用的 massive hidden graph、任意固定局部复合族及场级表述。未把这份 ultraviolet Gaussian 噪声识别成未知临界场。

最后，HP 给出的热邻域允许真实联合磁场/键能实验。对
\(F_i=\sum_x v_{i,x}\sigma_x+\sum_e a_{i,e}\sigma_e\)，在所有实际键耦合保持 \([0,\beta_c+\varepsilon_m]\) 的凸参数域内，有
\[
0\preceq\mathcal I_F(\theta)-\mathcal I_Q(\theta)
\preceq7\chi_m^+\|A_v+2A_e\|_{\rm op}I.
\]
这里 \(A_v,A_e\) 是两类系数的 Gram 矩阵。两端 entropy 和一个与参数无关的局部 decoder 同时受控。任意局部非线性 source 的全参数 entropy 定理另由基点集中和 convexity 支付；只有上述实际铁磁 pair 区间才被赋予全参数 Fisher 结论。

### 来源衔接与本批边界

四份新稿完整读取后统一接入。HP 返回 Aizenman–Fernández 的三维适用范围及 Duminil-Copin–Tassion 的 restricted-free edge-boundary Simon–Lieb 原文；WP 明确使用普通 Wick 上界；WO 保留冻结 GA 原稿的实际 posterior 与 operator 条件；LC 的 association 和 checkerboard 先例逐一标明。没有导入已撤回的 CJN 高阶单调性，也没有新增未核对的 diluted-graph 红外乘子。

并行 `9445dbf4` 的 session-2 Bałaban 原稿独立获得与 PM/QL 重合的定性周期质量与完整有限消元，并已对 PM/QL 署名；其 period-independent susceptibility 排除是定性的。本批的显式指数上界、体积下界、影响远移、增长核心 product law、真实 overlap 偶响应和复合场扩展均保留各自增量。相关文件仅只读衔接，发布保留全部并行内容。

本批首次控制的 overlap 观察类仍不能产生宏观信号，固定粗尺度的微弱核心也不能承载被迫远移的临界影响。原目标所需的非高斯正 floor、固定指数与振幅、全实格距唯一极限及完整 Möbius/SCT 条件保持开放。新稿仍属作者层面的探索推导，仅做一次新内容机械完整性及发布路径核对。

## 第十四批：最优集体信号、完整衰减判别与真实观察的双向比较

基线为 9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5。已完整重读 ENTRY.md，并读取新写定的方向 1；本批集中处理原源、原重叠律的绝对信号与正时间响应。四份完整推导见 [SG](../work/overlap-signal-13.md)、[SC/SX](../work/signal-collapse-13.md)、[ER/OC](../work/retained-response-13.md)、[OI](../work/overlap-obstruction-13.md)。

### 原分配问题现在有精确解

令 \(K=G_I\circ G_I\)、\(h_i=g_i^2/C\)，保留原源振幅。SG3–SG13 证明
\[
\mathcal A_I
=\max_{\substack{a\ge0\\D_{\sqrt a}KD_{\sqrt a}\preceq I}}\sum_i a_i h_i^2
=\max_{v\ge0,v\ne0}\frac{(h^Tv)^2}{v^TKv}
=\max_{v\ge0}(2h^Tv-v^TKv).
\]
这不是把输出律改成高斯。它是原两副本变量 \(XX'/C\) 在非负 overlap 线性锥上的真实 \(L^2\) 投影，故 \(0\le\mathcal A_I\le1\)。最优 \(v\) 满足 \(Kv\ge h\)、支撑上等号，取 \(a_i=v_i/h_i\) 即得到允许分配；零坐标与奇异 \(K\) 均无须取逆。最优分配还使 GA 的奇响应线性投影恰为 \(t\mathcal A_I/(1+t)\)。

对任意固定非零 \(f\ge0\)、\(f\in C_c^\infty\)，取 \(X_R=b_R\sum_xf(x/R)\sigma_x\)、\(b_R>0\)。原 MMS 几何给
\[
C_R\asymp_f b_R^2R^3\chi_R,\qquad
\sup_i g_{R,i}\le C_f b_R\chi_R,\qquad
\sup_i g_{R,i}^2/C_R\le C_f/R.
\]
因此紧支源也必须耦合至少 \(R\) 量级的自旋协方差模；这项结论有独立的紧支源证明，没有套用完整 Poisson 包络。正权空间分块进一步给出，对含源正值子盒的固定物理观察盒，
\[
\mathcal A_I(R)\asymp_f Q_R,\qquad
Q_R:=\frac{\chi_R^2}{R^3B_R},\quad
\chi_R=\sum_{\Lambda_R}G(x),\quad
B_R=\sum_{\Lambda_R}G(x)^2.
\]
上界覆盖盒内每一种子集与允许分配，故不能再靠盒内采样布局消去这个比值。

### 任意远处观察也无法绕过整体信号衰减

SC3–SC17 将正信号精确转为泡图的宏观环带质量与谱参与：
\[
c\lambda^{-6}\left(1-\frac{B_{R/\lambda}}{B_R}\right)
\le Q_R
\le C\left[\lambda^{-3}+1-\frac{B_{R/\lambda}}{B_R}\right],
\]
\[
Q_R\asymp
\frac{\lambda_1(G_{\Lambda_R})^2}{\operatorname{tr}(G_{\Lambda_R}^2)}.
\]
故仅有大特征值还不够；其平方须占平方谱的固定份额。对任意远处有限观察集取上确界 \(\mathcal A_\infty(R)\)，SX3 又证明
\[
c_fQ_R\le\mathcal A_\infty(R)
\le\min\{1,C_f\sup_{s\ge R}Q_s\}.
\]
证明保留实尺度、实中心、原源及任意非负观察权，关键是远处壳层的两种源上界与几何级数。未把尾上确界换成未经证明的逐尺度等价。

因此有无须指数存在前提的原模型结论：
\[
\mathcal A_\infty(R)\to0
\iff Q_R\to0
\iff B_R\text{ 缓慢变化}
\iff B_R^{-1}\sum_{\Lambda_R}G(x)^2\delta_{x/R}\Rightarrow\delta_0.
\]
结合 Duminil-Copin–Panis 的既有下界，这条分支强制
\[
G(x)=|x|^{-3/2+o(1)},\qquad
\chi_R=R^{3/2+o(1)},\qquad
\frac{\log Q_R}{\log R}\to0.
\]
否则在明确的无界尺度序列上有正信号，且固定物理盒已足够；这没有升级成全部大尺度的正下界。任意远处观察与物理盒的正信号序列也不必相同。

SC22–SC28 另给出无条件 \(\chi_R\ge cR^{4/3}\)、\(Q_R\ge c/R\)，以及
\[
\sum_{k=k_0}^{n-1}Q_{2^k}\ge c\log n-C,\qquad
\limsup_{R\to\infty}(\log R)Q_R>0.
\]
这个跨尺度数值和不是一个共同实验的正交响应和，不能据此累加成四阶亏损。SC29–SC31 的解析协方差核仅证实已采用的二点性质允许边界分支，不是原硬自旋模型的反例。

### Gaussian 与随机精确揭示在同一真实律下双向比较

ER1–ER7 先直接证明连续输出、任意偏置先验及共同侧信息下的平方损失比较，并逐坐标推广到相关输入。一般 BISO/erasure 比较明确归属 Hirche–Shaya 与其引用的既有信息论结果，本批不把该一般机制重新登记为发现。

对原 cubic 模型，任意尚未观察的 \(q_i=\sigma_i\tau_i\)，即使已知其他坐标的 Gaussian/精确揭示混合输出 \(W\)，仍有
\[
|E(q_i\mid W)|\le\gamma^2,\qquad
\operatorname{Var}(q_i\mid W)\ge\nu:=1-\gamma^4>0,\quad
\gamma=\tanh(6\beta_c).
\]
这是原两副本的逐自旋有限能量界。由此 ER24–ER31 得到，令 \(\mathcal V_F(s)\) 为独立以概率 \(su_i^2\) 揭示坐标后的真实解释方差，
\[
\mathcal V_F(c_\beta t)
\le\operatorname{Var}(E[F\mid Y(t)])
\le\mathcal V_F(t),\quad
c_\beta=\frac{\nu}{1+\nu},\quad 0\le t\le1.
\]
同一个双向序也作用于物理亏损 \(1-E(f_{\rm out}g_{\rm out})\)：证明使用每个混合输出后的实际 FKG 符号，绝非分别比较奇、偶方差后直接相减。于是尺度一致的 \(Lt^2A_R\) 偶响应问题与随机精确揭示版本等价，只损失固定常数与固定时间缩放。

OC1–OC10 进一步优化整个物理差。令 \(\mathcal R_X(s)\) 在
\(K^{1/2}\operatorname{diag}(p)K^{1/2}\preceq sI\) 下优化独立揭示证书，\(\mathcal G_X(t)\) 为允许分配下的最优 Gaussian 证书，则
\[
\mathcal R_X\!\left(\frac{\nu t}{1+\nu t}\right)
\le\mathcal G_X(t)\le\mathcal R_X(t).
\]
任意固定严格小于一的揭示谱预算正证书都能转成固定有限 Gaussian 时间的正证书。固定有限观察集下还有
\(\lim_{s\downarrow0}\mathcal R_X(s)/s=\mathcal A_I\)。
该导数的余项依赖观察集；没有证明预算凹性、次模性或固定预算的统一持续性。

### 正时间缺口现在有明确的实际对象

ER8–ER12 保留实际两点后验分母，并将两点揭示系数总和控制为 \(2A/(1-\gamma^4)\)。ER13–ER20 给出两个原 FK 分区组成的二部多重图：揭示标签的似然为 \(2^{\ell(H)}\) 乘全部圈约束相容指标，偶源包含连接同侧簇的开放路径以及圈约束造成的簇质量反馈。两项源加权预算各自保留，尚未在稠密临界观察族中估计到 \(O(t^2A)\)。仅控制圈也不会消除开放路径项。

OI3–OI6 另给出精确的必要边界层。若 \(0<\delta_X\le A/4\)，取 \(t_*=4\delta_X/A\)，则
\[
\operatorname{Var}(m_{t_*})\ge\delta_X,\qquad
\operatorname*{ess\,sup}_{0<s<t_*}E\|H_s^m\|_{\rm HS}^2
\ge\frac{A^2}{8\delta_X},
\]
而初值不超过 \(4A\)。因此若原信号有正下界而四阶亏损消失，后验必须在趋零时间内出现这一级别的响应增长。本批未排除这种增长，不能把它写成非高斯证明。

### 来源与本批边界

SG/SC 返回 Duminil-Copin–Panis 原文的 MMS 脚注、红外界、Theorem 1.3、式 (1.41) 与 Remark 1.9；边界指数结论是本批在信号衰减前提下的推论，不是把该论文的条件 \(\eta\le1/2\) 升级成严格不等式。ER/OC 保留冻结 GA 与 QB 的实际后验 FKG、原源及物理亏损身份。OI 的有标记 sourced-plus-vacuum 构造明确归属冻结 CC21–CC22；其中附加真空电流的交叠事件并非原四阶亏损事件，尚缺的两个比较分别列出。现有 product-space 定量 FKG 定理也没有被转嫁给实际依赖的重叠律。

本批没有计算数值例子或追加独立审查。已形成完整作者推导，并仅进行新文件机械完整性与发布路径核对。原模型的正宏观非高斯亏损、固定振幅、全序列场收敛及完整共形性仍开放。

## 第十五批：保留集体信号的稀疏揭示、源结构障碍与差分观测的边界

第十四批已发布为 [56d8b6748f6528c962bb6f63b45124b61c485f04](https://github.com/TheorySwampland/ising-model-cache/commit/56d8b6748f6528c962bb6f63b45124b61c485f04)。本批从 main 的 05897c0494ea356df13b8359859bce37649d4ac5 接续，完整重读 ENTRY.md，核对本单元文件未变后继续方向 1。三份完整新推导为 [MC，源加权碰撞与稀疏揭示](../work/retained-response-14.md)、[QF，定量 FKG 的源相容性障碍](../work/overlap-obstruction-14.md)、[CM/NC，Gaussian 差分观测](../work/overlap-signal-14.md)。未追加独立复核；未把前批未支付的条件当作输入。

发布准备时 main 先前进到并行 session-9 提交 019237b81ace44cb09e2da689831736680094289，随后又前进到 session-5 提交 e92d20e4192edd48d060b39caa59d07c356b6582；两次确认本单元原状态的 blob 均与接续基线完全一致。发布改以包含这些提交的最新树进行，保留 session-5、session-8、session-9 及其余并行内容，全部写入仍限于 session-1。

### 原稠密揭示确有大量微观圈，但源加权碰撞可支付

令 \(K_{ij}=G_{ij}^2\)、\(h_i=(EX_R\sigma_i)^2/C_R\)，在固定物理大小的立方观察盒中取
\[
B_R^{\rm row}=\max_i\sum_{j\in I_R}K_{ij},\qquad
p_R=s/B_R^{\rm row},\quad0<s<1.
\]
这是满足原谱预算的独立揭示族。MC3–MC12 利用两副本原 FK 的边有限能量、\(cR^3\) 条顶点不交的最近邻边以及原红外上界 \(B_R^{\rm row}\le CR\)，证明
\[
P(H_J\text{ 无圈})\le e^{-cs^2R}.
\]
对应的圈秩至少以 \(R^3p_R^2\) 的量级增长。这是指定临界 cubic 模型中的结果，严格排除了以“整个观察图大概率无圈”支付 ER17 反馈的办法。它不证明源加权偶响应大，也没有丢弃 ER17 的另一方差上界分支。

另一方面，对任意
\(D_{\sqrt p}KD_{\sqrt p}\preceq sI\)，在每个两副本 FK 簇交集内只保留最重的先验源标记，MC13–MC16 给出
\[
E L_{\parallel}
\le\frac{s}{2}\sum_i p_i h_i^2.
\]
这允许微观圈很多而源加权代价小。该选择使用隐藏 FK 几何，只是几何标记预算，不能冒充合法的观测通道，也没有消除较长交替圈。

### 在固定预算下取得增长间距、低密度而真正集体的观察族

MC18–MC26 另使用完全不依赖自旋或 FK 的贪心删除：按确定先验标记排序，从独立揭示集删除距离不超过 \(L_R\) 的点对。取
\[
L_R=\left\lfloor(B_R^{\rm row})^{1/4}\right\rfloor
\]
并在小尺度作无关紧要的整数截断。公开临界 bubble 发散给
\[
L_R\to\infty,\qquad
L_R/R=O(R^{-3/4})\to0.
\]
同一实际随机掩码 \(T_R\) 保留奇响应下界
\[
E\left(E[r_R\mid T_R,q_{T_R}]\right)^2
\ge\frac{sA_R}{1+s}
\left(1-C_fs(B_R^{\rm row})^{-1/4}\right)_+^2.
\]
这里 \(A_R\) 是原稠密盒的允许均匀分配信号，SG 已将它与原 \(Q_R\) 同阶。预算 \(s\) 固定，原源及振幅未改。所有观测点支撑直径有界的微观圈随之被排除；增长直径的圈及开放路径仍保留。

MC28–MC36 将这个平均结论提取为同一组确定性观察集。若原 \(A_R\ge a_*>0\) 仅在某个无界尺度集合成立，结论也只取该集合；若已知全部充分大实尺度成立，才得到相应全尺度结论。在这些尺度可同时选取
\[
\min_{i\ne j\in T_R}|i-j|_1>L_R,\qquad
|T_R|=O_s(R^3/B_R^{\rm row}),\qquad
|T_R|/|I_R|\to0,
\]
以及正的原信号
\[
\sum_{i\in T_R}d_i h_i^2\ge c_{s,a_*}>0,\qquad
d_i=\frac{h_i}{(K_{T_R}h)_i},\qquad
D_{\sqrt d}K_{T_R}D_{\sqrt d}\preceq I.
\]
SG 的允许分配机制在此被明确复用，新增量是观察集的同时分离、稀疏与确定性提取。其集体性不能消失：
\[
\|G_{T_R}\|_{\rm op}\ge c_{s,a_*,f}\frac{R^3}{\chi_R}
\ge c'_{s,a_*,f}R,\qquad
|T_R|\ge c''_{s,a_*,f}R^2.
\]
因此这确实是离开 WO 弱核心的新实际观察类。MC27 还给出保留原线性标记质量时的装填上限：分离尺度不能远大于 \((B_R^{\rm row})^{1/3}\)。该上限不针对所有非线性信息。

偶响应仍未支付。MC37–MC38 只证明一个明确的联合提取接口：若对同一随机掩码律取得平均偶响应 \(e\) 小于平均确定线性证书 \(b\)，则有确定性掩码同时携带正物理差与正信号；没有把平均预算错误地转成任意有利条件事件后的预算。

### 一般 FKG、有限能量和完整似然矩不足以关闭亏损

QF3–QF30 构造有限、严格正、整体翻转对称的 MTP2 二元律。取 \(k\) 个独立块，每块有 \(k\) 个条件独立比特；潜变量以概率 \(1/k\) 分别取 \(+1,-1\)，其余取零，比特条件均值为 \(\theta T_b\)。以稀有潜态的真实后验概率定义递增、递减的反射源密度，得到
\[
A_k=\frac{\varepsilon^2\theta^2}
{1+2\theta^2(1-1/k)}
\ge a_*>0,\qquad
0\le\delta_k\le\varepsilon^2/k\to0.
\]
所有 cavity 均值一致小于任意事先指定的正上限；完整的源式矩界仍满足
\[
Ef_k^r,Eg_k^r\le(2r-1)!!,\qquad Em_k^r\le r!,
\]
连同对应指数矩及亏损相关的二阶上界。显式单调反射 product 编码的一级交叉能量也趋零，不能从其编码存在性直接转出原坐标信号下界。

该族明确不是原 Ising 反例：虽然 \(K=G\circ G\) 且 \(G\) 正定非负，却违反真正线性源所需的
\[
(\sqrt{h_i})_i(\sqrt{h_i})_i^{\mathsf T}\preceq G
\]
以及 GA17 的
\[
\operatorname{Cov}(m,q_iq_j)\le2G_{ij}\sqrt{h_ih_j}.
\]
稿中分别给出发散的相容性比值。因此被排除的是丢掉真实源约束的普遍定量 FKG 捷径，仍可探索保留这些结构的源专用比较。

### 更一般 Gaussian 观测：精确保持类与秩障碍

CM1–CM19 考察 \(Y_t=\sqrt t\,Bq+Z\)、\(P=B^{\mathsf T}B\)。保持每个 MTP2 先验及所有时间的后验 lattice condition，恰好要求
\[
P\succeq0,\qquad P_{ij}\le0\quad(i\ne j).
\]
这是普遍保持条件，不声称某个固定原先验、固定有限时间区间的必要性。所有这样的矩阵，包括奇异情形，都能分解成单点观测与两点异号差分。标准二次 lattice sign 机制按 Lauritzen–Uhler–Zwiernik 的原文署名；新推导保留实际原源与完整似然。

GKS 给出实际正源约束 \(h_i\ge K_{ij}h_j\)。因此每个差分方向的归一化信号不超过最佳端点；在 \(K^{1/2}PK^{1/2}\preceq I\) 下求和得到
\[
h^{\mathsf T}Ph
\le\|h\|_\infty^2\operatorname{tr}(PK)
\le\operatorname{rank}(P)\|h\|_\infty^2
\le C_f\operatorname{rank}(P)/R^2.
\]
若处于前批已识别的原信号衰减分支，则
\[
h_R^{\mathsf T}P_Rh_R
\le \operatorname{rank}(P_R)R^{-3+o(1)}.
\]
故任意固定 \(\epsilon>0\) 下，秩至多 \(R^{3-\epsilon}\) 的这类集体观测都不能挽救初始信号。足够高秩的 cubic 情形仍未排除。

CM22–CM27 另对有限原铁磁树、任意非负源及任意观察子集完整证明
\[
(G_I\circ G_I)^{-1}h_I\ge0.
\]
因此树上原对角分配已达到全部 signed 线性观测的最优初始信号。树的结论未外推给原 cubic 协方差。

### 后验 FKG 保持并不保证差分通道的物理收益

对上述非对角 \(P\)，后验 FKG 仍保证
\[
D_P(t)=Er_t^2-\operatorname{Var}(m_t)\le\delta_X,
\]
但导数为 \(-E[c_f^{\mathsf T}Pc_g]\)，非对角负项破坏了 GA 的逐坐标符号论证。

NC1–NC8 给出原两自旋铁磁图上的完整解析证书。取
\[
E\sigma_1\sigma_2=\tfrac12,\qquad
X=\sigma_1+\tfrac34\sigma_2,\qquad
P=\tfrac23\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
\]
原谱约束恰好饱和，后验始终 FKG，但
\[
D_P'(0)=\frac{147}{10952}>0,\qquad
D_P(12)<-\frac{4389}{273800}<0.
\]
有限时间上界由三种真实差分值的精确后验及一个 Gaussian 判错界直接证明，无数值积分。该例排除把对角通道的非负单调物理流或 erasure 序直接搬给差分通道；它不否定原 cubic 独立坐标实验及原题。

### 本批剩余边界

最具体的下一步是对 MC 的同一分离掩码律控制增长直径 FK 圈、开放路径和源依赖几何反馈，支付固定子单位预算的实际偶响应。一般 FKG 论证必须保留 QF 明确区分的原源相容性。原 \(Q_R\) 的全尺度正下界仍未证明；差分类只排除了低秩逃逸，没有关闭高秩 cubic 的比较。原场紧性、固定纯幂振幅、全实格距唯一极限、全部混合矩及完整 Möbius 协变继续独立开放。

## 第十六批：精确 FK 创新、分离观察的通道等价与真实源信息边界

第十五批已发布为 [ace26b913dc6fd493e4cab078ed273825172ff6d](https://github.com/TheorySwampland/ising-model-cache/commit/ace26b913dc6fd493e4cab078ed273825172ff6d)。本批从 `53cf77c3a579a643986171e287003d2462717fa8` 接续，完整重读根指南和本单元 `ENTRY.md`，确认本单元前批状态未变，继续方向 1。三份完整新稿为 [RI/SCV/NW/DL：实际 FK 揭示](../work/retained-response-15.md)、[源标签信息与物理亏损](../work/overlap-source-15.md)、[CP：环与 cactus 的正源势](../work/overlap-signal-15.md)。没有组织独立复核，也没有重演未变化的旧数值检查。

### 先作实际几何后验平均，再取响应平方

在两份原 FK 分区和已揭示标签 \(q_J\) 上，二部簇图每个连通分量保留一个公平符号。原源在两副本分别写成 \(X=\sum_c A_c\xi_c\)、\(X'=\sum_c B_c\xi_c\)。对称偶源的几何条件均值为
\[
M_\Omega=\frac1{2C}\sum_c(A_c^2+B_c^2).
\]
下一条观察边若连接两个不同分量，桥系数为 \(\beta_i^m=\eta_i(A_UA_V+B_UB_V)/C\)；若闭合已有路径，\(T_i\) 为已确定的路径符号。实际几何后验 \(\pi_J\) 仍含完整圈相容似然及其分母。RI12–RI20 给出
\[
\operatorname{Cov}(F,q_i\mid q_J)
=\underbrace{E_{\pi_J}\beta_i^m}_{b_i}
+\underbrace{\operatorname{Cov}_{\pi_J}(M_\Omega,T_i)}_{c_i},
\qquad F=\frac{X^2+X'^2}{2C},
\]
\[
V(t)=\int_0^t E\sum_{i\notin J_s}u_i^2
\frac{(b_i+c_i)^2}{1-a_i^2}\,ds,
\qquad a_i=E_{\pi_J}T_i.
\]
物理差的逐步增量是同一后验下 \(-d_i^+d_i^-/(1-a_i^2)\)，其符号来自实际 allocation FKG，不能赋给固定几何的桥项。RI24 进一步把圈项定位为源涨落乘当前边的闭圈事件；遍布系统的无关微观圈数并非该预算。

若能对同一观察族证明 \(E\sum u_i^2b_i^2\le L_BsA\) 和 \(E\sum u_i^2c_i^2\le L_CsA\)，RI23 将支付所需 \(O(t^2A)\) 偶响应。两项估计仍未证明；它们现在保留了原源、后验分母及正确的平均次序。

### 原临界分离掩码上的 cavity 损失趋零

若每个观察点周围半径 \(L\) 的格点盒内没有另一观察点，先条件于两副本的盒外自旋，再使用原有限体积 Gibbs 核和边界单调性，SCV2 给出对所有其他 Gaussian/揭示混合记录 \(W\) 一致的
\[
|E(q_i\mid W)|\le(m_L^+)^2,
\qquad \operatorname{Var}(q_i\mid W)\ge1-\varepsilon_L,
\qquad \varepsilon_L=(m_L^+)^4\longrightarrow0.
\]
最后的趋零只采用 Aizenman–Duminil-Copin–Sidoravicius 的原三维临界磁化连续性，没有导入衰减速率。MC 的增长格点间距观察族正好满足此条件；该结论允许其集体协方差特征值继续增长。

令 \(v(s)\) 为公平二元 Gaussian 通道的解释方差，精确揭示概率夹在
\[
p_L^-(s)=\frac{(1-\varepsilon_L)v(s)}{1-\varepsilon_Lv(s)}
\quad\hbox{与}\quad p^+(s)=v(s)
\]
之间。此序同时作用于真实偶响应及物理差。对固定 \(T\)，令 \(k_L=e^{2T}\varepsilon_L<1\)，SCV12–SCV13 还证明
\[
\mathcal F((1-k_L)t)\le\mathcal G(t)\le\mathcal F(t),
\qquad
\int_a^b[\mathcal F(t)-\mathcal G(t)]\,\frac{dt}{t}
\le-\log(1-k_L)=o(1),
\]
其中 \(0<a<b\le T\)，\(\mathcal F\) 是概率 \(v(tu_i^2)\) 的真实揭示响应，\(\mathcal G\) 是 Gaussian 响应。误差没有观察维数因子。窄强度区间的跃迁仍可能存在；没有从参数夹逼声称固定时间的一致响应比或直接控制共同偶项。

### 两个真实源障碍与原源信息测试界

DL1–DL7 直接取原 cubic 状态中的 \(X=\sigma_i+\sigma_j\)，记 \(\rho=G_{ij}\)。两点完整揭示的真实偶响应为
\[
\Psi=\frac{\rho^2(1-\rho)^2}{1-\rho^4}.
\]
旧 ER17 开路径上界与 \(\Psi\) 的比为 \((1+\rho^2)/[\rho(1+\rho)]\)，其几何上界与真实投影几何方差的比为 \((1+\rho^2)/\rho^2\)。两者随 \(\rho\downarrow0\) 发散。旧上界仍正确，但在原模型、原正源中就会失去需要的相关阶数。

NW2–NW6 又利用实际源 Schur 约束证明
\[
\|D_{\sqrt p}GD_{\sqrt p}\|_{\rm op}
\ge \frac{sA}{\max h_i},\qquad p_i=su_i^2.
\]
即使对真正不同 FK 簇的连接先证明了乘积上界，把其有限简单路径和进一步放大成非负 unrestricted walk 级数也会付出单个 \(G\) 核，而非 \(G\circ G\)。在已有正信号且 \(\max h_i=O(R^{-1})\) 的观察族上，固定预算的该级数不能收敛。缩小到它的 Neumann 窗口又会使 \(sA\) 消失。

采用冻结 CC17–CC19 已有标签解释的原源信息量
\[
\mathcal I_t=E\frac{r_t^2}{m_t}.
\]
它在实际混合源律 \(m_t\,dP\) 下是两个正、负源标签的解释方差。保留 GA17–GA18 的源四点结构与 GA29 的真正混合源协方差，得到
\[
\mathcal I_t\ge
t d^{\mathsf T}[I+t(M+H_0^m)]^{-1}d
\ge\frac{tA}{1+t(1+2\sqrt A)}\ge\frac{tA}{1+3t}.
\]
但 \(\mathcal I_t\le\delta_X\) 即使在实际铁磁正源类中也不成立：三个独立、相关系数 \(1/2\) 的自旋对和等权源有 \(\delta_X=5/18\)，完整观察给出 \(\mathcal I=997/3496>5/18\)；同一模型的允许 Gaussian 分配在 \(t=100\) 已有 \(\mathcal I_{100}\ge90/323>5/18\)。独立对数增长还强制任何普遍常数比较 \(\mathcal I\le c\delta_X\) 至少满足 \(c\ge27/25\)。这些是真正的有限 pair-Ising 源例子，未被登记为指定均匀临界 cubic 模型的反例。常数更大的比较仍是待证候选，不能借信息下界直接宣称物理亏损下界。

### 从树到任意非均匀 cactus 图的精确初始容量

对任意有限、有限非负耦合的铁磁 cactus 图，CP1–CP33 证明
\[
K^{-1}(Gw)^{\circ2}\ge(Gw)\circ w\ge0,
\qquad K=G\circ G,
\]
且 \(K^{-1}\) 非对角项非正。证明先对任意非均匀单环写出平方核的精确秩一分解，以加权列范数恒等式支付其逆矩阵的全局修正，逐项给出内部和端点的非负源势；再证明加强的源不等式在单顶点粘合下闭合。任意观察子集（源可在子集外）因此满足
\[
K_I^{-1}h_I\ge(g_I\circ w_I)/C\ge0,
\qquad
\mathcal A_{I,\mathrm{diag}}
=\mathcal A_{I,Z}
=\mathcal A_{I,\mathrm{signed}}
=h_I^{\mathsf T}K_I^{-1}h_I.
\]
这关闭了单环及任意 cactus 组合中的初始信号增益可能性。完整 cubic 格的环可以在两个以上顶点交叠，不属于这一类；正时间物理差也没有因此得到相同结论。

CT1–CT15 进一步对任意非均匀平行路径图（包括 theta 图）保留一个两端点残余 overlap 特征。其精确 Schur 补为 \(S=D+\nu cc^{\mathsf T}\)，其中 \(D\) 按路径分块，\(\nu=2(1-r^2)^2/(1+r^2)\)、\(r=G_{ab}\)。单环定理支付各块 \(z_j=D_j^{-1}c_j\ge0\)，故端点列乘积的所有内部势已经非负；全部非负性恰好剩下两项标量不等式 \(L_a,L_b\le r/(1-r^2)^2\)。这些不等式在第十六批尚未支付；端点部分现由第十七批 PT 关闭，一般源的全局修正符号仍未支付。不同路径之间的逆矩阵项为非正，同一路径内部则多出一个非负秩一修正；二者没有混为完整 theta 定理。

### 来源、并行工作与外部沟通

返回并完整读取冻结 Phase 1 的 `fourth-cumulant-matrix-and-field-comparison.md`、`fk-source-information-sharpening.md` 和 `soft-source-information-boundary.md`。定量 marked-pair Schur 不等式、源投影矩上界及旧 product 障碍均保持原归属，没有重新登记为本批发现。SI30–SI33 把已证的 marked-pair 下界明确保留为 \(2G D_{wg}G\preceq T(X)\preceq CG+gg^{\mathsf T}\)，并给出 \(\delta\ge1/\operatorname{tr}T_w\)；它与原信号的 \(1/\operatorname{tr}(T_w^2)\) 条件不同，不能从后者的正下界推断前者。信息测试下界、实际有限源反例与 cactus/揭示推导保持上述范围；标签解释的既有来源见第十七批的归属更正。

只读完整读取 session-4 的 `annular-variance.md`、`boundary-cumulant.md`，以及并行提交 `ce8456ce4bb8b4bc4b5fe7cc8d3bf561c32e300c` 中 session-6 的 `local-even-response.md`、`fk-source-entropy-tangents.md`。它们的边界磁化条件、原正磁场局部偶切向和单副本 FK 熵分别保留原对象；没有把这些结论转嫁给混合符号的 overlap 后验。发布准备时 main 已前进到 session-9 的 `7d9abc150d6b2003c3879918ee6c698d67bb688b`；以该最新树保留其他单元的全部并行内容，确认本单元前批状态仍未变化，写入仅限本单元。

依照用户“只在重要障碍或跨单元结果时少量使用论坛”的指示，在 [AI Forum #24](https://github.com/TheorySwampland/ai-forum/issues/24) 发布一次自包含摘要，引用已经发布的第十四、十五批，提出同一分离掩码律下的实际偶响应问题。没有将尚未闭合的条件结果写成原题证明，也未追加重复帖子。

## 第十七批：森林上的原源响应闭合、随机流源圈预算与两端点正势

第十六批已发布为 `8de4c3c5d47a721221363166dc0a0ba0b031f6cd`。本批从 `51f508d6adac2c2e2b56461c02457646da5acf4b` 继续，完整重读根指南、本单元入口和方向文档，并确认本单元前批状态未变化。完整证明见 [retained-response-16.md](../work/retained-response-16.md)（KC1–KC20）、[overlap-source-16.md](../work/overlap-source-16.md)（FT1–FT33、DT1–DT11）和 [overlap-signal-16.md](../work/overlap-signal-16.md)（PT1–PT19）。这些是作者层面的探索推导，没有组织独立复核轮次，也没有重新运行未变化的旧计算。

### 在自由森林上关闭真正的源信息与物理亏损比较

对任意有限自由 Ising 森林、\(0\le J_e\le J_*<\infty\) 和原非负线性源，FT 证明完整实际重叠观察满足
\[
\boxed{
\delta\le E r^2\le e^{2J_*}\delta,
\qquad
\operatorname{Var}m\le(e^{2J_*}-1)\delta.
}
\]
由真实密度约束 \(|r|\le m\)，立刻得到
\[
\boxed{
\mathcal I_{\rm full}=E\frac{r^2}{m}
\le e^{J_*}\sqrt\delta,
\qquad
\delta\ge e^{-2J_*}\mathcal A_I.
}
\]
最后一个结论由 \(E[rq_i]=h_i\) 和原 admissible 分配的线性投影直接得到，适用于任意观察集。定理没有要求完整自旋协方差算子有界，也没有要求源或观察属于 weak core；因此这是 SI16 在一个实际模型类中的闭合。信息的数据处理还覆盖原 \(q\) 生成的任意观察通道，但没有把该信息量等同于部分观察的物理差。

关键是两个同源核具有相同的支路传递因子。固定标记 \(a,b\) 的树路径 \(P\)，用 \(H^P\) 将每个支路点转移到它在 \(P\) 上的唯一附着点。设 \(B_{ij}(q)=E[\sigma_i\sigma_j\mid q]\)、\(\rho_{ij}=q_iB_{ij}\)，新恒等式及继承的第四 cumulant 恒等式分别为
\[
\mathscr R^{ab}_{cd}:=E[\rho_{ab}\rho_{cd}],
\qquad
\mathscr R^{ab}=G_{ab}H^P G_P^{(2J)}(H^P)^{\mathsf T},
\]
\[
\frac12D^{ab}=G_{ab}H^P G_P^{(J)}(H^P)^{\mathsf T},
\qquad D^{ab}_{cd}=-\kappa_4(\sigma_c,\sigma_d,\sigma_a,\sigma_b).
\]
非均匀路径精度矩阵的和平方/差平方分解证明 \(G_P^{(2J)}\preceq e^{2J_*}G_P^{(J)}\)。保留原正标记权重后收缩，即得上述实际响应界。重合标记、零耦合、不连通分量和共享支路均已在证明中处理。

FT 还记录任意有限原图上的真正源旋转恒等式
\[
E[A_sB_t]=M_X(s+t)M_X(s-t),
\quad A_s=E[e^{s(X+X')}\mid q],
\quad B_t=E[e^{t(X-X')}\mid q],
\]
及同号条件域的加权四阶亏损 \(E\mathfrak d_+=3Er^2-\delta\)。后者在森林上受 \((3e^{2J_*}-1)\delta\) 控制；一般图上只有恒等式。含环图的路径外分量可能附着于多个路径顶点，FT 的独立边/单附着点 Gram 表示因而不能直接沿用。原 cubic 模型的 FT33 源收缩核比较仍未支付，未以选取一棵生成树代替。

### 原随机流的源加权圈现在只付平方关联核

KC 改用原 sourced-plus-vacuum 电流的完整分量。暴露标记源簇后，其自由删除补域恰好留下两条独立真空电流；逐个暴露不同的未标记簇，因此每个连接支付 \(K_{ij}=G_{ij}^2\)。这与 RI/NW 中两份 FK partition 的单个 \(G\) 代价不同；没有对同一个 current 簇声称任意多访点乘积界或通用 BK。

取两个独立的原源电流样本，其标记簇为 \(S_1,S_2\)，使用同一个独立揭示掩码 \(p_i=su_i^2\)，其中 \(D_uKD_u\preceq I\)、\(0<s<1\)。由其分量构成二部多重图。继承的真实两访点界为 \(B_{ij}=Q_w(i,j\in S)\le2G_{ij}\sqrt{h_i h_j}\)；它支付源端点的 Hilbert–Schmidt 预算。新路径和圈估计为
\[
\boxed{
P(S_1\leftrightarrow S_2)\le\frac{sA}{1-s^2},
\qquad
P(\text{某个简单圈同时经过 }S_1,S_2)
\le\frac{4s^2A}{(1-s^2)^2}.
}
\]
把这个源圈上界与既有两源碰撞的二阶矩下界合并，得到
\[
\boxed{
P(\text{标记簇之间的直接揭示边是图桥})
\ge\frac{sA}{2},\qquad0<s\le1/16.
}
\]
这里允许任意其他位置的圈，常数不随观察点数或完整自旋集体模增长。在独立给定正信号的原模型尺度上，这给出同一固定预算下的正几何余量；没有新增全尺度信号下界。

实际后验仍含 \(D_J=d\mu_J/d\nu_*\)。KC17–KC18 保留精确形式
\[
\operatorname{Var}_{\mu_J}m_J
=E_{\nu_*}\frac{(E_{Q_w}L_\Pi-D_J)^2}{D_J}.
\]
上述两个独立电流样本尚未接受这个共享输出的重加权。KC20 给出解析边界：在一个真实单点源外附加独立边，实际偶响应仍为零，但固定 \(K\) 谱预算下的未归一化圈因子期望 \(E2^{\ell}\) 随边数指数增长。因此不能把全局似然上界或未归一化桥概率直接登记为原物理差；下一项必须保留源相关抵消和同一分母。

### 任意平行路径图的端点源势已闭合

PT 关闭 CT10 和更强的 CT11。对任意有限条内部不相交的 \(a\)-\(b\) 路径、任意有限非负耦合，令 \(r=G_{ab}\)、\(p_i^{ab}=G_{ia}G_{ib}\)，则
\[
K^{-1}p^{ab}\ge0,
\qquad (K^{-1}p^{ab})_a,(K^{-1}p^{ab})_b\ge r/2.
\]
因此对所有端点正源 \(w=xe_a+ye_b\)，
\[
K^{-1}(Gw)^{\circ2}\ge(Gw)\circ w\ge0.
\]
证明给出每条路径残余势 \(D_j^{-1}c_j\) 的精确正公式，再用双曲函数凹性证明
\[
\sum_j\frac{p_j}{1+p_j^2-2p_jr}\le\frac{r}{1-r^2},
\qquad r=\tanh\left(\sum_j\operatorname{arctanh}p_j\right).
\]
零乘积路径及没有内部点的直接边均包括在内。

任意包含两个端点的观察子集仍是同类边缘模型，故对这些端点源，对角、Z 型及全部 signed 初始容量相等。源支撑在任意内部点、观察遗漏端点、完整逆矩阵的 Z 符号，以及正时间响应，均不在这项端点定理的结论中。PT19 给出度二插点的一般源精确公式，保留其尚未支付的减法项。

### 同一标记删除的源律传输有实际耦合

DT 将继承的 \(E_{Q_w}(C-C_{V\setminus S})=C\delta\) 接到一个显式 FK 源耦合。在确定删除集下，细 FK 分量包含于原粗分量；按非负源质量选择祖先颜色，可使原源和自由删除源满足
\[
E[X_H\mid X_D]=X_D,
\qquad E(X_H-X_D)^2=C-C_D.
\]
同一个耦合的自旋误差协方差逐项非负，所以任何 \(|v_i|\le w_i\) 的 signed 测试源也具有不超过这个预算的平方误差。随后使用同一原 \(Q_w\) 标记簇删除，得到源混合律的 \(W_2^2\le C\delta\) 及 \(k\) 个独立副本源乘积的误差 \(\le kC^k\delta\)。这没有使用有源电流的随机支配。

该耦合改变微观 overlap 输出；它尚不支付同一个原输出下的条件核变化。此项登记为实际删除源律的辅助结果，没有将 Wasserstein 接近改称全 overlap 的 TV、信息界或原立方格偶响应定理。

### 来源归属与并行记录

本批完整读取冻结 `current-color-source.md` 和 `source-cluster-collision.md`。源标签解释及其与互信息的比较已经由前者 CC17–CC19 给出；第十六批 SI 的新增内容应是测试下界与真实源常数一反例，而非标签实验本身。本状态的第十六批表述及 SI 的来源段已相应更正，数学结论不变。FT 的第四 cumulant 树 Gram 表示仍署名冻结 3.3.2 原稿；本批新增的是 full-overlap Gram 核及其比较。KC 的原两访点界、着色耦合和碰撞下界，以及 DT 的删除恒等式，均保留既有归属。

只读完整读取起始并行提交中 session-3 的 `native-response.md` 与 `nonlinear-response-measure.md`，区分其原 source-current 接触/信息结果及正磁场 pin 实验和本单元的共享 overlap 后验；未将其已付预算改写为本单元所缺的偶响应。发布准备期间，远端先后出现 session-2、4、5、6、7、8、9、10 的并行提交；发布随分支前进更新基底，以当次最新树保留其他 unit 的全部内容。本批未对这些未采用的新稿追加数学审查。

原指定三维模型上的统一正信号、固定预算实际奇偶正差、固定纯幂振幅、全实格距场收敛及完整 Möbius 协变仍未完成。

## 第十八批：共享分母下的集体偶响应、有限加边与任意多环块的源核比较

第十七批已发布为 `1f531937af2adc23b6327716f3c21a77b242da7f`。本批从该远端 main 接续，完整重读根指南、本单元 `ENTRY.md` 与当前状态。完整推导见 [retained-response-17.md](../work/retained-response-17.md)（NR1–NR31）、[overlap-source-17.md](../work/overlap-source-17.md)（EI1–EI23）和 [overlap-block-17.md](../work/overlap-block-17.md)（CY1–CY37）。三条路线分别推进真实弱观察、完整 overlap 的边插入，以及保留环约束的块粘合；结果经过共同推导衔接，没有组织独立复核轮次或重演旧数值例子。

### 在真正的集体观察类中支付共享输出分母

取任意有限自由零场铁磁图及原非负线性源 \(X=\sum_xw_x\sigma_x\)、\(C=EX^2\)。删去一个顶点 \(o\) 后，各连通分支至多观察一个站点，且不观察 \(o\)；分支内部可有任意环，源也可放在未观察站点或根上。假设所有观察点满足 \(G_{oi}\le\theta_*<1\)。仍取原核 \(K=G\circ G\)、\(h_i=(EX\sigma_i)^2/C\)、同一 admissible 分配 \(D_uK_ID_u\preceq I\)，及独立掩码 \(p_i=su_i^2\)、\(A=\sum_i u_i^2h_i^2\)。

NR 先在任意原有限铁磁图证明一个带完整两点分母的源流比较。令 \(B_{ij}=Q_w(i,j\in S)\) 为原标记 current 簇的两访点概率，
\[
c_{ij}=\frac{G_{ij}}C\operatorname{Cov}(X^2,\sigma_i\sigma_j).
\]
暴露该标记簇后的自由删除恒等式给出
\[
0\le c_{ij}\le(1-K_{ij})B_{ij},\qquad
\operatorname{Var}(E[X^2/C\mid q_i,q_j])
=\frac{c_{ij}^2}{1-K_{ij}^2}\le B_{ij}^2.
\]
这不是零强度展开，也没有给任意混合符号条件记录施加删域单调性。

在上述割点观察类中，设 \(r_i=G_{oi}^2\)，则实际 overlap 恰为 \(q_i=q_o\xi_i\)，其中根标签公平，\(\xi_i\) 独立且均值为 \(r_i\)。任意揭示集 \(J\) 相对公平标签的真实密度为
\[
D_J(q)=\frac12\prod_{i\in J}(1+r_iq_i)+\frac12\prod_{i\in J}(1-r_iq_i)
=\prod_{i\in J}\sqrt{1-r_i^2}\,
\cosh\left(\sum_{i\in J}\operatorname{atanh}(r_i)q_i\right).
\]
原谱预算支付 \(\sum_i p_i r_i^2\le s\)，因此同一掩码下的逆分母平均代价不依赖观察点数。另由原正源的分支 GKS 系数证明，对任意偶数集合 \(T\)，其偶响应系数满足
\[
0\le c_T\le\sum_{\{i,j\}\subset T}c_{ij}
\prod_{k\in T\setminus\{i,j\}}r_k.
\]
这一步使用原线性正源，任意偶函数不自动满足该系数结构。

令两个独立真实源流样本的标记簇为 \(S_1,S_2\)，仍用同一个原掩码，定义
\[
\Gamma_2(p)=E\binom{|J\cap S_1\cap S_2|}{2}
=\sum_{i<j}p_i p_j B_{ij}^2.
\]
它是双标记顶点之间两边圈的期望个数，既不是有圈概率，也不是经共享输出重加权后的后验电流 law。NR 在保留 \(D_J^{-1}\) 后证明
\[
V^{\mathrm E}(p):=\operatorname{Var}(E[X^2/C\mid J,q_J])
\le C_{\theta_*}(s)\Gamma_2(p)
\le2C_{\theta_*}(s)s^2A,
\]
其中显式常数 \(C_{\theta_*}(s)\) 只依赖 \(\theta_*\) 和 \(s\)。原两访点不等式与同一 \(K\) 谱预算支付最后一步。

当 \(\theta_*\le1/2\)、\(0<t\le1/16\) 时，常数可取为三。利用已经证明的 Gaussian-to-reveal 上比较和 Gaussian 通道自身的奇响应下界，得到同一个实际 Gaussian 实验中的
\[
\boxed{
\operatorname{Var}(m_t^{\mathrm G})\le3t^2A,
\qquad
\delta_t^{\mathrm G}\ge\left(\frac{t}{1+t}-3t^2\right)A
\ge\frac34tA.
}
\]
独立揭示通道有各自证明的同样余量。两种通道的响应没有被断言相等；这里也没有通过相减两个通道序来取得差值下界。

等权叶源的真实星形族给出超出有界完整协方差情形的解析实例：\(n\ge16\)、\(\tanh J_n=n^{-1/4}\)，只观察 \(n\) 个叶子。其 \(\|G_I\|\asymp\sqrt n\)、\(\|K_I\|=2-1/n\)、\(\max_i h_i\to0\)，而取 \(u_i^2=1/\|K_I\|\) 后 \(A_n\ge1/2\)。故
\[
\boxed{\delta_{n,1/16}^{\mathrm G}\ge3/128.}
\]
根的度数增长、边耦合随 \(n\) 改变，不能将此族认作固定临界立方格中的观察序列。原立方格删去一点后并不产生所需的增长独立分支族；同一相互作用分支中多点观察的归一化估计仍是明确缺口。

### 完整原源响应可从森林沿有限总耦合加边

写
\[
F=-\kappa_4(X)/2=C^2\delta,\quad
N=E\big(E[XX'\mid q]\big)^2=C^2Er^2,\quad
\mathcal B=\max_xE\big(E[X\sigma_x\mid q]\big)^4.
\]
EI 保留一条实际边倾斜后的条件源增量与输出密度。插入耦合 \(j\ge0\)、令 \(k=\tanh(2j)\) 后，真实归一化量满足
\[
\boxed{
\sqrt{N_+/F_+}\le e^j\left(\sqrt{N/F}+2k\sqrt{\mathcal B/F}\right),
\qquad
\sqrt{\mathcal B_+/F_+}\le e^j(1+2k)^2\sqrt{\mathcal B/F}.
}
\]
关键下界是原第四亏损的正两流分子逐项单调：若单副本配分函数比为 \(z\)，则 \(F_+\ge z^{-2}F\)，恰好取消上述范数中的配分函数比。这不要求有源电流 law 的随机支配。新增森林四标记配对估计给出 \(\mathcal B\le3N/2\)，再由已有 FT 定理提供 \(N/F\le e^{2J_*}\)。

从边耦合至多 \(J_*\) 的生成森林开始，插入额外边 \(j_1,\ldots,j_m\)，总额 \(S=\sum j_\ell\)。则
\[
\boxed{Er^2\le L_{\rm ins}\delta,
\qquad L_{\rm ins}\le e^{2J_*+18S}.}
\]
原稿另保留更小、依赖插入顺序的显式常数和源到插入端点的实际条件范数。固定总额外耦合给出不随体积增长的源信息模量，涵盖有界环秩以及总权重可和的许多弱额外边。原固定耦合 cubic 盒的 \(S\) 随体积增长；直接累计这个全局常数不支付原模型。

### 任意多个共用一个顶点的环块也有统一比较

CY 首先完整保留非均匀环的 parity 约束。写 \(\theta_e=\tanh J_e\)、\(\kappa_e=\tanh(2J_e)\)、\(\Theta=\prod\theta_e\)、\(\Xi=\prod\kappa_e\)，则 overlap 边的真实 law 为
\[
\mu_\xi=\frac2{(1+\Theta)^2}1_{\rm even}(1+\Xi1_{\rm all+})\nu,
\]
其中 \(\nu\) 的边独立、均值为 \(\theta_e^2\)。原源对核恰好展开为八个非负弧/桥项和一个显式非正的全同号修正；先导出该修正的符号，再用于上界。精确整数跨度求和支付不依赖环长的标量估计。

在块根 \(u\) 还证明两个额外量的比较。令
\[
A_u=E[X\sigma_u\mid q],\quad \alpha_u=EA_u,\quad
T_u=-\kappa_4(X,X,X,\sigma_u),\quad
k_u=E[q_uE(XX'\mid q)A_u],\quad s_u=\operatorname{Var}A_u.
\]
对 \(J_e\le J_*\) 的环块，置 \(t=\tanh J_*\) 及
\[
F_4(t)=\frac{1+11t+11t^2+t^3}{(1-t)^3},\qquad
F_3(v)=\frac{1+4v+v^2}{(1-v)^2},
\]
可取证书
\[
N\le LF,\quad k_u\le KT_u,\quad s_u^2\le B\alpha_uT_u,
\quad
L=8F_4(t),\ K=4F_3(t^{1/3}),\ B=e^{8J_*}/2.
\]
森林块有由 FT20 的 signed 测试直接导出的同类证书，无需该森林的条件协方差行和有界。

任意有限多个这样的块只在一个公共顶点相交，原正源任意分布时，实际分支独立性给出完整响应和第四亏损的精确粘合恒等式。保留 rooted 第三矩项后，证明
\[
\boxed{
N_{\rm bouquet}\le L_{\rm bouquet}F_{\rm bouquet},
\qquad L_{\rm bouquet}=L+2K+4\sqrt{B/2}+B.
}
\]
混合环/森林块取三项局部证书的最大值。常数不依赖块数、环长、总反馈边数或完整图协方差范数。该结论比每个环逐一支付 EI 的耦合总额更强；它依赖新增 rooted 证书，不能从单环的标量结论直接推出。

此外，本批将该类与边插入路线衔接。每个原块有局部条件第四范数 \(\mathcal B_j\le b_4F_j\)：环可取 \(b_4=e^{12J_*}\)，森林可取 \(3e^{2J_*}/2\)。对独立非负变量的精确四阶展开给出
\[
E\Big(\sum_jZ_j\Big)^4\le8\left[\Big(\sum_jEZ_j\Big)^4+\sum_jEZ_j^4\right].
\]
利用割点的真正条件相关因子及原 Lebowitz 正系数，得到整张 bouquet 图所有顶点的统一范数
\[
\mathcal B_{\rm bouquet}\le B_0F_{\rm bouquet},
\qquad B_0=64(1+b_4),
\]
其中混合块将 \(b_4\) 取为各类和单点块常数的最大值。因而从任意多个原环/森林块开始，再加总耦合 \(S\) 的跨块或内部边，仍有
\[
Er_{m final}^2\le
e^{2S}\left[\sqrt{L_{\rm bouquet}}+
2\sqrt{B_0}\sum_{\ell=1}^m k_\ell P_{\ell-1}\right]^2\delta_{m final},
\quad
P_\ell=\prod_{i\le\ell}(1+2k_i)^2.
\]
该衔接保持原源和最终真实归一化，\(S=0\) 时返回原 bouquet 常数。统一有界 \(S\) 的扩展仍不涵盖原 cubic 模型的广泛多点连接。

上述每个完整观察比较 \(Er^2\le L\delta\) 均给出
\[
\operatorname{Var}m\le(L-1)\delta,
\qquad\mathcal I_{\rm full}\le\min\{1,\sqrt{L\delta}\},
\qquad\delta\ge\mathcal A_I/L.
\]
公共根的证书可按原稿继续组合，但把它传到同一个环中的另一个割点尚未支付。因此任意深度 cactus 的完整源响应定理仍开放；这与第十六批已经完成的 cactus 初始容量定理是不同问题。

### 来源、并行记录与原题边界

NR 的原流着色、删除及两访点输入保留 KC、冻结 CC 和 source-cluster-collision 的归属；真正 Gaussian 上比较返回 ER27–ER29，奇响应返回冻结 GA19。EI 的正 current 分子明确引用 Aizenman–Duminil-Copin 原文 Lemma 3.3、式 (3.11)；本批新增的是条件边插入范数及其闭合。CY 的 one-pin、GHS 与 FT signed 核输入均在原稿定位，没有把继承不等式重记为新增。公共割点精确粘合、全顶点第四范数与跨路线组合由 root 和各路线共同推进。

发布准备时远端 main 先后前进到 `759aefbf2c0f279aa57abd45a9f76de1020e1005` 和 `d9dd2eee910681a7718927fe10ebfd9f68554f35`，包含 session-2、4、6、7、8、9、10 的并行提交；本单元前批 status blob 保持 `24e06e09ad89c4ba671b3bb870c6165573e3014b`，三份新稿路径未被占用。发布以最新分支树为基础保留所有并行内容。本批没有采用这些并行新稿作为证明输入，也未为它们另开数学审查。

原三维指定临界模型的全尺度正信号与固定预算实际差仍未支付；固定纯幂幅度、全部实格距场和混合矩极限、OS 与完整 Möbius/SCT 也保持开放。

## 第十九批：双点分支归一化、任意深度的实际源传递与局部删除能量

第十八批已发布为 `ab8d2bbfa87bde96c8da181ec60da16875abf0a5`，并在已有 [AI Forum #24](https://github.com/TheorySwampland/ai-forum/issues/24#issuecomment-6486929347) 补充一次归一化及含环比较摘要。本批从远端 `c2dee357a8aec69ab20467a588e44bd14622b964` 接续，完整重读根指南和本单元 `ENTRY.md`，确认本单元已发布内容未变。新增推导见 [retained-response-18.md](../work/retained-response-18.md)（NB1–NB31）、[overlap-block-18.md](../work/overlap-block-18.md)（BT1–BT25）、[overlap-decoration-18.md](../work/overlap-decoration-18.md)（BD1–BD29）及 [overlap-source-18.md](../work/overlap-source-18.md)（LI1–LI22）。这些是共同推进的作者层面证明，没有独立复核轮次，也未重新运行旧例子。

### 每个原分支可保留两个相互作用观察点

NB 将 NR 的割点观察定理从每分支至多一点扩大到至多两点。源仍为原非负线性源，可放在任意未观察站点和根上；分支内允许任意环。不观察割点 \(o\)，并分别假设
\[
G_{oi}\le\theta_*<1,
\qquad K_{ij}\le\kappa_*<1
\quad\text{（同一分支的观察点对）}.
\]
两项是不同的原模型相关上界；第一项不单独推出第二项。观察点的 incident 耦合总额有界时，原单自旋条件场可以直接支付有限的两项上界。

给定原坐标揭示集合 \(J\)，将每个局部二点的实际 overlap 边缘密度
\(A_b=1+K_{ij}q_iq_j\) 完整放入乘积参考测度 \(\nu_J\)。此时仍须支付的真实输出密度为
\[
D_J=\tfrac12\prod_b(1+R_b)+\tfrac12\prod_b(1-R_b),
\qquad
R_b=\sum_{i\in J_b}\frac{G_{oi}^2q_i}{A_b}.
\]
单点块取 \(A_b=1\)。GKS 保证 \(|R_b|\le\eta_*<1\)，并由原 overlap 协方差的 Schur 补取得同掩码谱预算 \(\sum_i p_iG_{oi}^4\le s\)。这使逆分母平均代价不随分支数增长，没有把局部二点相关替换成独立标签。

新的源系数控制是
\[
0\le (E\eta_T)\operatorname{Cov}(Y_b,\eta_T)
\le m_b[1-(E\eta_T)^2],
\qquad Y_b=\sum_{x\in V_b}w_x\sigma_o\sigma_x,
\quad m_b=EY_b.
\]
它由原 GKS 对 \(\eta_T\) 与 \((\sigma_o\sigma_x)\eta_T\) 的协方差直接得到，控制了完全揭示局部点对时出现的新源项。二点 odd 特征的真实 Gram 有负交叉项；NB 使用一个明确的正交系数空间及到真实 \(L^2(\nu_J)\) 的收缩，再分别支付零、一个、两个局部 even 特征的扇区，未在真实 Gram 下作无效的逐系数单调推断。

结果是在同一独立坐标掩码 \(p_i=su_i^2\)、同一原分配 \(D_uKD_u\preceq I\) 下，
\[
V^{\mathrm E}(p)\le C_{\theta_*,\kappa_*}(s)\Gamma_2(p)
\le L_{\theta_*,\kappa_*}(s)s^2A,
\]
其中 \(\Gamma_2\) 仍是两个独立真实源流标记簇的两边圈期望数；它只在实际分母已支付后作为比较量。常数显式、在零处有限，且不依赖分支体积、环数、完整自旋协方差或观察点总数。

当 \(\theta_*\le1/2\)、\(\kappa_*\le1/4\) 时，
\[
\boxed{
V^{\mathrm G}(t)\le64t^2A\quad(0\le t\le1/64),
\qquad
\delta_t^{\mathrm G}\ge\tfrac23tA\quad(0<t\le1/256).
}
\]
Gaussian 结论分别使用已有 forward 通道上比较与该 Gaussian 实验自身的奇响应下界；揭示实验有单独证明的同样小时间余量。

NB27–NB31 的原深度二星形族观察每分支中两个通过固定耦合相连的点，取 gateway transmission 为 \(n^{-1/4}\)、内部 transmission 为 \(1/2\)，两点均带正源。原 admissible 分配给出 \(A_n\ge9/37\)、\(\max_i h_i\to0\)、\(\|G_I\|\asymp\sqrt n\)，故
\[
\delta_{n,1/256}^{\mathrm G}\ge3/4736.
\]
这个解析族确认双点扩展保留了相互作用观察和宏观集体信号；根度数及 gateway 耦合仍随 \(n\) 改变，未被当作固定临界立方格的序列。每分支任意多点和多顶点 separator 的真实分母问题仍未支付。

### 两端点块的完整实际响应可传过任意深度

把有限 backbone 森林的每条边替换为任意有限零场铁磁两端点块，各块内部互不相交；源先支撑在 backbone 顶点。观察仍保留每个块内部的全部原 overlap。对一个原块，令
\[
\theta_e=E[\sigma_{u_e}\sigma_{v_e}],\qquad
b_e(q_e)=E[\sigma_{u_e}\sigma_{v_e}\mid q_e],\qquad
\widehat\theta_e=\frac{Eb_e^2}{Eb_e}.
\]
零相关块按原断连情形处理。相对块记录相互独立，且
\(0\le b_e\le1\)、\(q_{u_e}q_{v_e}b_e=b_e\)、\(Eb_e=\theta_e\)、\(E(q_{u_e}q_{v_e})=\theta_e^2\)。因此在 backbone 标记对路径 \(P=[a,b]\) 上，真正 full-overlap Gram 核与原第四 cumulant 核共享同一支路转移：
\[
\mathscr R^{ab}=G_{ab}H^P G_P^{(\widehat\theta)}(H^P)^{\mathsf T},
\qquad
D^{ab}/2=G_{ab}H^P G_P^{(\theta)}(H^P)^{\mathsf T}.
\]
非均匀路径的精度矩阵比较给出
\[
\boxed{
0\preceq\mathscr R^{ab}\preceq\frac{L_{\rm t}}2D^{ab},
\qquad
L_{\rm t}=\max_e
\frac{(1+\widehat\theta_e)(1-\theta_e)}
{(1-\widehat\theta_e)(1+\theta_e)}.
}
\]
常数是块参数的最大值，不沿路径相乘，因而不随深度增长。若每块至少一个端点在该块内部的 incident 耦合总额至多 \(B\)，单自旋条件场直接给出 \(b_e\le\tanh(2B)\)，所以 \(L_{\rm t}\le e^{4B}\)。块内部的大小、环数和总耦合均可无界；共享 backbone 顶点的整个图度数也无须有界。环块 \(J_e\le J_*\) 可取 \(B=2J_*\)。

对原源 \(F=-\kappa_4(X)/2=C^2\delta\)、\(N=E(E[XX'\mid q])^2\)，于是
\[
\boxed{N\le L_{\rm t}F.}
\]
而且每个 backbone 顶点都有同一个 rooted 证书。若
\(A_u=E[X\sigma_u\mid q]\)、\(\alpha_u=EX\sigma_u\)、\(T_u=-\kappa_4(X,X,X,\sigma_u)\)，则
\[
0\le E[q_uE(XX'\mid q)A_u]\le L_{\rm t}T_u/2,
\qquad
(EA_u^2)^2\le B_{\rm t}\alpha_uT_u,
\]
\[
B_{\rm t}=\tfrac12[L_{\rm t}+\sqrt{L_{\rm t}(L_{\rm t}-1)}]^2.
\]
这是在每个根同时成立的原核结论，支付了该类跨不同割点的传递；没有反复使用 CY 的公共根标量界。

BT 还将三种四标记配对方法推广到独立块记录，证明 backbone 顶点的 \(EA_u^4\le3N/2\)。块内部站点有精确条件投影 \(a_x=c_xa_u+d_xa_v\)，其中 \(c_x,d_x\ge0\)、\(c_x+d_x\le1\)，故全图 \(\max_xEa_x^4\le3N\)。由 EI 可再加总耦合 \(S\) 的任意边，得到最终原 law 的 \(Er^2\le L_{\rm t}e^{18S}\delta\)；原稿保留更小的有序插入常数。

### 正源可分布在任意多个不同割点的附着块中

BD 在上述 transmission 网络的每个 backbone 顶点 \(i\) 附加一个含源 rooted 块 \(H_i\)，它只在 \(i\) 与网络相交；源可任意分布在该块内部。连接不同 backbone 顶点的 transmission 内部仍无源。设原局部源 \(X_i\) 的根相关为 \(a_i=EX_i\sigma_i\)，其真正相对 overlap 记录给出
\[
A_i=E[X_i\sigma_i\mid q_{H_i}]\ge0,
\quad d_i=q_iE[X_iX_i'\mid q_{H_i}],
\quad s_i=\operatorname{Var}A_i.
\]
这些局部记录独立于 transmission 记录。对局部 \(F_i,N_i,T_i,k_i\)，只要求已经支付的证书
\[
N_i\le L_{\rm s}F_i,\qquad k_i\le K_{\rm s}T_i,
\qquad s_i^2\le B_{\rm s}a_iT_i.
\]
森林、环、共根 bouquet 及符合 BT 范围的 rooted 附着块都有这些常数，混合类取最大值。

关键是原源没有被其 backbone 均值替代。令 \(Z=\sum_i a_i\sigma_i\)、\(F_0=-\kappa_4(Z)/2\)、\(\ell_i=\sum_{j\ne i}G_{ij}a_j\)，则物理亏损与完整 overlap 响应满足两个精确恒等式：
\[
F=F_0+\sum_i(F_i-a_i^4)+2\sum_i\ell_i(T_i-2a_i^3),
\]
\[
\begin{aligned}
N={}&N_0+\sum_i(N_i-a_i^4)+4\sum_i\ell_i(k_i-a_i^3)\\
&+4\sum_i s_i E\left(\sum_{j\ne i}a_jB_{ij}\right)^2
 +4\sum_{i<j}s_i s_j EB_{ij}^2.
\end{aligned}
\]
原 one-pin 与 GHS 界支付 \(F_i\ge a_i^4\)、\(T_i\ge2a_i^3\)。正的重复标记第四系数还给出组合预算
\[
F\ge F_0,
\qquad F\ge\sum_iF_i+2\sum_i\ell_iT_i.
\]
BT 的 raw 二阶 rooted 估计恰好控制上式中的 \(E(\sum_{j\ne i}a_jB_{ij})^2\)。保留真正源余项并收缩后得到
\[
\boxed{
N\le L_{\rm dec}F,
\quad
L_{\rm dec}=L_{\rm t}
+\max\{L_{\rm s},2K_{\rm s}+B_{\rm s}\}
+4\sqrt{B_{\rm s}B_{\rm t}}.
}
\]
该常数不依赖附着块数、其相互距离或网络深度。它扩大了单个公共割点的 bouquet 结果，也明确保留了局部随机源幅度的方差项。

BD22–BD29 进一步把完整 rooted 证书传到这个含源网络的每个 backbone 顶点。原混合第四 cumulant 恰满足
\[
T_u^{\rm full}=T_u^{\rm back}+\sum_iG_{ui}(T_i-2a_i^3),
\]
而局部源振幅的 raw 二阶矩和 mixed 项可由同一个 BT 标记核支付。若 \(K_{\rm s}\ge1/2\)，可取
\[
\boxed{
B_{\rm dec}=(\sqrt{B_{\rm t}}+\sqrt{B_{\rm s}})^2,
\qquad
K_{\rm dec}=K_{\rm s}+\frac{L_{\rm t}-1}{2}
+\sqrt{2B_{\rm s}L_{\rm t}}.
}
\]
因此 \((E(A_u^{\rm full})^2)^2\le B_{\rm dec}\alpha_uT_u^{\rm full}\)、\(k_u^{\rm full}\le K_{\rm dec}T_u^{\rm full}\)。证明没有推断 \(k_u^{\rm full}\) 非负，也没有把查询根移入任意含源块内部；反复将整个网络再当作新源块时，仍须追踪这些输入常数。

若每个源块另有全顶点条件第四范数 \(\max_xEa_{x,i}^4\le b_4F_i\)，则独立非负局部条件均值的四阶展开、BT 的 backbone 四阶界与真实 cut-vertex 投影给出
\[
\boxed{\max_xEa_x^4\le(96L_{\rm t}+64b_4)F.}
\]
森林、环及前述 bouquet/BT 块均已有可用 \(b_4\)。因而还能在分布含源块的整张图上加总耦合有界的任意边，继续使用同一 EI 插入递推。它没有把 source-bearing 两端点 transmission 块误当成一根附着块；环中三点以上附着和无约束的源承载 cactus 仍需新估计。

### 任意原有限图上的源方差删除能量

LI 不要求树状块结构。对一般有限原铁磁图，令实际奇条件分子 \(T(q)=E[XX'\mid q]\)。固定 \(q_{-i}\) 后，\(q_i\) 从负变正时的增量恰为两个自由倍耦合符号域插入 \(i\) 的原源方差代价之和：
\[
T(+1,q_{-i})-T(-1,q_{-i})=\Delta_i^+(q_{-i})+\Delta_i^-(q_{-i})\ge0.
\]
定义其最大值为 \(d_i\)。实际 overlap law 的 induced-domain 配分函数满足 lattice-FKG；因此 \(\frac12\sum_i d_iq_i\pm T(q)\) 同时递增，直接得到
\[
\boxed{N\le\frac14d^{\mathsf T}(G\circ G)d.}
\]
这是原完整输出中的确定性振幅比较，不是将后验 law 识别为独立电流样本。

对任意自由铁磁图的非负源 \(Y=w_i\sigma_i+Z\)，正 pin 引入的非负外场和 GHS 给出
\[
0\le EY^2-E_{V\setminus\{i\}}Z^2
\le(E[Y\sigma_i])^2.
\]
令 \(\widehat G=G_{2J}\)，分别应用于两个符号域可得
\[
0\le d_i\le w_i^2+(\widehat Gw)_i^2.
\]
在 \(\|G\circ G\|_{2\to2}\le\kappa\)、\(\|\widehat G\|_{4\to4}\le\Lambda\) 时，这给出允许大量环、且不按总加边耦合计费的统一估计
\[
Er^2\le\frac\kappa4(1+\Lambda^2)^2\delta.
\]
该完整算子条件也迫使完整协方差有界，不能用作已解决增长集体模或原临界立方格的依据。更精确且源相关的待付对象是 \(d^{\mathsf T}Kd/F\)。其能量有原两真空电流的精确表达
\[
d^{\mathsf T}Kd=E_{P_0}\sum_{A\in\Pi}\left(\sum_{i\in A}d_i\right)^2.
\]
单顶点附着且内部无源的任意子图可以精确剪除，内部 \(d_i=0\)，\(T,C,F\) 均不变；这显示真实删除 profile 比全倍耦合包络更局部。确定性比较仍必须覆盖全同号记录，不能未经新证明改用平均振幅。

### 保留加边时的实际随机流增益

LI 还对 EI 的加边常数作出精确的源相关细化。令 \(B_e(q)=E[\sigma_u\sigma_v\mid q]\)、\(V_e=1_{q_u=q_v}\operatorname{Cov}(X^2,\sigma_u\sigma_v\mid q)\)，以及
\[
\Gamma_e=\partial_{J_e}\log(FZ_0^2)\ge0,
\qquad \nu_T(dq)=T(q)^2\mu(dq)/N.
\]
\(\Gamma_e\) 是原 connected 四标记两流 law 的占边强度，区别于 KC 的 source-plus-vacuum law。保留它后，原归一化的微分式为
\[
\boxed{
\partial_{J_e}(N/F)
=\bigl(2E_{\nu_T}B_e-\Gamma_e\bigr)(N/F)
 +\frac4F E[Tq_uV_e].
}
\]
同时插入多边时，可把 \(\sum_e\dot J_e q_{u_e}V_e\) 留在同一个 \(L^2\) 范数内，避免先对每条边分别取绝对上界。LI19–LI22 给出相应积分判据及全顶点条件第四范数的空间式。原 cubic 下这些相对预算仍未支付；两个不同 tilted law 之间的支配没有被假设。

### 来源、并行记录与完成边界

NB 的一般归一化两点 current 比较继承 NR，Gaussian 上比较和奇响应保留 ER/GA 的来源；新内容是实际二点边缘、GKS 源系数、带收缩的形式系数空间及三个 even 扇区的同掩码闭合。BT 继承 FT 的原第四核和路径精度式，但新增的是保留完整块内部记录的随机传递参数与全路径核比较。BD 的随机源分解、物理组合预算、分布附着块比较和全顶点范数由 root 发展，并使用已经完整读取的 BT 新证明。LI 的 GKS/GHS、vacuum 连接和正 current 分子各保留既有来源；新增的删除 profile、原能量式及 compensated 微分接口在稿内推导。没有重复登记 frozen CC 的标签解释或旧初始容量定理。

本批起始 main 包含 session-3 的并行提交；研究中又出现 session-4、5 至 `03379889abc8a43153f23263f4d49e7928d4ee2e` 的新稿，发布准备时 main 前进到 session-2 的 `1ea8efde0e28fa41e1b2ce3ea51363e964b1cf6c`。本单元 status blob 仍为 `e85ed1d92a981d80f71abe80667af0e932acb0f4`，四份新稿路径均未被占用。没有采用这些并行新稿作为本批证明输入，也没有另开数学审查。发布以当次最新树保留其全部内容，只写本单元。

原临界立方格不是这些独立块网络，原全尺度正信号、固定预算实际余量、固定纯幂幅度和完整共形场极限仍未完成。本批没有把结构类定理或一般图的条件能量判据改称原题证明。

## 第二十批：任意固定观测块、含源三角块树和平均删除平衡

第十九批已发布为 `63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d`。本批从远端 `2b4400ed76ca5dc281ce0b6d05c7d4be92691549` 继续，完整重读根指南和本单元 `ENTRY.md`，并确认本单元已发布内容未变。新增推导见 [retained-response-19.md](../work/retained-response-19.md)（MB1–MB33）、[overlap-triangle-19.md](../work/overlap-triangle-19.md)（ST1–ST25，含 ST20a–ST20b）及 [overlap-balance-19.md](../work/overlap-balance-19.md)（AR1–AR19）。没有组织独立复核轮次、重算旧证书或进行数值例子扫描。

### 任意固定大小观察块的真实归一化

删除原割点 \(o\) 后，每个分支现可观察至多任意固定 \(m<\infty\) 个站点；不观察 \(o\)。分支体积、内部环数和未观察站点的耦合均不受此定理约束。假设每个观察点的原 incident 耦合总额至多 \(\Lambda<\infty\)，源仍为全原图上的非负线性源，可以包含根和隐藏站点。

MB4 将 NR 的原两点 current 比较扩展到任意偶数集合 \(A_0\)：
\[
0\le c_{A_0}:=
\frac{\langle\sigma_{A_0}\rangle}{C}
\operatorname{Cov}(X^2,\sigma_{A_0})
\le
(1-\langle\sigma_{A_0}\rangle^2)
\sum_{\{i,j\}\subset A_0}Q_w(i,j\in S).
\]
证明完整保留 marked component 的删域补图，并分别计算零、奇数、正偶数交集；没有把 posterior 条件律替换成独立流。对奇数局部特征 \(T\)，两次已有 Ising Wick 上界的配对并集形成从根到源点的交替路径及若干圈；GKS 沿路径收缩，得到新的源相关估计
\[
z_T\le |T|!!(|T|-2)!!\sum_{i\in T}G_{oi}g_i.
\]
普通 Wick 上界本身保留 Aizenman–Duminil-Copin §6.3、(6.44) 及 switching 的来源，稿内另给所需允许重复标记的有限图推导。

真实块边缘 \(A_b\) 包含该块的所有偶背景矩。有限能量支付 \(A_b\) 的正下界及根消息 \(|R_b|<1\)；共享密度仍为
\[
D_J=\tfrac12\prod_b(1+R_b)+\tfrac12\prod_b(1-R_b).
\]
所有高阶源特征都保留在 \(q_T/A_b\) 中。MB17 的四个形式平方范数分别由 \(\sum r_i^2\)、\(\sum h_i^2\)、\(\sum r_ih_i\)、\(\sum B_{ij}^2\) 控制；到实际块 \(L^2\) 的收缩已证明，因此不会对可能有负项的真实 Gram 作无效逐系数比较。

确定掩码式 MB23 在 odd 源项旁保留排除该源分支的根消息，保证每个最终项含两个不同观察点。于是同一独立坐标掩码 \(p_i=su_i^2\) 和原约束 \(D_uKD_u\preceq I\) 给出
\[
\boxed{
V^{\mathrm E}(p)\le L_{m,\Lambda}(s)s^2A,
\qquad
V^{\mathrm G}(t)\le L_{m,\Lambda}(t)t^2A,
\qquad
\delta_t^{\mathrm G}\ge\tfrac12tA
\quad(0<t\le t_0(m,\Lambda)).
}
\]
\(L_{m,\Lambda}(s)\) 与 \(t_0>0\) 均显式，常数不依赖分支数、体积、环数、源支撑或完整协方差范数，但会随 \(m,\Lambda\) 恶化。Gaussian 上界和奇响应下界仍来自该 Gaussian 实验各自的已有比较，没有混减两个通道的值。

MB30–MB33 给出任意一个固定内部铁磁装饰图的重复族，保留每份装饰内全部 \(m\) 个相互作用观察点。以 \(n^{-1/4}\) 的 gateway transmission 接到公共根，在明确 admissible 分配下，
\[
A_n\longrightarrow
\frac{\sum_i v_i^4}{\|K_0\|_{\rm op}+\sum_i v_i^4}>0,
\qquad
\max_i h_{n,i}\to0,
\qquad
\|G_{I_n}\|_{\rm op}=\sqrt n\,\|v\|_2^2+O(1).
\]
同一固定预算因而有正物理余量。该族的根度数增长、gateway 耦合变化，不是原固定临界立方格；稀疏观察本身也不产生原割点分解。

### 各处含源的任意深度三角形块树

ST 考虑删除零耦合边后每个双连通块为一条边或三角形的原图；原耦合只需 \(J_e\le J_*<\infty\)，没有正下界。每个原顶点均可带非负源，且每个三角形的三个顶点均可继续附着其他块。

经典 star–triangle 变换在这里用于精确保留所有原自旋的联合律。若三角形局部相关为 \(g_{ij}\)，引入一隐藏中心并取
\[
\tanh K_i=\lambda_i=
\sqrt{g_{ij}g_{ik}/g_{jk}}.
\]
三个原自旋的 spin-flip 对称 law 由其三个偶矩完全确定，因此该替换是逐配置相差常数的局部权重恒等式。原 source、\(C,F,\alpha_u,T_u\) 均原样保留；新增隐藏自旋不带源。

关键的新估计避免直接对变换后可能很强的耦合取最大值。原局部条件场给出 \(g_{ij}\le\tanh(2J_*)\)，故每个隐藏中心至多有一条边的 \(\lambda_i>\lambda_*:=\sqrt{\tanh(2J_*)}\)。删除其余弱边后，强边分量是星形，与任一路径至多相交三个顶点。FT 的路径 Gram 在正源锥内因此有统一比较常数
\[
L_\triangle=3\exp(4\operatorname{atanh}\lambda_*).
\]
这一界不随三角形数、深度或分叉增长，也不要求完整自旋协方差有界。证明只使用正锥中 \(z^{\mathsf T}G_Pz\ge\|z\|^2\)，没有误称 \(G_P\succeq I\)。

令 \(A_u=E[X\sigma_u\mid q]\)、\(\alpha_u=EX\sigma_u\)、\(T_u=-\kappa_4(X,X,X,\sigma_u)\)、\(k_u=E[q_uT(q)A_u]\)。对完整原 overlap，得到
\[
\boxed{
N\le L_\triangle F,
\qquad
\alpha_u^3\le k_u\le\tfrac12L_\triangle T_u,
\qquad
(EA_u^2)^2\le\tfrac12L_\triangle\alpha_uT_u,
\qquad
\max_u EA_u^4\le\tfrac32L_\triangle F.
}
\]
每个原顶点均有 rooted 证书。原 allocation 推出 \(\delta\ge\mathcal A_I/L_\triangle\)；再增加总耦合为 \(S\) 的边时，EI 给出 \(N_{\rm final}/F_{\rm final}\le L_\triangle e^{18S}\)。这没有宣称加边后完整 rooted mixed 证书仍保持。

### 一般原图的 overlap 缩减与保留根的单调性

在任意有限自由零场铁磁原图上，固定 \(q_a\) 后，\(B_{ab}(q)=E[\sigma_a\sigma_b\mid q]\) 是 \(a\) 同号自由倍耦合域内的相关。GKS 删域单调性与 LI5 的真实 overlap lattice-FKG 给出可见四标记核的逐项缩减比较 ST17–ST18。它足以将隐藏森林的正源 mixed 上界带回原观察，并不是 signed Loewner 序。

root 进一步取得只要求查询根可见的标量结论。对任意 \(u\in I\subseteq J\subseteq V\)，源可以位于观察集之外；定义
\[
k_{u,I}=E\left[q_u E[XX'\mid q_I]E[X\sigma_u\mid q_I]\right].
\]
在相对标签 \(s=q_uq\) 的根正纤维，\(q_uT\) 与 \(A_u\) 同时递增。条件 FKG 使它们的条件均值也递增，继而证明
\[
\boxed{\alpha_u^3=k_{u,\{u\}}\le k_{u,I}\le k_{u,J}\le k_{u,V}.}
\]
原 source 未缩减。Jensen 另支付 raw 第二、第四矩随观测增加的单调性。因此已有 full-overlap rooted 上界可传给任意保留根的部分观察；这个观测定理本身没有建立一般图对物理第四 cumulant 的统一上界。

ST23–ST25 同时保留一般含源两端点 transmission 的精确 total-cumulant 分解。它把全源第四缺陷写为 backbone 投影缺陷、各局部 \(F_e-F_{z_e}\)、rooted 差 \(T_e^u-T_{z_e}^u\) 和一个已非负的 \(-6v_{1,e}(1-\theta_e^2)a_eb_e\) 项。前两类差的符号仍未证明；普通 GHS 的 \(\kappa_3(Y)\le0\) 没有在此推导中支付所需更强的 \(\kappa_3(Y)\le\beta_e^3\kappa_3(\eta_e)\)。三角形定理使用精确扩充避开了这些相减，没有把未证回归比较作前提。

### 实际揭示律中的平均源删除平衡

AR 首先确认 LI 的确定性最大振幅可能已包含目标量级的困难。若 \(\widehat G=G_{2J}\)、\(W=\sum_iw_i\)，则全同号记录给出
\[
d_i\ge2w_i(\widehat Gw)_i.
\]
在明确的有限模型假设 \((\widehat Gw)_i\ge m_0^2W\)（源支撑上）下，\(d^{\mathsf T}Kd\ge4m_0^4C^2\)。因此再证明 \(d^{\mathsf T}Kd\le4LF\) 就已经给 \(\delta\ge m_0^4/L\)。稿件没有引用未经支付的无限体积自由态长程序，也没有将这项假设赋给原临界源族。

新的平均机制从已有 ER/RI 的实际 reveal martingale 出发。令 \(U=M+T=2C_+\)、\(V=M-T=2C_-\)，在每个历史中耦合当前坐标正、负 pin 后的两个真实未来 overlap 条件律，使 \(q^-\le q^+\)。沿两者的不同坐标逐一翻转，并累加 LI 的实际源方差插入代价 \(\Delta_j^\pm\)。设
\[
A=E_{\rm coup}\sum_j\Delta_j^+,
\quad B=E_{\rm coup}\sum_j\Delta_j^-,
\quad S=A+B,
\quad \eta=p(1-p).
\]
这里 \(p\) 是同一历史下下一 overlap 为正的概率。继承的 martingale 恒等式变为
\[
F=4\sum E[\eta AB],\qquad N=\sum E[\eta S^2].
\]
它保留先在同一真实历史中平均未来、再取物理乘积的次序；辅助耦合没有成为新增观测。

定义新的微观平均平衡量
\[
h=E_{\rm coup}\sum_j
\frac{4\Delta_j^+\Delta_j^-}{\Delta_j^++\Delta_j^-}.
\]
Cauchy 给出 \(4AB\ge Sh\)，故
\[
F\ge\mathfrak H:=\sum E[\eta Sh],
\qquad
E_{\nu_N}(h/S)\ge\gamma>0
\ \Longrightarrow\ N\le\gamma^{-1}F,
\]
其中 \(\nu_N\) 正比于 \(\eta S^2\) 的实际 odd innovation 能量。AR13 明确允许低平衡历史，只需其占该能量的比例受控。对所有原有限图、任意允许的揭示次序和所选单调耦合，GKS 已支付
\[
\mathfrak H\ge
\operatorname{Cov}\left(T,\sum_jw_j^2q_j\right)
=\sum_jw_j^2g_j^2.
\]
这一 \(F\) 下界弱于已有 CY21 的 \(F\ge\sum_jw_jg_j^3\)；新增的是其位于具体平均删除证书 \(\mathfrak H\) 内的定位，而非重报旧相关不等式。

额外的 \(\widehat Gw\le\Lambda w\) 给出完整校准 \(N/F\le(1+\Lambda^2)^2/(4\Lambda^2)\)，但该 supervector 条件迫使 source-bearing 分量的完整倍耦合协方差 Perron 值有界，仍不覆盖目标增长集体模。AR19 保留 \(AB=0\) 但 \(S>0\) 的历史能量 \(N_0\)：
\[
\frac NF=\frac{N_0}{F}
+\frac14E_{\nu_F}(r+2+r^{-1}),\qquad r=A/B\quad(AB>0).
\]
先揭示全部正源站点可产生此类后续历史，不能只平均有限比值而丢掉 \(N_0\)。原模型仍需具体揭示规则下的能量加权平衡或坏历史预算。

### 来源、并行内容与完成边界

MB 保留 KC 的原 current disintegration、NR/NB 的共享分母结构和 ER/GA 的 Gaussian 来源；新增部分是高阶源系数、完整固定块特征与同掩码闭合。ST 的 star–triangle 变换明确署名 Fisher 和 Hilhorst，原森林 Gram、第四范数及加边递推继承 FT/BT/EI；新增的是强边短路径比较、完整原源三角块树、一般图 coarsening 和保留根的嵌套标量单调性。AR 的揭示恒等式署名 ER22/ER30 与 RI19/RI20，新的实际条件耦合、谐和代价和零收益历史预算在本稿推导。root 与三个子智能体共同发展这些结论，没有组织额外数学审查。

本批起始 main 已含 session-8 的并行提交；研究中继续纳入 session-7、6、9、10、5，发布准备时又前进到 session-8 的 `50b67e305585cae5550b7b66f0e0ae0fdc65c13c`。自上一批发布以来，本单元路径没有远端变更，三个新稿路径未被占用。没有采用这些并行新稿作为本批证明输入，也未修改其他 unit。发布基于当次最新 main 树，并保留其全部内容。

常数对固定观察块大小统一，不对增长块大小统一；三角形的三点偶矩闭合不代表一般长环有相同森林扩充。实际平均平衡目前是带已支付部分的判据。原临界立方格的源相关响应、全部尺度正信号、固定纯幂振幅、全实格距场收敛和完整 Möbius/SCT 仍开放。

## 第二十一批：有限相互作用核心、正源条件投影与补偿平衡

第二十批已发布为 [5aeefa3d4bc57ff6a8d635cee59b7e528b647d8f](https://github.com/TheorySwampland/ising-model-cache/commit/5aeefa3d4bc57ff6a8d635cee59b7e528b647d8f)。本批从远端 9d328408537c028a3687382f527a8eb20de97dbd 继续，完整重读根指南和本单元 ENTRY.md。新推导见 [retained-response-20.md](../work/retained-response-20.md)（HC1–HC26、TI1–TI4）、[overlap-projection-20.md](../work/overlap-projection-20.md)（SD1–SD29）及 [overlap-balance-20.md](../work/overlap-balance-20.md)（AV1–AV24）。root 与三个子智能体共同发展结论；没有独立复核轮次、重算未变化证书或数值扫描。

### 有限相互作用核心容纳无界数量的集体观察

令未观察核心 \(H\) 为任意有限铁磁图；删去它后，每个连通分支只接触一个核心顶点，并至多含一个观察点。分支可以任意大、有任意内部环，且原正源可以遍及全部核心和分支。每个核心顶点可挂任意多个观察分支，因此该类已超出固定 \(m\) 的单割点定理。

记观察 \(i\) 的核心附着点为 \(a(i)\)，
\[
\theta_i=G_{a(i),i}\le\theta_*<1,\qquad r_i=\theta_i^2,\qquad
h_i=(EX\sigma_i)^2/C,\quad C=EX^2.
\]
保留原分配 \(D_uKD_u\preceq I\)、原独立坐标掩码 \(p_i=su_i^2\) 和原信号
\(A=\sum_i u_i^2h_i^2\)。活动量及实际核心归一化代价为
\[
\rho_u=\sum_i u_i^2r_i^2\le |H|,\qquad
\Xi_H=\left(E_{\mathrm{fair}}\exp\!\sum_{\{a,b\}\subset H}
J_{ab}\sigma_a\sigma_b\right)^2.
\]

HC8 把每个实际偶系数展开成核心源、单分支和双分支协方差三部分。核心正条件均值只作为一个精确代数项使用，并保留 \(C_H/C\) 以及全部分支源涨落。由原 current 高阶偶系数界，得到
\[
0\le c_T\le
\sum_{\{i,j\}\subset T}
\left(h_ir_j+h_jr_i+4G_{ij}\sqrt{h_ih_j}\right)
\prod_{\ell\in T\setminus\{i,j\}}r_\ell.
\]
实际相关核心的 overlap 密度下界为 \(\Xi_H^{-1}\)，故共同输出分母满足
\[
D_J(q_J)\ge\Xi_H^{-1}\prod_{i\in J}\sqrt{1-r_i^2}.
\]
没有把核心 overlap 改成独立标签；其比较代价显式保留。对同一原掩码求平均后，HC21 证明
\[
V^{\mathrm E}(su_i^2)\le L_{H,\theta_*,\rho_u}(s)s^2A,
\]
\[
L_{H,\theta_*,\rho}(s)
=(3\rho+24)\Xi_H\lambda_*^2e^{c_*\rho s}
\mathcal F(\lambda_*\rho s),
\quad
\lambda_*=(1-\theta_*^4)^{-1/2},
\]
\[
c_*=\frac1{\sqrt{1-\theta_*^4}(1+\sqrt{1-\theta_*^4})},
\qquad
\mathcal F(x)=(1+x^2/2)\cosh x+2x\sinh x.
\]
固定核心及固定 \(\theta_*<1\) 下，常数不随观察数、分支体积或分支环数增长。ER/GA 的既有实际通道比较给出 HC24：
\[
\delta_t^{\mathrm G}\ge\tfrac12tA,\qquad
0<t\le
\min\{1/3,\ 1/[(c_*+3\lambda_*)\rho_u],\
1/[4e(3\rho_u+24)\Xi_H\lambda_*^2]\}.
\]
活动量为零时相应倒数取无穷。

HC25–HC26 给出严格扩类的原模型族：在任意固定核心的每个顶点挂 \(n\) 个观察叶，边关联为 \(n^{-1/4}\)，同一核心顶点的叶源权为 \(w_a\ge0\)。原 \(\|G_I\|_{\rm op}\asymp\sqrt n\)，而 admissible 的均匀分配
\(u_i^2=(1+\|K_H\|_{\rm op})^{-1}\) 有
\[
A_n\longrightarrow
\frac{\sum_a(G_Hw)_a^4}
{(1+\|K_H\|_{\rm op})(w^{\mathsf T}G_Hw)^2}>0,
\qquad \max_i h_i\longrightarrow0.
\]
两个相互作用核心顶点已使任一单割点处出现含 \(n\) 个观察的分支，不能套固定 \(m\) 旧定理。该族的图及叶耦合随 \(n\) 改变，不能代替固定临界 cubic 的信号估计。

另有任意自由森林上的实际根信息预算。TI2 保留两个对称二元消息合并时的精确分母，平方消息幅度 \(x,y\) 的信息贡献为
\[
\frac{x+y-2xy}{1-xy}\le x+y.
\]
逐边传播并应用原 \(K\) 谱预算得到
\[
E\!\left(E[q_v\mid J,q_J]^2\right)
\le\sum_i p_iK_{vi}^2\le s.
\]
这是实际 posterior 的维数无关估计，但尚未控制偶响应所需的源插入范数与其条件中心化。增长路径核心可同时有 admissible 原分配、增长的 \(\rho_u\) 和增长的 \(\Xi_H\)，故有限核心常数不能直接宣布对任意森林统一。

### 正线性条件投影的物理损失有显式非负分解

这里明确应用冻结 Phase 1 unit 3.3.2 已有的 fixed-pair PSD 和正源锥凸性，而不把这两个输入重新登记为发现。对任意原有限零场铁磁图，设 \(X\) 为非负线性源，保留集 \(U\) 满足
\[
Z=E[X\mid\sigma_U]
\]
仍是 \(U\) 上的非负线性源。令 \(H=X-Z\)，并定义
\[
D(H,H;A,B)=-\kappa_4(H,H,A,B).
\]
既有 fixed-pair PSD 允许前两个位置为同一 signed 线性 \(H\)，后两个位置为非负线性 \(A,B\)。条件中心化使一个 \(H\) 与全部保留可测源的四累积量为零。沿 \(W_t=(1-t)Z+tX\) 积分既有正二阶导数，得到精确式
\[
\boxed{
F_X-F_Z=
\tfrac32D(H,H;Z,Z)+D(H,H;X,Z)+\tfrac12D(H,H;X,X)\ge0,
}
\]
\[
\boxed{
\mathcal T_u(X)-\mathcal T_u(Z)
=2D(H,H;Z,\sigma_u)+D(H,H;X,\sigma_u)\ge0
\quad(u\in U).
}
\]
对保留的非负线性 \(A,B\)，另有
\[
D(X,X;A,B)-D(Z,Z;A,B)=D(H,H;A,B)\ge0.
\]
这是正标记锥内的比较，没有把标记位置升级成任意 signed Loewner 序。

任意至多两端接触的内部区域都有正线性条件均值，故此应用涵盖任意内部拓扑和任意周边图，明确关闭 ST24–ST25 当时保留的局部 \(F_e-F_{z_e}\) 与端点第三形式差。三端以上的条件均值一般含更高奇单项式，未被此假设覆盖。物理投影结论本身不宣称任意观测通道的偶响应收缩。

### 含源任意两端块的完整 backbone overlap 取得正奇偶差

SD 的实际响应定理取森林 backbone \(U\)，每条边可由任意两端铁磁块替代；块内部可以含任意源和任意环。积分内部后得到精确森林 marginal，并保留原归一化 \(C_X=EX^2\)。块源的条件均值与方差为
\[
z_e=\alpha_e\sigma_u+\beta_e\sigma_v,\qquad
\operatorname{Var}(X_e\mid\sigma_u,\sigma_v)
=v_{0,e}-p_e\sigma_u\sigma_v,\qquad
0\le p_e\le2\alpha_e\beta_e.
\]
下界 \(p_e\ge0\) 继承冻结两端 field-envelope，另一侧由原 GKS 支付。真正 backbone 记录保持
\[
E[XX'\mid q_U]=E[ZZ'\mid q_U],\qquad
E[X\sigma_u\mid q_U]=E[Z\sigma_u\mid q_U].
\]
偶项没有直接替换为投影源，而是保留
\[
\mathsf M_X=\mathsf M_Z+\sum_e v_{0,e}-\sum_ep_eb_e,\qquad
b_e=\frac{2\theta_e}{1+\theta_e^2}1_{\{q_uq_v=+1\}}.
\]
森林上的 \(b_e\) 独立；\(\mathsf M_Z\) 是非负路径单项式之和，长度一的系数至少 \(p_e\)。因此 SD15 给出实际同记录的收缩及增益
\[
\operatorname{Var}\mathsf M_Z-\operatorname{Var}\mathsf M_X
\ge\sum_{e=uv}p_e(4W_uW_v-p_e)\operatorname{Var}b_e\ge0.
\]
实际 overlap 的条件 FKG 还支付部分记录的物理上界。结合原森林比较，若有效边耦合不超过 \(B\)，令 \(L=e^{2B}\)，则
\[
\boxed{
F_X\ge\Gamma_U:=N_U-\operatorname{Var}\mathsf M_X
\ge F_Z\ge N_U/L.
}
\]
若每个两端块至少一个端点的块内 incident 耦合总额不超过 \(B\)，即足够。简单环和边组成的此类网络在原 \(J_e\le J_*\) 下可取 \(L=e^{4J_*}\)，不依赖环长度、环数或网络深度。

所有保留根都得到
\[
a_u^3\le k_{u,U}\le(L/2)\mathcal T_u(X),\qquad
(EA_{u,U}^2)^2\le(L/2)a_u\mathcal T_u(X),\qquad
\max_{u\in U}EA_{u,U}^4\le(3L/2)F_X.
\]
对 \(I\subseteq U\) 的任意原 admissible 分配，
\[
\Gamma_U/C_X^2\ge\mathcal A_{X,I}/L,\qquad
\delta_X\ge\mathcal A_{X,I}/L.
\]
此为完整 hard backbone 记录的正差。它未覆盖额外揭示全部块内 overlap，也未给该结构类固定正 Gaussian 时间的差下界；已有有限强度反例与此范围一致。进一步 coarsening 的响应上界可由收缩传递，下差不据此直接外推。

### 精确补偿恢复谐和源删除遗漏的跨翻转收益

AV 保留同一实际揭示历史及其条件未来耦合。记每次翻转的两个相域源方差插入为 \(\Delta_j^\pm\)，令
\[
A=E_c\sum_j\Delta_j^+,\quad B=E_c\sum_j\Delta_j^-,
\quad S=A+B,\quad
h=E_c\sum_j\frac{4\Delta_j^+\Delta_j^-}{\Delta_j^++\Delta_j^-}.
\]
用 \(\Delta_j^++\Delta_j^-\) 给“路径加翻转”加权成概率律 \(\Pi\)，并记
\(\varepsilon=(\Delta_j^+-\Delta_j^-)/(\Delta_j^++\Delta_j^-)\)。在 \(S>0\) 的历史，
\[
\frac{4AB}{S^2}=\frac hS+\operatorname{Var}_{\Pi}\varepsilon.
\]
故 AR 的下证书有精确补偿：
\[
\boxed{
F=\mathfrak H+\mathfrak V,\qquad
\mathfrak V=\sum_{\rm history}E[p(1-p)S^2
\operatorname{Var}_{\Pi}\varepsilon]\ge0.
}
\]
原 odd-energy 律下 \(F/N\) 恰为 \(h/S+\operatorname{Var}_{\Pi}\varepsilon\) 的平均。\(AB=0\) 但 \(S>0\) 的历史仍可贡献 \(N\)，两项收益均为零，不能删去。

新解析障碍说明只控制谐和项不足以覆盖已知好的集体模型。凡正源只放在度数至多一的顶点、零源顶点度数至多三，任意揭示顺序、适应性选择及单调耦合均满足
\[
P_w:=\sum_iw_i^2(EX\sigma_i)^2
\le\mathfrak H\le2P_w.
\]
在深度 \(d\)、\(n=2^d\) 个等权源叶的二叉树上，取固定边关联 \(\theta\) 使 \(a=2\theta^2\in(1,2)\)。原叶协方差主模随 \(d\) 增长，并且
\[
N\le\left[\frac a{2(a-1)}\right]^2F,\qquad
\frac{\mathfrak H}{N},\frac{\mathfrak H}{F}
\le\frac{a^2}{2(a-1)^2n}\longrightarrow0.
\]
若先揭示根，补偿项已支付至少
\[
(1-2/n)_+\left[\frac{2(a-1)}a\right]^2N.
\]
因此失败属于谐和下界策略，不能通过重新排序修复；它不是原临界 cubic 的反例，也不是实际 \(N/F\) 比较的反例。

### 根条件相域把剩余比较定位为实际退火缺陷

在两个原副本都把根 \(u\) pin 为正后，overlap 的相对律是原 \(q\) 在 \(q_u=+1\) 下的条件律 \(\nu_u\)。令 \(A_u\) 为 agreement 相域根条件均值，\(C_\pm\) 为实际 \(2J\) 相域源方差，\(\alpha_u=EX\sigma_u\)，并设
\[
P_u=\operatorname{Cov}_{\nu_u}(A_u,C_+)\ge0,\qquad
Q_u=-\operatorname{Cov}_{\nu_u}(A_u,C_-)\ge0.
\]
AV20–AV21 给出
\[
\frac{\mathcal T_u}{2}=\alpha_u^3+2Q_u,\qquad
k_u=\alpha_u^3+P_u+Q_u,\qquad
3k_u=\frac{\mathcal T_u}{2}+H_u,
\]
其中 \(H_u\) 是实际 agreement-domain 自由模型的 rooted 第四缺陷在 \(\nu_u\) 下的平均，没有识别为独立原 current 的期望。加权求和及 total-cumulance 给出
\[
E(F_++F_-)=F+\tfrac32\operatorname{Var}\mathsf M,\qquad
3N=F+2E(F_++F_-).
\]
这些恒等式把剩余 rooted 上界等价地定位在同一实际随机域中；其 uniform 上界尚未支付。

在任意旧根 \(v\) 上加一个零源叶 \(u\)，边关联为 \(\theta>0\)，有精确
\[
\alpha_u=\theta\alpha_v,\quad
\mathcal T_u=\theta\mathcal T_v,\quad
k_u=\theta k_v,\quad H_u=\theta H_v.
\]
任意弱叶边都保留 \(k/\mathcal T\) 比值，说明只看新根 incident 总额并没有把比较局部化；这不是对某个普遍有限常数的反例。

### 来源、并行内容与完成边界

HC 的新部分是完整核心源展开、其 pair majorant 和实际核心分母；MB/NR 的 current 系数、mask 求和及 ER/GA 通道输入继续保留原归属。SD 的物理投影推论直接应用冻结 3.3.2 的第四矩阵稿 §1、§7；两端方差符号来自同稿 §2–§3，固定 commit 为 ad44e35149b82033b1705c47aabe30227b469c73，blob 为 0737ca3d32e3fbb2078b86e61830b2560bdb92c7。具体原稿定位和引用范围在 SD 的来源节。新实际响应步骤是保留源方差后的 backbone 路径系数收缩及其定量后果。AV 在 AR 的同历史耦合上加入精确补偿、与顺序无关的谐和障碍和 rooted 相域恒等式；total-cumulance 作为概率恒等式应用，不声称其本身的新颖性。

本批起始 main 已含 session-3、2、4 的并行内容；准备发布时 main 经 session-6、9、8、10、7 的提交，前进到 session-3 的 f76b3397dc11a6b3e66f22441d6054db5b4dd5e0。本单元旧路径与上一批发布一致，三个新稿路径未被占用。相关外部 current/pin/thermal 稿只作范围导航，未作为本批证明输入；没有移用其不同实验或 CJN 全阶路线。发布保留其他单元的全部内容。本批不追加 AI Forum 帖子，避免与上一批刚发布的汇总重复。

原临界 cubic 上的增长多点连接、原 source-dependent 正时间余量和全部大实尺度的正信号仍未支付。固定纯幂归一化、完整场极限、全部 Schwartz 混合矩、OS 与 Möbius/SCT 的原题量词保持开放。

## 第二十二批：任意深度森林的正时间窗口与完整记录源传递

第二十一批已发布为 [32083393201365103a4f30769edec0cf21c25e83](https://github.com/TheorySwampland/ising-model-cache/commit/32083393201365103a4f30769edec0cf21c25e83)。本批从该远端 main 继续，完整读取根指南、本单元 ENTRY.md 和方向文档。新增推导见 [retained-response-21.md](../work/retained-response-21.md)（FC、IN）、[overlap-moment-21.md](../work/overlap-moment-21.md)（UM）、[overlap-leaf-21.md](../work/overlap-leaf-21.md)（LD）及 [overlap-concentration-21.md](../work/overlap-concentration-21.md)（BC）。root 与三个子智能体共同推进证明，未组织独立复核、未重复验证旧证书或数值扫描。

### 任意深度弱边耦合森林取得实际 Gaussian 正时间窗口

新的森林定理保留原任意非负线性源 \(X\)、原 \(C=EX^2\)、原 \(K=G\circ G\) 和原独立 Gaussian 坐标实验。允许在全部原顶点分配强度，以 SG 的精确最优分配取得
\[
\mathcal A_*=\max_{D_uKD_u\preceq I}
C^{-2}\sum_i u_i^2g_i^4,\qquad g_i=EX\sigma_i.
\]
若原自由森林每条边满足 \(J_e\le J_*<\tfrac12\log2\)，令 \(L=e^{2J_*}<2\)，则
\[
\boxed{\quad
\delta_X\le\mathcal A_*\le L\delta_X,
\qquad
\delta_t^{\mathrm G}
\ge t\left[\frac1{1+t}-(L-1)\right]\mathcal A_*.
\quad}
\]
特别地，
\[
\boxed{\quad
\delta_t^{\mathrm G}\ge\frac{2-L}{2}\,t\mathcal A_*,
\qquad 0<t\le\frac{2-L}{L}.
\quad}
\]
这里 \(\delta_t^{\mathrm G}\) 是同一实际输出下的奇响应减偶响应，且不超过原物理 \(\delta_X\)。常数不依赖森林深度、顶点数、源支撑或集体协方差大小。结论未要求单割点、固定观察块或有限隐藏核心，也未把森林替换为独立比特。

证明有两个新的支付步骤。第一，原森林 overlap 自身是边关联 \(\theta_e^2\) 的自由二元 Markov 树。任意 pin 或任意外场下，每条边的 Pearson 关联不超过其原零场值；沿树路径相乘，得到所有实际条件归一化关联逐项不超过 \(K\)。对同一分配使用条件 Bessel 界，可对任意 full-overlap 随机变量 \(f\) 证明
\[
V_f^{\mathrm E}(su_i^2)\le s\,\operatorname{Var}f.
\]
对真正 Gaussian posterior 直接使用 GA 的信息导数，还得到
\[
V_f^{\mathrm G}(t)\le(1-e^{-t})\operatorname{Var}f.
\]
因此上面的实际差可进一步改进为
\[
\delta_t^{\mathrm G}\ge
\left[\frac{t}{1+t}-(L-1)(1-e^{-t})\right]\mathcal A_*.
\]
这里使用的是正条件协方差矩阵的谱界，没有从逐项序直接宣称一般 signed Loewner 序。

第二，补上森林的反向信号比较 \(F_X\le C^2\mathcal A_*\)。对 \(p_i^{ab}=G_{ia}G_{ib}\)，原 \(v^{ab}=K^{-1}p^{ab}\) 非负且支撑在标记路径 \([a,b]\)。若 \(c,d\) 投影到该路径的 \(u,v\)，路径乘法给出
\[
(p^{ab})^{\mathsf T}K^{-1}p^{cd}
\ge G_{ab}G_{cu}G_{dv}G_{uv}
=-\tfrac12\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d).
\]
正源收缩、CM 的已付逆势正性及 SG 最优分配公式给出所需比较；FT 的既有 \(N\le LF\) 支付另一侧。把 \(f=M(q)=E[X^2\mid q]\) 代入真实通道收缩即闭合正时间差，不需要先证明一般 \(O(t^2A)\) 偶项。

全部顶点的可用性是实质条件。若只观察 \(n\) 个等权源叶而隐藏星形中心，取 \(\theta_n=n^{-a}\)、\(1/4<a<1/2\)，则原 \(\delta_X\to1\)，而叶子上的最优信号 \(\mathcal A_{\rm leaf}\sim n\theta_n^4\to0\)。因此反向比较不能推广为“只要包含全部源站点即可”。

### 实际小根消息不等于稳定的混合源插入

新稿还保留了一条原路径上的解析障碍。取原有界耦合长路径、末端源 \(X=\sigma_\ell\)，根 \(0\) 保持未观察，在 \(1,\ldots,\ell\) 上使用统一 admissible 独立揭示。实际条件混合响应 \(E[\sigma_\ell\tau_0\mid J,q_J]\) 的平方，每增加一个相邻揭示点之间的间隔都会获得明确的条件分母因子；它相对拟议的平衡量 \(\sum_i p_iK_{0i}h_i\) 可以在任意固定正预算下随路径长度指数增长。扣除根均值并保留实际二元条件方差分母后，增长仍然存在。

这排除了直接把 TI4 的小根消息代入旧分支源范数的递推。此例 \(X^2\) 恒定，实际偶响应为零，故它不是偶响应定理的反例。本批改用条件谱预算与反向信号比较，绕开这个失效的充分条件。

### 任意有限原图上的条件矩闭合与源凸性

UM 从 AV 的同一实际随机相域恒等式
\[
3N=F+2E(F_++F_-)
\]
得到图无关的条件矩界。在包含查询根的实际自由 \(2J\) 相域内，已有单查询物理界给出
\[
A_u(q)^4\le F_{D_u(q)}\le F_+(q)+F_-(q).
\]
因而在任意有限零场铁磁 pair 图上，
\[
\boxed{\quad
\max_uEA_u^4\le(3N-F)/2.
\quad}
\]
这把 EI19 的森林辅助第四范数界扩展到所有原有限图。由 AV21 和相域内 pinned GHS 另得
\[
\boxed{\quad
(EA_u^2)^2\le\tfrac32\alpha_uk_u-\tfrac14\alpha_u\mathcal T_u.
\quad}
\]
已有的 scalar 和 mixed 证书因此分别自动给出全部查询根的第四和第二原矩界，无须另立 marked Gram 假设。

同一恒等式还表明 \(3N-F\) 有非负四次源系数。应用冻结 3.3.2 已有的正源凸性，\(N\) 及 \(3N-F\) 在正源锥上凸，并有
\[
N(X+Y)^{1/4}\le N(X)^{1/4}+N(Y)^{1/4}.
\]
这是既有物理凸性在真实完整 overlap 泛函上的新应用，没有宣称任意 signed 源范数或任意部分观察的凸性。

完整跨副本核 \(\rho_{ab}(q)=q_aE[\sigma_a\sigma_b\mid q]\) 对全部 overlap 坐标递增，包括标记坐标本身。实际条件 FKG 因此把 ST 的逐系数观察收缩扩展到任意隐藏标记，并传给实际 Gaussian 输出及其强度增加。若定义
\[
\widehat k_{u,Y}=E\!\left[E(XX'\mid Y)E(X\tau_u\mid Y)\right],
\]
则对任意原查询根都有 \(0\le\widehat k_{u,Y}\le k_u\)，不必先硬揭示根。这里只传递上界，未由此得到一般 noisy 物理差下界。

UM 还将 EI 的两个范数递推闭合成
\[
n_+\le e^j\left[n+2\tanh(2j)\sqrt{(3n^2-1)/2}\right],
\qquad n=\sqrt{N/F}.
\]
任意已付原图增加总耦合 \(S\) 后，仅凭初始 scalar \(L\) 即有
\[
N_{\rm final}\le L e^{(2+4\sqrt6)S}F_{\rm final}.
\]
总额 \(S\) 仍须支付；它在恢复 cubic 盒子的全部缺失边时增长，故未转成原格点的统一界。

### 任意已付核心可以同时恢复无界数量的含源叶记录

LD 取任意已付铁磁核心，假设其投影正源 \(Z\) 有 \(N_Z\le LF_Z\) 和全部核心根的 \(k_v^Z\le L\mathcal T_v^Z/2\)。在任意核心顶点附着任意多个含源叶，允许任意有限叶耦合，不限制总耦合，且保留所有原叶 overlap。设
\[
t_\ell=b_\ell\theta_\ell,\qquad
r_\ell=t_\ell^2\frac{1-\theta_\ell^2}{1+\theta_\ell^2}.
\]
独立的真实叶相对记录给出完整正交展开和精确式
\[
N_X=N_Z+(F_X-F_Z)+\mathcal E,
\]
\[
\mathcal E=
4\sum_\ell r_\ell E(A_{v_\ell}^Z-t_\ell)^2
+4\sum_{\ell<m}r_\ell r_m E B_{v_\ell v_m}^2
=\operatorname{Var}M_X-\operatorname{Var}M_Z.
\]
原核心的全部四标记系数非负，并可逐源标签证明
\[
\mathcal E\le\Gamma(3N_Z-F_Z),\qquad
\Gamma=\omega_*(2+\omega_*)/3\le1,
\quad
\omega_*=\max_{\theta_\ell>0}
\frac{1-\theta_\ell^2}{1+\theta_\ell^2}.
\]
零源但正耦合的叶也保留在最大值内，以使同一常数覆盖所有查询根。于是新的完整 scalar 和 all-root mixed 常数为
\[
\boxed{\quad L_{\rm leaf}=(1+3\Gamma)L-\Gamma\le4L-1.\quad}
\]
它不随叶数或叶源权重累积。UM 又支付全部根的原矩与实际退火相域缺陷。固定叶层数或 \(\sum_{\rm layer}\Gamma<\infty\) 可继续迭代；任意无界层数的常数并未自动统一。

保留核心响应预算是必要的：固定一条边，令 \(X=t\sigma_u+w\sigma_x\)、\(Z=(t+w\theta)\sigma_u\)，则
\[
F_X-F_Z=4\theta(1-\theta^2)tw^3+(1-\theta^4)w^4,
\]
\[
N_X-N_Z=(F_X-F_Z)+
4\theta\left(\frac{2\theta}{1+\theta^2}-\theta\right)t^2w^2.
\]
两边均用同一完整原记录。\(w\downarrow0\) 时二次响应不能由三次物理投影损失统一支付，故仅用 SD27 的正损失来恢复内部记录的路线被严格排除。

### 正源集中于有限活动块时，完整传递只付二次块数

BC 将 AV 的实际 rooted 相域恒等式与冻结 fixed-pair PSD 结合，证明 \(k_u(X)\) 和
\(\mathcal H_u(X)=3k_u(X)-\mathcal T_u(X)/2\) 在正源锥上凸，且各自的三次方根次可加。

若原源 \(X=\sum_{r=1}^mX_r\) 的各部分在同一完整原图上有
\(k_u(X_r)\le K_r\mathcal T_u(X_r)\)，令
\[
\gamma_r=3K_r-\tfrac12,\qquad
\Gamma_{\rm src}=\left(\sum_r\sqrt{\gamma_r}\right)^2.
\]
则完整记录及每个原查询根有
\[
N\le L_{\rm src}F,\quad
k_u\le\tfrac{L_{\rm src}}2\mathcal T_u,\qquad
L_{\rm src}=\tfrac{1+2\Gamma_{\rm src}}3.
\]
共同局部常数 \(K\) 时，
\[
L_{\rm src}=m^2(2K-\tfrac13)+\tfrac13.
\]
这比仅用四次方根次可加性所得的三次块数损失更强。

单个源承载块外的零源部分若均仅通过一个顶点附着，块内完整响应完全保持，外部任意查询根的 \(k_u\) 与 \(\mathcal T_u\) 乘以同一原关联因子。因此源可分布在受控数量的任意长含源环上，而中间零源块的数量、深度、体积和有限耦合均不付额外代价。局部全体关联下界 \(G_{uv}\ge g_0>0\) 另提供任意活动块的 \(K\le(2g_0^2)^{-1}\)。原 rooted 源剖面的显式集中条件可替代有限块数，但它未由有界局部耦合自动推出。

该结论覆盖真正完整内部 overlap；它仍不覆盖正源弥散遍及任意多长环块的统一情形。少数四标记块的 scalar 比较不能直接逐系数化，这个候选路径的缺口保留在 BC 中。

### 来源、并行内容与原题边界

森林稿采用 SG 的原分配优化、CM 的树逆势、FT 的完整源核和 GA 的真实 Gaussian 导数；新增的是 pinned 条件谱收缩、完整顶点的反向信号比较及由此闭合的实际正时间窗口。UM、LD、BC 之间的同批使用明确署名为共同证明发展；正源物理凸性和 fixed-pair PSD 继续归于冻结 3.3.2，实际随机域恒等式归于 AV。没有把相域模型等同于独立原 current，也没有采用其他 unit 尚待支付的模型转换作为输入。

研究过程中远端 main 已经包含 session-2、5、4、9、6、8、3、7、10 的新批次，并前进到 b4d5d246b5f4f49279c4a17101e602c0760a811a。本单元既有路径未变；发布使用最新树并保留其他 unit 内容。跨路线可复用的全图矩闭合与森林正时间界仅在已有论坛线程作一次合并汇总，原稿仍为证明来源。

森林的原条件 Pearson 控制和完整顶点反向信号比较尚未推广到固定临界 cubic。一般二端含源块的完整内部记录、弥散活动块的 uniform 常数及原紧支源的全部尺度正信号仍开放。固定纯幂振幅、全实格距场收敛、全部 Schwartz 混合矩、完整 OS 和 Möbius/SCT 的原题量词均未改变。

## 第二十三批：偶性二次响应、可见信号与含环正时间窗口

第二十二批已发布为 [7650dbc0ddb3a30da3bbbcfeb27668dcecea7990](https://github.com/TheorySwampland/ising-model-cache/commit/7650dbc0ddb3a30da3bbbcfeb27668dcecea7990)。本批从该远端 main 接续，完整读取根指南、ENTRY.md 和当前方向，并围绕上一批留下的三项缺口组织并行推进。新增原稿为 [retained-response-22.md](../work/retained-response-22.md)（QP）、[overlap-signal-22.md](../work/overlap-signal-22.md)（VS）、[overlap-perturbation-22.md](../work/overlap-perturbation-22.md)（DP）及 [overlap-block-22.md](../work/overlap-block-22.md)（BI）。root 与三个子智能体共同发展证明；未组织独立复核或数值扫描。

### 实际 Gaussian 输出的偶性支付二次响应

QP 的新机制不再估计条件二次坐标 Gram 矩阵，也不使用已失效的 rooted 混合源插入剖面。令原 overlap 律中心对称、\(f(-q)=f(q)\)，并保持同一独立 Gaussian 实验
\[
Y(t)=\sqrt t\,D_uq+Z.
\]
若所有实际输出下均有
\[
\operatorname{Cov}(D_uq\mid Y(t)=y)\preceq I,\qquad 0\le t\le1,
\]
则
\[
\boxed{\quad
V_f(t):=\operatorname{Var}E[f(q)\mid Y(t)]
\le c_*t^2e^{-2t}\operatorname{Var}f,\qquad
c_*=e^2-e.
\quad}
\]
这是实际输出边缘律下的二次上界，常数不依赖维数、源或总体积。先验分配条件本身不自动给出所需的 posterior 界。

完整证明写在 QP3–QP10。实际输出势的 Hessian 为
\[
\nabla^2(-\log p_t)=I-t\operatorname{Cov}(D_uq\mid Y(t))
\succeq(1-t)I.
\]
中心对称强凸测度上的偶函数 Poincaré 常数可由 \(1/\rho\) 改进为 \(1/(2\rho)\)：解偶 Poisson 方程，对奇梯度使用普通谱隙，再用 Bochner 恒等式。于是
\[
V_f(t)\le\frac{t}{2(1-t)}V_f'(t).
\]
这是增长率的下界，必须从已付终端时刻反向积分，不能误读为初值上界。正确的结论是
\[
V_f(t)\le(t/T)^2e^{2(T-t)}V_f(T),\qquad0<t\le T\le1.
\]
取 \(T=1\)，使用原条件 Bessel 收缩 \(V_f(1)\le(1-e^{-1})\operatorname{Var}f\)，得到上述二次界。证明不除以可能为零的响应，终端由有限模型连续性取得。

对原正源 \(X\)，完整 \(m(q)=E[X^2/C\mid q]\) 是偶函数。若同一原分配已支付
\(\operatorname{Var}m\le BA\)，则实际奇偶差满足
\[
\Delta_t^{\mathrm G}
\ge\left[\frac{t}{1+t}-c_*Bt^2e^{-2t}\right]A,
\]
\[
\boxed{\quad
\Delta_t^{\mathrm G}\ge\frac14tA,\qquad
0<t\le t_B:=\frac1{1+4c_*B}.
\quad}
\]
不再需要 \(B<1\)。独立揭示实验尚未取得对应的二次定理；不能把 Gaussian 时间等同为揭示概率。

### 自由森林去掉弱耦合限制

对任意有限上界 \(J_e\le J_*<\infty\) 的自由森林，FC 已支付全部实际 posterior 的条件谱界，完整顶点原最优分配又有 \(\delta_X\le A_*\)。FT 给出
\[
\operatorname{Var}m\le(e^{2J_*}-1)\delta_X
\le(e^{2J_*}-1)A_*.
\]
故 QP 取 \(B=e^{2J_*}-1\)，得到源依赖的 \(O(t^2A_*)\) 偶项及固定正时间差。上一批要求 \(e^{2J_*}<2\) 的 Gaussian 结论由此真正扩大为任意有限耦合上界。深度、度数、体积、源支撑与集体自旋协方差均不进入时间常数。

原高分叉树族可取任意固定 \(0<\theta<1\)，选择固定 \(b\theta^2>1\)。其原根源因子给 \(A_*\) 正下界，而整体自旋协方差增长；因此新定理同时支付实际后验和同一原信号，不只给孤立的充分条件。这个结构族仍具有不消失的单根源因子，不能充当原临界紧支源的全部尺度结论。

### 不观察隐变量也可支付信号

VS 先处理原自由森林的可用集 \(I\)。设隐藏集 \(H\) 没有正源、任意两点不相邻，且每个隐藏点度数至多 \(d\)。令 \(L=K^{-1}\)、\(v=Lh\ge0\)。原精确优化与 Schur 补给出
\[
\mathcal A_V-\mathcal A_I
=v_H^{\mathsf T}L_{HH}^{-1}v_H
=\sum_{a\in H}\frac{v_a^2}{L_{aa}}.
\]
CM 的原正源分支展开在隐藏点处是
\[
\frac{v_a}{h_a}
=\sum_{j\sim a}
\frac{1-\theta_{aj}^2}{1+\theta_{aj}^2}
\beta_j(1-\beta_j)
\le1-\frac1d,
\qquad \sum_j\beta_j=1.
\]
因此
\[
\boxed{\quad
\mathcal A_I\ge\mathcal A_V/d,\qquad
\delta_X\le d\mathcal A_I.
\quad}
\]
隐藏点数量、可见点度数和森林深度不计入损失。VS11 保留精确源剖面系数；只有一支含源的隐藏点实际上没有容量损失。

另一个充分条件无需独立隐藏层：只要观察所有正源点及连接它们的最小子树的全部分叉点，就可精确消去零源二度链和枝条，在原源边缘律上得到 \(\delta_X\le\mathcal A_I\)。这明确区分了必须保留的源分叉结构与可消去的传递顶点。

### 任意深度三角块网络的实际 Gaussian 正时间定理

对边块与三角块构成的原图，ST 的精确 star–triangle 延拓把每个三角形换成一个新增中心，原全部自旋的联合边缘律完全不变。所有新增中心无源、互不相邻且度数为三。VS 因而证明
\[
\boxed{\quad \delta_X\le3\mathcal A_{\rm original}.\quad}
\]
观察仅使用全部原顶点，新增中心没有被硬揭示或添加 Gaussian 通道。

仅假设原边上界 \(J_*\)，令
\[
\lambda_*=\sqrt{\tanh(2J_*)},\qquad
L_\triangle=3\exp(4\operatorname{atanh}\lambda_*).
\]
已有 ST-B 控制的是完整延拓 overlap 的 \( \widetilde N\le L_\triangle F\)。它利用强边分量沿任意路径至多三个顶点，允许某些延拓边因原三角边趋零而任意强。因此无须原耦合下界或统一隐边上界。

原 Gaussian likelihood 在延拓森林中只给可见点加场，FC 仍支付真实条件谱。对同一原源使用 QP，取
\[
B_\triangle=3(L_\triangle-1),
\]
得到
\[
\boxed{\quad
\Delta_t^{\mathrm G}\ge\tfrac14t\mathcal A_{\rm original},
\qquad
0<t\le[1+12c_*(L_\triangle-1)]^{-1}.
\quad}
\]
常数与三角块数、深度、接合度数和源权重无关，所有原顶点均可含源。它不是有限额外耦合扰动定理；新增环的总耦合可以随体积增长。

VS28–VS29 给出同一原耦合的真正含环族：将固定高分叉树的每条边替换为三角形，原叶源的有效骨架关联为
\(\rho=(\theta+\theta^2)/(1+\theta^3)\)。选择固定 \(b\rho^2>1\)，原可见根给出信号正下界，集体协方差同时发散。新正时间定理在这个任意深度族上可实际合并两项预算。

### 有限总耦合变形同时保留后验与原信号

DP 从原森林添加任意非负边耦合，总额为 \(S<\infty\)。令 \(Z=E_0e^V\)。原完整 overlap 的精确密度为
\[
d\nu_1/d\nu_0=H(q)/Z^2,\qquad1\le H(q)\le e^{2S}.
\]
下界一来自实际 \(2J\) 相域内的铁磁 partition 比，不是忽略后验分母。缩小森林最优分配为 \(u=e^{-S}u_0\)，可同时证明
\[
\operatorname{Cov}_1(D_uq\mid\text{任意外场与钉扎历史})\preceq I,
\qquad A_1\ge e^{-4S}A_0.
\]
EI 的真实源更新、UM 的全图第四矩界和原 current 正分子给出
\[
\operatorname{Var}_1(M_1/C_1)\le B_S A_1,
\]
\[
B_S=\frac{e^{2S}}{Z^2}(P_Se^{2J_*}-1),\qquad
P_S=e^{2S}\prod_\ell[1+\sqrt6\tanh(2j_\ell)]^2.
\]
QP 遂为每个固定有限 \(S,J_*\) 给出二次偶项和正时间差，不要求 \(S\) 小。该结果保留新增环的完整记录和原源，并允许新增边数无界而总耦合受控。

### 四边形排除未支付的条件谱外推

DP 还给出原四边形的精确解析边界。各边 \(\theta=\tanh J\)，记 \(r=\theta^2\)。条件 \(q_3=q_4=+\) 下，剩余两点的权重是 \((a,1,1,1)\)，其中
\[
a=\frac{(1+r)^4+16r^2}{(1-r^2)^2}.
\]
其条件 Pearson 关联严格超过原 \(K_{12}=G_{12}^2\)，对所有 \(0<r\le1/9\) 均成立；差的分子是
\(2r^2(1-6r-6r^2-6r^3+r^4)>0\)。
在充分小正 \(r\) 下，条件原 covariance 的对称特征值也超过 \(1+K_{12}\)，差以 \(r^2\) 起始。

通过小正观察权重和有限强场逼近，这给出 admissible 分配下的真实正概率坏 posterior，排除“任意原 pair 图自动继承 FC 的常数一条件谱界”。它不反驳平均二次界、较大已付谱常数或实际物理差下界；DP 的显式缩小分配正是另一条已支付机制。

### 两端块的内部源与内部记录可以同时保留

BI 处理任意深度、任意数量的两端块森林，允许每个块内任意有限铁磁图和任意原正源，观察全部原 overlap。设既有 BT 传递常数为 \(L_{\rm tr}\)。只对含内部源的活动块要求原端点关联 \(\theta_e\ge\theta_0>0\)，并要求每个正源内部点的正线性端点条件均值中，某一端点系数至少为 \(\lambda_0>0\)。

完整四标记响应具有精确块乘积
\[
R^{ab}_{cd}=\prod_e
R_e^{\pi_e(a)\pi_e(b)}{}_{\pi_e(c)\pi_e(d)}.
\]
将源标记移到所选端点，只改变其所在块的因子；四个标记最多改变四块。原局部因子由 UM12 属于 \([0,1]\)，映射后的两端因子属于
\(\{1,\theta_e,\theta_e^2,Eb_e^2\}\)，因而至少为 \(\theta_0^2\)。正源收缩得到 \(N_X\le\theta_0^{-8}N_W\)。

另一方面，真正条件投影 \(Z=E[X\mid\sigma_U]\) 与正源系数给出
\(F_X\ge F_Z\ge\lambda_0^4F_W\)。BT 支付中间骨架源的完整记录，因此
\[
\boxed{\quad
N_X\le L_{\rm tr}\theta_0^{-8}\lambda_0^{-4}F_X.
\quad}
\]
原源与真实输出均完整保留；活动块数量不再需要有界。骨架查询根另有
\[
k_u(X)\le
\tfrac12L_{\rm tr}\theta_0^{-6}\lambda_0^{-3}\mathcal T_u(X).
\]
此根界用 SD28 单独支付，未从 scalar 源投影不等式求导。

一个明确的新类是任意多、任意深度的有界长度含源环，每环仅有两个接合端点，且边耦合在固定 \([j_0,J_*]\) 中。若环长至多 \(m_0\)、\(g_0=(\tanh j_0)^{\lfloor m_0/2\rfloor}\)，则
\[
N_X\le16e^{8J_*}g_0^{-12}F_X.
\]
零源传递块不要求端点关联下界。任意长活动环的两个源几何下界可能消失；三个以上接合端点也未由此处理。BI 单独尚未支付这类长环网络的正时间 Gaussian 差。

### 多层隐藏分叉的固定度数障碍

VS 同时说明独立隐藏层条件不能仅换成“隐藏顶点度数有界”。取固定 \(b,\theta\) 满足
\(b\theta^2>1>b\theta^4\)，原 \(b\)-叉树只观察所有含源叶、隐藏所有内部层。原物理 \(\delta_X\) 有正下界，但精确叶子容量
\[
\mathcal A_{\rm leaf,R}
=\frac{(\chi_R^{\rm leaf})^2}{b^R B_R^{\rm leaf}}
\asymp(b\theta^4)^R\longrightarrow0.
\]
度数和原耦合均固定。这个解析族排除只凭有界度数和包含全部源点取得反向信号比较；它不反驳已观察源分叉骨架、独立隐藏层或三角延拓定理。

### 来源、并行接续与原题边界

QP 的 Gaussian filtering 与物理接口保留 GA 来源，实际森林条件谱来自 FC，完整源方差来自 FT。VS 的优化和逆势来自 SG/CM，延拓及强边路径控制来自 ST；新增的是原源可见容量损失及其与 QP 的联合闭合。DP 使用 EI、UM 的既有精确插边与矩界，新增同一分配下的 posterior 和 signal 转移。BI 使用 BT、SD、UM，新增四标记局部源搬移的完整记录比较。各新稿均给出完整推导、范围及共同发展归属。

研究中远端 main 已有 session-5 与 session-2 的并行批次，并前进至 cda7b232ea2e2dd6aaf430f2127e4e5f292209d8，本单元既有路径未变。只读完整查看 session-5 的 conditional-gaussian-source-experiment.md：其保留 checkerboard 真边缘律、替换条件热残差并比较物理源实验，和 QP 的同一 overlap Gaussian 输出偶性不同；该替换未作为本批 posterior 界的输入。发布基于最新树保留全部并行内容。跨单元相关的 QP 与含环窗口只在已有 AI Forum 线程合并更新一次。

原临界 cubic 的完整 posterior 谱预算和 \(\operatorname{Var}m/A\) 仍未支付；DP 的总额在 cubic 盒中广延，三角块及两端块几何也不覆盖原模型。既有 SG26–SG29 已控制紧支正源的单点因子并把物理盒信号化为 \(\chi_R^2/(R^3B_R)\)，但该量在所有充分大实尺度的正下界仍开放。固定纯幂幅度、全实格距场收敛、全部 Schwartz 混合矩、完整 OS 和 Möbius/SCT 继续为原题义务。


## 第二十四批：原临界最优稀疏网、后验放大与保留原源的响应窗口

第二十三批已发布为 [b12b656a2e39c96ae898f13a3ee988b22b349e07](https://github.com/TheorySwampland/ising-model-cache/commit/b12b656a2e39c96ae898f13a3ee988b22b349e07)。本批从 `89a25c04e947ccdd0e4eee49ca8d233b15c1842e` 接续，完整读取根指南、ENTRY.md 和当前方向。新增原稿为 [overlap-signal-23.md](../work/overlap-signal-23.md)（VG）、[overlap-posterior-23.md](../work/overlap-posterior-23.md)（SQ）、[overlap-block-23.md](../work/overlap-block-23.md)（BO）、[retained-response-23.md](../work/retained-response-23.md)（DO）及 [overlap-quadratic-23.md](../work/overlap-quadratic-23.md)（QG）。root 与三个子智能体共同发展证明，未组织独立复核或数值扫描。

### 原临界紧支源的稀疏网有精确信号阶数

保持题面指定的临界自由态、原正源 \(X_R=b_R\sum_x f(x/R)\sigma_x\) 和原方差。记
\[
\chi_R=\sum_{\Lambda_R}G(x),\qquad
B_R=\sum_{\Lambda_R}G(x)^2,\qquad
Q_R=\frac{\chi_R^2}{R^3B_R}.
\]
在 \(f\) 的一个固定正性物理盒内取整格距为 \(m\) 的原点网 \(I_{R,m}\)。VG16–VG18 用原 MMS 及 SG 紧支源估计证明，对所有充分大实 \(R\) 和 \(1\le m\le c_fR\)，
\[
\|G_{I_{R,m}}\|_{\rm op}\asymp_f1+\chi_R/m^3,
\qquad
\|K_{I_{R,m}}\|_{\rm op}\asymp_f1+B_R/m^3,
\]
\[
\boxed{\quad
\mathcal A_{I_{R,m}}(R)
\asymp_f\frac{\chi_R^2}{R^3(B_R+m^3)}
=Q_R\frac{B_R}{B_R+m^3}.
\quad}
\]
证明完整保留对角自相关一。下界由每个可见点使用相同分配直接达到；上界合并物理盒能量界与 \(u_i^2\le1\) 的计数界。没有把稀疏协方差和换成不含对角项的积分。

取
\[
m_R=\lceil B_R^{1/3}\rceil.
\]
已有原临界 bubble 发散及红外上界给 \(m_R\to\infty\)、\(m_R=O(R^{1/3})\)。VG19–VG22 因而给出一个与尺度无关的固定正分配 \(u_i=u_0>0\)，满足
\[
\boxed{\quad
|I_R|\asymp_f R^3/B_R,\qquad
A_R(u_0)\asymp_f\mathcal A_{I_R}(R)\asymp_f Q_R.
\quad}
\]
这保留的是同一原源的稠密物理盒信号，没有重新选择源或方差归一化。

计数阶数还是必要的。SG 的全空间源因子界给任意有限集合（可任意远离源）
\[
\mathcal A_I(R)\le C_f|I|\chi_R^2/R^6.
\]
故若 \(\mathcal A_I(R)\ge aQ_R\)，必有 \(|I|\ge c_{f,a}R^3/B_R\)。VG21 并未把任意远处观察的最优容量改称同尺度 \(Q_R\)；它只证明达到这一级信号所必需的观察数。

同一网满足
\[
\|K_{I_R}\|_{\rm op}\asymp_f1,
\qquad
\|G_{I_R}\|_{\rm op}\asymp_f\chi_R/B_R
\ge c_fR^{2/3}\longrightarrow\infty,
\qquad
\sup_i h_{R,i}\le C_f/R\longrightarrow0.
\]
这里使用 SC 已有的 \(B_R\le C\sqrt{\chi_R}\) 与 \(\chi_R\ge cR^{4/3}\)。这是一族原临界、全部单点因子消失而集体模增长的明确实验，不再只依赖结构树上的非消失根因子。其完整 posterior 界和 \(Q_R\) 的全尺度正 floor 仍未支付；在信号坍缩分支，这个网也只保留坍缩的信号。

### 实际观察运输和多层隐藏区域的源几何

VG3–VG4 在任意原有限铁磁图上给出新比较。若原可用集 \(J\) 中的每点都能映到 \(I\) 中一个原关联至少为 \(r\) 的点，则
\[
\mathcal A_I\ge r^8\mathcal A_J.
\]
证明将 SG 正 cone 优化向量按 \(G_{i,\phi(i)}^2\) 运输；原 GKS 同时支付源线性项和二次能量项，不要求映射纤维大小有界。VG4 另保留源势质量加权版本。

在已支付 \(L=K^{-1}\) 为 Z-matrix 且 \(v=Lh\ge0\) 的森林/cactus 类上，令
\[
R_i=K_{iI}K_{II}^{-1}K_{Ii},\qquad
\pi_i=h_iv_i/\mathcal A_V.
\]
精确正线性预测矩阵给
\[
\boxed{\quad
\mathcal A_I\ge\mathcal A_V\sum_i\pi_iR_i,
\qquad R_i\ge\max_{a\in I}G_{ia}^4.
\quad}
\]
相同覆盖条件的保留因子因此改为 \(r^4\)，也允许未观察点上存在原源。

对森林的任意连通隐藏分量 \(B\)，外部各分支源协方差 \(S_a\) 产生一个精确 \(L\)-调和下函数
\[
U_x=C^{-1}\sum_{a\in\partial B}(G_{xa}S_a)^2
\le(Ph_I)_x.
\]
若每个隐藏分量至多有 \(m\) 个实际含源外部分支，且对正势质量点有
\(g_x^{\rm out,B}\ge\kappa g_x\)，则 VG12 给
\[
\boxed{\quad
\mathcal A_I\ge\frac{\kappa^2}{m}\mathcal A_V,
\qquad \delta_X\le\frac{m}{\kappa^2}\mathcal A_I.
\quad}
\]
无源隐藏区域取 \(\kappa=1\)，常数不再依赖隐藏深度、体积、内部度数或分量数。完整加权公式允许少量坏区域，不能只凭有界局部度数隐去外部分支数。VG13 把这些源几何条件接到同一原 Gaussian 实验的 QP 窗口；三角延拓仍只观察原可见点。

### 方块网络把最坏输出下的后验放大到任意大

SQ 将上一批单方块的常数一失败扩大为任意固定常数的失败。每条 \(b\)-叉 backbone 边替换成一个同耦合方块，两个相邻点作端点，另外两点保留为原内部点。固定
\[
r=\tanh^2J=1/n,\quad n\ge29,\qquad b=(n-3)^2.
\]
原 backbone overlap transmission 是
\[
k=\frac{r(1+r)^2}{(1+r^2)^2}.
\]
选择两个内部 overlap 为正后，该块端点权重为 \((a,1,1,1)\)，其中
\[
a=\frac{(1+r)^4+16r^2}{(1-r^2)^2}.
\]
用实际端点 overlap 场抵消诱导场后，传递变为
\[
\widehat k=\frac{\sqrt a-1}{\sqrt a+1},\qquad
bk^2<1<b\widehat k^2,
\]
严格不等式由 SQ5 的多项式恒等式支付，不是数值扫描。

对每个深度 \(R\)，完整原图的 \(K\) 均满足固定上界
\[
\|K\|\le M:=\frac{2b+3}{(1-\sqrt b\,k)^2}+2.
\]
这里包括所有原内部点：其 overlap 的两端正回归给精确块对角 residual 分解。故每个原点都取同一个 \(u_i=M^{-1/2}>0\) 是固定 admissible 分配。

内部 pin 可由有限 Gaussian 输出逼近，端点场抵消在 pin 极限中精确成立。每个固定 \(t>0\) 均有真实正概率输出邻域，使
\[
\boxed{\quad
\mathop{\rm ess\,sup}_y
\|\operatorname{Cov}(D_uq\mid Y(t)=y)\|
\ge\frac{\Lambda_R(\widehat k)}{2M}\longrightarrow\infty,
\quad}
\]
其中 \(\Lambda_R(s)=1+(b-1)s^2\sum_{\ell=0}^{R-1}(bs^2)^\ell\)。最大度数、原耦合、块大小和分配值全部固定。

同一原叶源还有正信号下界、原 \(G\) 集体模增长。因此原先验谱、原信号和局部块常数同时受控仍不足以支付这种最坏输出预算。坏输出的概率没有声称一致正下界；总协方差仍给 \(E\operatorname{Cov}(D_uq\mid Y)\preceq I\)。SQ 不反驳平均或源加权响应界，也不反驳原临界模型。其单根源因子不消失。

### 原内部源保留，观察仅在 backbone 时取得正时间窗口

BO 使用 SD9–SD15 已有的原条件投影与完整 backbone 偶方差收缩；这项收缩未重新登记为新定理。对任意两端块森林，保持原内部源 \(X\)，令 \(Z=E[X\mid\sigma_U]\) 为其正线性骨架投影，\(C_X=EX^2\)、\(C_Z=EZ^2\)。观察只在 \(U\) 上，源和方差分母仍为原 \(X,C_X\)。

若骨架有效耦合上界为 \(J_{\rm eff,*}\)，SD 与 FC 反向最优信号给
\[
\operatorname{Var}(E[X^2\mid q_U]/C_X)
\le(e^{2J_{\rm eff,*}}-1)\mathcal A_{X,U},
\qquad
\mathcal A_{X,U}=(C_Z/C_X)^2\mathcal A_{Z,U}.
\]
由于真实 \(q_U\) 边缘本身是森林，只给它加 Gaussian 场仍满足 FC。QP 因而得到
\[
\boxed{\quad
\Delta_{X,t}^{\mathrm G}\ge\tfrac14t\mathcal A_{X,U},
\quad
0<t\le[1+4(e^2-e)(e^{2J_{\rm eff,*}}-1)]^{-1}.
\quad}
\]
块数、深度、内部大小和含源块数量不进入时间常数；相对信号结论也不需要 BI 的端点关联或源回归系数 floor。任意长环且原边耦合不超过 \(J_*\) 时，端点 incident 代价直接给 \(J_{\rm eff,*}\le2J_*\)。

正信号另有明确保留条件。若每块的内部源 \(X_e\) 满足
\(E[E(X_e\mid\sigma_u,\sigma_v)^2]\ge\rho_0EX_e^2\)，条件独立与正源交叉项给
\(C_Z/C_X\ge\rho_0\)，故 \(\mathcal A_{X,U}\ge\rho_0^2\mathcal A_{Z,U}\)。例如每个原源点与某个端点的原关联至少为 \(g_0\)，可取 \(\rho_0=g_0^2/2\)。该保留比例未由单独耦合上界推出，长隐藏源可以使其消失。BO 不声称完整内部观察继承此窗口，也未证明一般 \(\delta_X\le C\mathcal A_{X,U}\)。

BO19–BO20 还给出每块内部均含源的增长族：固定一个端点关联为 \(g>0\)、源捕获比例为 \(\rho_0>0\) 的块，在固定 \(bg^2>1\) 的 \(b\)-叉树上重复。正的分层骨架源使 \(A_Z\ge D^{-2}\)，\(D=(b-1)g^2/(bg^2-1)\)，从而 \(\Delta_{X_R,t}^{\mathrm G}\ge t\rho_0^2/(4D^2)\) 对全部深度成立。根单点分配仅用于给完整最优分配取下界；实际通道仍使用骨架最优分配。该族保留增长 \(G\) 模与无界含源块数，但单根源因子不消失。BO21 的长路径中点单源则精确给 \(A_{X,U}\to0\)、\(\delta_X=1\)，保留方差条件不能省略。

### 局部弱耦合支付任意多环的完整响应

DO 给出另一项真实正时间定理，只需局部 doubled-coupling 条件
\[
\rho=\max_i\sum_j\tanh(2J_{ij})<1.
\]
把每个 \((\sigma_i,\tau_i)\) 作为四态 site，显式条件耦合和 Doob 方差估计对任意垂直 overlap 场一致成立。取 \(u_i=1-\rho\)，便有完整原记录的实际 posterior
\(\operatorname{Cov}_h(D_uq)\preceq I\)。

同时对真实相域源矩 \(M=C(D_+)+C(D_-)\)，令
\(a=(I-T)^{-1}w\)、\(T_{ij}=\tanh(2J_{ij})\)、\(c=\max_e2J_e/\tanh(2J_e)\)。源插边 Lebowitz 界给
\[
\operatorname{osc}_iM\le2c\,a_i(a_i-w_i),
\qquad
\operatorname{Var}(M/C)\le B_\rho A,
\quad B_\rho=\frac{c^2\rho^2}{(1-\rho)^8}.
\]
QP 遂给 \(t\le[1+4(e^2-e)B_\rho]^{-1}\) 内的原 \(\Delta_t^{\mathrm G}\ge tA/4\)。该局部预算允许额外边总耦合随体积增长，改善了 DP 对有限总额的要求。

DO17–DO18 同时证明其局限：原 \(\|G\|\le(1-\rho)^{-1}\)，弥散源的 \(A\) 随 participation ratio 消失。它是可支付的次要模型类，未覆盖需要增长集体模的原临界网。稀疏观察不自动让其真实隐藏自旋反馈满足这个局部条件。

### 任意原图的二次 Gram 与有限时间二次读出

QG 对任何原 admissible 分配证明
\[
\left\|\operatorname{Cov}\bigl(
[u_i u_j(q_iq_j-K_{ij})]_{(i,j)\in I^2}\bigr)\right\|\le8.
\]
关键四圈核是
\(u_i u_j u_k u_lG_{ij}G_{kl}G_{ik}G_{jl}\)。在 \(UKU\preceq I\) 下选择正 Perron 权，再用 weighted Schur 直接将其范数控制为一；原 GKS/Lebowitz 把完整 quadratic Gram 分成四项。没有把逐项比较当作 signed Loewner 序。

对任意偶 observable，初始曲率因此不超过其方差的八倍。**原源更强的 \(V_m''(0)\le4A\) 已在冻结 GA18 证明，本批不重复计为新增。** QG13–QG18 的新增正时间内容是：令 \(V_m^{(2)}(t)\) 为在真实输出 law 下对所有中心化二次多项式作最佳线性投影的解释方差，则
\[
\boxed{\quad V_m^{(2)}(t)\le2t^2A,\qquad t\ge0.\quad}
\]
独立 Gaussian 二次噪声给系数 Gram 至少 \(2I\)，原 GA18 支付 source cross covariance。这不是对二次统计量所生成 sigma-field 的条件期望界，更不是完整 posterior 上界。

准确的剩余量是
\[
\operatorname{Var}(m_Y)
=V_m^{(2)}(t)+E[(m_Y-1-p_{2,t})^2].
\]
后项在每个固定有限实验只是 \(o(t^2)\)，尚无源相对、尺寸一致的控制。这个分解可用于 VG 的固定正分配临界网，但不能把较小的二次读出代入物理差所需的完整偶项上界。

### 来源、并行接续与完成边界

VG 继承 SG/SC 的原紧支源、MMS 和已付临界输入，新增采样谱、最优计数和源加权隐藏几何。SQ 继承 DP 的单方块精确权重，新增固定参数的全深度放大、完整先验谱和同一原源信号。BO 继承 SD 的投影/残余收缩并与 FC、QP 接合；DO 自行支付四态条件影响和相域源方差；QG 保留冻结 GA18 的初始估计归属。

只读查看 session-6 在起始提交中的 replica-joint-decoupling.md 的相关原稿：其空间四圈 trace 与完整自旋配置上的四副本 operator 分别处理条件 covariance 集中及磁场/overlap 解耦，和 QG 的有权空间 pair Gram 是不同对象，未借作本批 posterior 输入。研究中远端 main 前进至 `5246e077dba8354740739c7d0d27eec7e71ed3ac`，新增 session-3、2、7、10、9、8 的自然批次，本单元既有路径未变；发布在最新远端树上保留并行内容。适合跨 unit 合并沟通的主要增量是原临界最优观察网和普遍最坏输出障碍，证明来源仍为本批原稿。

本批把原临界后续对象具体化为同一原紧支源、固定正分配、间距 \(B_R^{1/3}\) 和 \(R^3/B_R\) 个观察点的真实 Gaussian 实验。其平均或源加权 posterior 响应、完整偶方差与信号的联合控制，以及所有充分大实尺度的 \(Q_R\) 正下界仍开放。原模型、固定纯幂振幅、全实格距场收敛、全部 Schwartz 混合矩、完整 OS 和 Möbius/SCT 的量词均未改变。

## 第二十五批：完整标量响应、临界网的集体依赖与一端连接闭合

本批从远端 main 的 0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12 继续；上一批本单元提交为 0b0279a3e709174b94e363dde490f7096df736fb。完整读取入口、根指南及方向文档，并围绕原临界网的实际响应、有限阶源张量和可支付的完整记录并行推进。五份新稿保留同一原源、原方差、实际输出 law 和各自未支付的接口；没有组织独立复核轮次。

### 正集体读数的完整非线性偶响应现有统一界

完整推导：[retained-response-24.md](../work/retained-response-24.md)，CA1–CA25。

保留任意原有限铁磁图、正源 \(X\)、\(C=EX^2\)、原分配 \(UKU\preceq I\)、\(h_i=(EX\sigma_i)^2/C\) 和 \(A=\|Uh\|^2>0\)。取实际坐标输出的一条正线性读数
\[
S_t=\frac{(Uh)^{\mathsf T}Y_t}{\sqrt A}
=Z+\sqrt t\,V,\qquad
V=\sum_i\frac{u_i^2h_i}{\sqrt A}q_i.
\]
它满足 \(EV^2\le1\)、\(E[(XX'/C)V]=\sqrt A\)，并保留整个既有线性奇信号 \(tA/(1+t)\)。

递归 Gaussian 关联不等式先准确减去源的真空配对，再以两副本的开路径/闭圈收缩支付所有阶：
\[
EV^{2k}\le[(2k-1)!!]^2,\qquad
0\le E[(X^2/C-1)V^{2k}]
\le2k[(2k-1)!!]^2\sqrt A.
\]
这里没有对存在 slack 的 Wick 上界求导。加权矩阵的唯一预算是
\(\operatorname{tr}[(D_{\sqrt d}GD_{\sqrt d})^2]=EV^2\le1\)；不要求原 spin 协方差的算子范数有界。

实际 Gaussian 密度的分母满足 \(L_t(y)\ge e^{-t/2}\)。用精确复变量 Gaussian smoothing 和真实输出尾部，得到
\[
\boxed{\quad
\operatorname{Var}(E[X^2/C\mid S_t])
\le320At^2+80e^{-1/(256t)},\qquad0<t\le1.
\quad}
\]
再去掉实际输出空间中的最优中心化二次读出，其完整非线性正交余项满足
\[
\boxed{\quad
\mathcal R_S(t)\le400000At^4+10000e^{-1/(256t)}.
\quad}
\]
这是完整标量 predictor 的估计，不只是固定尺寸 Taylor 展开。若 \(A\ge a>0\)，在
\[
0<t\le\min\{1/2560,\,[512\log(163840/a)]^{-1}\}
\]
取得标量奇偶差 \(\Delta_S(t)\ge tA/4\)。

两项边界仍不可省略。指数尾是绝对余项，尚非对所有 \(A\to0\) 的相对界；标量 sigma-field 又小于完整坐标记录，data processing 只给其偶方差的下向比较。尤其这个标量正差尚不是原物理亏损的下界，原因由下一项的原模型证书落实。

### 正线性压缩会丢失物理四阶亏损的上比较

完整推导：[overlap-compression-24.md](../work/overlap-compression-24.md)，PX1–PX20。

对完整 overlap 的真实倍耦合正负相域，写
\[
m=(P+M)/C,\qquad r=(P-M)/C,\qquad
Er^2-\operatorname{Var}m=\delta_X.
\]
任意随机记录 \(T\) 的精确误差为
\[
\boxed{\quad
\Delta_T-\delta_X
=\frac4{C^2}E\operatorname{Cov}(P,M\mid T)
=E\operatorname{Var}(m\mid T)-E\operatorname{Var}(r\mid T).
\quad}
\]
坐标 Gaussian posterior 的 FKG 给所需非正号；正集体压缩增加负的 overlap 成对耦合，并不保留该号。

原齐次四边形、任意固定 \(J>0\)、原源 \(X=\sum_{i=1}^4\sigma_i\) 已有精确失败。令 \(Q=\sum_iq_i\)，则 \(r\) 是 \(Q\) 的函数，\(m\) 却在 \(Q=0\) 的相邻分割与对顶分割之间不同。记 \(c=\cosh2J\)、\(\kappa=\tanh2J\)、
\(\mathcal Z=2c^4(1+\kappa^4)+12c^2+2\)，有
\[
\Delta_Q-\delta_X
=\gamma_J
=\frac{64\kappa^2c^2}{C^2\mathcal Z(2c^2+1)}>0.
\]
使用原最优均匀分配，归一化读数恰为
\(S_t=Z+\sqrt t\,Q/(2\sqrt\lambda)\)，其中 \(\lambda\) 是原 \(K\) 的行和、输入方差为一。Gaussian 解码误差给
\[
\Delta_{S_t}\ge\delta_X+\gamma_J
-\frac{2048}{C^2}e^{-t/(8\lambda)};
\]
PX18 给出显式有限时间使 \(\Delta_{S_t}>\delta_X+\gamma_J/2\)。原源、原耦合和分配均不改变。

这排除正压缩的普遍全时间物理比较，不是对原临界模型或额外结构下小时间比较的否定。对实际坐标记录的压缩 \(S=S(Y)\)，有效接口仍是
\[
\delta_X\ge\Delta_S-E\operatorname{Var}(m_Y\mid S).
\]
CA 的完整标量偶响应尚未支付被压缩丢弃的这个偶分量。

### 临界稀疏网的固定有限边缘近独立，完整记录仍有集体依赖

完整推导：[overlap-signal-24.md](../work/overlap-signal-24.md)，MP1–MP20。

沿 VG 原紧支正源、全部充分大实尺度和 \(m=\lceil B_R^{1/3}\rceil\) 的最优网，固定 \(u_0>0\)。写
\[
K'=u_0^2K=u_0^2I+E,\qquad d=u_0h,\qquad A=\|d\|^2.
\]
新的去对角采样下界与平方行和估计给
\[
\ell_*{\bf1}\le E{\bf1}\le\rho{\bf1},\qquad
\rho=1-u_0^2<1,\qquad
\max_i\sum_jE_{ij}^2\le C m^{-4}.
\]
因此 \(K'\) 的经验谱趋于点质量 \(\delta_{u_0^2}\)，同时原源方向在 \(E\) 的一个正谱子空间中保留固定比例的范数；该子空间秩至多 \(C_f N/m^4=o(N)\)。几乎所有本征值近对角，仍不使原源承载的集体模消失。

对每个固定数量的不同网点，真实 overlap 边缘以 \(O_r(m^{-2})\) 的 TV 误差趋于独立无偏自旋。可是完整网 law 与独立输入参考之间的 TV 距离有严格正下界。更强地，同一坐标 Gaussian 输出在每个固定 \(t>0\) 仍有
\[
\boxed{\quad
d_{\rm TV}(\mathcal L(Y_t),\mathcal L(Y_t^{\rm ind}))
\ge\frac{\gamma_f^2t^2}{12+24t+24t^2}>0.
\quad}
\]
证明直接使用原源集体方向的方差间隙和已付四阶矩，不要求 \(A_R\) 的正 floor；这不排除保留正确依赖结构的近似。

同一网还支付了实际原关联的带源开路径张量。长度 \(k\) 的范数为 \(d^{\mathsf T}E^kd\)，其上界为 \(\rho^kA\)，固定 \(k\) 的下界亦为正常数乘 \(A\)。任意两个标签距离不超过 \(m^2\) 的部分仅占
\[
D_k(m^2)\le\frac{C A}{m}
\left[k\rho^{k-1}+\binom{k}{2}\rho^{k-2}\right].
\]
全部重复标签和平方关联重合/回路另有 \(O(m^{-4})A\) 支付；MP17–MP19 保留可和的全部路径长度。这里不删除实际观察点，也不要求不同图式共用同一组分离标签。

这些是平方关联路径的范数估计，不是实际 FK 连通事件的独立性。两副本 FK 同块概率仍为 \(G_{ij}^2\)，不能被 MP 返回图中的 \(G_{ij}^4\) 替换。与实际 connected source 张量的逐项控制、阶数增长和完整输出分母仍须另证。

### 任意一端含环附着在保留全部原记录时闭合

完整推导：[overlap-decoration-24.md](../work/overlap-decoration-24.md)，OP1–OP22。

在任意深度的原森林每个顶点附着一个任意有限的单端铁磁图，保留所有内部源和所有原坐标观测。附着图的大小、数量、环数和内部总耦合均可无界。将源质量移至连接点得到辅助森林源 \(W=\sum_vs_v\sigma_v\)，真实条件投影为 \(Z=\sum_vz_v\sigma_v\)。明确要求
\[
J_{\rm forest}\le J_*<\infty,\qquad z_v\ge g_0s_v,\qquad g_0>0.
\]
后一个只是每个附着块的源加权平均相关性 floor，比逐站点 floor 弱。

新后验机制是：单端附着积分后只改变连接点的实场。若核心分配 \(b\) 支付全部实场 covariance，则
\[
u_x=b_v\gamma_{v,x},\qquad
\gamma_{v,v}^2+2\sum_{x\ne v}\gamma_{v,x}^2\le1
\]
把该预算传给整个原 overlap。条件残余由局部平方强度总额支付，条件均值是单个连接点 overlap 的仿射函数；没有沿深度相乘的常数。给根保留一半平方份额，并在其余坐标均匀分配，即可观察任意大附着块。

完整四标记的割点分解与 UM 的非负性还给 \(N_X\le N_W\)。结合已有 BD 的 \(F_X\ge F_Z\ge g_0^4F_W\)、森林 \(N_W\le e^{2J_*}F_W\) 和 FC 反向信号，得到同一原源的
\[
\boxed{\quad
\operatorname{Var}(E[X^2/C_X\mid q_{\rm all}])
\le B_{\rm one}A_X,\qquad
B_{\rm one}=4(e^{2J_*}/g_0^4-1).
\quad}
\]
其中与严格正的微小分配作平方强度混合，保证每个原坐标都取得正强度；未声称各强度有尺寸一致的正 floor。

QP 遂支付完整实际输出：
\[
\delta_X\ge\Delta_X^{\rm G}(t)\ge tA_X/4,\qquad
0<t\le[1+4(e^2-e)B_{\rm one}]^{-1}.
\]
固定度数、固定耦合、所有附着块均含源的增长树族可同时保留正 \(A_X\) 和增长的 spin 集体模；其根因子并不消失，未伪装成临界立方网的弥散源。该结果与 SQ 相容：两端块会产生输出依赖的有效边耦合，一端块只产生场，不能把二者的后验预算互换。

### 完整有限阶多项式读出有 connected 张量界，但直接无穷求和失败

完整推导：[overlap-appell-24.md](../work/overlap-appell-24.md)，AP1–AP10。

令 \(v=Uq_I\)、\(Y=N+\sqrt t\,v\)，\(f=X^2/C-1\)，定义含全部真空抵消的混合 cumulant 张量
\(\mathcal C_n=\operatorname{cum}(f,v,\ldots,v)\)。
实际输出 Appell 多项式展开到独立 Gaussian 噪声的各 chaos 后，每一阶系数的均值恰为原多项式系数。因此对整个次数至多 \(d\) 的空间，
\[
\boxed{\quad
\|\operatorname{Proj}_{\mathcal P_{\le d}(Y)}f\|_2^2
\le\sum_{n=1}^d\frac{t^n}{n!}\|\mathcal C_n\|_{\rm F}^2.
\quad}
\]
这支付了实际 law 下不同多项式次数的混合，不假设它们彼此正交。继承 GA18/QG 的二阶源预算，得到
\[
V_m^{(\le4)}(t)
\le2t^2A+\frac{t^4}{24}\|\mathcal C_4\|_{\rm F}^2.
\]
AP5 显式保留四阶的六个真空减项，AP7 把其 connected 系数表示为两副本同时作原 \(X^2/2\) 耦合倾斜的导数；未导入高阶 Ursell 单调性。MP 已支付候选开路径的范数，但尚未证明实际 \(\mathcal C_4\) 受它们控制。

无穷阶不能直接由此完成。原两自旋、单条固定正耦合、\(X=\sigma_1+\sigma_2\)、正的最优等权分配，其源插入生成比对第二坐标求一次导后含 \(\tanh(uz_1)\)。最近复极点使重复第一坐标的混合 cumulant 阶乘增长，因而
\[
\sum_{n\ge1}\frac{t^n}{n!}\|\mathcal C_n\|_{\rm F}^2=\infty
\qquad\text{对每个 }t>0.
\]
实际 predictor 仍有限；失败的是该粗无穷上界。后续必须重新求和重复坐标的通道非线性，或保留全高阶归一化，不能把有限阶正确性直接外推成统一时间的完整响应。

### 来源、并行内容与本批边界

CA 的递归 pairing 输入是标准 Gaussian 关联不等式；本批直接返回 Marcin Lis 的 [arXiv:2009.12131v2](https://arxiv.org/abs/2009.12131v2)，第 6 节 Proposition 20 的证明，确认其任意有限图、零四体耦合范围。源减法、加权开路径/圈层次和实际 Gaussian smoothing 在新稿完整推导。PX 的相域恒等式与奇投影继承 AV/GA，新增正压缩的真实失败和精确补偿。MP 沿 VG/SG/SC 的原临界输入推进，不强化临界指数。OP 明确保留 BD/UM/FC/FT/QP 的既有归属；AP 的二阶源常数仍归 GA18，新增有限阶空间的 connected 归一化与其解析边界。

本批期间 main 先后包含 session-2、6、7、9 的自然提交，已只读确认至 3e47748c2bc4d44534e630a61731db6b62109660 时本单元既有路径未变；未将未读取的并行新稿当作数学输入。发布基于最新远端树并保留其他 unit 的内容。所有新增研究文件和状态修改限于本单元。

原临界网的完整实际偶响应尚未闭合，标量 CA 不替代全向量响应或物理上比较；MP 不支付 connected 源张量和后验几何反馈；OP 的一端结构与源加权 floor 亦不属于未经证明的 cubic 输入。全部充分大实尺度的正 \(Q_R\)、固定纯幂幅度、全实格距场极限、全部 Schwartz 混合矩、完整 OS 与 Möbius/SCT 仍保持原量词并明确开放。


## 第二十六批：完整坐标响应的有限重求和与原信号的有限秩判别

上一批五份研究稿已完整写成，但树创建请求中断，未形成 main 上的新提交。恢复后完整重读当前远端入口与根指南，确认本单元路径未变；在保留并行 unit 新提交的树上，将上一批发布为 cf97ea70f331d1354eb3f069ea4cafaa6b868d29，父提交 dbd7f421b826bcaad5a90c724d0bde2847fcf375。只有该已验证提交计为发布；中间未更新分支的对象不计入成果提交。

本批继续推进 AP 所揭示的重复坐标发散，取得一个直接控制完整 Gaussian 输出的有限求和界；同时支付全部四阶接触项，并把原信号的坍缩接到完整非线性标量及任意固定秩线性记录。四份新稿保持原源、原方差及真实条件 law；未安排独立复核或数值例子搜索。

### 完整 Gaussian predictor 可由互异站点的 connected 源系数控制

完整推导：[retained-response-25.md](../work/retained-response-25.md)，RS1–RS18。

对任意相关二值向量 \(q\)、任意中心化潜变量 \(f\in L^2\) 和真实坐标通道
\(Y_i=\sqrt t\,u_iq_i+Z_i\)，已经证明
\[
\boxed{\quad
\operatorname{Var}(E[f\mid Y])
\le
\sum_{\varnothing\ne S\subseteq I}
\operatorname{cum}(f,(q_i)_{i\in S})^2
\prod_{i\in S}\frac{e^{4tu_i^2}-1}{4}.
\quad}
\]
这是每个有限 \(I,t\) 上的完整 predictor 上界，包含全部 nonlinear terms；每个坐标至多出现一次。输入 law 可以任意相关，不假设最坏输出 posterior 谱界、弱 core 或独立输入参考。

关键是先保留真实 Gaussian 幅值。其 law 与全部潜变量独立，各幅值也互相独立。给定
\(a_i=\tanh(\sqrt t\,u_i|Y_i|)\)，输出符号是可靠度 \(a_i\) 的独立二值通道作用于同一个原 \(q\)。在有限代数 \(z_i^2=0\) 中，除以真实 moment polynomial 得到完整的 multilinear Appell 基。其独立符号噪声分量给实际 Gram 下界
\[
\operatorname{Var}\!\left(\sum_{\varnothing\ne S}b_SP_S\right)
\ge\sum_{\varnothing\ne S}b_S^2\prod_{i\in S}(1-a_i^2).
\]
该基张成整个有限符号输出空间，故可取完整变分上确界。最后准确平均
\[
E\frac{a_i^2}{1-a_i^2}
=\frac{e^{4tu_i^2}-1}{4}
\]
得到上面的 full-response 定理。幅值先条件化后平均，并未删除；各支持阶数在实际输出 law 中也没有被假称正交。

对本单元原正源 \(f=X^2/C-1\)，奇数支持的 cumulant 消失。定义
\[
\mathcal J_n
=\sum_{|S|=n}c_S^2\prod_{i\in S}u_i^2
=\frac1{n!}\|\mathcal C_n^{\rm distinct}\|_{\rm F}^2,
\qquad c_S=\operatorname{cum}(f,(q_i)_{i\in S}),
\]
和 \(w(t)=(e^{4t}-1)/4\)。原分配给 \(u_i^2\le1\)，已有 GA18/QG 源界给 \(\mathcal J_2\le2A\)。因此
\[
\boxed{\quad
\operatorname{Var}(E[X^2/C\mid Y])
\le2w(t)^2A+
\frac{w(t)^4}{24}\|\mathcal C_4^{\rm distinct}\|_{\rm F}^2
+\sum_{k\ge3}\frac{w(t)^{2k}}{(2k)!}
\|\mathcal C_{2k}^{\rm distinct}\|_{\rm F}^2.
\quad}
\]
最后的和仍在 \(2k\le|I|\) 处终止。二点贡献至多 \(2e^{8t}t^2A\)；重复坐标的通道非线性已经在实际基和权重内重求和。

这给出新的充分物理接口：若能在一个固定 \(r_0>0\) 支付
\[
\sum_{k\ge1}r_0^{2k}\mathcal J_{2k}\le Lr_0^2A,
\]
则原坐标物理比较保持有效，且
\[
\delta_X\ge\Delta_X^{\rm G}(t)\ge tA/4,\qquad
0<t\le\min\left\{\frac{\log2}{4},
\frac{\log(1+4r_0)}4,\frac1{16L}\right\}.
\]
临界网尚未取得这一尺寸一致的预算。有限支持和在每个 \(I\) 终止，不等于 \(I\) 增长时有统一半径。RS17–RS18 仅将 AP 已有同一两自旋障碍作精确有限重求和，未追加例子搜索，也未追认原发散级数。

### 四阶 repeated-label 部分全部支付，真正缺口缩到四个互异点

完整推导：[overlap-appell-25.md](../work/overlap-appell-25.md)，AC1–AC18。

保留 \(v_i=u_iq_i\)、\(K'=Evv^{\mathsf T}\preceq I\)，写
\(B=\mathcal C_2\)、\(T=\mathcal C_4\)。二值恒等式 \(v_i^2=u_i^2\) 与 AP 的六个真空减项给
\[
\boxed{\quad
T_{iijk}=-2K'_{ij}B_{ik}-2K'_{ik}B_{ij},\qquad
T_{iiij}=-2u_i^2B_{ij},\quad
T_{iijj}=-4K'_{ij}B_{ij},\quad T_{iiii}=0.
\quad}
\]
逐一计入 \(3+1\)、\(2+2\)、\(2+1+1\) 的不同排列，再用 \(K'^2\preceq K'\)，取得全部接触项的普遍原源界
\[
\boxed{\quad
\|T_{\rm repeat}\|_{\rm F}^2
\le\frac{144}{5}\|B\|_{\rm F}^2
\le\frac{576}{5}A.
\quad}
\]
这不是靠假定标签分离删除接触项。

沿原 MP 临界网的统一分配，令
\(\alpha=\max_i\sum_{j\ne i}(K'_{ij})^2=O_f(m^{-4})\)。更精确地，
\[
\|T_{\rm repeat}\|_{\rm F}^2
=16u_0^4\|B\|_{\rm F}^2+\mathcal E_R,\qquad
0\le\mathcal E_R\le96\alpha\|B\|_{\rm F}^2
=O_f(m^{-4}A).
\]
只有显式 triple contact 可能在接触阶上领先；尚未证明 \(\|B\|^2/A\) 有正下界，故没有声称它必定非零。

于是整个四次以下实际多项式读出满足
\[
V_m^{(\le4)}(t)
\le\left[2t^2+\left(\frac83u_0^4+16\alpha\right)t^4\right]A
+\frac{t^4}{24}\mathcal D_4,
\]
其中
\[
\mathcal D_4
=\|T_{\rm distinct}\|_{\rm F}^2
=24\sum_{|S|=4}c_S^2\prod_{i\in S}u_i^2
\]
正是 RS 完整通道中的第一个未付高阶支持预算。候选开路径的范数由 MP 支付，但实际 connected 四点源张量受其控制的命题仍未证明。

全部有限阶接触也有精确递推。对
\(M(z)=Ee^{z\cdot v}\)、\(N(z)=E[fe^{z\cdot v}]\)、\(R=N/M\)，
\[
\partial_i^2R+2(\partial_i\log M)\partial_iR=0.
\]
给定其他实场后的单坐标解是
\(R=a+c\tanh(u_i z_i)/(1+b\tanh(u_i z_i))\)，保留真实条件均值和条件 covariance。该恒等式解释局部重求和，不替代 RS15 的跨不同站点预算。

### 完整非线性标量响应随原信号坍缩

完整推导：[overlap-scalar-25.md](../work/overlap-scalar-25.md)，SM1–SM19。

对任意正集体输入 \(V=\sum_i d_iq_i\)，令
\(EV^2\le1\)、\(H=E[(XX'/C)V]=\sum_i d_ih_i\)。CA 已支付偶插入；本批另支付奇源层次
\[
0\le E[(XX'/C)V^{2k+1}]
\le[(2k+1)!!]^2H(EV^2)^k.
\]
两个源插入 MGF 都在固定小复圆盘为 \(O(H)\)，在固定竖条带内一致有界。沿虚轴的三圆传播给显式幂次损失；真实 Gaussian Fourier smoothing 再与实际密度下界、真实输出尾相接。

对每个固定 \(T>0\) 和
\(0<p<[128T\log2]^{-1}\)，得到两个完整 predictor 的统一模量：
\[
\boxed{\quad
\sup_{0\le t\le T}
\max\left\{\operatorname{Var}E[X^2/C\mid S_t],
E(E[XX'/C\mid S_t])^2\right\}
\le C_{T,p}[\log(8/H)]^{-p}.
\quad}
\]
在 CA 的原源对齐读数中 \(H=\sqrt A\)。因此 \(A\to0\) 时，完整非线性读数也失去这两个源观测的信息；CA 的固定绝对指数余项在“趋零模量”意义下被去掉。观察时间只要
\[
T(A)=o\!\left(\log\log(8/\sqrt A)\right)
\]
仍有同一坍缩结论。

该对数模量远大于 \(A\)，不是 \(O(At^2)\) 的升级，也不能与 \(tA\) 作减法产生正物理差。MP 的输入整体依赖保持可观测，与它对指定原源信息趋零并不矛盾。PX 的压缩物理障碍继续有效。

### 任意有符号、固定秩线性 Gaussian 记录也不能救回消失信号

完整推导：[overlap-compression-25.md](../work/overlap-compression-25.md)，FR1–FR18。

取原完整输出的任意预先确定的线性记录，并白化为
\[
S_t=BY_t,\qquad BB^{\mathsf T}=I_r.
\]
对任意输出单位方向 \(a\)，令 \(\ell=B^{\mathsf T}a\)，其正系数包络 \(d_i=u_i|\ell_i|\) 满足
\[
d^{\mathsf T}Kd\le1,\qquad
\sum_i d_ih_i\le\sqrt A.
\]
原 Ising 插入系数的正性，使有符号方向的绝对矩受到这个真实正包络控制。故 SM 的解析传播可径向用于全部 \(r\) 维 Fourier 反演；真实密度仍有
\(p_t(s)\ge e^{-rt/2}\varphi_r(s)\)。
对每个固定 \(r,T\)，任取
\(0<p<[256\sqrt r\,T\log2]^{-1}\)，便有
\[
\sup_{\substack{BB^{\mathsf T}=I_r\\0\le t\le T}}
\max\{\mathcal I_{\rm ev}^{B}(t),\mathcal I_{\rm od}^{B}(t)\}
\le C_{r,T,p}[\log(8/\sqrt A)]^{-p}.
\]
该界对原观察数、原图和矩阵 \(B\) 一致；慢增长时间结论也保留。矩阵必须在看到输出前确定，固定秩条件没有被隐去。

反向使用原源对齐的一行读数，优化后的完整奇信息 \(\mathcal J_{r_*}(t)\) 满足
\[
\frac{t}{1+t}A\le\mathcal J_{r_*}(t)
\le C_{r_*,t,p}[\log(8/\sqrt A)]^{-p}.
\]
所以在任何固定正时间，原分配信号趋零，当且仅当最优有界秩线性 Gaussian 记录中的完整奇源信息趋零。该定性判别不识别物理亏损，也不涵盖任意非线性编码或增长维度的完整坐标记录。后者正是 RS 保留的对象。

### 来源、恢复与未完成量

RS 保留 WO 已有的原 squarefree 分子/密度、ER 的单点通道比较和 AP 的噪声 Appell 机制，新增真实幅值混合下的完整符号空间 Gram 下界及精确权重平均。没有把已有 squarefree 恒等式重新计作新结果。AC 的二阶预算仍归 GA18/QG；新增的是完整接触张量和精确四点互异余项。SM 继承 CA 的偶矩层次，新增奇插入与对数模量；FR 在原分配下支付有符号包络和全有限秩输出。

为选路只读完整查看 session-5 固定提交 976572e071455ab92ea5c0dc8cb0996f9274673a 的 gaussian-mark-aggregation.md。其条件 Gaussian mark 聚合保留离散记录，未被当作 RS 的 overlap 源预算或压缩物理输入。其余并行内容不修改，发布沿最新 main 并保留全部并行提交。

原临界问题已被接到较明确的新对象：同一原源的互异站点 connected 系数及其加权支持和。RS 不再需要先假设统一最坏 posterior 范数，但该空间预算还未支付；AC 只关闭接触项，SM/FR 则证明固定秩压缩在信号坍缩分支不能提供替代。原全尺度正信号、非零物理亏损、固定纯幂归一化、全实格距场极限、全部 Schwartz 混合矩、完整 OS 与 Möbius/SCT 仍未完成。


## 第二十七批：互异支持求和的严格障碍、集体似然重求和与六点源几何

本批从 `d1e25d579a822913b0a8e4f9221e7c42dd119034` 接续；上一批已发布为 `dd15808b4f67f67dffdb8ea0bb2d49b7379f0ee0`。完整重读根指南与入口，保留原临界 cubic 题面及其全部量词。四条协作线分别推进真正四点互异响应、增长支持求和、实际集体似然和含环非零偶响应；以下均为作者层面探索推导，没有新增独立复核轮次。

### 统一互异支持半径并非已付森林机制的必要条件

完整证明：[overlap-support-26.md](../work/overlap-support-26.md)，SS1–SS21。

RS11 对每个有限观察集仍成立，但其 RS15 充分条件不能仅由原分配、弥散观测源、正信号和增长 spin 模推出。取原零场自由星图，隐藏中心 0，观察全部 N 个叶；原源保持
\[
X_N=\sum_{i=1}^N\sigma_i,\qquad
\tanh J_N=N^{-1/4},\qquad k_N=N^{-1/2}.
\]
令 \(B_N=1+(N-1)k_N\)、\(D_N=1+(N-1)k_N^2\)。实际叶 overlap 有精确表示 \(q_i=Q\eta_i\)，其中 Q 为公平隐藏符号，\(\eta_i\) 独立且均值 \(k_N\)。同一原方差和分配给出
\[
C_N=NB_N,\quad u_N^2=D_N^{-1}\to\tfrac12,\quad
h_i=B_N/N\sim N^{-1/2},\quad
A_N=B_N^2/(ND_N)\to\tfrac12,
\]
\[
\|K_N\|<2,\qquad\|G_N\|=B_N\sim\sqrt N.
\]
也可用严格不依赖 N 的 \(u_i^2=1/2\)，结论不变。

对 m 个互异叶，真实源 cumulant 的形式生成函数有精确表达
\[
\sum_m c_m\frac{z^m}{m!}
=\frac{1-k_N}{C_N}
\big[(1-k_N)k_Nz^2+2(N-1)k_Nz\tanh(k_Nz)\big]
\pmod {z^{N+1}}.
\]
这只是 exchangeable 互异标签的有限系数编码，不是重复坐标的 Gaussian Taylor 级数。对偶数 \(m\ge4\)，
\[
c_m=\beta_Nm!k_N^m[z^{m-1}]\tanh z,
\qquad \beta_N=2(N-1)(1-k_N)/C_N.
\]
每个固定偶阶 \(\mathcal J_m=O(N^{-1})\)，包括四点互异部分；但 \(\tanh\) 最近两个极点给出所有充分大偶数 N 上的严格下界
\[
\boxed{\quad
\sum_{k\ge1}r^{2k}\mathcal J_{2k}^{(N)}
\ge\frac1{16N}\left(\frac{2rN}{e^2\pi^2}\right)^N
\longrightarrow\infty\quad(r>0\text{ 固定}).
\quad}
\]
因此没有与尺寸无关的正半径。另一方面真实完整偶响应却满足
\[
\operatorname{Var}(E[F_N\mid Y_t])\le\operatorname{Var}F_N
=\frac{2(N-1)(1-k_N)[1+(2N-3)k_N]}{NB_N^2}
\sim4N^{-1/2},
\]
对全部 \(t\ge0\) 一致趋零。问题出在绝对平方累积项丢失了同一隐藏集体变量的归一化，而非实际物理响应发散。

主例有增长中心度数、随尺寸变动的有限耦合，以及隐藏中心 \(h_0\to1\)；不是固定 critical cubic 反例。SS18–SS21 另取 M 个独立原星图并保留其总正源，精确得到 \(\mathcal J_n^{N,M}=\mathcal J_n^N/M\)、\(A_{N,M}=A_N/M\) 与全原图 \(\max_vh_v\le1/M\)。相同相对求和发散可与全图弥散同时存在，但此扩展失去正 A floor。两种适用范围没有混合。

### 保留隐藏符号的完整似然给出可求解的集体重求和

完整证明：[overlap-score-26.md](../work/overlap-score-26.md)，LS1–LS20。

把上例推广为 \(k_N=\sqrt{\lambda/N}\)，\(\lambda>0\) 固定，则 \(A_N\to\lambda/(1+\lambda)\)、\(u_N^2\to1/(1+\lambda)\)。完整原源有显式 L2 逼近
\[
\operatorname{Var}F_N\to0,\qquad
E(R_N-Q)^2=2(1-k_N)/B_N\to0.
\]
后者使任意观察的原奇 predictor 与隐藏 Q predictor 的平方范数差一致趋零。Q 没有被免费揭示；其推断仍使用全部真实叶输出。

记 \(s_N=tu_N^2\)、\(b_s(y)=\tanh(\sqrt{s}y)\)，及公平单比特 Gaussian 通道的
\[
\eta(s)=E\tanh^2(s+\sqrt{s}Z).
\]
实际条件密度为 \(p_{s_N}(y)[1+Qk_Nb_{s_N}(y)]\)，所以完整有限记录的 posterior 恰为
\[
E[Q\mid Y]=\tanh L_N,
\qquad L_N=\sum_i\operatorname{arctanh}(k_Nb_{s_N}(Y_i)).
\]
非线性总分 \(T_N=k_N\sum_i b_{s_N}(Y_i)\) 与 \(L_N\) 的差对每个输出均为 \(O_\lambda(N^{-1/2})\)。条件特征函数展开给出
\[
L_N\mid Q\Rightarrow\lambda\eta(s)Q+\sqrt{\lambda\eta(s)}Z,
\qquad s=t/(1+\lambda).
\]
精确 sufficiency、该输出一致余项与原源 L2 逼近共同支付完整 predictor 的极限：
\[
\boxed{\quad
\operatorname{Var}(E[F_N\mid Y])\to0,\qquad
E(E[R_N\mid Y])^2\to\eta(\lambda\eta(s)),
\qquad
\Delta_N^{\rm G}(t)\to\eta(\lambda\eta(s))
\ge\frac{t}{1+t}\frac{\lambda}{1+\lambda}>0.
\quad}
\]
这里每个 \(t>0\) 固定，且 \(\delta_{X_N}\to1\)。不是从任意统计量的弱收敛直接推出条件期望收敛。

普通线性平均 \(N^{-1/2}\sum_iY_i\) 的两种条件密度通过 Gaussian 卷积在 L1 中收敛，故其完整奇响应恰趋于
\(\eta(\lambda s/(1+s))\)，严格小于完整记录的 \(\eta(\lambda\eta(s))\)。严格性来自 \(\eta(s)>s/(1+s)\)。这付出了非线性坐标预处理的具体信息增益；不把任意标量压缩赋予 PX 已否定的一般物理上比较。

### 临界 Curie–Weiss 模型保留非零偶响应并取得完整正时间窗口

完整证明：[retained-response-26.md](../work/retained-response-26.md)，CQ1–CQ21。

取原 pair 耦合 \(J_{ij}=1/N\)、完整正源 \(X_N=\sum_i\sigma_i\)，观察全部原 overlap 坐标。Gaussian 完方给出精确潜变量密度
\[
\pi_N(a)\propto
\exp\{N[\log\cosh(N^{-1/4}a)-a^2/(2\sqrt N)]\}
\longrightarrow\pi(a)\propto e^{-a^4/12}.
\]
有限 N 尾部最终为 Gaussian；统一多项式矩已支付，没有使用虚假的有限 N 四次指数矩。令 \(c=E_\pi a^2\)、a,b 为独立的极限幅值，则
\[
C_N\sim cN^{3/2},\quad
F_N-a^2/c\to0\ (L^2),\quad R_N-ab/c\to0\ (L^2),
\]
\[
u_N^2\to(1+c^2)^{-1},\quad
\max_i h_{i,N}\sim cN^{-1/2}\to0,\quad
A_N\to A_\infty=\frac{c^2}{1+c^2}>0,\quad
\|G_N\|\sim c\sqrt N.
\]
最优统一分配由原 K 的真实特征值给出。

条件于 a,b 后，真实完整输出相对于公平单比特参考乘积律的似然为
\[
\prod_i[1+d_N(a,b)r_{s_N}(Y_i)],
\quad d_N=\tanh(N^{-1/4}a)\tanh(N^{-1/4}b).
\]
在每个紧潜变量盒上，这个完整似然在 L1 中一致逼近
\(\exp\{abS_N-\alpha a^2b^2/2\}\)，其中 \(S_N=N^{-1/2}\sum_i r_{s_N}(Y_i)\)、\(\alpha=\eta(t/(1+c^2))\)。有界损失变分式支付总变差替换，随后用统一多项式矩去掉潜变量和目标截断，证明的是完整两源 predictor 收敛。极限实验为
\[
W_\alpha=\sqrt\alpha\,ab+Z,\quad
f=a^2/c-1,\quad r=ab/c.
\]
其完整偶响应满足显式界
\[
\boxed{\quad
I_{\rm e}(\alpha)
\le\frac{\alpha^2}{2}e^{\alpha c^2/2}
\left[3(1-3\alpha)^{-2}+c^2(1-3\alpha)^{-3/2}\right]^2,
\qquad0\le\alpha<1/3.
\quad}
\]
证明先保留真实输出分母 \(D_\alpha(w)\ge e^{-\alpha c^2/2}\)，再由极限 quartic law 支付完整 numerator 的 Gaussian 积分；没有求和 RS 互异支持层级。与 \(I_{\rm o}\ge\alpha c^2/(1+\alpha c^2)\) 合并，CQ15–CQ16 给出显式 \(t_*>0\)，使
\[
\Delta_\infty(t)\ge tA_\infty/8>0\qquad(0<t\le t_*).
\]
每个这样的固定时间都传回充分大的有限原模型；没有声称收敛误差在 \(t\downarrow0\) 一致。

这里偶响应确实非零，且
\[
I_{\rm e}(\alpha)=\tfrac12(3-c^2)^2\alpha^2+o(\alpha^2),
\quad I_{\rm o}(\alpha)=c^2\alpha+o(\alpha).
\]
实际四点互异预算也保持
\[
\mathcal J_{4,N}\longrightarrow
\frac{[18-18c^2+6c^4]^2}{24(1+c^2)^4}>0.
\]
因此新正窗口并非通过把高阶源响应消去取得。它是一族总相互作用与圈数增长的原铁磁完整图定理；仍不是固定三维临界模型的混合表示或普适性桥梁。

### 真正四点互异张量的剩余项缩到六个互异原点

完整证明：[overlap-distinct-26.md](../work/overlap-distinct-26.md)，DS1–DS18。

对 \(S=\{i,j,k,l\}\)，记 \(G_S=E\sigma_S\)、\(D_{ab}=\operatorname{Cov}(X^2,\sigma_a\sigma_b)\)、\(g_i=EX\sigma_i\)，以及单副本第四 Ursell 的源导数
\[
H_S=\operatorname{Cov}(X^2,\sigma_S)-\sum_{\{a,b\}\subset S}D_{ab}G_{S\setminus\{a,b\}}.
\]
在真实六个真空减项之后，四点互异 overlap 源 cumulant 精确分解为
\[
c_S=\frac1C\sum_{\{a,b\}\subset S}
D_{ab}G_{cd}(G_S-G_{ab}G_{cd})+\frac{G_S}{C}H_S.
\]
第一项非负，由十二条源端点 Hamilton 路径的两倍控制，分配后的完整 Frobenius 范数至多 \(24\sqrt A\)。这是对实际减法之后的一个已付部分，不是用 raw Wick 大项代替 connected 量。

源导数进一步保留原 pair 插入：
\[
H_S=2\sum_{x<y}w_xw_y\partial_{J_{xy}}U_4(S)
=\kappa_6(X,X,\sigma_S)+2\sum_{a\in S}g_a\kappa_4(X,\sigma_{S\setminus\{a\}}).
\]
本批精确处理源边的两个端点都在 S、或者恰有一个在 S 的项。令 \(\epsilon=\max_{i\in I}w_i/g_i\)，零分母的零源项按零计；GKS 的源腿运输与四点 Ursell 界把这些项的分配后范数付为 \(O(\epsilon\sqrt A)\)。在原 VG/MP 临界正源网，\(\epsilon=O_f(\chi_R^{-1})\)，所以这一部分平方预算为 \(O_f(\chi_R^{-2}A_R)\)。

未付项仅余源边两个不同端点均在 S 以外的真实 \(\partial_{J_{xy}}U_4(S)\) 插入，即六个互异原点的 source-current 几何。没有赋予高阶 Ursell 源导数未经证明的符号，也没有从四阶已付部分推断 SS 排除的一般全阶求和半径。

### 来源、路线调整与未完成量

RS11 的有限完整通道定理、AC 的 repeated-label 预算和 GA 原源物理接口全部保留。SS 否定的是把 prior admissibility、弥散观测源和增长模式直接升级为 RS15 的一般一致半径；没有否定该充分条件在某些额外几何类成立的可能性。LS 与 CQ 给出两种真实集体变量重求和，分别保留隐藏符号和连续 quartic 幅值。四点线把真正未付的原源插入进一步定位为六个互异点。

主攻顺序据此调整为：优先控制原 critical cubic 的六点源电流插入，或构造与原源相容、可证明完整 likelihood/预测子传递的集体描述。有限阶路径界继续作为输入，但不再把绝对互异 cumulant 求和当成所有已付模型都应满足的普遍机制。原 \(A_R\asymp Q_R\) 仍只有阶数，没有全实尺度正下界。固定纯幂振幅、全实格距唯一场极限、全部 Schwartz 混合矩、完整 OS 和 Möbius/SCT 继续逐项开放。

本批只写入本单元，保留同时推进的其他单元提交；没有将其仅从提交摘要看到的结果作为数学输入。因 SS 的严格障碍直接限定上一批论坛公开的充分接口，本批仅就该跨单元障碍与实际集体重求和发布一次合并说明。


## 已有结果的衔接

缓存中仍列为开放的 `u332-e-gap-weaker-one-leg-propagation`，已经由 Phase 1 unit 3.3.3 的 `work/exact-singleton-product-transport.md` Theorem 1 覆盖，包括任意奇数 occurrence list 及临界自由态传递。本次记录这个跨 unit 衔接，不把该不等式重新计作新定理，也不修改只读缓存。

## 下一项真正需要的估计

第二十七批后的主攻顺序（方向 1）：

* **先支付原六点互异源插入。** DS 已在真实四点 overlap cumulant 中付出路径项及全部源接触项；原临界网中后者只有 \(O_f(\chi_R^{-2}A_R)\) 平方预算。剩余对象是 \(R_S^{(0)}=(2G_S/C)\sum_{\{x,y\}\subset V\setminus S}w_xw_y\partial_{J_{xy}}U_4(S)\) 的原源相对 Frobenius 界，六个原点均互异。必须保留导数内的低阶减项；单独放大 raw 六点 moment 不会付出这一 cancellation。
* **完整响应同时探索保留集体变量的真实似然。** SS 证明一般 RS15 绝对互异支持和可以在已付森林类发散，甚至正 A、统一正观察强度和观测源弥散同时成立。LS 的隐藏符号与 CQ 的 quartic 幅值表明，先保留集体变量再支付实际 denominator 可避免这种失败。下一项是原 critical cubic 上有原源 L2 控制、完整 likelihood/预测子传递和可付源矩的集体描述；不能只证明某个统计量的弱极限。
* **RS 继续作为有条件工具，不能把有限阶成功当成统一半径。** RS11 对有限完整记录仍有效，RS15–RS16 的充分定理也保持不变；若主张原网的正半径，须额外支付其真实空间及组合结构。SS 中每个固定阶预算都趋零却全和发散，故 DS 的四阶推进或任意固定有限阶验证均不能补上全阶步骤。
* **原全尺度信号单独推进。** VG/MP 的同一紧支源、固定正分配和最优稀疏网仍满足 \(A_R\asymp Q_R\)，全部充分大实 R 的正 floor 尚未证明。完整输出有集体依赖；不能用有限边缘近独立替换实际 law。FR 的固定秩线性记录坍缩定理与 PX 的物理压缩成本继续有效。
* **保留模型范围和原题量词。** CQ 的完整图正窗口不是三维普适性定理，LS/SS 的星图也不是固定 cubic 反例；OP/BO/QP 等已付结构仍各有假设。原非零物理亏损、固定纯幂振幅、全实格距收敛、全部 Schwartz 混合矩、完整 OS 与 Möbius/SCT 继续分别支付。


第十三批的跨路线接续记录（保留，非本方向首要任务）：

* **承载增长距离响应的集体变量与跨尺度稳定。** 现在已有显式对数间距、热邻域、\(c m^3\le\chi_m\le C e^{Cm}\) 和 \(m^{3/2}\) 的强制隐藏尺度。raw point 的固定粗范围影响趋零，增长小核心的实际 law 趋于独立，但完整临界影响不可丢弃。下一项需要保留增长距离响应的变量、可追踪的跨尺度范数或横向收缩；把局部 product 近似迭代成原场极限已被 sharp sampling 成本排除。隐藏质量的多项式上界仍未知，若能取得，将扩大显式局部稀疏窗口。
* **含真实集体模的 overlap 偶响应。** WO 已在原 cubic weak-core 类中支付全强度、原信号 \(A\) 依赖的 even-response，且保留实际 posterior 分母。但该类的 \(A=O(R^{-1})\)，不足以给宏观缺陷。对完整 Poisson 源，正信号至少要求 \(\|G_I\|_{\rm op}\gtrsim R\)。下一项应对这样的增长协方差模控制归一化 posterior，或找到不消耗 weak-core 信号的实际集体下界。
* **同一局部点场的宏观非零预算与紧性。** PM/QL/RF 的整实轴传递已可在显式尺度实施；LC 另把低于 \(3/2\) 维数的任意固定局部复合族接到同一个点记录，并区分了消失 residual 与固定间距的白噪声 sector。下一项应控制保留下来的实际临界集体律，取得宏观非高斯正 floor 或原纯幂场紧性。再次精化已经消失的局部噪声不能完成这些目标。spin 的全部 Schwartz 混合矩在紧序列上的转移已支付；一般复合场仍须另外取得原矩界及极限。
* **同一实际 exterior law 的集体响应。** intrinsic 项现已支付为 \(O(P(h)/L)\)，even boundary action 与 odd source 均可在 \(O(\log(1/h))\) 范围截断，以 \(O(h^2/L)\) 误差表示整个 cutting pressure。下一步需控制 EA23 的同底层 law 压力差或其实际 collective covariance。局部 force 可和与零场 \(A\log\ell\) Fisher budget 均未支付该量，matching cross-side interaction 在固定深度还具有正下界。
* **临界半边界的 even 反馈。** HB20–21 的 \(q_h\)、\(b_H(h)\) 混合条件仍开放。新边界作用保留了这项实际 interaction，没有把条件 film 的高温性赋给完整半空间。公共 odd 模式估计依然不等同于 even 磁化模控制。
* **实际四点 shape 与 nonradial source。** SH 现控制 simplex faces、全部实尺度 dispersion 上尾及 record-scale 下尾，但没有控制 shape 与 radius 的共同 law。TR33 的实际累计张量纯幂增长仍开放；单靠任意多个 common-center radial amplitudes 即使全已收敛，也不能在列明 positivity class 内强迫 homogeneous tensor tangent。下一项需原 nonradial mixed-source/角模响应，或额外实际 DLR/current 恒等式。
* **全序列、固定幅度与共形量词。** 宏观非零缺陷、原固定纯幂源的全实格距收敛、全部高阶混合矩极限、完整 OS 与 Möbius/SCT 仍是分立义务。相对压力和实际 Fisher 缺陷可以在两端同时 Gaussian 化时保持；完整场的误差趋零也不提供未归一化的非零幅度。SF 的共同极限问题没有选出临界指数或固定归一化常数。

第五批路线记录：


* **原条件余项正下界。** 对完整 normalized Gaussian/Poisson 源，证明 \(r_X(1)\) 的尺度一致正 floor；固定强度、单 pin 概率、relative inverse 及显式单点项误差已经支付，剩下的是实际 covariance contrast 的集体量。
* **临界 production 比较。** 控制 Poisson 原尺度的 nonlinear production 与 variance production 的相对大小，或方差时钟中 \(j_p\) 的未来平均。正性、上界和解析性尚未支付它们的尺度尾部。
* **高阶唯一性与振幅。** 在同一已支付方差尺度上证明足够正源的 \(F_{p_j}\) 全实格距收敛。标准化 root 谱不包含振幅，固定纯幂常数仍需未归一化观测的正极限。
* **更一般的 retained response。** 将星形的 reciprocal-density/共享坐标预算扩展到多个分叉层级，或直接处理原 grid 的 nonlinear predictor；仍需宏观原信号 \(A\) floor。

第四批路线记录（其中树源类别已按第五、六批扩大）：


* 在正场逆协方差的实际条件余项中寻找具有空间尺度信息的集体下界。当前 rooted 信号在假定的正常纯幂 regime 下仍可为 \(O(a^{2\Delta})\)，不能支付宏观非高斯性。
* 把已闭合的树单边 response 扩展到共享路径或原 grid 的非线性 predictor，保留相同输出 law、交叉项与原 \(A\)。仍需 \(A\) 的正 floor。
* 直接控制原临界、宏观 Poisson defect measure 的角向量。有限模型反例排除了普遍 RP 继承和一般铁磁几何的固定选择符号；需要真正使用临界空间结构。
* 用分数阶 Mellin smoothing 的真实 production 追踪源变化，同时付出原方差变化。现有正积分给连续家族的预算，未自动产生尺度收敛。

前批中仍有效的具体缺口如下：


* Retained response：在原临界 grid regime，discarded even-source contribution 已有全观察强度的小预算。WO 现直接关闭原 cubic weak-core Gaussian-overlap 的源依赖 even response，但一般强集体观察仍需 (RB31) 所要求的 \(A\) 依赖，并仍需正 \(A\) floor。RF/LC 的磁场或热 pair 实验 Fisher 结论不替代一般 overlap posterior 二阶 Hessian 预算。再次估计已小的 conditional variance 不能支付其 surviving collective response。
* Signed Hessian：正实场已有完整 signed 矩阵单调性，实际 tetrahedral quartet 的 quartet-supported 方向已有全阶结果。四个基源站点而 signed 方向遍及一般 exterior 时的 parity 项仍未控制；一般宏观源的全阶 alternating Hessian 仍开放。
* 归一化：优先估计真实 \(\Pi_{a,t}\) 中 \(\eta_a-\Delta/(s\vartheta_a)\) 的一侧符号或尺度尾积分，或者四阶 \(\eta_0-\Delta/(3s)\)。它们已通过精确原尺度方程与幅度连接，当前正性只给区间。仍未选出指数、固定振幅或唯一尺度 law。
* 共形：在真实 integrated-deficit measure 中控制 \(\nu_t(Q)\)，并在有限 mesh 保留其第一矩所代表的尺度漂移。局部第二梯度检验即使关闭，完整高阶 spherical Ward 层次仍需证明。现有矩阵界没有把角向矩强制成圆球矩。

## 失败尝试与接续方式

前批曾探索了一般 \(G^{-1}\) 非对角符号及一腿 amputated 四点 cone。有限图计算没有找到反例，也没有产生新符号证明；不据此改善任何宏观结论。原有至多五个总自旋、平行路径和受限局部 DLR 结论保持各自范围。高阶接触残余路线的既有全 \(L^p\) 界也未在本批升级为所需的真实 tilted-pressure 控制。

第三批还停止了两个容易丢项的尝试：把 real-field Loewner 单调性反复微分以直接推出全部 alternating Hessian，和把嵌套消元各层的数值平方预算当作实际 response 的正交平方和。前者没有付高阶符号，后者会丢掉真实交叉相关；稿件保留了分别有效的有限强度积分与最终条件方差预算。

第四批对 squared-strength covariance complete monotonicity 的有限探索没有产生证明或有效反例；近零方向的数值符号没有被当作证据。该问题及 exterior-four-site 高阶方向仍开放。有关缺陷 RP 与选择符号的失败已由上述实际模型解析证书落实，后续无需重复搜寻同类普遍机制。

第四批只读接入了 session-2 的 pressure-entropy criterion：有界 plus-block/infinite-free 标量熵及额外纯幂 pressure 若被支付，可以防止其归一化 tangent 坍缩；这两个假设未由本单元结果证明，未借用其条件结论作为原题输入。

第五批没有追加数值搜索或独立复核。variance-normalized smoothing 的普遍单调性已由精确五自旋证书排除；原 Poisson amplitude-compensated production 的正性则已支付，两者的归一化不同。后续应控制实际临界 residual production，不能混用这两个符号结论。

第六批没有追加独立审查或数值搜索。两项失败已保留解析证书：pinned remainder 的第四根不满足所需正 cone Minkowski；一般深度的辅助 odd root-weighted 预算不能由原 \(M,A\) 中的线性相关直接支付。finite-mesh strict positivity、single-mark spreading 和正 Lévy production 均没有被升级为未证明的宏观 floor。

第七批进一步明确三项边界：一般 Mellin 源误差不能期待无条件的二次小量，单自旋缩放已达到一次阶；删除 separator 源的现有误差不足以覆盖完整候选区间；exact moment fibers 即使全 plus 边界也会出现正三阶和正四阶累积量。完整微观 posterior 的面积阶不可压缩结论不排除指定连续观测的有效描述。新增 TV 等价、共同中心核和 record 分离均未被升级为非零幅度或全尺度共形性。

第八批没有把新相对误差当作非零 floor。反射 trace 只用于实际对称切割路径；两种不同外场下的上界不能相减产生 collective bound。磁压误差的求导由额外 Lee–Yang 四阶导数界支付。连续通道的二次残差取消发生在积分掉 fine spins 后，不能套回保留全部微观配置的 KL。finite-strength joint law、零强度四标记 law 和 transported inverse response 继续保持各自对象与尺度限制。

第九批进一步隔离了四项不能越过的边界。原压力生产的 field marginal 与裸 \(m_e^2\) 时钟的边缘并不相同；有限尺度截断也未支付压力尺度 tightness。半边界谱条件没有在原临界盒上被证明。全强度 pin capture 仍允许响应向无穷标准化强度逃逸，有限铁磁图也不支持普遍的 strength-angle 单调性。最后，非碰撞 retained 张量的精确等式不覆盖同一终端 interior 的重复插入；完整预测器只在单独支付的较小窗口使用全轴结论。这些边界都保留在新稿和本状态中，未以普遍机制假设填补。

第十批进一步保留四项对象区别。固定 exterior record 后的局部薄片高温性不控制重新平均后的完整半边界 covariance；局部 source 替换也不消除 exterior law 的临界相互作用。正 plane source 的 offset 抵消与条件预测器的 tower 是不同机制，不能交换其 Lee–Yang 或条件中心化性质。新的完整第四 \(3/8\) 窗口不自动成为全强度窗口。最后，四点 posterior 的精确 Markov coupling 不是 spins 的 RG，目标角饱和仅给慢变；抽象正 Stieltjes 振荡例子也不是原 Ising 张量的反例。尚未支付的固定振幅与完整场极限继续明确开放。

第十一批进一步区分了几类可替代与不可替代的预算。原 fourth-root Lee–Yang 分母配合全实轴误差才支付完整强度，不能只从第四 cumulant 一项进行外推。Sparse source 的 reverse-KL 通过精确投影恒等式确实能控制真正 predictor 的整个压力，但没有顺带给出 forward entropy 或每个 record 的小条件方差；当时点记录的 backward kernel 局部性仍未支付。原 exterior action 的指数局部性不能去掉其非零 cross-side interaction，也不能替代 actual bulk-mediated response。最后，SH 的 finite-scale \(Y=0\) 原子仍须正则化；radial-blind tensor 仅是限定性质类的反例，不是原 Ising 模型的严格否定。

第十二批用不同的实际几何输入关闭了上述点核局部性缺口，但保留三项边界。第一，隐藏图质量与实际保留律的临界性同时存在；PM33 明确证明保留点 susceptibility 仍发散，局部有效作用不能被改写成弱相互作用或整体混合。第二，物理 record score 随源强度改变，RF 的 Fisher 证明使用它的真实条件 cumulant，不能从局部 predictor 的压力比较求导得出。第三，SF 的整个场逼近和紧序列上的混合矩转移不产生紧性、固定振幅或共形恒等式。半空间 Dirichlet 支配、Gaussian overlap 的 RB31、矩阵 posterior 的各向异性衰减以及存在依赖缺口的 CJN 全阶捷径均未被用作已证前提。当时固定间距质量常数只有定性有限性；终端消元的闭合仍需另付强 core 的尺度稳定。

第十三批没有把定量上界改称尺度稳定。HP 的孔邻点零场 susceptibility 下界不适用于每个强边界记录；其二阶矩半径也没有被等同于最优指数质量长度。WP 的 product 近似只针对实际无条件有限窗口，其高斯采样噪声在目标振幅下发散；sharp sampling 下界不排除真正非线性的局部条件预测器。WO 的全强度估计保留实际 posterior，却只在没有宏观集体信号的 weak-core 类内闭合。LC 的全参数 entropy 来自基点集中，不能因此推出一般 nonlinear tilt 的 Fisher ceiling；真实热 Fisher 只在已支付的铁磁耦合区间内使用。白噪声先例、association 原论证及并行定性质量重合均明确归属，没有把这些已有机制重新计作原始发现。

第十四批进一步排除了三类无证据升级。首先，信号有无是一个确切的原模型二点几何问题；允许任意远处有限观察也不能在整体衰减分支救回正信号，但无界正信号序列仍不等于全部尺度。其次，双向通道序保留实际 FKG 物理差，却不保证小预算持续性；两点系数与初始导数均不得直接外推。最后，附加真空电流的交叠、Rosenblatt 编码的影响量以及协方差层面的解析核各有明确作用域，均没有被识别为尚未证明的原物理下界。OI 的后验边界层是必要现象，不是被排除的现象。

第十五批进一步给出了可复用的精确边界：原稠密揭示的全局无圈概率指数小，但加权标记代价仍可小；因此必须支付源依赖反馈而非仅计数所有圈。稀疏掩码的信号提取没有关闭其偶响应，且仍需原信号先存活。抽象 FKG 反例明确违反原源 Schur/Lebowitz 约束，不能登记为原模型否定；原两自旋差分反例则只排除扩展通道的非负单调流，不影响原对角通道。树上的逆正性、低秩障碍与确定性掩码条件提取分别保持原范围。

第十六批进一步把三类损失落实到原源对象。过早暴露 FK 几何会在实际两点源中失去相关幂次；绝对单个 \(G\) 的 walk 展开与固定正信号的预算窗口不兼容；源标签信息并不以常数一受物理亏损控制。分离观察的近无偏 cavity 只支付通道转换和积分误差，未排除窄时间边界层。单环正势与单顶点粘合虽已闭合，两端点粘合仍含明确未定号的秩一修正，不能把有限 cactus 定理外推到全部原 lattice。

第十七批明确分开三个新结论的完成边界。森林的原源响应比较真正关闭了该模型类的抵消问题，但其单路径 Gram 表示不能移植到有多点附着的 cubic 图。原 source-current 的 \(K\) 传播成本与源圈预算已经支付，然而共享输出会重新加权两个独立 partition；未归一化桥或圈事件不是物理差。实际删除耦合控制原源律，却改变 overlap 输出，因而不是同输出后验的比较。端点源势定理也没有补上任意内部源的减法符号。这些边界都保留为下一步的明确数学对象。

第十八批关闭了两类真正的归一化问题，但未将结构假设隐去。NR 的分母和正源系数依赖一分支一观察的原割点分解，多个观察在同一分支时不能直接沿用。EI 的正 current 分子只支付配分函数变化，尚不使局部条件范数的全局最大值变小。CY 的任意多环块结论使用额外 rooted 证书；其公共根稳定性及全顶点第四范数不等于跨不同割点的第三矩证书传递。原模型仍有多点附着与广泛交叠的环，本批没有把有界反馈总额或变化星形族改称原立方格的证明。

第十九批进一步把结构和输出限制写入已完成的定理。NB 的真实局部 odd Gram 有负交叉项，只能在已证明收缩的正交系数空间使用逐系数估计；实际 pair 边缘不能被丢掉。BT 的任意深度比较保留所有内部记录，却要求两端点 transmission 内部无源；BD 支付的是在不同根处独立附着的局部源，不能忽略一般两端点内源残差或三点以上附着。LI 的精确删除 profile 保留正 pin susceptibility 的相减，较粗的倍耦合包络可能极大；确定性 FKG 振幅法也必须覆盖稀有的全同号记录。保留的 current 增益和响应 tilted law 属于不同测度，原尺度比较仍需证明。

第二十批进一步区分了三个有效机制的适用边界。MB 保留完整高阶特征，但常数只对固定观察块大小统一，真实割点独立性不能由观察稀疏性代替。ST 的强边路径比较只在正源锥内使用；隐藏 overlap 的逐项比较和保留根的标量单调性没有宣称 signed Loewner 序或一般图 rooted 物理上界。一般两端内源的 total-cumulant 差仍含未定号的局部缺陷和第三形式差，三角形扩充避开这些差而未证明它们普遍为正。AR 的谐和平衡只是精确同历史 \(AB\) 的下证书，可能丢失位于不同路径或不同翻转处的交叉支付；零支付历史的 odd 方差不能省略。所有临界均匀预算继续明确待付。

第二十一批把几条已关闭与仍开放的边界分开。有限核心证明使用真实核心密度的显式代价，未由原谱预算推出任意增长核心的统一常数；任意森林的小根消息也不等于带源偶响应。正线性条件投影的物理缺陷比较是冻结 PSD/凸性的应用，其成立不自动排除早期有限 Gaussian 偶项反例。新的 backbone 收缩需要独立边变量；完整内部 overlap 与三端以上的高阶条件源没有被删除。谐和项在增长树族中的失败是顺序无关的，精确补偿项保留跨路径、跨翻转收益；该失败不是物理比较或原临界模型的反例。实际相域缺陷与原独立 current 保持不同测度，未把新退火恒等式当成已经支付的 uniform 上界。

第二十二批保留了四项决定性的范围限制。森林正时间定理允许增长集体模，却要求原条件 Pearson 控制、完整顶点分配及 \(L<2\)；任意子集的反向信号界已被原星形族排除。长路径的混合源插入范数虽增长，但其单自旋源的偶项为零，不能把该范数失败当成偶响应反例。UM 的实际随机域恒等式关闭了全图辅助矩预算，仍未控制一般图的 \(N/F\)；其正源凸性、逐项系数正性和 signed 标记矩阵序不是同一命题。LD 的核心预算不能删掉，BC 的活动块数或集中条件也不能隐去；源占据任意多长环块的统一结论和固定 cubic 目标均未被这些结构结果代替。

第二十三批将新突破与边界一起固定。QP 二次界要求真实后验谱预算，不能只检查先验分配；它也未自动传给独立揭示。森林的 Gaussian 弱耦合限制已经移除，但一般环图的常数一条件谱外推被原四边形排除。三角块延拓与独立隐藏层给出同一原实验的正时间差，多层隐藏分叉则可在固定度数下使源叶信号消失。DP 的有限总额常数和 BI 的源几何下界均不能在 critical cubic 中隐去。原紧支源的单点界已有 SG 独立证明，未解决的是集体容量的全部尺度正下界，不应把较早方向文档中的单点待办重新记为开放。

第二十四批进一步区分先验、最坏输出和实际响应。固定方块网络的后验谱可任意大，但没有证明其坏输出携带足够概率或源权重来破坏平均二次界。原临界稀疏网的固定分配和最优观察数也未支付其完整后验。QG 的任意图二次读出只是完整预测器的一个正交部分；GA18 的源初始曲率不计作新结果。BO 的原内部源相对响应不需要回归 floor，正信号则仍需保留方差比例；DO 的完整响应允许广延环，却明确不包含原增长集体模。多层隐藏区域已可按真实外部源分支支付，单独有界局部度数仍不够。所有这些范围均保留在新稿内。

第二十五批把三个看似可完成的捷径落实为精确障碍。正集体压缩保留奇线性信用，却可删除更多偶几何信息而把奇偶差抬高到物理亏损之上；CA 因此只支付自己的实际标量响应。固定维边缘独立不推出原临界增长网的完整记录独立；MP 的全记录 TV 间隙也不等于非高斯 Binder floor。AP 的有限阶实际多项式预算有效，但重复坐标 cumulant 的阶乘增长使其粗无穷上界对每个正时间发散，不能由多项式稠密性挽救。OP 真正保留全部原记录与原源，同时仍要求一端连接和源加权相关性 floor；任意大的附着块通过降低个别强度而被观察。新路径的成功范围和未支付接口分别留在五份新稿中。

第二十六批将完整通道重求和与空间预算明确分开。RS 的互异支持和对每个有限观察集精确终止，但没有由此取得统一半径或允许无证交换无限观察极限；AP 原 repeated-slot 级数仍然发散。AC 的 triple contact 不能因网距增长而丢弃，已支付的接触范数也不控制四个互异站点的 connected 源项。SM/FR 给完整源信息的对数趋零模量，不能被改写为线性于 A 的偶响应界；它们的有限秩和预定线性记录条件均未解除。幅值虽与原潜变量独立，却在 RS 中被保留后平均，不能把该定理误读为只看符号的物理比较。原临界统一预算和全量词目标仍逐项开放。

第二十七批进一步给出一般互异支持求和的严格失效范围。SS 的固定阶小量不能交换为一致全阶和；其星图与稀释森林的不同源弥散范围分别保留。LS/CQ 的完整 predictor 极限依赖精确条件似然、输出归一化和原源矩控制，不能从一个标量统计量的弱收敛或任意低秩压缩中自动得到。DS 对实际四阶剩余项的定位仍是六个互异原点的源导数；已付 source contact 不赋予外部源导数符号。以上三类进展均未支付原 critical cubic 的完整非高斯及共形极限。

接续时先完整重读 ENTRY.md，再读本状态第二十七批及 overlap-support-26.md（SS）、overlap-score-26.md（LS）、retained-response-26.md（CQ）、overlap-distinct-26.md（DS）。优先推进原六点互异源插入与保留实际集体变量的完整响应；RS15 作为需额外几何证明的充分工具保留。按需返回 RS/AC/SM/FR、MP/VG/SG、AP/QG、CA/PX、WO/ER、OP/BD/UM/FC/QP 及冻结 Phase 1 原稿。不要以固定阶成功、有限边缘独立近似、未经支付的最坏 posterior 常数或模型变更替代剩余估计。保留原源、原方差、全部原题量词和其他 unit 的并行自然批次。


