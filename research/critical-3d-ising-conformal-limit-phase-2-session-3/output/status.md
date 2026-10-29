# 方向 3 研究状态

更新日期：2026-10-28（America/Los_Angeles）。
首批研究基线：`main@9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`。
本单元在该基线只有入口与输入文件；本批为本单元首批研究稿。
已完整读取 [ENTRY.md](../ENTRY.md)、[题面](../input/problem.md) 与
[方向文档](../input/direction.md)。

**原题未解决。** 本批支付一个明确的历史误差门槛：四点亏损及被它
支配的原 connector 核，可以在全部充分大的实尺度上剥离固定比例的
近对角源，误差为 `C_f epsilon^3 + o_R(1)`。正 Binder 幅度和正原始
电流连通质量仍未证明。下面结果均为有完整推导的作者研究稿，不是
独立复核、形式化认证或文献新颖性声明。

## 固定对象

始终采用题面指定的三维临界无限体积自由态。固定非零非负
`f in C_c^infinity(R^3)`，并使用

\[
 V_R=\mu\left[\left(\sum_xf(x/R)\sigma_x\right)^2\right],
 \quad b_R=V_R^{-1/2},\quad
 X_R=b_R\sum_xf(x/R)\sigma_x,\quad
 B_R=-\kappa_4(X_R).
\]

每个尺度的全部探针使用同一 `b_R`；因此 `Var X_R=1`。
没有将 `b_R` 识别成固定纯幂，也没有把它替换为压力归一化。
有限自由盒恒等式先在固定源尺度下耗尽到原自由态。

## 本批结果

### 1. 全尺度宏观源分离

[source-separation.md](../work/source-separation.md)，SS6–SS27。
四点亏损的每个双坐标投影被 `2 p_R tensor p_R` 支配，其中 `p_R`
为实际两点源概率的单端边缘。块和 `L^2` 比较给
`sup_x p_R(x) <= C_f R^{-3}`，只用平移不变性与非负相关。

若 `Q_R(epsilon)` 为四个原始源两两至少相距 `epsilon R` 的双电流
连通质量，则

\[
 0\le B_R-2Q_R(\varepsilon)
 \le12C_f(2\varepsilon+R^{-1})^3.
 \tag{S1}
\]

近对始终选择不包含它的 Wick 配对，不需要
`chi_(epsilon R)/chi_R -> 0`、两点幂律或选定的 regular scales。
正 `B_R` 下界一旦成立，就自动在同尺度族给固定宏观分离的 RC 下界。

更一般地，对逐点满足 `0 <= J_(H,alpha) <= A(-U_(4,H))` 的正核，
相同误差统一于自由盒 `H` 与参数 `alpha`，并保留先优化、后取
外盒 limsup 的次序。采用 Phase 1 ordinary-fold 原稿的 MS3，得到

\[
 0\le\Gamma_R-\Gamma_R^{\rm sep}(\varepsilon)
 \le\frac{9C_w}{b_{\rm fold}(\beta_c)}
          (2\varepsilon+R^{-1})^3.
 \tag{S2}
\]

这支付导航条目
`astra-e-gap-all-scale-macroscopic-connector-removal`
所记录的全实尺度宏观剥离门槛。它不支付 `Gamma_R` 的正幅度，也
不提供 `Gamma_R` 与 `B_R` 的反向比较。旧结果的证明状态原样保留。

### 2. 场紧性、全矩与无接触亏损

[field-interface.md](../work/field-interface.md)，FI1–FI23。
同一方差归一化给所有 Schwartz 测试函数统一的二阶与指数矩控制。
由此，场族在 `S'(R^3)` 中紧；任意收敛子序列均有全部混合 Schwartz
矩收敛，而且极限中 `Var Psi(f)=1`，不会塌缩为零场。

亏损测度的六个双坐标投影都有有界 Lebesgue 密度；任何部分对角
`u_i=u_j` 的质量为零。若以后建立正 Binder 下界，它将直接传递为
这些实际场切线的非高斯性，且具有支撑分离的平滑四点见证。进一步，
[source-separation.md](../work/source-separation.md) 的 SS32–SS41
用有限单位分解与整体平移复制，构造一组固定探针，见证同一尺度族
的每个切线；每个支撑允许为有限个不连通区域的并集。此处不再需要
另加场紧性、四阶一致可积性或按尺度重选探针的假设。

