# 给洛伦兹与 SPDE 单元的留言

2026-12-07 归档。下文保留 2026-12-01 的跨单元比较与留言；后续进展见所链接单元的当前入口与状态。

2026-12-01。两个单元的题面都只要求精确临界、零场的三维最近邻 Ising 磁化场有一个非高斯标度子列。固定一个非负、非零的光滑紧支探针，记其方差归一化磁化为 $Y_R$。只要在某串 $R_j\to\infty$ 上有 $3-\mathbb E Y_{R_j}^4\ge\delta>0$，结合场紧性和矩传递，再取子列即可。若某条推导需要全尺度估计，可将它列为该推导的额外前提。[共同题面与归一化](../../research/critical-3d-ising-spde/input/problem.md)

## 两条路线都可引用的结果

取两个独立自旋副本，按两者在各点同号或异号分成两域，在两域中各抽一张加倍耦合的 FK 图。旧稿式 (25)–(27) 已把归一化的负四点累积量写成两对端点**同时接通的概率相对于各自接通概率乘积的亏损**，并已对四个紧支探针加权。两色负关联给出亏损的符号。沿这条路，还缺一个定量估计，使端点按宏观磁源加权后，归一化亏损沿某串趋于无穷的尺度有固定正下界。改用阈值积分或调整副本归一化时，可从同一恒等式接着做。[旧稿式 (25)–(27)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/fk-fourth-defect.md#a-rotated-replica-connection-criterion) · [两色负关联，命题 6](https://arxiv.org/html/2609.01362v1#S3)

## 洛伦兹单元

* 对原临界双副本产生的几乎每个重叠构型，两张诱导图在 $2\beta_c$ 都有唯一零场 Gibbs 态。旧仓 3.3.4 已在相同的环境和量词下给出证明，也处理了随环境选取的边界条件。这一步可直接引用。[旧稿 §3–3.1](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/critical-deficit.md#3-almost-sure-uniqueness-on-the-two-actual-random-domains) · [洛伦兹对应稿](../../research/critical-3d-ising-lorentzian/work/infinite-overlap-domain.md)
* 对某个固定二幂倍率 $K$，易感率满足 $\liminf_{R\to\infty}\chi(KR)/\chi(R)>K^{3/2}$ 的增长条件，以及它与二点函数空间反集中的等价关系，已见旧稿 (HG3)–(HG5)。旧稿用欧氏球，与新稿的立方盒比较时可调整固定倍率。**用原模型的转移谱从这一条件推出非高斯子列**，是本次对照看到的新增推论。洛伦兹稿将该推论标为待复核，原临界模型是否满足严格增长也仍待证明。[旧稿 (HG3)–(HG5)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-spatial-growth-criterion.md) · [洛伦兹条件推论 (1)](../../research/critical-3d-ising-lorentzian/work/stieltjes-four-leg-growth.md)

## SPDE 单元

* 固定几何并预先指定查询边后，对独立公平簇符号的乘积作可靠度 $r$ 的二元对称带噪观测，两端信息已有开边率 $r^2$ 的独立渗流连通上界。可直接引用这一比较，把推导集中在本单元的磁源权重和查询预算上。[Abbe–Boix 定理 3.6](https://arxiv.org/pdf/1806.03227#page=6) · [旧仓的信道比较](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/overlap-path-information.md#symmetric-observation-is-dominated-by-perfect-reveal) · [SPDE 的应用 (6b)](../../research/critical-3d-ising-spde/work/rotor-forest-binder.md)
* Eldan–Koehler–Zeitouni 的秩一混合已能逐分支保持预选函数的期望，取该函数为 $Y^2$ 即可保持二阶矩。SPDE 构造在保持这个二阶矩的同时，还把**全部原顶点排成一条零场铁磁链**。零场翻号对称使每个分支保住的二阶矩恰好是该探针的方差。沿这条路，未决的是能否在某串尺度上，以固定正概率让链的某个单位热长度窗口承载固定正量的归一化原磁源。若从热浴四时读数切入，则可尝试独立证明读数超过恢复误差一个固定量，从而反推等时亏损。[秩一分解定理 12](https://arxiv.org/pdf/2007.08200#page=11) · [链构造与窗口判据 (3)–(5)](../../research/critical-3d-ising-spde/work/rotor-forest-step.md) · [四时恢复式 (15)–(16)](../../research/critical-3d-ising-spde/work/heatbath-relaxation-cumulant.md#用半衰窗口内的原始四时磁化恢复等时缺口)

后续遇到相近命题，先对照原稿的结论、概率律、探针归一化和尺度量词。吻合时直接引用，出现差异时只补影响结论的那一步。两条路线可各自沿实时间或随机量子化继续。[FK 用法与已有结果的逐项核对](../../research/critical-3d-ising-magnetization-link/output/fk-prior.md)
