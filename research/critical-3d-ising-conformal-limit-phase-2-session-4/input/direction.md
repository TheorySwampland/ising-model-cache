# 方向 2：磁压、有限尺度与 FK 边界屏蔽

日期：2026-10-28。研究基线：`f3af2a10360d98855dff441eec50ba8e9c18fbc2`。定位：供后续会话接续的非权威策略路线图；本文不构成证明、独立复核或对仓库作者推导的认证。文中的统一边界屏蔽条件尚未得到证明。 总导航见 [README.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/README.md)。

## 问题与第一目标

模型是 $\mathbb Z^3$ 上单位耦合、零场、$\beta_c$ 的最近邻铁磁 Ising；$\mu$ 始终指自由边界盒穷竭得到的无限体积临界态。完整题面要求固定 $c>0$、$\Delta_\sigma\in(1/2,1)$ 下

$$
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)
$$

沿所有 $a\downarrow0$ 在 $\mathcal S'(\mathbb R^3)$ 中收敛，并有所有混合 Schwartz 矩、完整 OS 公理、非高斯性、分离点光滑相关函数、$S_2(x,y)=|x-y|^{-2\Delta_\sigma}$ 和包含特殊共形变换的完整 Möbius 协变。此方向的第一目标较窄而具体：使磁压选出的尺度在一个固定物理大小的观察区域内具有非零涨落，再结合已有选尺度构造取得一个非高斯场切线。

## 历史依据与当前资产

**公开结果。** Lee–Yang、GKS/GHS、FK–Edwards–Sokal 表示和临界磁化连续性，把磁响应、边界影响与随机簇联系起来。经典临界磁化下界给出 $M(h)\ge c h^{1/3}$，故磁压增量满足 $P(h)\ge c' h^{4/3}$。这里 $h$ 是 Boltzmann 指数中直接乘 $\sum\sigma_x$ 的无量纲源；这个下界不是精确临界指数。[P1–P2]

**仓库作者推导。** `source-growth.md` 组织了压力归一化下的源控制与切线紧性；`pressure-record-selection.md` 构造可能为零的次二次 Laplace 增长切线；`scalar-boundary-entropy.md` 把不塌缩条件削弱为一个标准化边界均值上界，并给出等价的普通外边界 FK 质量分位条件。没有一份原稿证明了所需的统一上界。[R1–R4]

**新增研究选择。** 把主要力量放在真实外边界影响的大小，而不是继续压低整个微观边界构型的相对熵。允许边界簇进入观察盒；只需有固定正概率，其进入质量不超过体涨落标准差的固定倍数。

这条路线的吸引力在于，它把一个无限维场论的第一道障碍缩到一个有明确概率意义的标量。压力记录尺度已经提供次二次源增长的候选极限；只要证明该极限没有塌成零，非高斯性即可通过增长阶数区分。相比直接识别三维异常维数，边界传入的有序质量与原态涨落的竞争更可能接受单调性、几何切割和有限尺度比较。真正的新输入仍是临界边界穿透的定量估计，不能因为目标写成一个数字就低估其难度。

## 量与桥接关系

定义临界磁压增量及压力归一化

$$
P(h)=\lim_{L\to\infty}\frac1{|B_L|}
\log\frac{Z_{B_L,\beta_c}(h)}{Z_{B_L,\beta_c}(0)},\qquad
b_a=P^{-1}(a^3),\qquad X_a(f)=b_a\sum_x\sigma_x f(ax).
$$

令 $B_R=[-R,R]^3\cap\mathbb Z^3$、$S_R=\sum_{B_R}\sigma_x$，并令 $\nu_R$ 为 $B_{2R}$ 上正边界 Ising 测度。关键无量纲量是

$$
V_R=\operatorname{Var}_{\mu}(S_R),\qquad
m_R^{\mathrm{blk}}=\nu_R(S_R),\qquad
u_R=\frac{m_R^{\mathrm{blk}}}{\sqrt{V_R}}.
$$

