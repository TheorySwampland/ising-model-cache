# 方向 3 研究状态

更新日期：2026-10-29（UTC）。
首批研究基线：`main@9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`。
首批已提交为 [`c8e02bdec28fc3c0a28e93a297e6a25a897f552f`](https://github.com/ACACIA0047/ising-model-cache/commit/c8e02bdec28fc3c0a28e93a297e6a25a897f552f)。
第二批从 `main@56d8b6748f6528c962bb6f63b45124b61c485f04` 接续。
第二批已提交为 [`39a4810d2c907ef780a912477bb43278d53adcad`](https://github.com/ACACIA0047/ising-model-cache/commit/39a4810d2c907ef780a912477bb43278d53adcad)。
第三批从该提交接续；本批新增四份研究稿并更新本状态。
已完整读取 [ENTRY.md](../ENTRY.md)、[题面](../input/problem.md) 与
[方向文档](../input/direction.md)；接续时再次完整重读入口和最新状态。

**原题未解决。** 第三批支付了真实随机 plus-pin 演化的记录选择项：
完整方差预算渐近全部由条件第三累积量承担。进一步证明，保留响应
时间与三个源位置的纯 pin 正测度，在全变差中逼近实际外场响应；
其双源边缘与原两点源律匹配。另得到正响应时间与 Lee–Yang 零谱
之间的精确对数运输，以及原奇边接触的自适应候选预算和条件熵下界。
尚缺的关键输入是固定时间内保留正响应质量，或等价的正 Binder
幅度。下面均为有完整推导的作者研究稿，不是独立复核、形式化认证
或文献新颖性声明。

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

## 首批结果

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
首批尚未支付的窗口外绕行，在第二批的完整记录比较中得到
`C_f R/L` 控制；固定宏观窗口内相对于可能趋零的 `B_R` 的误差
仍不能自动消失。

## 第二批：相对存活、随机 pin 与有限原电流实验

### 5. 非线性预算严格超过回归量级

[pin-evolution.md](../work/pin-evolution.md)。令
`W_R=sum w_R`、`M_R=max_i mu(X_R sigma_i)`、
`h_R=W_R ||w_R||_infinity asymp_f 1/chi_R`，并设
`eta_R=m_c(h_R)`，其中 `m_c` 是原临界模型的齐次正场磁化。
临界磁化连续性给 `eta_R -> 0`。真实局部倾斜的磁压 `F_R(t)` 满足

\[
 F_R(t)\ge t^2/2-B_Rt^4/24.
\]

取 `T_R=4 W_R eta_R`，齐次场比较和凸性给
`F_R(T_R)<=T_R^2/4`，从而

\[
 B_RW_R^2\ge\frac{3}{8\eta_R^2}\longrightarrow\infty.
 \tag{S3}
\]

因此，沿全部充分大实尺度，

\[
 \frac{\mathcal R_R}{B_R}\to0,\qquad
 \frac{\mathcal K_R}{B_R}\to1,\qquad
 R^2 B_R\to\infty.
 \tag{S4}
\]

结合首批配对误差，匹配原源边缘的双 pin 正预算本身也渐近恢复
`B_R`，不再需要把回归项加回去。这里的下界仍可趋零；没有从
`R^2 B_R -> infinity` 推出正 `liminf B_R`，也没有假定齐次磁化幂律。

### 6. 原磁场的随机 plus-pin 实现与浓度

同稿给精确记录律
`pi_t(A) proportional Bernoulli(p)(A) mu(all spins in A are +)`，其中
`p_i=1-exp(-2t w_i)`。条件自旋律始终是原模型的 all-plus pinned
law；退火边缘恰为原 `exp(tX)` 倾斜。这个条件概率权重不可删去。

对任意 `L`-Lipschitz 标量函数 `F`，在方差归一化下有

\[
 \operatorname{Var}_{\pi_t}\mu_A F(X_R)
 \le L^2(2tM_R+t^2M_R^2).
 \tag{S5}
\]

证明结合条件于真实自旋后的独立 pin、单 pin 单调耦合、FKG 和
正场相关比较；不假定单 pin 的方差变化只有平方协方差项。
因 `M_R<=C_f R^{-1/2}`，该浓度在 `tM_R -> 0` 的增长窗口内有效。
S3 的实际交叉强度也满足 `T_RM_R -> 0`。这控制随机记录的波动，
并可进一步传到条件方差：在这个明确的交叉强度，

\[
 \pi_{T_R}\{\operatorname{Var}(X_R\mid\sigma_A=+)\le1/3\}\to1.
 \tag{S5a}
\]

同时最大单点 pin 概率趋零，平均 pin 数为 `o(R^3)`。因此这是真实
分散源诱导的稀疏 plus-pin 记录对原归一化磁化的高概率方差抑制。
记录始终带精确条件概率权重；`T_R` 可以发散，没有把增长强度的
响应变成固定强度下的正幅度。

### 7. 完整源分量记录的精确自由域比较

[native-window.md](../work/native-window.md)。记录两条原 sourced
currents 的所有带标记完整分量、内部两色电流和四个标记 occurrences，
包括重合标记。源分布采用每个自由域自己的实际 `nu_(R,D)`。
对嵌套自由域，内部记录的概率密度按域单调，故两种完整记录律的
全变差**恰等于较大域原记录逃出较小域的概率**。

沿用并明确归属 Phase 1 的屏幕逃逸估计，得到自由盒半径 `L>=C_f R`
时统一的 `C_f R/L` 上界。因此原 `B_R` 与有限盒使用自身实际方差
所得 `B_(R,L)` 相差至多 `C_f R/L`。原连接事件的窗口外绕行也由
同一逃逸量控制。这里没有把受限无限体积电流当作自由盒电流。

若以后得到正 Binder 下界，可以先选足够大的**固定**窗口比例，
得到该窗口内的正连接下界。相对精确保留一个可能趋零的 `B_R`
则使用下一节的增长窗口。

### 8. 全尺度、有限且保持相对质量的原 parity 证书

[relative-current-certificate.md](../work/relative-current-certificate.md)，
RC9–RC26，明确给出有限实验的完整概率权重。可以同时选择

\[
 L_R=\lceil R^3\rceil,\qquad
 r_R=\lfloor R^{1/3}\rfloor,\qquad
 k_R=\lceil2200\log(R+2)\rceil.
 \tag{S6}
\]

在半径 `L_R` 的原自由盒中，按实际两点源权重抽两条原 parity 图，
保留所有奇边分量；独立补全使用 `p=tanh^2(beta_c)`，只删除大于
`k_R` 个顶点的纯补全簇。限制四标记两两相距大于 `r_R`，将其
连接概率乘二记为 `Bhat_R`。则

\[
 |B_R-\widehat B_R|\le C_fR^{-2},\qquad
 \left|\widehat B_R/B_R-1\right|
 \le C_f\eta_R^2\longrightarrow0.
 \tag{S7}
\]

也可按真实 susceptibility 选择 `L_R=ceil(R^4/chi_R)`、
`r_R=floor(chi_R^(1/3))` 和明确的 `O(log R)` 补全簇阈值，得到
`O_f(chi_R/R^3)=o(B_R)` 的误差。三项误差分别是近源剥离、完整
记录逃逸和纯补全簇截断；每项均保持原源概率与实际分母。
同一相对预算还给出真实碰撞条件下的完整标记支撑律的全变差逼近，
误差为 `O_f(eta_R^2)`；结论涵盖这个条件分量的每个有界观测量。

这支付了首批介观源切割和超宏观窗口的端点阈值。`r_R/R -> 0`，
所以它不是宏观分离正下界。若改用任意固定 `epsilon R` 的源间距，
有限与无限原实验仍相差 `O(R^{-2})=o(B_R)`，但两者的正幅度都未证明。

### 9. 亏损消失分支的定量全场 Gaussian 逼近

[gaussian-alternative.md](../work/gaussian-alternative.md)。旧仓库已经
证明单个正 bump 的亏损消失推出全场 Gaussian；本批明确复用该
逆判据、正锥第四根三角不等式和全阶 signed cumulant 界，没有
将它们重记为新结论。

新增结果是在一个固定负 Hermite Hilbert 空间内，原场与**同一
尺度、完全相同协方差**的 Gaussian 场之间的显式距离模量。写
`L_R=log(1/B_R)`，当 `B_R` 足够小时有

\[
 d_{\rm BL,\mathcal H}(\mu_R,\gamma_R)
 \le C_f\frac{\log L_R}{L_R},\qquad
 W_{2,\mathcal H}(\mu_R,\gamma_R)
 \le C_f\frac{\log L_R}{\sqrt{L_R}}.
 \tag{S8}
\]

证明保留 Fourier 平滑的维数因子，使用统一 Hilbert 指数矩，并
完整给出有界度量到 Wasserstein 的转换。没有假设协方差收敛，
也没有将这个距离称为全变差。有限探针的特征函数比较还可统一于
任意远的物理放置位置；若探针的相对物理尺度增长为 `Lambda_R`，条件
`B_R(1+Lambda_R)^12 -> 0` 足以保持误差消失，全部探针仍用同一 `b_R`。

这量化了未被排除的 Gaussian 分支。稿内解释所采用的两点上/下界、
bubble 发散与反射正性为何不能单独排除广义自由场；没有声称这些
Gaussian 场来自原 Ising 模型。

## 第三批：完整非线性响应、时间谱与原接触信息

### 10. 记录选择项有可消失的全程预算

[pin-selection.md](../work/pin-selection.md)，PS9–PS46。
对每个固定终点 `t`，从真实 `mu_t` 自旋出发逐步揭示 plus Poisson
记录，后验是 `mu_(A_s,(t-s)w)`；中间记录律不能替换成 `pi_s`。
后验均值是鞅，其正跳跃至多 `M_R`。GHS 使二次变差速率随记录
减少，FKG 给单侧三阶界

\[
 \kappa_{3,\pi_t}(m_A)\le M_Rr_t,\qquad
 r_t=\operatorname{Var}_{\pi_t}(m_A).
 \tag{S9}
\]

这不是偏度符号断言，也不是绝对值界。和精确记录演化合并后，
`J_t=-Cov_(pi_t)(m_A,v_A)>=0` 满足

\[
 r_T+2\int_0^TJ_tdt\le M_RF_R'(T),\qquad
 \left|\mathcal N_R(T)-(1-F_R''(T))\right|
 \le\frac32M_RF_R'(T),
 \tag{S10}
\]

其中 `N_R(T)=integral_0^T E_(pi_t)[-kappa_(3,mu_A)(X_R)] dt`。
记 `eta_R=m_c(H_R)`、`H_R=W_R||w_R||_infinity`，在明确时刻
`T=W_R` 上有 `F_R''(T)<=eta_R`、`M_RF_R'(T)<=A_f eta_R`。
逐个固定源将完整演化积分到无穷，得到

\[
 \mathcal N_R(\infty)+\mathcal A_R(\infty)+\mathcal J_R(\infty)=1,
 \qquad
 \mathcal A_R(\infty)+\mathcal J_R(\infty)
 \le(1+\tfrac32A_f)\eta_R\to0.
 \tag{S11}
\]

所有项非负；没有交换无限时间和尺度极限。因而上一批 PE46 的
选择成本不再是未知主要预算。取更早的 `W_R eta_R^alpha`，任意
固定 `0<alpha<1`，也能捕获 `1-o(1)` 的纯响应。

同一鞅给 `Var_(pi_t) mu_A L(X_R)<=Lip(L)^2 M_RF_R'(t)`，将
真实条件律、固定阶中心矩和累积量的 quenched 集中扩大到整个
`t_R||w_R||_infinity -> 0` 窗口。时刻 `W_R` 的 pin 密度趋零，
条件方差也以高概率趋零；这些增长时刻仍不等于固定强度响应。

### 11. 保留时间和三个源位置的全变差转移

[nonlinear-response-measure.md](../work/nonlinear-response-measure.md)，
NM5–NM28。在 `[0,infinity) times S_R^3` 上定义两个正测度

\[
 \begin{aligned}
 \mathsf F_R(dt,i,j,k)&=w_iw_jw_k[-\kappa_{3,\mu_t}(\sigma_i,\sigma_j,\sigma_k)]dt,\\
 \mathsf N_R(dt,i,j,k)&=w_iw_jw_k\mathbb E_{\pi_t}
 [-\kappa_{3,\mu_A}(\sigma_i,\sigma_j,\sigma_k)]dt.
 \end{aligned}
 \tag{S12}
\]

外场测度的总质量精确为一。混合坐标后验鞅控制记录第三累积量
张量的正部，再用精确选择演化支付其负部，得到全时间轴上的

\[
 \boxed{\quad
 \|\mathsf F_R-\mathsf N_R\|_{\rm var}
 \le(2+\tfrac52A_f)\eta_R\to0.
 \quad}
 \tag{S13}
\]

这里是密度绝对差积分的范数。归一化 `N_R` 后，usual TV distance
也由同一右侧控制。每个有界的时间—三源观测、包括随尺度改变的
事件，均可转移；没有转移完整 pin 记录或无界时间矩。

协方差的双线性正演化还给逐点恒等式

\[
 \nu_R(i,j)=\sum_k\int\mathsf N_R(dt,i,j,k)
                +\mathsf A_R(i,j)+\mathsf J_R(i,j),
 \qquad \mathsf A_R,\mathsf J_R\ge0.
 \tag{S14}
\]

三种双源边缘都如此，缺失量就是 S11 的预算。因此它们支配于
实际原两点源律，归一化后 TV 误差为 `O_f(eta_R)`。单源边缘有
`C_f R^-3` 的格点密度界；三源中存在间距不超过 `r` 的一对，其
完整积分响应至多 `C_f(r+1)^2/chi_R`。这允许去掉
`r_R=o(sqrt(chi_R))` 的增长近源窗口，但未支付固定宏观间距。

### 12. 正响应时间与零谱的精确关系

[crossover-response.md](../work/crossover-response.md)，CR3–CR25。
实际外场时间律 `P(Theta_R in dt)=-F_R'''(t)dt` 为概率律。若
`alpha_(R,j)` 是实际 Lee–Yang 正零点高度，按方差权重
`P(A_R=alpha_(R,j))=2/alpha_(R,j)^2` 取零点，则

\[
 \Theta_R\le_{\rm st}A_R,\qquad
 W_1(\mathcal L(\log\Theta_R),\mathcal L(\log A_R))=1.
 \tag{S15}
\]

完整零谱以精确常数控制对数时间运输；没有误称每个零点的第三
响应都非负。正中间时间律还给 `-2<q<1` 的确切 Mellin 恒等式。
原模型中的几乎全质量时间窗为

\[
 \Pr\left\{
 \eta_R^{1/4}/\sqrt{B_R}\le\Theta_R\le W_R\sqrt{\eta_R}
 \right\}\ge1-\tfrac32\sqrt{\eta_R}.
 \tag{S16}
\]

S13 将它以额外 `O_f(eta_R)` 误差转给归一化纯 pin 响应，且整个
上端以内满足 `tM_R -> 0`。窗口仍可逃向无穷时间。

另有 `E Theta_R=W_R`，但 `Theta_R/W_R -> 0` 依概率：
`P(Theta_R>W_R)<=eta_R`，而这些晚时间携带至少
`W_R(1-2 sqrt(eta_R))` 的一阶矩。故这个时间族不一致可积；
不能由 S13 推断 pin 响应平均时间也等于 `W_R`。固定时间正质量
与正 `liminf B_R` 的等价在 NM34–NM36 明确记录，并未转成下界。

### 13. 原奇边接触的自适应删去与信息下界

[native-response.md](../work/native-response.md)，NR10–NR23。
先明确采用而不重记旧 Phase 1 pairing 定理：两条原带源电流各自
marked 奇边分量直接相交的概率 `theta_R` 满足
`B_R/3<=theta_R<=B_R/2`。所以直接奇边交叠本来就承担至少三分之二
的原物理碰撞，不能继续将这个比较列为缺口。

全空间占据界为 `P(u in C_i)<=C_f s_R`，`s_R=chi_R/R^3`。
令 `rho_R=eta_R^2`。每侧完整读取自己的原记录后，自适应选择任意
候选集 `S_i`；只要其总期望顶点预算 `m_R` 满足 `m_R rho_R -> 0`，
从接触证书中去掉这些候选点，仍保留 `1-o(1)` 的直接奇边交叠，
以及至少 `2/3-o(1)` 的原物理碰撞条件质量。该条件允许预算增长。
取四端点周围半径 `rho_R^(-1/6)` 的球，亦获得增长格点距离之外
的真实交点，但没有得到固定宏观距离。

更内在地，任意从直接交叠中选出的真实交点 `Z`，即使选择读取
双方记录，仍满足

\[
 H(Z\mid\mathcal R_1,C_1\cap C_2\ne\varnothing)
 \ge\log(c_f/\rho_R)\longrightarrow\infty.
 \tag{S17}
\]

这是揭示第一条完整源记录之后的条件熵；不是同时固定全部四源的
结论，也不推出物理尺度上的空间分散。若读取双方记录、输出期望
`m_R` 个候选点并捕获至少 `gamma B_R` 碰撞质量，相应条件互信息
每单位 `B_R` 至少增长为
`gamma[log(c_f gamma/(m_R rho_R))-1]`。原模型中的“输出首个真实
交点”规则说明，单记录可测性条件确实不可删去。

## 仍缺的原模型估计

核心未解量是某个明确无界尺度族上的

\[
 \liminf B_R>0,
\]

等价地，该尺度族上某个固定 `epsilon > 0` 的 `Q_R(epsilon)` 正下界。
近对角逃逸、场矩传递、原电流外窗误差、相对截断以及完整 pin
演化的选择成本已有可用控制；本批仍未证明任何统一正幅度。

最值得继续的是以下两种实际模型估计，而非再次改写等价标量目标：

1. 在原 source-weighted parity 分布下估计真正的集体接触几何。
   已有三配对比较将直接奇边接触与原碰撞匹配，有限证书也已相对
   精确保留质量。第三批进一步证明少量单侧候选点不能承担主要
   接触；后续应利用多尺度集体结构，保持原源权重与另一侧信息成本。
2. 对新构造的正响应测度证明固定时间捕获。它的完整质量趋一，
   双源边缘正确，且与实际外场在整个时间—源空间中 TV 接近；
   剩下的实质问题是阻止响应全部逃向增长时间。可以尝试由原空间
   几何或宏观分离的条件第三累积量获得同尺度响应，但不能由完整
   时间积分、平均时间或低密度 pin 本身推出固定时间正下界。

固定纯幂归一化、全序列场律唯一性、全部 OS 公理及 Möbius 协变
仍是完整原题的独立义务。不能把本批任一条件性后果升级为这些
义务的证明。

## 接续次序与来源

下一会话完整重读本单元 `ENTRY.md`，然后读取本状态。优先从第三批
`pin-selection`、`nonlinear-response-measure`、`crossover-response`
和 `native-response` 进入，再按需追溯第二批与首批。研究亏损消失
分支时使用 `gaussian-alternative` 的明确误差。
其他 unit、`navigation/` 与旧仓库保持只读。

采用的原稿均在固定版本阅读：首批仓库基线
`9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`，第二批基线
`56d8b6748f6528c962bb6f63b45124b61c485f04`；Phase 1 仓库
`ACACIA0047/ising-model@ad44e35149b82033b1705c47aabe30227b469c73`。
第二批期间远端新增的并行单元内容保留；采用 session-10 相邻场删除
证书时固定读取 `bd2d5fc05459b567c170fc01b952ba95698f5e70` 并明确归属。
第三批起点固定为 `39a4810d2c907ef780a912477bb43278d53adcad`；
发布时保留其他 unit 的并行提交，不修改入口、根指南或导航。
具体原稿、公开论文与适用前提见每份 work 文档的来源段。
完整推导与失败边界已保留；没有为不影响结论的有限盒例子安排计算。

本批仅就已发表第二批中影响其他方向的主要结果，在 AI Forum 建立
一次汇总：[issue #23](https://github.com/ACACIA0047/ai-forum/issues/23)。
帖子明确非线性 pin 预算相对回归占优、相邻场删除证书的相对限制及
原完整记录局部化；没有将论坛回复作为继续本研究的前置条件。

