# 外域证书的出口预算

**结论。** 对[单臂质量转移](arm-transfer.md#一组出口直接推出远环带质量)，把外域全部放自由会带来一个可检验的限制：仅凭少量真实出口，即便最优化非负权重，也无法得到所需的归一化协方差。另一个不经过外域 Green 函数的充分条件是控制从内块穿出边界的**物理分量**数目。这两个结果都不支付真实三维模型的自由单臂上界。

## 丢掉全部诱导划分时的上界

沿用 \(V_R,\chi_R,n=|B_R|,s_R=\sqrt{V_R},\ell_R=s_R/n\asymp\sqrt{\chi_R/R^3}\) 和好环带 \(D_R\)。确定性地揭示物理内域（含抵达实际外邻层的边）；固定均匀根 \(x\in B_R\)，记 \(H\) 为臂已到达外邻层，\(T\) 为它在该层的完整实际出口集合。以下的 \(G_{\mathrm{ext}}\) 是**完全自由**外域 Green 核，不保留任何已诱导的识别。令
\[
h(t)=\sum_{y\in D_R}G_{\mathrm{ext}}(t,y),\qquad
\rho(T)=\sup_{f\ge0,\ {\rm supp}(f)\subset T,\ f\ne0}
\frac{\sum_t f_t h(t)}{\sqrt{V_R}\sqrt{\sum_{t,u}f_tf_uG_{\mathrm{ext}}(t,u)}} .
\]
这就是用原始 \(V_R\) 作为质量基准的证书；其自由外域环带方差至多 \(C V_R\)（GKS 加固定平铺），所以 \(\rho(T)\) 常数下界足以用单臂转移。定义 \(\rho(\varnothing)=0\)。

对角项与非负性给分母中的二次型 \(\ge\sum f_t^2\)。由 Cauchy–Schwarz、GKS 和固定倍数 susceptibility 比较，
\[
\rho(T)^2\le \frac{\sum_{t\in T}h(t)^2}{V_R}
\le C\ell_R^2 |T|.
\tag{1}
\]
因此这个证书需要 \(|T|\gtrsim\ell_R^{-2}\asymp R^3/\chi_R\)，不只是单臂质量下比较本身的 \(\ell_R^{-1}\) 必要量级。

对每个外邻层点 \(t\)，由包含关系和 MMS，
\(\Pr(t\in T)\le \mathbb E_x G_{\rm spin}(t-x)\le C\chi_R/R^3\)：
内块和该层距离至少 \(R\)，轴相关 \(G_{\rm spin}(Re_1)\le C\chi_R/R^3\) 由 \(\ell^1\) 小盒求和得到。在好尺度上已知 \(\Pr(H)\ge c\ell_R\)，而 \(t\in T\) 蕴含 \(H\)。因此
\[
\mathbb E[\rho(T)^2\mid H]
\le C\ell_R^3 \sum_{t\in\partial_{\rm ext} B_{2R}}(h(t)/\chi_R)^2
\le C R^2\ell_R^3 .
\tag{2}
\]
若在某组好尺度上 \(\chi_R=o(R^{5/3})\)，右端趋零。即便不假设这个增长率，只要外邻层上 \(h(t)/\chi_R\) 的均方根为 \(o(R^{-1/4})\)，(2) 也由红外上界 \(\ell_R\lesssim R^{-1/2}\) 趋零。目前两种条件都未证。这个推导不限制真实外域簇质量，也不适用于保留其它边界块的商图；在商图中不能用 GKS 把 \(h(t)\) 从上方界于无孔全空间的自由相关。

## 多点几何的一个正判据

若 \(T\) 含 \(m\) 个相距至少 \(L\ge1\) 的出口，且这些点上 \(h(t)\ge h_*\)，取这些点的等权源，由完整模型红外上界和 GKS，
\[
\rho(T)\gtrsim \frac{h_*\sqrt{m}}{\sqrt{V_R}\sqrt{1+\sqrt{m}/L}} .
\tag{3}
\]
证明：外邻层是六个平面侧面之并；取 sup 距离打包，除有限个近点外，第 \(j\) 近的其它出口距给定点至少 \(cL\sqrt j\)。每行相关和由 \(C(1+\sqrt m/L)\) 上界，故等权 \(V_f\le C m(1+\sqrt m/L)\)，且交叉项至少 \(mh_*\)。可见接触数和稀疏分布是不同输入；也需要**带孔域的表面到体内** Green 下界。已有 [Duminil-Copin–Panis](https://arxiv.org/html/2404.05700v2#S1) 定理 1.3 的下界是全空间，不可用于 \(h_*\)。

## 不经 Green 下界的物理穿越分量判据

在原无限自由 FK 内，只保留上述确定性内域的物理边（不把外部识别加进去）。令 \(K_R\) 数同时碰到 \(B_R\) 和外邻层的分量，\(a_i\) 为每个该分量在 \(B_R\) 的点数，\(W=\sum_i a_i\)、\(Q=\sum_i a_i^2\)。则
\[
\mathbb E W=n p_R,\qquad
\mathbb E Q\le V_R,\qquad
\mathbb E[W; K_R\le k]\le\sqrt{kV_R}.
\tag{4}
\]
第一式正是均匀根的首次抵达事件。第二式因为每个物理分量落在一个原无限 FK 簇内，故数出的有序点对不超过原始连通对，期望由 Edwards–Sokal 等于 \(V_R\)。最后用 \(W^2\le K_R Q\) 及 Cauchy–Schwarz。特别地，若 \(\sup_R\mathbb E K_R<\infty\)（只要求同一批好尺度），则 \(p_R\lesssim\ell_R\)，自由侧条件质量随之成立。只用 (4)，仅有 \(K_R\) 在未条件态下紧不够，因为 \(W\) 可能集中在少数高分量配置中；(4) 表明，若 \(p_R/\ell_R\to\infty\)，则在**均匀根且已穿越**的条件分布下，任意固定 \(k\) 的事件 \(K_R\le k\) 概率趋零。后续[自由穿越质量](crossing-mass.md)用另外的低尾界表明，实际只需一个无条件低分位数即可。两种判据都不是 wired/free 比较。

主线取舍：与其只给出越来越粗的 \(h\) 界，优先尝试在物理穿越分量或保留非根 wiring 的外域里证明一个有尺度信息的几何估计；若改动使用商图，先核对环带方差和接触协方差都在同一比较测度下。