分母必须保留原无限体积自由态的方差，不得改用边界态自身的方差。仓库 R3 的 SB4 给出，若 $\chi_L=\sum_{x\in B_L}G(0,x)$、$r=\lfloor L/3\rfloor$、$\mathcal V_L(b)=L^3b^2\chi_L$，则

$$
L^3P(b)\le C u_r\sqrt{\mathcal V_L(b)}+\tfrac12\mathcal V_L(b).
$$

在 $b=b_a$、$L=\lfloor1/a\rfloor$ 时左边有正下界。因此，**待证条件** $\sup_Ru_R<\infty$ 会迫使 $\mathcal V_L(b_a)$ 有正下界，进而使同一固定非负光滑 bump 的方差不塌缩。这一步不能只靠压力的定义得到；缺失的正是边界均值控制。

## 主要攻击：普通外边界 FK 质量

在 $B_{2R}$ 的正边界 Edwards–Sokal 表示中，保留连向外邻层 $T_R$ 的真实边，边参数为 $1-e^{-2\beta_c}$。定义

$$
W_R=\#\{x\in B_R:x\text{ 经实际 FK 边连到 }T_R\}.
$$

不要额外固定一个内部正自旋壳层。按原稿 SB14，条件簇着色给出

$$
\mathbb E_{\mathrm{FK}}W_R=m_R^{\mathrm{blk}},\qquad
\operatorname{Var}_{\mathrm{FK}}(W_R)\le V_R.
$$

**拟证目标 PS。** 存在固定 $K<\infty$、$\varepsilon>0$，满足

$$
\boxed{\mathbb P_{\mathrm{FK}}\{W_R\le K\sqrt{V_R}\}\ge\varepsilon.}
$$

它是“小于阈值的事件有正概率”，绝不是对 $W_R$ 的正下界。Cantelli 不等式给出

$$
u_R\le K+\sqrt{(1-\varepsilon)/\varepsilon}.
$$

允许 $K>0$ 比要求边界簇完全不进入 $B_R$ 弱。可先探索实际环域分解、边界簇内部质量与有限尺度方差的联合控制；若要做跨尺度递推，须证明条件边界分割的变化仍在可控类内，不能直接移用二维 RSW 或独立环域相乘。

另一种足够条件是 R3 中的投影 Fisher 长度。给外层加有限正源 $tS_{T_R}$，观察 $Y=S_R+\sqrt{V_R}Z$，令

$$
I_R(t)=\operatorname{Var}_t\!\left(\mathbb E_t[S_{T_R}\mid Y]\right).
$$

原稿得到 $u_R\le\sqrt2\int_0^\infty\sqrt{I_R(t)}\,dt$。新增待证目标是这个积分的一致上界；用整个边界方差粗暴替代 $I_R$ 往往丢掉投影优势。高斯噪声只属于诊断观察通道，不应加入待构造的 Ising 场。

## 分阶段里程碑

1. **核对最低接口。** 先重读 R3 的 SB1–SB16，只使用原模型 GHS、FK 着色和标量压力桥；把使用其他未复核作者结论的步骤单独登记。
2. **选择最弱尺度目标。** 优先证明 PS 在压力记录尺度所对应的 $R=\lfloor\lfloor1/a_n\rfloor/3\rfloor$ 上成立。任意“好尺度子列”未必与压力记录尺度相交，必须证明匹配。全尺度统一界是更强的后续目标。
3. **取得非零、非高斯切线。** R4 的记录选尺度论证使用 $P(h)\ge c h^{4/3}$，产生

   $$
   \log\mathbb E e^{t\Phi(f)}\le |t|\|f\|_1+|t|^{4/3}\|f\|_{4/3}^{4/3}.
   $$

   同尺度不塌缩会排除零场；次二次增长排除非零高斯边际。须保留源指数矩和混合矩的极限控制。这里的 $4/3$ 只是选定切线的增长包络，不能据此宣布 $\Delta_\sigma=3/4$。
4. **升级尺度结论。** 将选尺度屏蔽推进到全部尺度，再结合方向 4 证明正则变化、慢变因子消除与固定振幅。直到方向 6 完成全律识别，才可声称无需抽子序列。

## 进展标准与失败边界