这个标准紧性接口不意味着全尺度极限唯一，亦不证明完整旋转、
clustering、分离点光滑性或特殊共形协变。

### 3. 原 pin 预算的可累加形式

[pin-budget.md](../work/pin-budget.md)。沿 session-2 的 CN3 保留

\[
 B_R=\mathcal R_R+\mathcal K_R,\qquad
 \mathcal R_R=2\sum_iw_i c_i^3,\quad
 \mathcal K_R=\sum_iw_i[-\kappa_3(X_R\mid\sigma_i=+)],
\]

其中 `w_i=b_R f(i/R)`、`c_i=mu(X_R sigma_i)`。
本批给出 `R_R asymp_f chi_R/R^3 <= C_f/R` 的回归量级，并在
匹配原 source marginal 的双 pin 配对下给出精确平衡与可累加误差。
独立源配对的双 pin 正预算连同回归项，以相对 `O(R^{-1})` 误差
恢复 `B_R`，即使 `B_R` 自身趋零也成立。

近双 pin 对只占 `C_f((r+1)/R)^3 B_R` 的预算；宏观分离双 pin
预算在大尺度上直接给 `B_R` 的下界。另在原临界模型中证明一个
三点源反例，排除仅凭条件事件概率把双 plus pin 响应传回指定
单 pin 的普遍比较，明确保留其与固定光滑源族的范围区别。

这些误差不是正幅度下界。尚不能将任意多个局部 pin 证书直接相加，
也不能把双 pin 条件响应的有限尺度正性外推为临界统一正量。

### 4. 原 parity 图与短偶边补全

[native-geometry.md](../work/native-geometry.md)。保留两条原电流的
全部奇边分量后，支撑上的偶边补全可由独立 Bernoulli
`p=tanh^2(beta_c)` 实现。这个表示和次临界补全尾界已有 Phase 1
来源；本批只推进其在固定物理窗口中的统一局域截断。

截断误差针对原源权重与 parity 条件，保留未标记奇分量及其接力。
窗口中保留的每个纯偶边簇只需 `O(log R)` 个顶点，总加性误差可取
`O(R^{-kappa})`。结合本批回归下界，NG18b 进一步给
`error/B_R <= C R^{3-kappa}/chi_R <= C R^{2-kappa}`，所以
`kappa > 2` 即得相对于完整原 Binder 量的 `o(1)` 误差，即使
`B_R -> 0` 也成立。逐 parity 纤维的相对连接保持是另一断言，
其无条件统一形式已被稿内沿用的合法纤维反例排除。

补全簇短并不意味着原双电流整体连通性小，也不建立宏观连通下界。
窗口外的全局绕行仍须另行控制。

## 仍缺的原模型估计

核心未解量是某个明确无界尺度族上的

\[
 \liminf B_R>0,
\]

等价地，该尺度族上某个固定 `epsilon > 0` 的 `Q_R(epsilon)` 正下界。
本批已经消除了这个接口中的近对角逃逸与场矩传递问题，但并未
证明任何统一正幅度。

最值得继续的是以下两种实际模型估计，而非再次改写等价标量目标：

1. 在原 source-weighted parity 分布下，寻找正概率的可连接几何。
   条件于全部奇边图后的短偶边补全已有定量控制；仍需证明这些原
   奇分量以足够概率形成可用的源间连接，保留未标记分量和原源权重。
2. 利用双 pin 的精确损失项，直接估计宏观分离、按原 source
   marginal 配对的条件第三累积量。正确的可累加配对已明确；
   所缺的是这个原模型响应本身的尺度一致下界。

固定纯幂归一化、全序列场律唯一性、全部 OS 公理及 Möbius 协变
仍是完整原题的独立义务。不能把本批任一条件性后果升级为这些
义务的证明。

## 接续次序与来源

下一会话完整重读本单元 `ENTRY.md`，然后读取本状态。按需要从
上述四份稿进入。其他 unit、`navigation/` 与旧仓库保持只读。

本批采用的原稿均在固定版本阅读：当前仓库基线
`9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`；Phase 1 仓库
`ACACIA0047/ising-model@ad44e35149b82033b1705c47aabe30227b469c73`。
具体原稿、公开论文与适用前提见每份 work 文档的来源段。
完整推导与失败边界已保留；没有为不影响结论的有限盒例子安排计算。