第一项实质成果可以是固定 $K,\varepsilon$ 的真实 FK 质量分位界，或与指定记录尺度兼容的 $u_R$ 上界。若仅有随 $R$ 发散的常数，必须量化它能否抵消压力桥中的方差损失。

有限盒模拟适合检验应优先研究哪一种质量分位、源强窗口或环域厚度，但最终证明必须控制有限体积、外边界和记录尺度的三种误差。建议每批只交付一个带完整量词的估计：明确它针对无限自由态的方差还是有限正盒的方差，适用于全部半径还是某个选定半径序列，常数是否依赖源或条件记录。这样的中间结果可以直接接入压力桥；仅给经验临界指数或未注明边界条件的穿越概率，不能安全接入。

微观面积阶相对熵、甚至 $o(R^2)$ 改进，都不自动给出所需的有界标量量；GHS 控制方差并不决定边界簇均值；添加内正壳得到的更强边界问题也不能无条件与普通正盒互换。压力紧性允许零切线；两侧幂次可比仍不保证精确纯幂、固定幅度或全序列唯一性。完整旋转、接触项去除与 OS 结论若来自冻结推导，必须保留原来的依赖条件。

## 方向接口与下一会话

[方向 1](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/01-random-current.md) 的 pin 预算可检测这里产生的非高斯性；[方向 4](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/04-scaling-normalization.md) 处理压力归一化向固定纯幂的升级；[方向 6](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/06-observable-rg.md) 处理不同切线的全律识别。[方向 8](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/08-certified-bootstrap.md) 可辅助寻找有限尺度候选不等式，但数值曲线不能代替任意大尺度的屏蔽证明。

- 依次阅读 R0、R3 的 SB1–SB16、R4 的记录选尺度段落；需要源紧性时再读 R1。
- 对照基线后的变动，确定 PS 或投影 Fisher 长度中的一个作为主任务。
- 第一批只处理一个真实环域与其边界条件，写出常数是否随尺度、源强、条件记录变化。
- 若局部估计失败，记录失败的是质量分位、跨尺度匹配还是条件边界控制；不要把未证统一性藏入“典型性”表述。

## 提交前更新：2026-10-28

新提交 `c394e0d3b62d4cf01af7377e8dff2867598377a1` 已推进与本路线相接的有效作用量表示；以下仅记录作者推导的新增接口，不构成独立证明认可，也不改变原分析基线。

- [interface locality，BIL33–BIL40](https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-interface-locality.md) 已把固定压力大小分量中的真实膜外部边缘律局域化，给出有限程正密度近似的 TV $O(h^{10/9})$ 误差，并分别控制全部二进尺度上拼接压力的相对误差。后续应复用这一表示，直接研究其强短程核的临界响应；不再把获得该外部律的局域表示列为新的首要缺口。整个 TV 结论不统一覆盖任意大的拼接分量。
- [retained action，BA1–BA2、BA21](https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-retained-action.md) 给出固定外层尺度上有限个强边界响应方向及其嵌套预算；其子空间依赖边界记录，小源二次控制还不能推出 $u_R$ 上界或完整边界态压缩。

PS 的普通外边界 FK 分位条件与压力不塌缩仍未补上。有限程正近似未证明保留 FKG、Lee–Yang 或反射正性，因此 PS 仍须在原 FK 测度中证明；通过近似律转移时须另外证明所需结构或事件误差。新增 [status](https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/output/status.md) 明确确认这些下界与完整极限目标不变。

## 来源

- P1：Duminil-Copin–Tassion, *A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model*，Proposition 2.3、§2.6：<https://arxiv.org/html/1502.03050v3>。
- P2：Aizenman–Duminil-Copin–Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*：<https://arxiv.org/abs/1311.1937>。
- R0：[固定题面](https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/input/problem.md)。
- R1：[source-growth](https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md)。
- R2：[pressure-entropy criterion](https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-entropy-criterion.md)。
- R3：[scalar boundary entropy，尤其 SB4、SB14–SB16、SB23](https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/scalar-boundary-entropy.md)。
- R4：[pressure record selection](https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-record-selection.md)。
