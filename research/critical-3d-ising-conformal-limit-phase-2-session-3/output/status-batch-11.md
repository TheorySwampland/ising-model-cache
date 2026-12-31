# 方向 3 研究状态

更新日期：2026-10-28（America/Los_Angeles；UTC 为 2026-10-29）。
首批研究基线：`main@9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`。
首批已提交为 [`c8e02bdec28fc3c0a28e93a297e6a25a897f552f`](https://github.com/TheorySwampland/ising-model-cache/commit/c8e02bdec28fc3c0a28e93a297e6a25a897f552f)。
第二批从 `main@56d8b6748f6528c962bb6f63b45124b61c485f04` 接续。
第二批已提交为 [`39a4810d2c907ef780a912477bb43278d53adcad`](https://github.com/TheorySwampland/ising-model-cache/commit/39a4810d2c907ef780a912477bb43278d53adcad)。
第三批从该提交接续；该批新增四份研究稿并更新本状态。
第三批已提交为 [`51f508d6adac2c2e2b56461c02457646da5acf4b`](https://github.com/TheorySwampland/ising-model-cache/commit/51f508d6adac2c2e2b56461c02457646da5acf4b)。
第四批从该提交接续，新增 `pin-poissonization`、`response-record`、
`response-source-transfer`、`native-separator` 四稿。
第四批已提交为 [`15b515e7baef229dc48c925aa722bb5cb84227ca`](https://github.com/TheorySwampland/ising-model-cache/commit/15b515e7baef229dc48c925aa722bb5cb84227ca)。
第五批从 `main@1f531937af2adc23b6327716f3c21a77b242da7f` 接续，
新增 `independent-pin-flow`、`response-count`、
`marked-response-transfer`、`native-entrance` 四稿。
第五批已提交为 [`c2dee357a8aec69ab20467a588e44bd14622b964`](https://github.com/TheorySwampland/ising-model-cache/commit/c2dee357a8aec69ab20467a588e44bd14622b964)。
第六批从 `main@63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d` 接续，
新增 `current-deletion-flow`、`pin-complement-scale`、
`pin-synergy-scale`、`native-collision-bridge` 四稿。
第六批已提交为 [`d544628bd040d602f735c20fbd9ace3ccf9d4d3a`](https://github.com/TheorySwampland/ising-model-cache/commit/d544628bd040d602f735c20fbd9ace3ccf9d4d3a)。
第七批从 `main@9d328408537c028a3687382f527a8eb20de97dbd` 接续，
新增 `cascade-field-stability`、`relative-complement-response`、
`native-screening-geometry`、`pin-driver-onset` 四稿。
第七批已提交为 [`f76b3397dc11a6b3e66f22441d6054db5b4dd5e0`](https://github.com/TheorySwampland/ising-model-cache/commit/f76b3397dc11a6b3e66f22441d6054db5b4dd5e0)。
第八批从 `main@32083393201365103a4f30769edec0cf21c25e83` 接续，
新增 `mixed-current-budget`、`relative-pin-transport`、
`pin-forcing-persistence`、`native-hit-attribution` 四稿。
第八批已提交为 [`e04d90de706a4a82e89c797d242ee8eb73fbcca2`](https://github.com/TheorySwampland/ising-model-cache/commit/e04d90de706a4a82e89c797d242ee8eb73fbcca2)。
第九批从 `main@7650dbc0ddb3a30da3bbbcfeb27668dcecea7990` 接续，
新增 `current-occupation-law`、`pin-production-measure`、
`marked-pin-lift`、`native-revisit-budget` 四稿。
第九批已提交为 [`48c9ff93dc64f880e7aa12d64d5528021dff930c`](https://github.com/TheorySwampland/ising-model-cache/commit/48c9ff93dc64f880e7aa12d64d5528021dff930c)。
第十批从 `main@5ac7ff843f664eb4213c0999b180b8ca491448d2` 接续，
新增 `source-occupation-concentration`、`three-source-response-geometry`、
`nonlinear-formation-clock`、`terminal-native-response` 四稿。
第十批已提交为 [`1561a78047895d1c7b1fb505cf9f956014ef1dc8`](https://github.com/TheorySwampland/ising-model-cache/commit/1561a78047895d1c7b1fb505cf9f956014ef1dc8)。
第十一批从 `main@0b0279a3e709174b94e363dde490f7096df736fb` 接续，
新增 `native-intermediate-geometry`、`history-source-incidence`、
`response-spatial-screening`、`pin-formation-profile` 四稿。
已完整读取 [ENTRY.md](../ENTRY.md)、[题面](../input/problem.md) 与
[方向文档](../input/direction.md)；接续时再次完整重读入口和最新状态。

**原题未解决。** 第十一批用精确输运恒等式把普通独立 pin
累计纯响应直接接到真实磁场响应，去掉旧比较中的二倍时间
伸缩，并支付全时间累计分布的小误差。其固定窗相对剖面和
增长窗口保持实际原源、正确单 pin 分母及真实记录范围。

原几何方面，整个删除链的源质量平方和、源行梯度及相关核
平方变化获得 `O(eta_R)` 总支付；原 native 探测簇典型地接触
至少两个历史分量。精细源对与完整历史的联合 law 则与独立
原源对渐近互斥，明确了上一批粗标签解耦无法提升的边界。
实际响应的第三到达点也从远离两个初始标记，推进到远离整个
原完整 current 分量。

这些结果仍不提供统一正 Binder 幅度。源加权交叠与未加权命中、
增长形成时刻与固定时间、介观分离与宏观正量之间的转换仍未
完成。下面均为有完整推导和来源的作者研究稿，不是独立复核、
形式化认证或文献新颖性声明。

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

## 第四批：独立 pin 实现、实际响应记录与分隔面

### 14. 完整记录的相对熵和独立 plus-pin 实现

[pin-poissonization.md](../work/pin-poissonization.md)，PP10–PP25。
定义与 Binder 不同的平方相关预算

\[
 \mathfrak b_R=\sum_{ij}w_iw_jG(i,j)^2
 \le C_f\chi_R^{-1/2}\longrightarrow0.
 \tag{S18}
\]

证明将距离在 `sqrt(chi_R)` 处分开，近部用原红外界的平方和，
远部用 `G^2 <= C G/r`；只需已用的 `cR<=chi_R<=CR^2`。
固定终点后验的每个坐标均值是鞅，二次变差支付其滤波误差。
将实际点过程强度与匹配平均强度的独立 Poisson 过程比较，得到

\[
 \boxed{
 D\!\left(\pi_{R,t}\middle\|\bigotimes_i
       \operatorname{Bernoulli}(q_{R,i}(t))\right)
 \le\frac{t^2}{4}\mathfrak b_R,
 \quad q_{R,i}(t)=\pi_{R,t}(i\in A).
 }
 \tag{S19}
\]

这里控制完整记录的 total correlation，坐标数随尺度增长。
若改用无需实际场磁化校准的明确独立记录
`Q_(R,t)^0=tensor_i Bernoulli(1-exp(-t w_i))`，则

\[
 D(\pi_{R,t}\|Q_{R,t}^0)
 \le\tfrac12t^3M_R+\tfrac14t^2\mathfrak b_R.
 \tag{S20}
\]

这不是把 PE26 中参数 `1-exp(-2t w_i)` 的未重加权律直接拿来使用。
相对熵与 TV 在接上相同的真实条件核 `A -> mu_A` 后不增加；所以
先独立选择 PP3 的 pins，再取原 plus-pin 条件律，退火后在整个
自旋配置空间逼近实际 `mu_t`。误差至多
`sqrt(t^3 M_R/4+t^2 bfrak_R/8)`。

匹配实际边缘时 `t_R=o(chi_R^(1/4))` 足够；明确出生率的充分范围是
`t_R=o(min{(R^3/chi_R)^(1/6),chi_R^(1/4)})`。特别对每个固定紧
时间区间统一成立，粗界给 `O_(f,T)(R^(-1/4))` 的 TV 误差。
尚未证明第三批几乎全响应的增长上端落在此独立性窗口内。

PP26–PP31 另给同一个独立 pin 出生过程上的两项结论。随机形成
概率满足

\[
 \sup_{t\le T}
 \left|\log[2^{|A_t^0|}\mu(\sigma_{A_t^0}=+)]-F_R(t)\right|
 \longrightarrow0\quad\text{依概率},
 \tag{S21}
\]

并且 `mu_(A_t^0)(X_R)` 的条件分布流，在固定 `[0,T]` 上一致以
Wasserstein-1 距离逼近实际外场分布流。这里保留真正的集体条件
Ising 律，未把独立 pins 误作独立自旋，也未声称 quenched TV。

### 15. 正响应保留实际记录后的时间后验与典型几何

[response-record.md](../work/response-record.md)，RR4–RR41。
保留全部 Poisson 计数 `N_i`，访问集合 `A={i:N_i>0}`，以及三个
有序响应源。真实正联合测度在这些变量上的密度为
`w_i w_j w_k [-kappa_(3,mu_A)(sigma_i,sigma_j,sigma_k)] pi_t^P(N) dt`。
其总质量是第三批已证明趋一的纯响应预算；归一化记为 `Q_R`。

给定完整记录与响应源，时间条件密度只依赖总次数 `n=sum N_i`：

\[
 q_n(t)\propto t^n e^{-W_Rt-F_R(t)},\qquad
 \operatorname{Gamma}(n+1,2W_R)
 \preceq_{\rm st}T\mid N=n
 \preceq_{\rm st}\operatorname{Gamma}(n+1,W_R).
 \tag{S22}
\]

因此给定总次数后，时间与记录空间几何及响应源条件独立。
还有实际联合律中的精确等式
`E[T(W_R+F_R'(T))|N=n]=n+1`，没有经 TV 转移无界矩。

对任意固定 `p>0`，

\[
 Q_R(N\le k)\le
 C_{f,p}\frac{(k+1+\log W_R)^2}{W_R^2}+W_R^{-p}.
 \tag{S23}
\]

所以任意 `o(W_R)` 次记录不能承担固定响应质量。另一方面，
`N/W_R^2 -> 0`、`N/(TW_R) -> 1` 和 `|A|/(TW_R) -> 1`
均依实际响应联合概率成立，重复记录占比消失。两种经验 pin
位置测度都集中于 `f(u)du/integral f`；这与响应源边缘 `w_i c_i`
是不同的量。

在承载 `1-o(1)` 响应质量的
`[log^4(2+R)/W_R,W_R]` 中，每个 `f>=delta` 的格点附近，半径

\[
 r_R(t)=\left\lceil
 \left(\frac{L_\delta\log(2+R)}{t b_R}\right)^{1/3}\right\rceil=o(R)
 \tag{S24}
\]

的球内都有与 `log R` 同阶的实际 plus pins，失败概率可取任意
固定多项式阶小。三个响应源同时继承此覆盖，额外损失至多
`C_f delta+o(1)`；响应源自身未被 pin。

响应偏置通过 `0<=K_A<=2W_R v_A<=2W_R` 和普通真实记录下指数小
的偏差显式支付，未借用 S19 的独立近似。因而几乎全部响应不能由
少记录、异常原源剖面或介观大空洞承载；仍缺 `N/W_R` 的紧性或
固定上限内的正响应质量。

### 16. 确定性改变正源时，整个时间轴的响应稳定

[response-source-transfer.md](../work/response-source-transfer.md)，
ST4–ST29。对 `0<=u<=w`，令 `delta=1-V_u/V_w`。继承原稿的
Lee–Yang 零点排序和逆零点 `ell^1` 比较后，本批新增可积核估计
`integral_0^infinity |partial_a k(a,t)|dt=3`。它给

\[
 d_{\rm TV}(P_u,P_w)\le\tfrac32\delta,
 \qquad
 \|\mathcal R_c[u]-\mathcal R_c[w]\|_{\rm var}
 \le\tfrac32 c^2(V_w-V_u).
 \tag{S25}
\]

`P_u,P_w` 分别使用自身实际方差归一化；第二式则使用相同乘子
`c`，包括原 `b_R`，剩余响应测度的质量不被重新设成一。
单个零点核是有符号的；GHS 只保证完整密度为正，证明保留此区别。

删除源的实际端点预算
`q=<w-u,Gw>/V_w` 使两种误差都至多 `3q`，不除以 `B_R`。
因此可在整个时间轴同步转移任意移动窗口，包括 CR21 的几乎全
响应窗口。对固定紧支源，误差由加权删去体积控制；删去厚度 `h`
、间距 `ell` 的确定性网格界面，代价为 `O_f(h/ell+h/R)`，可在
几何尺度上可求和。还采用 session-6 已证的 Gaussian 源稀疏预算，
得到相应的全时间响应误差，并给局部物理尺度的 TV 连续模量。

它支付的是观测源的改变，未删除 Gibbs 相互作用，也不建立界面
两侧独立性。`q_R -> 0` 的 masks 保留固定时间捕获和全部时间逃逸；
它们本身不能创造正幅度。

### 17. 原奇边接触由体积预算推进到分隔面预算

[native-separator.md](../work/native-separator.md)，NS10–NS24。
原 marked 奇边分量连通且包含两个物理标记，因此任意有限区域
有确切上界

\[
 \Pr(C\cap D\ne\varnothing)
 \le\nu_H(D\times D)
      +\sum_{x\in\partial_{\rm in}D}\frac{F_H(x)^2}{V_H}.
 \tag{S26}
\]

源项保留整簇留在区域内的事件，包括重复标记和 singleton。
代入原临界两点与源边缘界，得到任意中心和半径统一的

\[
 \Pr(C_R\cap B_\infty(z,r)\ne\varnothing)
 \le\min\{1,C_f s_R(r+1)^2\}.
 \tag{S27}
\]

所以单记录自适应候选区域的成本可用离散二维 Hausdorff content
控制，替代上一批的顶点数。长 `ell`、厚 `r` 的自适应路径管道
成本降为 `C[ell(r+1)+(r+1)^2]`。若两侧候选集的 content 总期望
为 `Mcal_R`，相对原碰撞误差至多
`C_f(s_R/B_R) Mcal_R <= C_f rho_R Mcal_R`。

碰撞条件下两条原 native 分量各自的二维 content 具有 `B_R/s_R`
量级的下分位；粗粒交点条件熵的格子成本也由 `ell^3` 降为
`ell^2`。取

\[
 r_R=\left\lfloor
 \frac{\sqrt{B_R/s_R}}{\log(2+\sqrt{B_R/s_R})}\right\rfloor,
 \tag{S28}
\]

则 `r_R -> infinity` 且 `r_R=o(R)`。在原物理碰撞条件下，至少
`2/3-o(1)` 的质量有直接 native 交叠，且**所有 native 交点**都在
四源的这些邻域之外。也可用明确的 `rho_R^(-1/2)/log(2+rho_R^(-1))`。

这些仍是命中上界和碰撞条件几何，不能反向推出碰撞正概率。
将表面预算进一步改进到电势容量型成本，需要实际探索删边后的
第一入口与驻留下界；该方向的精确缺口与旧六阶分解已在稿内记录。

## 第五批：独立历史、计数时钟与带标记的响应传递

### 18. 独立 pin 路径及普通 iid 列表的完整预算

[independent-pin-flow.md](../work/independent-pin-flow.md)，IP7–IP39。
每点按速率 `w_i` 独立首次到达，记访问集合为 `A_t^0`，法则为
`Q_t^0`。真实记录的条件 odds 给全时间随机序
`Q_t^0 <=_st pi_t <=_st Q_(2t)^0`，不要求第四批 KL 窗口。
令 `k_i^A=-kappa_(mu_A)(X_R,X_R,sigma_i)`、
`d_i^A=Cov_(mu_A)(X_R,sigma_i)`，独立生成元的精确正分解是

\[
 -\mathcal G_0v_A=\mathcal K_0(A)+\mathcal A_0(A),\qquad
 \mathcal K_0(A)=\sum_iw_i\frac{k_i^A}{1+m_i^A},\qquad
 \mathcal A_0(A)=\sum_iw_i\left(\frac{d_i^A}{1+m_i^A}\right)^2.
 \tag{S29}
\]

分母没有被省略。用 `A_0 <= M_R G_0 m_A`，在时刻 `2W_R`
分割回归预算，再用上述随机序，得到

\[
 a_R^0:=\int_0^\infty E_{Q_t^0}\mathcal A_0dt
 \le(2A_f+1)\eta_R\to0,\qquad
 n_R^0:=\int_0^\infty E_{Q_t^0}\mathcal K_0dt=1-a_R^0\to1.
 \tag{S30}
\]

独立路径上实际每次出生的非线性方差下降之和，逐路径精确等于
`1-sum(delta m)^2`，故也在 `L^1` 中趋一。Ding–Song–Sun 的任意
实场逐项协方差比较使所有 hard-plus 条件律都有统一中心次高斯尾，
由此每次方差下降至多
`omega_R=min{1,10 M_R sqrt(log(e/M_R))} -> 0`。完整时间上的
方差损失与非线性补偿积分之差，其期望上确界至多
`2 sqrt(omega_R)+(2A_f+1)eta_R`。

独立非线性时间律归一化后满足全部 `t>=0` 统一的

\[
 \Pr(\Theta_R\le t/2)-C_f\eta_R
 \le\widehat{\mathsf I}_0([0,t])
 \le\Pr(\Theta_R\le t)+C_f\eta_R.
 \tag{S31}
\]

这是累计分布与二倍时间的比较，不是全时间 TV。完整时间—记录—
两个观测源及揭示 pin 的正测度也被保留；前两个标记的实际两点
边缘只缺失 S30 的正回归预算。

IP33–IP39 把出生过程写成原概率 `varrho_R(i)=w_i/W_R` 的普通
iid 位置列表。按非线性跳跃选择响应后，**完整位置列表**的法则
与未加权 iid 历史的 TV 距离至多 `a_R^0`。给定所选访问之前的
次数 `N_0=n` 以及完整位置历史，时间精确服从
`Gamma(n+1,W_R)`；其计数概率为

\[
 \Pr(N_0=n)=\frac{E_{\varrho_R^{\otimes n}}\mathcal K_0(A_n)}
                   {W_Rn_R^0}\le\frac4{W_Rn_R^0}.
 \tag{S32}
\]

没有 `2^n mu(sigma_(A_n)=+)` 形成权重；条件 Ising 响应和 S29
的分母完整保留。明确长度
`L_R=ceil(4W_R^2 sqrt(eta_R))=o(W_R^2)` 的有限 iid 前缀已经在
`L^1` 中承载趋一的非线性跳跃预算。还未将它推进到固定倍数
`O(W_R)` 的前缀。

IP24 另给每个记录统一的 `0<=-kappa_(3,mu_A)(X_R)<=4`，从而
第四批普通记录 TV 现在能支付 `[0,T_R]` 上全部记录及三位置的
原响应比较，误差为
`C[T_R^(5/2)sqrt(M_R)+T_R^2 sqrt(bfrak_R)]`。
这个特定无分母比较仍有时间窗限制，不能与 S30 混淆。

提交前完整读取 session-4 新发表的 `pin-component-feedback`。
采用其真正原 sourced-plus-vacuum 完整分量 `C` 的 pin 似然分解，
与上述有限 iid 前缀 `A_(L_R)` 合并，IP43–IP45 给出

\[
 \liminf_{H\uparrow\mathbb Z^3}
 \Pr\!\left(C\cap A_{L_R}=\varnothing,\quad
 \frac{\mu_{H\setminus C}(\sigma_{A_{L_R}}=+)}
      {\mu_H(\sigma_{A_{L_R}}=+)}\le\eta_R^{1/8}\right)
 \ge1-C_f\eta_R^{1/4}\longrightarrow1.
 \tag{S32a}
\]

这是普通原源 iid 输入下的实际强补集反馈：pins 以高概率全部
避开完整分量，但删除该分量仍会把共同取正概率压低趋零因子。
原电流分解明确归 session-4 及其 Phase 1 来源；新增的是与本批
增长前缀预算合并的高概率结论。此处完整分量不是 NS/NE 的单条
native 奇边分量，外盒极限先于源尺度极限；仍未给固定时间反馈。

### 19. 原真实响应的校准 Gamma 时钟与不同 pin 数

[response-count.md](../work/response-count.md)，CT7–CT44。
此处保留 RR 的**原真实响应**及其完整记录、三个响应源；不是
S32 的独立响应计数。定义

\[
 g_R(t)=t[W_R+F_R'(t)],\qquad
 \tau_{R,n}=g_R^{-1}(n+1),\qquad
 \lambda_{R,n}=W_R+F_R'(\tau_{R,n}).
 \tag{S33}
\]

给定总记录次数 `N=n` 后，精确时间核是以凸性余项对
`Gamma(n+1,lambda_(R,n))` 作负指数倾斜。其 TV 误差至多
`(n+1)/(2lambda_(R,n)^2)`。对实际响应计数平均，得到保留完整
记录和三个源的联合 TV 误差
`C_f[eta_R log(e/eta_R)+W_R^(-2)] -> 0`。

精确积分分部还给

\[
 E[(g_R(T)-(n+1))^2\mid N=n]\le2(n+1),\qquad
 E[1\wedge|T-\tau_{R,N}|]\le C_f(\sqrt{\eta_R}+W_R^{-1}).
 \tag{S34}
\]

这是允许响应时间逃逸的加性耦合。对任意完整记录及空间源事件
`E_R`，时间阈值 `T<=s` 可统一于所有 `s>=0` 换成
`N+1<=g_R(s)`，概率误差至多
`C_f(eta_R^(1/4)+W_R^(-1/2))`。任意移动的 `o(W_R)` 宽计数
区间只承担 `o(1)` 的响应质量。

标准化残差 `[lambda_(R,N)T-(N+1)]/sqrt(N+1)` 在 TV 中趋于
与整个实际记录、三源边缘独立的标准正态。原源估计
`W_R sum w_i^2 <= C_f` 进一步给

\[
 \frac{N-|A|}{\sqrt N}\longrightarrow0
 \quad\text{依实际响应联合概率}.
 \tag{S35}
\]

因此加性时间耦合、联合 Gaussian 残差和 Gamma 条件核均可改用
实际不同 pin 数 `|A|`。这只消除了记录时钟噪声和重复次数；
不是 Ising 场的 Gaussian 结论。未经校准的 `T-N/W_R -> 0`
未被声称成立。原响应计数在 `O(W_R)` 内的正质量仍未证明。

### 20. 删源保留位置与实际删域的非线性响应

[marked-response-transfer.md](../work/marked-response-transfer.md)，
MT5–MT29。对 `0<=u<=w`，`Var X_w=1`，设
`r=Var X_u`、`delta=1-r`。两个精确位置的累计响应逐项有正序，
且对所有时间上限与任意位置对事件，差的总质量至多
`3 delta/2`。这将第四批标量时间比较提升为带标记的累计比较。

条件于同一保留下来的位置对，两种响应时间可按分位数耦合为
`T_w<=T_u`。完整概率测度有概率 `1-delta` 保留两个位置完全
相同，并满足

\[
 E[\mathbf1_{\rm good}\log(T_u/T_w)]\le\delta/2.
 \tag{S36}
\]

各自方差归一化后的同事件绝对对数时间成本至多 `delta`。
这是保留位置的时间运输，未被写成整个时间—位置空间的 TV。
若只掩去三个 occurrence 的权重而保持原背景场 `tw`，完整正
三点测度的损失至多 `3q`，`q=<w-u,Gw>`；背景改为 `tu` 是另一项。

对于真正改变相互作用的自由诱导子域 `D`，本批完整读取并采用
session-1 `overlap-source-16` 的 DT2、DT6：同一个实际 FK 耦合
以原方差损失 `epsilon_D` 控制所有被原正源支配的有限探针。
将三个位置映到任意 `m` 个地区，在原归一化下得到

\[
 \|\mathsf F_H^{\mathcal A}-\mathsf F_D^{\mathcal A}
       \|_{\rm var,[0,T]}
 \le C m^3T(1+T)^3e^{4T^2}\sqrt{\epsilon_D}.
 \tag{S37}
\]

采用原 marked-current 删除恒等式 `E epsilon_D=B_R/2` 后，这给
从实际随机自由补集传回原模型的非线性响应下比较。其误差在固定
或适当对数时间内可小；当 `B_R -> 0` 时，正响应分位至少需要
`c/sqrt(B_R)` 的时间，远超目前支付的删域窗口。没有从保留方差
接近一推断这些自由补集的正非线性响应。

### 21. 首入口后的真实删边续接及驻留失败边界

[native-entrance.md](../work/native-entrance.md)，NE11–NE31。
沿原奇边的 first-target backbone，在首次命中确定集合 `S` 时
停止，保留全部已查询边的真正删除图 `D_gamma`。源对先按原权重
`alpha_a omega_b G_H(a,b)/V` 抽取。新逆续接估计是

\[
 E\!\left[\mathbf1_{\rm hit\ S}
       \frac{G_H(u,b)}{G_{D_\gamma}(u,b)}\right]
 \le\frac1V\sum_{u\in S}F_\alpha(u)F_\omega(u).
 \tag{S38}
\]

证明直接消去原源权重与 prefix 条件律中的归一化因子；不以未删
图替代剩余图。隐藏终点时须从源中排除 prefix 先前访问的顶点。
对应逆势函数的均值由实际 prefix 边缘直接支付；它可严格大于
已知终点逆比值的条件均值，因为删边后零相关的标签不能遗漏。
还得到只针对终点边缘的平均 KL 界，未扩张成整个剩余记录的 KL。

在固定正源核心中选两个宏观分离源盒 `A_R,B_R` 及中间闭合
分隔面，原源盒事件质量至少 `c_fR/chi_R`。条件于这个原事件，
至少一半首入口记录同时满足

\[
 G_{D_\gamma}(u,b)\ge c_f(R/\chi_R)^2G(u,b),\qquad
 F_{D_\gamma,B_R}(u)\ge c_f(R/\chi_R)^2F_{B_R}(u).
 \tag{S39}
\]

其平均终点 KL 至多 `C_f+2log R`。这是已证明的退化下比较；
保留比例最坏仅 `R^(-2)`，还没有常数比例或空间占据下界。

短端口阻碍也在原临界立方格内具体实现。若实际删边图里两个
端口保留一条长度 `k` 的连接，其原 native 分量在半径 `r` 球内
的平均驻留至多 `C(tanh beta_c)^(-k)r`。相邻原源有一致正概率
的真正第一跳入完整盒事件，但条件驻留只有 `O(r)`。
将 MMS、红外界与 Duminil-Copin–Panis 的反射不等式拼合，自含
重建既有 `chi_r>=c r^(4/3)`，故该入口下驻留达到
`epsilon chi_r` 的概率至多 `C epsilon^(-1)r^(-1/3)`。

宏观分离原源也可通过概率至少 `exp[-C(R+r^2)]` 的合法外部记录
留下完整盒内的相邻端口法则。这个例子只排除逐记录一致的
susceptibility 驻留下界；它没有支付这些记录在宏观碰撞中的频率，
不能作为平均下界路线的反例。

NE25b 将上述已知 susceptibility 下界与 PE12 合并，另明确得到

\[
 B_R\ge\frac{c_f}{R^{5/3}\eta_R^2},\qquad
 R^{5/3}B_R\longrightarrow\infty.
 \tag{S40}
\]

这加强了原先记录的可衰减 Binder 下界，仍未得到正的尺度一致幅度。

## 第六批：真实删域的集体屏蔽、增长窗口与边界成本

### 22. 逐次原电流删除保留原源，却压低实际余域方差

[current-deletion-flow.md](../work/current-deletion-flow.md)，CD1–CD39。
完整读取并采用 Phase 1 GI3–GI5 的实际删除链和 GG7–GG8 的有限场
恒等式：每一步按当前自由余域的原两点权重抽取一条有源和一条
无源电流，删除其完整 marked 分量。源系数保留为原 `w` 的限制，
没有对余域重新归一化，也没有把后续分量当作原图中的独立分量。

对于当前余域 `D`，记 `v(D)=mu_D X_D^2`，
`K(D)=-kappa_(4,D)(X_D)`。继承的一步漂移为
`E(delta v|D)=K(D)/(2v(D))`。本批把 PE 的临界磁化比较统一应用到
每个真正自由余图：当 `v(D)>=4eta_R`，

\[
 K(D)\ge\frac{3v(D)^3}{8W_R^2\eta_R^2}.
 \tag{S41}
\]

它不要求余图处于自身临界点。由此对整个实际过程得到

\[
 E v_n\le4\eta_R+
       \frac{\Lambda_R}{n+\Lambda_R},
 \qquad \Lambda_R=\frac{16}{3}W_R^2\eta_R^2.
 \tag{S42}
\]

同时 PF 的原访问恒等式在每一步给直接删源协方差费用至多
`M_R^2`。因此明确步数 `N_R=ceil(W_R^2 eta_R)=o(W_R^2)` 满足

\[
 E\operatorname{Var}_{\mu_{D_{N_R}}}X_{D_{N_R}}
       \le C_f\eta_R,\qquad
 E q_{N_R}\le C_f\eta_R,\quad
 q_n=\sum_{i\notin D_n}w_i\mu(X_R\sigma_i).
 \tag{S43}
\]

删源观测放回原测度后仍有
`mu X_(D_n)^2>=1-2q_n`、`mu(X_R-X_(D_n))^2<=q_n`。
所以同一个随机余域以高概率几乎保留原探针，却通过真正删去交互
作用把自由域中的方差压低。其原源总系数移除比例也只有 `O(eta_R)`。

同一删域并集的纯交互作用压力
`J_(H,D)(t)=log mu_H exp(tX_D)-log mu_D exp(tX_D)` 在固定 `t=1`
已有 `J>=1/3` 的高概率下界。与下节的统一 pin 似然定理合并，
先生成该余域、再按保留源做普通独立 pins，其共同取正概率比以
高概率至多 `exp(-1/4)`。这里使用增长数量的当前分量之并集，
以及之后在保留源上的 pin 输入，不能代回单分量 PF/Binder 恒等式。

本批另直接读取一手 Camia–Jiang–Newman 的零场 Ursell 耦合单调性。
它使全部正偶阶累积量在每个删域上逐点下降。结合 GG 的同一个
解析恒等式，得每步损失的全阶相对矩
`E(delta^m|D) <= (2m+1)m! b_D^(m-1) E(delta|D)/3`，
其中 `b_D` 是最近 Lee–Yang 零点倒数的平方。
于是全历史可预测预算 `A_n=sum K(D_j)/(2v_j)` 满足

\[
 E\sup_n|(v_0-v_n)-A_n|^2\le\frac{40}{3}b_Hv_0,\qquad
 P(\max_j\delta_j\ge x)
 \le\frac{5v_0}{3b_H(e^{x/(2b_H)}-1)}.
 \tag{S44}
\]

`b_H<=sqrt(K_H/12)`。在 `B_R->0` 分支，整条自适应历史的最大
方差跳跃以高概率为 `O(sqrt(B_R)log(1/B_R))`。这不是分量直径
或体积上界。单步六阶关系已有 GG；新增的是所有阶相对控制、
全历史支付及 S41–S43 的临界集体屏蔽。
外盒先于源尺度耗尽；未假设完整无限体积分量有限。

### 23. 反向路径熵与多项式增长时间的实际补集似然

[pin-complement-scale.md](../work/pin-complement-scale.md)，PC1–PC33。
对普通 rate-`w_i` Poisson 过程 `Q` 与固定终点实际磁场记录 `P^[T]`，
完整路径密度仍为 PP 的
`dP/dQ=2^N mu(sigma_A=+) exp(-F(T))`。
本批在普通独立 law 下直接支付对数似然，得到反向熵

\[
 D(Q^{[T]}\Vert P^{[T]})
 \le T^3M_R/2+T^2\mathfrak b_R/4,\quad
 \mathfrak b_R=\sum_{i,j}w_iw_jG(i,j)^2.
 \tag{S45}
\]

对同一出生路径，令
`L(t)=log[2^|A_t| mu(sigma_(A_t)=+)]`、
`E_T=T^3M_R+T^2 bfrak_R`。Poisson 鞅、中心补偿积分、单调反向
熵漂移和重复访问修正给

\[
 E\sup_{t\le T}|L(t)-F(t)|
 \le3\sqrt{E_T}+E_T,\qquad
 E\sup_{t\le T}|L(t)-F(t)|^2\le16(E_T+E_T^2).
 \tag{S46}
\]

所有界统一于每个原系数的自由诱导子域。
完整读取 session-4 的 QD，采用其单分量似然分解及纯交互作用
压力 `J_C` 后，整个路径的 hard-pin survival 与 `exp(-2J_C(t))`
之差的 `L^1 sup` 至多
`TM_R+12sqrt(E_T)+4E_T+2T^2M_R^2`。它也允许在同一窗口任意
自适应取时；若取时依赖路径，比较值当然不再与路径独立。

因此 `T_R^3M_R+T_R^2 bfrak_R->0` 是明确的充分窗口；
粗原模型界允许 `T_R=o(R^(1/6))`。固定时间的全路径对数 `L^1`
误差是 `O(R^(-1/4))`。这去掉了 QD 原写法中的指数换算和网格
损失，并用同一时钟给普通 iid 所有前缀
`n<=floor(W_RT_R)` 的同步乘法似然比较。

PC33 也精确记录失败边界：在已知近满捕获时间
`T_R^cap=2W_Rsqrt(eta_R)`，这个充分预算至少为
`(3/2)eta_R^(-1/2)->infinity`。该发散不是实际熵或误差的下界。
固定时间的单分量交互作用正量仍未得到。

### 24. 完整外部揭示在真实平均中支付指数面积成本

[native-collision-bridge.md](../work/native-collision-bridge.md)，CB1–CB23。
对完整临界盒 `D=Lambda_r(z)`，揭示所有盒外及跨界奇边 `xi` 后，
实际内源是
`A_D=(S_ab cap D) triangle (partial xi cap D)`。
未标记背景分量的全部边界端口必须保留。

在一面选面积数量的顶点不交跨界 plaquette，给定其余边，各
cycle 的两种 parity 通道条件独立且概率有固定正下界。翻转使两个
内端口状态同时改变，故 `|A_D|>=cr^2` 以 `1-exp(-cr^2)` 概率
成立，统一于原源位置及重复标记。二分图有限能量和边界 T-join
分别给实际内多点相关的上下界，得到

\[
 P\!\left(cr^2\le\log[1/G_D(A_D)]\le Cr^2\right)
 \ge1-e^{-cr^2},\qquad
 e^{cr^2}\le E[1/G_D(A_D)]\le e^{Cr^2}.
 \tag{S47}
\]

原外部边缘确实含 `G_D(A_D)`；消去这个因子后，剩余未归一化
正测度的总质量精确等于 S47 的逆相关期望。因此“消去内源因子
后外部成本有界或仅为固定次多项式”的步骤在实际原模型中失败，
其问题不只来自罕见坏记录。

CB19–CB22 给了保留真实内核和所有附件端口的可累加短端口碰撞
剥离界，费用为 `C(s_R/B_R)C_R`；它没有证明这些事件覆盖碰撞。
取半径 `Ksqrt(log R)` 的小盒，`K` 充分大，在 `R^3` 窗内两条
原电流的每个完整外部揭示都以 `1-o(1)` 的原碰撞条件概率具有
至少 `c log R` 个全部内奇源。它们可大量来自未标记背景，不能
替代 marked 端口分离。

这一阻碍针对完整空间外部揭示。NE 的 first-target 只揭示部分
边，留下不同的两源核，S47 不反驳其已有逆续接估计。
可继续的方向是保留多点分子的完整比值，或减少揭示范围；
不把指数归一化成本误当成真实碰撞概率的下界。


### 25. 原 pin 协同的初始加速、全历史阻尼与实际反号

[pin-synergy-scale.md](../work/pin-synergy-scale.md)，SY1–SY41。
令原零场双 pin 方差协同
`s_ij=v_{i}+v_{j}-v_{i,j}-1`，
`d_ij^(4)=-kappa_4(X_R,X_R,sigma_i,sigma_j)`。准确二元条件化给

\[
 s_{ij}\le d_{ij}^{(4)},\qquad
 \sum_{i,j}w_iw_j|s_{ij}-d_{ij}^{(4)}|\le8M_R^2=o(B_R),
 \qquad -V_0''(0)=B_R(1+o(1)).
 \tag{S48}
\]

所以独立出生方差曲线实际先加速；协同正部测度也以相同的
相对精度保留原四阶亏损的 pin 对边缘。重复源按同一单 pin
处理，其对协同贡献为负。没有把起点 Taylor 式未经余项支付
延长到 `O(W_R)` 次访问。

任意正 pin 背景上，保留
`D_ij=(1+m_i)(1+m_j)+C_ij`，定义有符号第四驱动
`b_j(A)=sum_i w_i[-kappa_(4,mu_A)(X,X,sigma_i,sigma_j)]/D_ij`。
精确单 pin 更新给 `Delta_j K_0=b_j-e_j`，其中 `e_j>=0`，
且 `sum_j w_j e_j<=4M_R D_0(A)`。均值的增量实际次模，
所以平方回归率的全部下降恰为起点 `alpha_R<=M_R`。
沿普通原源 iid 列表得到

\[
 D_0(A_n)=\alpha_R+\sum_{k<n}b_{I_{k+1}}(A_k)-\mathcal R_n,
 \qquad \mathcal R_n\uparrow,\quad E\mathcal R_\infty\le5M_R.
 \tag{S49}
\]

这是整个无限列表及任意事后选取前缀的统一误差支付。
非线性率自身的阻尼期望至多 `4M_R`；四阶驱动仍保留真实符号。

进一步令真正不同位置的协同变化
`gamma_j(A)=sum_(i!=j) w_i[ell_i(A+j)-ell_i(A)]`。
删除已经 pin 的坐标造成的全部额外下降逐路径至多 `max_i w_i`。
利用第五批近满前缀 `L_R=ceil(4W_R^2 sqrt(eta_R))` 和离散方差
补偿鞅，在前 `2L_R` 次普通访问内，第四驱动和异点协同的正、负
总量均满足

\[
 \mathsf B_R^\pm,\ \mathsf S_R^\pm
 \ge(1-o_{\mathbb P}(1))\,W_R/L_R.
 \tag{S50}
\]

原稿 SY38 给出四个量的明确 `L^1` 下缺口界。
`(L_R/W_R)M_R->0`，故 S50 的尺度远大于已支付的全部阻尼。
最大 pin 占据概率趋零，且这些前缀上的原源平均自旋逐路径趋零。
因此原实际方差集合函数既非全局次模，也非全局超模；后续 pin
并不一直增强之前的作用。这里的反号发生在已知增长前缀，不是
固定时间的正驱动下界。

SY40–SY41 另给有限尺度残余方差界
`V_0(t)>=exp(-t^2-M_Rt)` 及 iid 计数版本。
固定倍数 `O(W_R)` 前缀不能消除全部方差的渐近后果，已明确
归到 GG12 与既有 IP 接口；它不排除消除一个固定正比例。


## 第七批结果

### 26. 四阶亏损支付整条电流删除历史及自适应磁场

[cascade-field-stability.md](../work/cascade-field-stability.md)，
CF1–CF37。Phase 1 GG22 已有的单步正六腿恒等式沿真正删除链
望远镜求和，得到新的全历史总账

\[
 K_H=\frac32E_0\sum_j\delta_j^2
       +\frac{45}{4}E_0\sum_{j:v_j>0}
                        \frac{\mathcal A_3(D_j)}{v_j}.
 \tag{S51}
\]

其中 `delta_j=v_j-v_(j+1)`，`A_3` 保持原完整六 ghost 腿
活动量的定义与归一化。因此
`E sum delta_j^2 <= 2K_H/3`，方差损失减去可预测预算的
`L^2 sup` 至多 `8K_H/3`，最大方差跳跃为
`O_P(sqrt(B_R))`。这严格加强 S44 的总误差阶数；不把方差
跳跃界当成分量体积或直径界。单步恒等式归属 GG，本批新增
完整适应历史的四阶支付。

在每一步抽当前分量之前，可以根据已有历史选择
`0 <= t_j <= T`，再使用当前实际自由余图上的有限场两腿 Palm
核。它以两腿分量数作 size bias，不能换成仅条件于该数非零的
均匀选取。若 `P_0,P_pi` 是零场和该策略的完整删除历史，
`b >= b_H`、`bT^2<1`，则

\[
 D(P_0\Vert P_\pi)
 \le\frac12\left[
 T^2\sqrt{2K_H/3}+
 \frac{K_HT^4}{12(1-bT^2)}\right]^2.
 \tag{S52}
\]

证明把实际压力跳跃写成二次损失加可求和的零场累积量余项；
后者逐路径总和至多 `KT^4/[12(1-bT^2)]`。不使用尚未证明的
逐删域 `Delta F <= t^2 Delta v/2`。没有候选策略数、历史长度
或外盒体积因子。

CF27a–CF27e 进一步把每个实际方差速率的指数等待时间加入历史：
零场速率为 `v(D)`，场速率为 `F_D''(t_j)`。等待时间似然中的
速率比恰与 Palm 分母抵消，同一个 S52 仍成立。这一时钟不同于
普通 pin 的 `W_R` 速率，未将两种实验混同。

在 `B_R->0` 分支、`T_R^4 B_R->0` 下，完整历史 TV 为
`O(T_R^2 sqrt(B_R))+O(T_R^4 B_R)=o(1)`，统一于上述策略。
因此 S43 的同一源保留、余域屏蔽事件及本批 SG 空间事件均可
转给这些实际有限场删除历史。它不能提前压缩分量数：若
`n_R B_R->0`，任意这样的策略在前 `n_R` 步损失固定比例
方差的概率仍趋零。原模型极限始终先固定源尺度、耗尽外盒。

### 27. 单个原分量的反馈选中分布与方差损失分布相对接近

[relative-complement-response.md](../work/relative-complement-response.md)，
RR1–RR41。对一个原 sourced-plus-vacuum 完整分量 `C`，写
`delta_C=v-v_D`、`bar delta=K/(2v)`、`Delta_C=F_H-F_D`。
从 CD13 的正系数展开抽取线性累积量下降项，得到
`E[U_m(H)-U_m(D)] <= U_(m+1)(H)/(2v)`。这给相对于真实平均
单分量损失的整个时间窗口比较：

\[
 E_Q\sup_{0<t\le T}
 \left|\frac{1-e^{-2\Delta_C(t)}}{t^2}-\delta_C\right|
 \le\bar\delta\,q(bT^2),\qquad
 q(r)=\frac{(5r-3r^2)/(1-r)^2+5r}{3}.
 \tag{S53}
\]

`q(r)<=4r` 于 `r<=1/8`。这是原完整实验上的密度误差，保留
任意端点、内部电流及空间标签；不只是总响应的标量展开。
当反馈质量为正，其归一化选中 law 与
`delta_C Q/bar delta` 的 TV 至多 `q(bT^2)`。

对同一限制源下的纯交互作用压力 `J_C`，直接源费用只增加
`2M^2` 的未归一化误差。PE12 支付

\[
 \frac{4M_R^2}{B_R}\le\frac{32A_f^2}{3}\eta_R^2\to0.
 \tag{S54}
\]

因此纯交互反馈的归一化标记 law 与原单分量方差损失选中 law
相差 `O(b_RT_R^2)+O_f(eta_R^2)`；所有归一化均明确要求正响应
质量。保守统一窗口同为 `T_R^4 B_R->0`，实际最近零点允许
时可用更长的 `b_RT_R^2->0` 窗口。
`bar delta<=3b` 同时说明这个窗口内的总质量可以趋零。

配对普通 pin 的均值偏差另有确定符号：
`0<=E_Q K_pin<=E_(P_D) K_pin<=J_D`。但相对 `o(B)` 的
完整 pin 误差仍未支付。RR40–RR41 保留了具体失败记录：
二次 Poisson proxy 的共享一个 pin 的方差项，通用原行界仅给
`O(MB)`；转为 `L^1` 是 `O(sqrt(MB))`，不能由
`M^2/B->0` 推出 `o(B)`。这是所用上界的局限，不是实际误差
下界，也未把二次 proxy 识别为完整 log likelihood。

### 28. 集体屏蔽迫使多数介观盒中的原条件源碰撞

[native-screening-geometry.md](../work/native-screening-geometry.md)，
SG1–SG26。固定正源核心，在其中取互不相交的小盒 `A_j`，
局部限制源为 `g_j=f_R 1_(A_j)`。其原单有源电流奇边 law
精确等于原全局 law 条件于两源均在 `A_j`，没有改成独立均匀点。

先采用既有 native vacancy 因子化及原完整记录退出控制，得到
任意实际删集 `U` 的局部自由余域下比较

\[
 \frac{V_{H\setminus U}(g_j)}{V_H(g_j)}
 \ge\left[1-e_M-
 C_f\frac{\chi_\ell}{\ell^3}
 \mathcal H_\infty^2(U\cap\Lambda_{M\ell}(z_j))\right]_+.
 \tag{S55}
\]

没有揭示探测电流的完整外部奇边；故不会产生 S47 的完整外揭示
多端口逆归一化成本。所有未标记奇边背景仍在原法则中。

对第六批实际 `U=H minus D_(N_R)`，在同一个余域上把局部
方差求和。令 `ell=ceil(R eta_R^alpha)`、`0<alpha<1/2`，
则坏盒期望比例为 `O_f(eta_R^(1-2alpha))`。每个好盒在精确
原条件源 law 下，探测分量以至少 `3/4` 的概率碰到
`U cap Lambda_(M_0 ell)(z_j)`，且两个物理源均未被删除；
相应局部二维内容至少 `c_f ell^3/chi_ell`。
指数范围使用 ADC Theorem 5.6 的滑动红外界，未假设临界幂律。

对局部真实源质量求和还精确消去归一化，原全局 law 下该局部
相交总质量至少 `c_f chi_ell/chi_R-C_f eta_R`。条件于两源在
同一网格盒，相交概率至少
`1-e_M-C_f eta_R chi_R/chi_ell`；该条件事件的原质量可以趋零。

同一删集在正源核心中顶点密度只有 `O_f(eta_R)`，其
`C ell` 邻域却覆盖核心除趋零体积分数以外的所有点。还有
无需对中心作并集计费的确定性空洞界及其概率后果：

\[
 U\cap\Lambda_r(z)=\varnothing
 \ \Longrightarrow\ v(D)\ge c_f(r/R)^5,\qquad
 P(\text{正核心存在半径 }hR\text{ 的空洞})
 \le C_f\eta_Rh^{-5}.
 \tag{S56}
\]

这些是增长分量并集的真实空间下界。局部内容不直接相加为
Green 容量，也未证明存在拓扑分隔面或某一个分量承担固定比例
的局部相交。CF30 可传递这些同一历史事件，不改变它们的对象。

### 29. 原四阶驱动的起始窗口与普通 O(W) 前缀的纯响应下界

[pin-driver-onset.md](../work/pin-driver-onset.md)，PO1–PO30。
一手 Lebowitz 正场上界给
`kappa_4(X,X,sigma_i,sigma_j)<=2(m_i k_j+m_j k_i)`，
其中 `k_i=-kappa_3(X,X,sigma_i)>=0`。因此负四阶驱动由
已经存在的第三响应支付，并有
`G_0 K_0>=-(4m+4M)K_0-2M^2`。

另在**仍然零场**的 ghost 扩展图中增加正耦合，再取硬 pin 极限，
CJN 保留原四阶亏损。完整展开所有条件均值项后得到

\[
 \mathcal B(A)\ge B/4-4m_AK_0(A)-2m_A^4,\qquad
 \mathcal G_0K_0(A)
 \ge B/4-2m_A^4-(4m_A+4M)K_0(A)-2M^2.
 \tag{S57}
\]

没有在正场本身使用零场高阶单调性。转向门槛针对完整原源收缩的
`Bscr` 与生成元漂移，不针对每个到达位置的 `b_j`。
当 `m_A<=a_* sqrt(B)` 时它们仍为正；在更长均值窗口中，
若收缩驱动转为非正，必已有相应大小的 `K_0`。

沿普通原源 iid 列表，逐路径 `m_(A_n)<=nM`。定义
`I_R(n)=E sum_(j<n) zeta_(I_(j+1))(A_j)`，它是纯非线性
方差损失，无形成概率或响应偏置。实际递推给

\[
 n_{0,R}=\left\lfloor\frac{B_R^{1/4}}{16M_R}\right\rfloor\to\infty,
 \qquad n_{0,R}\le W_R/8,\qquad
 E K_0(A_n)\ge\frac{B_Rn}{16W_R}\quad(1\le n\le n_{0,R}),
 \quad \mathscr I_R(n_{0,R})\ge c_fB_R^{3/2}.
 \tag{S58}
\]

这是起点 Binder 导数的真实增长前缀延长，未把两次 pin Taylor
式未经余项支付地叠加。用已支付的负驱动界继续传播种子响应，
在原 `ceil(W_R)` 前缀得到

\[
 \boxed{\quad
 \mathscr I_R(\lceil W_R\rceil)
 \ge c_f\min\{B_R^{5/4},\,B_R^{5/2}/M_R^2\},\qquad
 W_R^3\mathscr I_R(\lceil W_R\rceil)\to\infty.
 \quad}
 \tag{S59}
\]

这是纯非线性质量的直接下界，不另减 `O(M_R)` 回归误差。
但在 `B_R->0` 分支上仍可衰减。S57 的 `2m_A^4` 是当前
延长强迫的真实限制；不能删除它，也不能用带负 ghost 系数的
中心化源超出正权 CJN 收缩范围。

## 第八批结果

### 30. 原方差损失加权下的直接 pin 命中成本

[mixed-current-budget.md](../work/mixed-current-budget.md)，MC1–MC15。
保持原 source-weighted sourced-plus-vacuum 完整分量 law Q，令
\(D=H\setminus C\)、\(\delta_C=v-v_D\)，并将余域源行在被删顶点
延拓为零。记
\(c_i=\mu_H(X\sigma_i)\)、\(r_i(C)=c_i-c_i^D\)、
\(u_i=-\kappa_4(X,X,X,\sigma_i)\)。两变量原电流恒等式与
\(\sigma_i^2=1\) 的重复槽计算给

\[
 E_Qr_i=\frac{u_i}{2v},\qquad
 \boxed{E_Qr_i^2+E_Q[\delta_C\mathbf1_{\{i\in C\}}]
              =\frac{c_i u_i}{v}.}
 \tag{S60}
\]

其六阶输入在稿内逐项推导：
\(\kappa_6(X,X,X,X,\sigma_i,\sigma_i)=8c_i u_i\)。
不用正场四阶符号，也没有另加真空电流。以原源收缩后，

\[
 E_Q\sum_iw_i r_i^2+E_Q[\delta_Cs_C]
   =\frac1v\sum_iw_i c_i u_i
   \le2M\bar\delta,\qquad
 s_C=\sum_{i\in C}w_i,\quad \bar\delta=K/(2v).
 \tag{S61}
\]

因此损失选中 law \(\delta_CQ/\bar\delta\) 下的源质量均值至多为
\(2M\)。普通 Poisson pins 避免 C 的相对损失至多
\(2tM\bar\delta\)，N 个普通 iid visits 的对应损失至多
\(2NM\bar\delta/W\)。在固定归一化时间或 \(N=O(W_R)\) 内，
两者都是 \(o(B_R)\)，即使 \(B_R\to0\)。
这支付了以往粗略 \(\mathbb E s_C\) 估计留下的绝对误差。
行平方本身仍只得到 \(O(M_RB_R)\) 量级；没有把其平方根冒充
\(o(B_R)\)，后续下比较不需要那个更强的全标签 L1 结论。

### 31. 真实外场记录单调夹住普通 pin 的纯补集反馈

[relative-pin-transport.md](../work/relative-pin-transport.md)，RP1–RP33。
对任意实际自由补集 D，在 H 与 D 上都只用同一限制源
\(w\mathbf1_D\)。令 \(J_D(t)\) 为两图的纯相互作用压力差，
\(R_D(A)=\mu_D(A+)/\mu_H(A+)\)。增加 plus pins 时 R 递减。
固定终时的真实外场记录，其到达强度在 \(w_i\) 与 \(2w_i\)
之间；保留重复访问的候选时钟耦合给
\(Q_t^D\preceq P_{H,t}^D\preceq Q_{2t}^D\)，且精确地
\(\mathbb E_{P_{H,t}^D}R_D=e^{-J_D(t)}\)。从而

\[
 \boxed{1-e^{-J_D(t/2)}
 \le E_{Q_t^D}(1-R_D^2)
 \le1-e^{-2J_D(t)}.}
 \tag{S62}
\]

这对每个有限自由图和所有非负 t 成立。它比较同一个 pin 事件的
跨域概率比，不要求分别近似两个 log likelihood。
回到一个原分量 C，全原源 pins 的纯反馈是
\(\mathcal H(C,A)=\mathbf1_{\{A\cap C=\varnothing\}}(1-R_D(A)^2)\)。
Poisson 情形精确多一个 \(e^{-ts_C}\)；S61 支付其相对成本。
结合第七批 RR 的相对软反馈误差，得到

\[
 \mathcal F_{\rm P}(t):=E\mathcal H(C,A_t)
 \ge\frac{t^2\bar\delta}{8}
       [1-2tM-q(bt^2/4)-4vM^2/K].
 \tag{S63}
\]

这里 b 为原源最近 Lee–Yang 零点的逆平方，q 沿用 RR2。
同样给出任意原电流标签的单边缺失质量界，未声称全变差趋同。
对恰好 \(N_R=\lceil W_R\rceil\) 个 iid visits，先条件于避免 C，
再只对 D 内的递增函数去 Poisson 化；尾项
\(\exp[-(\log2-1/2)W_R]\) 在除以 \(B_R\) 后仍趋零。
原临界源因此满足

\[
 \liminf_R\liminf_H\frac{\mathcal F_{{\rm P},H,R}(1)}{B_R}
   \ge\frac{1-1/\sqrt6}{16}>\frac1{32},\qquad
 \liminf_R\liminf_H
   \frac{\mathcal F_{{\rm iid},H,R}(\lceil W_R\rceil)}{B_R}
   \ge\frac{1-1/(4\sqrt6)}{64}>\frac1{128}.
 \tag{S64}
\]

外盒极限先于尺度极限。Poisson 纯反馈同时有上界
\(\mathcal F_{\rm P}(t)\le t^2K/(2v)\)。
上述均为原一个完整分量与独立 pins 的真实贡献，而非把分量
改按已归一化响应 law 抽样后省略其总质量。
RP30–RP31 还允许最近零点时间 \(T_R=c/\sqrt{b_R}\)，
\(0<c\le1/2\)：由 \(B_R\le6b_R\) 与 \(M_R^2/B_R\to0\)，
仍有 \(T_RM_R\to0\)，得到该时间及相应 iid 前缀的
\(c'B_R/b_R\) 下界。若另有未证明的 \(b_R\asymp B_R\)，
这给增长时间上的固定响应；它没有把时间降为固定常数。

### 32. 残余电流首次命中逐路径支付全部回归损失

[pin-forcing-persistence.md](../work/pin-forcing-persistence.md)，
FP10–FP20。对于一个确定 plus-pin 历史 A，保留已由 PF/CS 给出的
原分量存活子测度
\[
 \lambda_A(dC)
 =v\,\mathbf1_{\{A\cap C=\varnothing\}}R_D(A)^2Q(dC),
 \qquad \lambda_A(1)=v_A.
\]
它不是在条件图里重抽一个零场分量。对额外单点软场逐项比较
二次系数，得到新的精确正分解

\[
 \boxed{\lambda_A(i\in C)
 =d_i(A)^2+
   \int\bigl[
      \mathbf1_{\{i\notin C\}}m_i^{D,A}-m_i^A
       \bigr]^2\,d\lambda_A(C)
 \ge d_i(A)^2\ge\delta_i(A)^2.}
 \tag{S65}
\]

其中 \(\delta_i=d_i/(1+m_i)\) 是该步条件均值增量，不能与上节
的整分量方差损失 \(\delta_C\) 混同。沿任意确定次序，一个 C 只在
首次命中时支付残余权重；其权重至多原权重。因此

\[
 \sum_{j<n}\delta_{I_{j+1}}(A_j)^2
 \le vQ(C\cap A_n\ne\varnothing),\qquad
 \boxed{\sum_{j<n}\zeta_{I_{j+1}}(A_j)
       \ge vE_Q\mathcal H(C,A_n).}
 \tag{S66}
\]

最后一式是纯非线性响应与纯补集反馈之间的逐路径正桥，保留
重复 visits。这里先证明确定记录的不等式，再按普通 iid 记录
平均，不把有偏形成历史当成独立历史。S64 因而真正提高 S59：

\[
 \boxed{
 \liminf_{R\to\infty}
 \frac{\mathscr I_R(\lceil W_R\rceil)}{B_R}
 \ge\frac{1-1/(4\sqrt6)}{64}>\frac1{128}.}
 \tag{S67}
\]

普通 Poisson 时间一的纯非线性累计预算也有大于 \(B_R/32\)
的最终下界。回归由原首次命中质量逐路径支付，没有从 \(cB_R\)
中再扣除 \(\mathbb E\sum\delta_i^2=O(M_R)\)。
这跨过了 S59 的幂次损失；其正数仍乘着可能消失的 \(B_R\)。

同稿 FP24–FP30 给另一条独立的前向估计。零场 ghost 图的
fixed-pair 四阶矩阵允许只在前两槽放
\(X-m_A\sigma_g\)，并准确支付原生成元中的平方回归阻尼。
令 \(p_A=\sum_iw_i m_i/(1+m_i)\le m_A\)，则

\[
 \mathcal G_0K_0=\mathcal Q-\mathcal D,\qquad
 \mathcal Q\ge0,\qquad
 0\le\mathcal D\le(2p_A+4M)K_0,\qquad
 \mathcal G_0K_0\ge-(2m_A+4M)K_0.
 \tag{S67a}
\]

没有加性 \(M^2\) 项，已产生的响应率在固定归一化时间窗内
可保留固定比例。signed 使用来自 fixed-pair PSD 的明确槽位，
不是对该补偿源使用 CJN，也不声称 \(\mathcal Q\) 自动保留
原 Binder 的正强迫。该独立估计不作为 S67 的前提。

### 33. 原 native 首命中由真实历史的方差损失支付

[native-hit-attribution.md](../work/native-hit-attribution.md)，
HA1–HA35。另取一个与实际删除历史独立的原 H 奇边探测分量，
保留其原源配对、完整内部记录和未标记背景。对于非负探测源 g，
令 \(\tau_g\) 是它首次碰到被删并集的步数，\(\mathcal F_j\)
是第 j 步抽取前的真实历史。证明在尚未命中时，原 H 中的
未归一化 inside-record 逐记录被真实 \(D_j\) 上的原核支配。
结合旧 NA 的 native–augmented 混合碰撞上界，得到

\[
 P(\tau_g=j+1\mid\mathcal F_j)
 \le \frac{2}{V_H(g)}
 E[V_{D_j}(g)-V_{D_{j+1}}(g)\mid\mathcal F_j].
 \tag{S68}
\]

没有把后续分量当作 H 中独立样本。对任何仅由删除历史决定的
有界停止时刻 T，与旧 vacancy 下界合并可得

\[
 \ell_g(T)\le P(C_g^{\rm odd}\cap U_T\ne\varnothing)
       \le\min\{1,2\ell_g(T)\},\qquad
 \ell_g(T)=1-\frac{EV_{D_T}(g)}{V_H(g)}.
 \tag{S69}
\]

若 g 是删除过程的原源，并只在每次抽取前决定是否选择该步，
预期选中次数不超过 k，则 CF 的整历史平方预算支付

\[
 P(\hbox{首次命中落在被选步骤})
 \le\frac{2}{v_H}\sqrt{\frac{2kK_H}{3}}.
 \tag{S70}
\]

允许跳过任意多步，甚至查看任意长的既往删除历史；条件是选择
在当前分量抽出前可测。全历史之后的选择另有明确的相对熵代价：
若捕获质量为 p，参考预测质量为 \(q\le C\sqrt{kB_R}\)，则
选择信息至少 \(p\log(p/q)-p\)。因此不能把 S70 无成本扩张到
事后选出的最佳分量，也未声称控制后续重访同一个探测簇。

对互不交的源盒限制 \(g_\ell=w\mathbf1_{A_\ell}\)，真实局部
方差损失之和逐步至多全源损失。条件于两原源同处一盒，
总归一化质量 \(p_\ell\asymp\chi_\ell/\chi_R\) 保持显式。
策略不读源盒标签时上界为
\(C\sqrt{kB_R}/p_\ell\)；先知道盒标签且每个标签预期最多选 k 步时，
上界为 \(C\sqrt{JkB_R}/p_\ell\)，其中 \(J\asymp(R/\ell)^3\)。
均未允许策略查看探测分量内部或其精确端点后免费保留同一界。

在假设 \(B_R\to0\) 的分支，取
\(\ell/R\asymp\max\{\eta_R^\alpha,B_R^\beta\}\)，
\(0<\alpha<1/2\)。S55 的局部高命中仍成立，且
\(p_\ell\ge cB_R^{2\beta}\)。
不读盒标签时 \(\beta<1/4\) 就迫使正首命中捕获所需候选数至少为
\(cB_R^{4\beta-1}\to\infty\)；读盒标签时取 \(\beta<1/7\)，
相应门槛为 \(cB_R^{7\beta-1}\to\infty\)。
这把集体屏蔽与有限候选之间的差距落实到原实验和明确尺度，
没有将这种差距当作 Binder 亏损不能消失的证明。

## 第九批：完整标记相对比较与全部重访的方差时钟

### 34. 方差损失选择精确恢复原 current 分量

[current-occupation-law.md](../work/current-occupation-law.md)，CO1–CO20。
对实际零场 sourced-plus-vacuum 删除链，令
`D_j=D_(j-1)\C_j`、`v_j=mu_(D_j) X_(D_j)^2`、
`delta_j=v_(j-1)-v_j`。保留的记录 `rho_j` 包含有序源对、完整
分量及两份内部整数 current。每步仍从当时真实自由余域抽样。

冻结 GI15 的正双分量 activity 交换允许乘任意固定非负记录函数
F。把交换等式望远镜求和得到

\[
 E\sum_j\delta_jF(\rho_j)=v_0E_{Q_H}F,
 \qquad
 E\sum_{j\le T}\delta_jF(\rho_j)
 +E[v_T E_{Q_{D_T}}F]=v_0E_{Q_H}F.
 \tag{S71}
\]

第二式对删除历史停止时刻成立；有界有符号 F 由线性延拓。
因此条件于完整历史，按 `delta_j/v_0` 选择一步，所选内部记录
恰为原 `Q_H`。等价地，独立取 `U` 在 `(0,v_0)` 均匀，选择
方差首次越过 U 的一步。这个精确 law 保留源对和全部内部计数。
原图未使用的外部两份零源 current 可以在选定 C 后，按原
`H\C` 重新抽取；此前删除记录不能充当该外部 law。

取顶点 visit 函数还给
`E sum_j delta_j 1_(x in C_j)=c_x(H)^2`，源权 occupation 总量
为 `sum_x w_x c_x(H)^2<=M v_0`。任意独立 native 探测簇可以
先条件化后使用 S71，因此该式支付所有命中，包括首命中之后的
重访。它不是对每个历史分量逐一宣称原 law。

同一完整三变量 current 恒等式还给物理键 `e={x,y}` 的热响应
预算。令 `h_e(D)=partial_(J_e) v_D`、
`ell_e(D)=partial_(J_e)(-kappa_4(X_D))>=0`，端点删除后这些键量
置零。保留混合矩的全部交叉项可得

\[
 E\sum_j\delta_j\,[G_{D_{j-1}}(x,y)-G_{D_j}(x,y)]
 +\frac14E\sum_j\frac{\ell_e(D_{j-1})}{v_{j-1}}
 =c_x(H)c_y(H)+\frac12h_e(H)
 \le2c_x(H)c_y(H).
 \tag{S72}
\]

两项非负。CJN 只用于零场各实际自由余域的键导数符号；没有
假定 `h_e` 在删除下逐点单调。对于端点位于正源支撑的固定有限
键集，完整历史热四阶响应因而是 `O(M_R^2)=o(B_R)`。
这不能无成本求和到增长数量的键，也不支付依历史挑选最优键。
有界自适应磁场引导后，S71 的选择 law 由 CF 的完整历史 TV
收缩控制；该一般误差是绝对量，未承诺相对于 B 消失。

### 35. 普通 pin 的相对差额闭合与实际生产的位置分离

[pin-production-measure.md](../work/pin-production-measure.md)，PM1–PM33。
令 `I(t)=int_0^t E K_0(A_s) ds` 为原普通 Poisson pin 的累计
纯非线性预算，`Phi(t)` 为以方差单位计的终点纯补集反馈，
`alpha=sum_i w_i c_i^2<=Mv`。原 SY14 增量先给
`0<=-G_0 a_0<=2M K_0+4M a_0`，再与 FP 的精确非负差额
合并。因此在 `2Mt<1` 时

\[
 \Phi(t)\le\mathscr I(t)
 \le\frac{(K/2+2M\alpha)t^2}{1-2Mt},\qquad
 0\le\frac{\mathscr I(t)-\Phi(t)}{Kt^2}
 \le\frac{Mt+2M\alpha/K}{1-2Mt}.
 \tag{S73}
\]

误差来自两个回归阶量的差，未分别舍弃成可能大于 K 的 `Mt`。
恰好 N 次普通 iid 访问也有离散式；只对随访问计数单调的累计
非线性预算 Poissonize，Chernoff 尾进入乘性分母，不留下
`tail/K` 的附加误差。

原源族已有 `M_R^2/B_R->0`。故 `t_R M_R->0` 时，按先固定
源耗尽外盒的次序，

\[
 \mathscr I_R^0(t_R)
 \le(\tfrac12+o(1))B_Rt_R^2,\qquad
 \mathscr I_R^0(t_R)-\Phi_R^0(t_R)=o(B_Rt_R^2).
 \tag{S74}
\]

其中完整 current 一侧按 PM14 的有序外盒极限理解。固定时间一
及 `N_R=ceil(W_R)` 的 iid 前缀，差额为
`O(B_R M_R+M_R^2)=o(B_R)`。与 S67 的下界相配，固定窗口
捕获的纯响应和纯反馈均为原 Binder 量级。

实际正生产另定义为真实对称响应率增量的正部：
`p_ij(A)=[(Delta_j zeta_i+Delta_i zeta_j)/2]_+`。
它在重复位置和已有 pin 的位置均不产生正质量。FP 的补偿矩阵
逐项支配 p，但没有将补偿正项全部混称实际生产。Poisson Mecke
保留随机磁化与响应率的相关性，给
`(1+2Mt)k'(t)>=-(2MWt+4M)k(t)`。由此支付固定窗响应率尖峰
及全部正生产，得到对每个固定 `T>0`

\[
 c_{f,T}B_R\le
 \mathcal P_R(T):=
 \int_0^T\sum_{ij}w_iw_j E p_{ij}(A_t)\,dt
 \le C_{f,T}B_R.
 \tag{S75}
\]

在原零场 ghost 图仅对非负 X 使用配对上界，并保留均值项的
准确相消，可得生产位置边缘
`P_T(i,j)<=L_T (w_i c_i)(w_j c_j)`，其中
`L_T=2T+(4/3)vT^3+2MT^2`。其归一化生产概率满足

\[
 E_{\widehat{\mathsf P}_{R,T}}G(i,j)
 \le C_{f,T}\frac{M_R^2}{B_R}\to0,\qquad
 \widehat{\mathsf P}_{R,T}
   (\|i-j\|_\infty\le\lfloor\chi_R^{1/3}\rfloor)
 \le C_{f,T}\eta_R^2\to0.
 \tag{S76}
\]

第二式用既有原源边缘 `sup_i w_i c_i<=C_f R^(-3)` 与 PE 的
`B_R>=c_f chi_R/(R^3 eta_R^2)`。这是实际动态生产的介观分离；
没有证明指定分离宏观盒的正质量，也没有从正生产推出额外幅度。

### 36. 保留正确三源张量的完整 marked lift

[marked-pin-lift.md](../work/marked-pin-lift.md)，ML1–ML27。
逐原源对 `(x,y)` 保留 CS/PF 的正残余 measure
`lambda_A^(xy)=G_xy 1_(C avoids A) R_A^2 Q^(xy)`。
一个额外单点软场的二次系数直接给

\[
 \lambda_A^{xy}(k\in C)
 =C^A_{xk}C^A_{yk}
 +\int[\mathbf1_{\{k\notin C\}}m_k^{D,A}-m_k^{H,A}]^2
          \,d\lambda_A^{xy}.
 \tag{S77}
\]

这是每个 `(x,y,k)` 的正恒等式，不是从 PSD 推断非对角符号。
在原 CS 停止实验中，保留所有非命中停止，只在直接命中部分
按 ML8 拒绝回归量。得到的正 lift `L` 投影后恰为真实
`w_x w_y [-kappa_3(sigma_x,sigma_y,sigma_k)]/(v(1+m_k))`
三源响应。完整 current、初始源对、全部普通 pin 输入、停止
计数、第三到达位置及指数阈值都保留；Poisson 版本还保留到达
时刻。该 lift 与 CS 原统一 thinning 的物理三源边缘相同，
其完整 current 条件 law 一般不同。

令 `P` 为原停止实验在终点 pin 集避免 C 时的限制，则

\[
 \mathsf P=\mathbf1_{\{C\cap A_{\rm terminal}=\varnothing\}}
              \mathsf L\le\mathsf L,\qquad
 v\|\mathsf L-\mathsf P\|_{\rm var}=\mathscr I-\Phi,
 \qquad
 d_{\rm TV}(\widehat{\mathsf L},\widehat{\mathsf P})
       =\frac{\mathscr I-\Phi}{\mathscr I}.
 \tag{S78}
\]

因此 S73–S74 和 S67 把时间一或 `ceil(W_R)` 前缀的完整 marked
variation 支付为 `o(B_R)`，normalized TV 为
`O(M_R+M_R^2/B_R)->0`。任意有界 current、源对、第三位置和
历史标签同时保留。此结论关闭的是新的实际正 lift 与终点纯
反馈之间的接口；不把 RP 的倍率二夹逼变成 pin 与软场等量。

原 `delta_C` 偏置分量的初始源对边缘也精确为

\[
 \nu_\delta(x,y)
 =\frac{w_xw_y[-\kappa_{4,H}(X,X,\sigma_x,\sigma_y)]}{K}.
 \tag{S79}
\]

若任意非负 pair mask 保留此分布至少固定比例 `beta>0`，
ML21 给真实早期三源响应至少 `c beta^2 B_R`；在该 mask 后
条件化，完整 TV 误差只增加 `beta^(-2)`。mask 不必为秩一
或 PSD。该结论没有代替指定宏观盒质量的证明，第三到达位置
也不能与另抽的四点亏损辅助标记混同。

### 37. 全部重访的原时钟预算、返回势与后选费用

[native-revisit-budget.md](../work/native-revisit-budget.md)，NR1–NR25。
独立抽原图原源的 native 奇边分量 S，保持整条实际零场删除链。
令 `omega_j=delta_j/v_0`、`B_H=K_H/v_0^2`。
S71 对固定目标 S 条件化，再用冻结 native–augmented 比较，给

\[
 E\sum_j\omega_j\mathbf1_{\{S\cap C_j\ne\varnothing\}}
 =\theta_H^{\rm na},\qquad
 \frac{B_H}{2}\le\theta_H^{\rm na}
       \le B_H-\frac{B_H^2}{4}.
 \tag{S80}
\]

它控制所有命中和后续重访。把每步表示为长度 omega_j 的方差
时钟区间，则所有接触区间的总长度均值与 B 同阶；并有
`P(存在被命中且 omega_j>=a 的分量)<=B_H/a`。
未加权命中次数可以很大。没有把被删除后的 S 片段重抽为余域
的两源 native 法则，也不需要省掉未知多端口分母。

令 `h_D(S)=Q_D^(aug)(C intersects S)`，
`Psi_n=(v_n/v_0) h_(D_n)(S)`。完整 S 可从时间零进入初始信息，
真实下一步删除核仍不改变。S71 的局部式给

\[
 \Psi_n+\sum_{j\le n}\omega_j
       \mathbf1_{\{S\cap C_j\ne\varnothing\}}
 \quad\hbox{是有界 martingale},\qquad
 P(\exists\hbox{ 所选命中且 }v_{j-1}\ge\varepsilon v_0)
       \le\frac{k\theta_H^{\rm na}}{\varepsilon}
       \le\frac{kB_H}{\varepsilon}.
 \tag{S81}
\]

后一个结论要求路径上至多 k 个候选，并在抽取当前分量之前
选择。它允许读取 S 及全部既往记录，且覆盖已有首命中后的
任何返回。证明使用 `J-1` 在扩大过滤信息中的可选停止。
只有候选数量期望上界时，准确替代界为
`2 sqrt(k theta_H^(na)/epsilon)`。
这些界不能删除剩余方差比例 epsilon；近耗尽阶段仍可能有强
返回。首次命中的累计时钟分布另有
`t<=F_H(t)<=min(1,2t+2 sqrt(2B_H/3))` 及积分超额 `<=2B_H/3`，
只作 CDF 比较，不宣称有界密度或无原子。

全历史后的选择核 `pi_j` 必须与同一历史的 `omega_j` 比较。
两实验保留相同未选历史及独立原 S，完整条件相对熵为

\[
 \mathcal I_\pi
 =E\sum_j\pi_j\log\frac{\pi_j}{\omega_j}
 \ge\operatorname{kl}(p\Vert\theta_H^{\rm na})
 \ge p\log\frac{p}{B_H}-p,
 \tag{S82}
\]

其中 p 是所选分量命中 S 的概率。若逐历史 `pi_j<=L omega_j`，
则 `p<=L B_H`。这是真正任意次命中的后选费用；可读取 S，但
须计入联合选择成本。正捕获比例在 `B_H->0` 时至少要求
`log(1/B_H)` 量级的信息，有限列表不自动使该费用小。

原源对条件于同处若干互不交源盒时，保留其实际质量
`p_box=sum_l V_H(w 1_(A_l))/v_0`。相同原参考实验满足

\[
 \theta_{\rm box}\le\frac{B_H}{p_{\rm box}},\qquad
 P_{\rm box}(\exists\hbox{ 所选命中且 }v_{j-1}\ge\varepsilon v_0)
       \le\frac{kB_H}{\varepsilon p_{\rm box}},\qquad
 \mathcal I_{\pi,\rm box}
       \ge p\log\frac{p\,p_{\rm box}}{B_H}-p.
 \tag{S83}
\]

盒标签可以进入初始独立信息，没有另乘盒数；代价是明确的
路径候选预算、epsilon 或完整 KL，不能替代 HA 的不同预算。
在 `ell/R=max(eta_R^alpha,B_R^beta)`、
`0<alpha<1/2, 0<beta<1/2` 的亏损消失分支，
`p_ell>=c(ell/R)^2`，所以 `B_R/p_ell->0`。
NR20–NR22 将这些界与既有高概率局部碰撞组合：全部接触都落在
很短的方差区间；固定数目预测候选若要捕获正质量的任意次接触，
其贡献必须移到 `v/v_0=o(1)` 的末端。
仍未排除末端少数分量碰到很多此前已被首触的 native 分量，
也未找到后选信息成本可控的几何压缩。

## 第十批：单历史集中、真实三源几何与极晚返回

### 38. 完整删除历史的源对 occupation 自平均

[source-occupation-concentration.md](../work/source-occupation-concentration.md)，SO1–SO19。
对真实删除链，写 `omega_j=delta_j/v_0`，并在原有序源对空间定义
`mu_n=sum_(j<=n) omega_j delta_((a_j,b_j))`。
实际余域的未归一化源对 measure 是
`q_D(a,b)=w_a w_b G_D(a,b)/v_0`，缺失端点补零。
则 `lambda_n=q_H-q_(D_n)` 与 mu_n 都是质量
`1-v_n/v_0` 的正 measure。

任意非负 pair mask 的两点质量在删除下逐点单调，单次下降至多
delta_j。这是 CO 一般 current 测试函数未有的额外输入。
CO 补偿 martingale 与 CF 的 `E sum delta_j²<=2K_H/3` 给

\[
 E|\mu_m(f)-q_H(f)|^2\le\frac23B_H,\qquad
 E\max_{n\le m}|\mu_n(f)-\lambda_n(f)|^2\le\frac83B_H,
 \quad 0\le f\le1,\quad B_H=K_H/v_0^2.
 \tag{S84}
\]

这里 m 是源耗尽时补齐的确定终点。任意 q 个 cells 的源对分区
还满足总方差 trace `<=4B_H/3`，而非逐格误差相加成 q 倍。
条件于整条内部记录历史 H，按 omega 选择一步但丢掉所选编号，
只保留其分区标签 L，则

\[
 d_{\rm TV}\bigl(\operatorname{Law}(\mathcal H,L),
       \operatorname{Law}(\mathcal H)\otimes q_H^{\mathcal P}\bigr)
 \le\sqrt{qB_H/3}.
 \tag{S85}
\]

若各非零 cell 的原概率至少 beta，还给
`I(H;L)<=4B_H/(3 beta)`；r 次独立方差级别选择与 r 个独立原
粗标签的完整联合 KL 至多 `4rB_H/(3 beta)`。这些结论允许
任意完整历史事件，但不保留选择编号或选择时的方差级别。
它们也不把 full component 的条件 law 变成独立原 law。

用同一分区 trace 作 dyadic 空间求和，原位置除以 R 后得到

\[
 \left(E\max_n W_1(\mu_n^{\rm pair},\lambda_n^{\rm pair})^2
       \right)^{1/2}\le C_fB_H^{1/6},\qquad
 \left(E\max_n W_1(\mu_n^{\rm end},\lambda_n^{\rm end})^2
       \right)^{1/2}\le C_fB_H^{1/3}.
 \tag{S86}
\]

终点 reference 分别是原两点源对 law 和原单端 `w_x c_x/v_0`。
无需假设该 reference 已有唯一连续极限。uniform prefix 则
跟随真实随机余域的 correlation-loss measure，未擅自换成
确定空间 profile。上述误差不是相对于 B 的小误差，也不适用于
缺少逐点单调性的任意 current 几何事件。

### 39. 三个真实响应位置一起获得相对空间剥离

[three-source-response-geometry.md](../work/three-source-response-geometry.md)，TG1–TG22。
在正 pin 背景，零场 ghost 四点配对界减去两侧相同的秩一项，给
`-kappa_3(i,j,k)<=2 min(m_i C_jk,m_j C_ik,m_k C_ij)`。
普通输入下的原均值预算 `E m_i(A_t)<=t c_i` 因而控制所有
三种两坐标投影；第三位置始终是实际 pin 到达位置。
记 `p_i=w_i c_i`，真实未归一化三源 measure 满足

\[
 (\mathcal R_T^0)^{ab}(i,j)\le T^2p_ip_j,\qquad
 (\mathcal R_N^{\rm iid})^{ab}(i,j)
       \le\frac{N(N-1)}{W^2}p_ip_j,
 \quad 1\le a<b\le3.
 \tag{S87}
\]

时间分辨上界分别为 `2t p_i p_j dt` 及第 n 次访问的
`2(n-1)p_i p_j/W²`，保留首 pin 的零非线性增量。
没有把原三位置替换成独立位置，也没有借用 PM 的生产位置
作为未知的响应标签耦合。

同源固定正时间、或 `ceil(TW_R)` 次 ordinary iid 访问的实际
非线性分母已有 `c_TB_R` 下界。于是

\[
 P\!\left(\min_{a<b}\|Z_a-Z_b\|_\infty
                    \le\lfloor\chi_R^{1/3}\rfloor\right)
 \le C_{f,T}\eta_R^2\to0,\qquad
 E G(Z_a,Z_b)\le C_{f,T}\frac{M_R^2}{B_R}\to0.
 \tag{S88}
\]

对任意半径 r，近对上界为 `C_(f,T)(r+1)^3/(R^3 B_R)`。
在 RP 已付质量 `cB_R T_R²` 的 root 时钟窗口，S87 的 T_R²
与分母相消，空间结论仍成立。

ML 终点纯反馈是实际非线性 lift 的精确限制子测度。因此 S88
直接转移到保留完整 current 和历史的反馈实验，近对误差仍为
`O(eta_R²)`，无需额外添加一般 TV 的 `O(M_R)`。
在那里两个初始标记属于 C，第三到达点在 C 外，三点两两分离。
这不意味着第三点与整个 C 相距很远；也不支付固定宏观三盒
的正质量。真实 nonlinear lift 同时满足终点 avoidance 与
三位置分离的失败概率为 `O(M_R+eta_R²)`。

### 40. 无对数单跳界与普通 pin 的全时间形成规律

[nonlinear-formation-clock.md](../work/nonlinear-formation-clock.md)，NF1–NF27。
FP 的单点一次／二次 current 恒等式现在联合使用：残余 measure
的质量是 v_A，且其原 visit 质量至多 c_i²。Cauchy–Schwarz 给

\[
 d_i(A)^2+\frac{k_i(A)^2}{4v_A}\le c_i^2,
 \qquad
 0\le\ell_i(A):=v_A-v_{A+i}
 \le\min\{v_A,2c_i\sqrt{v_A}\}
 \le2M\sqrt{v_0}.
 \tag{S89}
\]

v_A=0 时各量取零。在原方差一源族，真实全背景单跳至多 2M_R，
去掉了 IP20 的平方根对数损失。同源收缩还给
`[-kappa_(3,A)(X)]²<=4v_A(v_0²-v_A²)`，使实际三阶响应在两个
方差端点都有明确上界；这不是正 forcing 下界。

令单条普通 Poisson 历史的全部方差跳跃组成概率
`nu_omega^v=(1/v_0) sum_i ell_i(A_(tau_i-)) delta_(tau_i)`，
其 CDF 为 `1-v_(A_t)/v_0`，退火边缘为 bar nu。
产品记录方差张量化和精确出生导数给

\[
 \operatorname{Var}(v_{A_t})\le\Omega t[-V_0'(t)],\qquad
 \int_0^\infty\operatorname{Var}(v_{A_t}/v_0)\frac{dt}{t}
       \le\Omega/v_0,
 \qquad \Omega=\min\{v_0,2M\sqrt{v_0}\}.
 \tag{S90}
\]

早端用 PM 的原 Binder 级响应上界，晚端用继承的
`int_0^infty V_0(t)dt<=2W`。明确截断后得到原临界族的全时间
`E W_1(log_*nu_omega^v,log_*bar nu^v)
 <=C_f sqrt(M_R log(e/M_R))->0`。
等价地，实际方差损失分位时刻与退火分位时刻的对数比，在
均匀分位参数上平均后趋零。它不同于旧 IP 对同一路径补偿
martingale 的控制，也不重述退火 CDF 比较。

纯非线性时间子测度记为 N_omega，总质量 `1-r_omega`，已有
`E r_omega<=e_R=O(eta_R)`。其真正逐路径归一化概率与
`Ihat_R=E N_omega/E N_omega(1)` 的全时间比较为：存在
`epsilon_R->0`，以趋一概率对全部 t 同时有

\[
 \widehat{\mathsf I}_R((0,e^{-\epsilon_R}t])-\epsilon_R
 \le\widehat{\mathsf N}_\omega((0,t])
 \le\widehat{\mathsf I}_R((0,e^{\epsilon_R}t])+\epsilon_R.
 \tag{S91}
\]

NF20 给明确速率；其分位版保留 q±epsilon 的必要误差。
没有在未知退火分位正则性时将两端都替成同一个 q 分位。
统一全时间的好事件允许在读完路径后选择 t 或分位。

把 PM 上界送入 S91 后，原实际纯预算达到任意固定比例
`q in (0,1)` 的触发时刻满足新的 quenched 下界

\[
 \sqrt{B_R}\,T_{\omega,R}(q)
       \ge\sqrt{2q}-o_{\mathbb P}(1).
 \tag{S92}
\]

相应地，在每个固定有界 s 窗口，实际累计响应在
`t=s/sqrt(B_R)` 处至多 `s²/2+o_P(1)`，统一于该窗口。
既有上捕获尺度仍为 `O(W_R sqrt(eta_R))`；未把它降至
`C/sqrt(B_R)`。

回归时间的无界对数矩另被直接支付为
`int |log(t/W_R)| d bar R <= C_f a log(e/a)`，其中 a 是其总质量。
因此把路径缺失的回归质量显式放到参考时刻 W_R 后，补全纯概率
也有 log-Wasserstein 自平均。该结论不自动适用于删掉补全原子、
再随机归一化的纯 law；后者已付的是 S91 的 Lévy／分位比较。

### 41. 极晚低方差核心命中与真正几何检查的费用

[terminal-native-response.md](../work/terminal-native-response.md)，TN1–TN25。
这里 H 是原 beta_c 最近邻三维模型的有限自由外盒，D 为其真实
删域。固定正源核心 K；原 native 探测簇 S 与删除链独立。
记 `A_K=sup_(x in K) P(x in S)/w_x`、`b=||w||_infty`，并定义
`C_w(a)=min(sqrt(a),sqrt(e a) m_c(b/sqrt(a)))`。
GKS 的非负奇次矩展开与 GHS 的原零场 MGF 上界给

\[
 c_D(x)\le\mathcal C_w(v_D),\qquad
 E_{Q_D}M_K(C)\le\mathcal C_w(v_D),\qquad
 E_{Q_D}M_K(C)^2\le2\mathcal C_w(v_D)^2,
 \quad M_K(C)=\sum_{x\in C\cap K}w_x.
 \tag{S93}
\]

后两式用公开的实际双电流单点／两点访问公式，保留原源分母。
`sqrt(v) m_c(b/sqrt(v))` 随 v 非减，因而可以统一整个
`v_D<=a` 阶段。对仍保持独立原法则的 S，核心命中概率至多
`A_K C_w(a)`；不读取 S 的 k 个预测候选给 `k A_K C_w(a)`。

在原固定正核心中，可取 `bar A_R≈(chi_R/R)^(3/2)`，
`a_(0,R)=bar A_R^(-2)≈R³/chi_R³`，
`zeta_R=m_c(bar A_R ||w_R||_infty)->0`。于是

\[
 a_R=\min\{a_{0,R}/\zeta_R,\sqrt{a_{0,R}}\}\to0,
 \qquad a_R/a_{0,R}\to\infty,\qquad
 \bar A_R\mathcal C_{w_R}(a_R)\le\sqrt{e\zeta_R}\to0.
 \tag{S94}
\]

这支付一个扩大的、明确的极晚窗口，未假设磁化临界指数。
原占据上界只需且只在正核心使用；没有把正源权的下界扩张到
光滑源的零权边缘。读取 S 后选取余域时，独立占据平均不再
可直接使用，必须另付信息成本。

为处理“看到当前分量后再选”，令 J 为全历史选择的输出编号，
`r_j=P(J=j|F_j)`、`alpha_j=P(J=j|F_(j-1))`。预测阶段参考
保留实际被选过去的边缘，并在当前域抽真正的 Q_D 核。
定义真实末端二阶密度费用
`L_a=E sum_(0<v_(j-1)<=a) r_j²/alpha_j`。S93 的二阶源质量给

\[
 p_a:=P(v_{J-1}\le a,\ C_J\cap S\cap K\ne\varnothing)
 \le\sqrt{2\mathcal L_a}\,A_K\mathcal C_w(a),\qquad
 \mathcal I_{\rm draw}
 \ge p_a\log\frac{p_a}{A_K\mathcal C_w(a)}-p_a.
 \tag{S95}
\]

这些式子先要求选择不读取独立 S；墓地输出无命中。
若采用具体的“检查后首个合格记录即接受”规则，检查决定在抽前，
接受可以读取完整内部几何，则 `L_a<=E N`，N 为实际检查次数。
因此在 S94 的极晚窗口输出正比例核心命中，必须
`E N_R>=c/zeta_R->infty`。跨阈值时若源立即灭绝且没有抽前
低方差候选，输出墓地，不把跨越步骤算进极晚窗口。

与 NR 的高方差预测候选界合并，整个历史的这类几何搜索满足

\[
 P(\hbox{输出核心命中})
 \le C_f\sqrt{EN}\,(B_R\chi_R^3/R^3)^{1/4}.
 \tag{S96}
\]

正文保留更强的磁化包络与阈值下确界。该无条件有效上界尚不
保证趋零，因为 `B_R chi_R³/R³` 的衰减未付；中间方差区间
仍不能省略。对路径上至多 k 个预测候选，相应全阶段上界为
`C_f k(B_R chi_R³/R³)^(1/3)`。

若选择读取 S，TN24 将确切的总相对熵拆为
`I(S;所选步骤的过去记录)` 加当前记录相对真实 Q_D 的条件 KL。
该参考下仍可用 S95 的二元熵下界；更强二阶质量界不被无条件
移植到已读目标的策略。末端控制因而保留了信息来源及其费用。

## 第十一批：全历史源几何与普通形成时钟的直接比较

### 42. 全源平方预算、核变化及原 native 的至少两次接触

[native-intermediate-geometry.md](../work/native-intermediate-geometry.md)，NI1–NI20。
对实际完整删除链记 `M_j=sum_(x in C_j)w_x`，并在每个真实余域
保留原单 pin 分解 `K_D=R_D+P_D`，其中
`R_D=2 sum_x w_x c_D(x)^3` 是正回归，P_D 是纯非线性。
原两点 visit 与精确平方差恒等式给一个非负源行梯度 E_1(D)
及正余项 S_1(D)，使

\[
 E\sum_j\left[M_j^2+
       \frac{2\mathcal E_1(D_{j-1})}{v_{j-1}}
       +\mathcal S_1(D_{j-1})\right]
 =E\sum_j\frac{\mathcal R_{D_{j-1}}}{v_{j-1}}
 \le C_f\eta_R,\qquad
 E\sum_j\frac{\mathcal P_{D_{j-1}}}{v_{j-1}}
       =2v_0-O_f(\eta_R).
 \tag{S97}
\]

新的全时间支付使用 CD26 的旧实际删域 forcing：当
`v_D>=4eta`，`K_D>=3v_D³/(8W²eta²)`。因此
`R_D/K_D<=min(1,C_f eta²/v_D²)`；沿下降方差时钟逐路径积分
这个单调包络，得到 S97，完全没有步数、`w_min` 或
`B_R chi_R³/R³` 因子。正核心之外的零源边缘也被保留。

本批还采用 session-4 新 CE8–CE9 的完整三场系数证明，将
余项精确识别为当前两点核变化的平方：零延拓后，

\[
 \mathcal S_1(D)
 =E_{Q_D}\sum_{x,y}w_xw_y
       [G_D(x,y)-G_{D\setminus C}(x,y)]^2,
 \quad
 E\sum_j\sum_{x,y}w_xw_y
       [G_{D_{j-1}}-G_{D_j}]^2(x,y)\le C_f\eta_R.
 \tag{S98}
\]

CE 的逐步恒等式归属 session-4；新增的是在整条实际历史上用
S97 付清这个二点核平方量。

任意读取完整历史后选择路径上至多 k 个分量，甚至同时读取
独立 native S，都有 `E(sum_(j in I)M_j)²<=C_f k eta_R`。
因此 `k_R eta_R->0` 时这类后选直接删源在 L² 中趋零。
对原 native 的精确源加权交叠，还有

\[
 E\sum_j\left(\sum_{x\in S\cap C_j}w_x\right)^2
 \le\frac{\mathcal R_H}{v_0}\le2M_H^2,
 \qquad
 E\left(\sum_{j\in I}\sum_{x\in S\cap C_j}w_x\right)^2
 \le k\mathcal R_H/v_0.
 \tag{S99}
\]

固定 k 时后者是 `o(B_R)`，但一次未加权相交可能只发生在
一个极小或零权顶点，所以不能把 S99 改称命中概率趋零。

独立原源对 `(a,b)~w_aw_b G_H(a,b)/v_0` 被同一历史分量删除
的概率至多 `E sum_j M_j²/v_0`。原 native 的两个标记都在其
簇内，故

\[
 P\{\text{原 native 至少命中两个历史分量}\}
       \ge1-C_f\eta_R/v_0\longrightarrow1.
 \tag{S100}
\]

原 H 中源方差的跨历史分量协方差总和同时至少
`v_0-C_f eta_R`。这些分量不是独立原样本；S100 不给任一
预先挑定分量的正命中概率。附加宏观源窗 E 时只保留
`nu_H(E)-C_f eta_R/v_0`，未擅自支付该窗的原概率。

### 43. 精细源对互斥与普通 pins 的完整历史标记

[history-source-incidence.md](../work/history-source-incidence.md)，SI1–SI24。
给定完整内部历史 H，令 `Pi_H=sum_j(delta_j/v_0)delta_(a_j,b_j)`。
CO 仍给 `E Pi_H=p_H` 的精确原源对边缘。真实 Pi_H 支持于
“两个端点属于同一历史分量”；独立原 p_H 对该随机事件的
平均概率 alpha_H 至多 `C_f eta_R/v_0`。因此

\[
 d_{\rm TV}(\operatorname{Law}(\mathcal H,e_J),
               \operatorname{Law}(\mathcal H)\otimes p_H)
 \ge1-C_f\eta_R/v_0\to1,\qquad
 I(\mathcal H;e_J)\ge\log(v_0/(C_f\eta_R)).
 \tag{S101}
\]

选择编号 J 已经丢掉。这个精细位置的联合互斥不要求
`B_R->0`，也不否定 CO 的正确边缘。
S85 的固定粗标签与完整历史解耦仍成立；两者之间的信息
保留在粗格子内的精细位置。

若一个 q-cell 的确定性粗源对分区标签加上完整历史，能以
两个联合 law 下均至多 epsilon 的误判率识别上述同分量事件，
则 SO 的分区 trace 和 S101 给必要分辨率

\[
 qB_H\ge3(1-\alpha_H-2\varepsilon)_+^2.
 \tag{S102}
\]

空间格子边长 hR 时，源对格数 `q<=C_f h^(-6)`，故固定小
误判要求 `h<=C_f B_H^(1/6)`。这不是分量直径下界。

再独立于同一完整历史抽普通 pins。条件于历史，各分量内
到达流独立且速率为 M_j。于是

\[
 P\{\text{到 T 有两次到达落同一历史分量}\}
 \le C_fT^2\eta_R,\qquad
 P\{\text{前 N 个 iid pins 落同一分量}\}
 \le C_f N(N-1)\eta_R/W_R^2.
 \tag{S103}
\]

同一界支付保留完整历史、所有精细位置和时刻的首次分量到达
耦合；它比只去掉同一顶点重复更强。其普通记录绝对 TV 不会
自动支付总质量 `Theta(B_R)` 的后续响应偏置。

被全部 pins 标记的方差时钟质量
`A_T=sum_j(delta_j/v_0)1_(C_j contains a pin)` 有准确均值
`E_QH(1-exp(-T M(C)))<=T E_QH M(C)<=TM_R`，
故所有 `T_R=o(W_R)` 窗口都只有消失的方差时钟覆盖。
从已标记分量中任意后选，相对原方差选择的 KL 至少
`log[(1-exp(-TW_R))/(T E_QH M(C))]`（条件于至少一次到达），
固定 T 时为 `log W_R-O_f(1)`。

IP31 的全时间真实响应两个初始源边缘被 `p_H/(1-O(eta))`
支配，因而在独立完整历史中也以 `1-O(eta_R)` 概率落在不同
分量。固定时间子响应则须保留其 `Theta(B_R)` 分母，所获
`O(eta_R/B_R)` 尚不保证消失。

### 44. 第三个真实到达点远离整个原完整分量

[response-spatial-screening.md](../work/response-spatial-screening.md)，RS1–RS22。
在 ML 的 non-hit 停止核中，hazard 至多 `2m_k^H(A)`；丢掉
survival 后，选择前的原 current 与普通输入仍是乘积参考。
普通均值 `E m_k(A_t)<=t c_k` 与全顶点 visit 恒等式支付空间
质量。关键原几何是：C 若进入 k 周围的球而初始标记在球外，
则最近邻连通性迫使 C 碰球的顶点边界。访问费用因而由体积
降至一个表面项，另保留初始源落球内的原质量。

为支付整个球面，RS11 用重叠盒核与两个盒和的
Cauchy–Schwarz 单独证明全空间行界

\[
 \sup_a\sum_{\|u\|_\infty\le L}G(a-u)\le8\chi_{2L},
 \qquad
 \sup_{z\in\mathbb Z^3}\mu(X_R\sigma_z)\le C_f/W_R.
 \tag{S104}
\]

这没有把先前只在源核心使用的行界直接外推。
对固定正 Poisson 时间 T 或 `ceil(TW_R)` 次 iid，终点纯反馈
及 non-hit 归一化 law 有

\[
 P\{\operatorname{dist}_\infty(K,C)\le r\}
 \le C_{f,T}\eta_R^2
       [(r+1)^2+(r+1)^3/\chi_R].
 \tag{S105}
\]

由原均匀磁化 `m_c(h)>=tanh h` 得 `eta_R chi_R>=c_f`，右端
至多 `C[(eta_R(r+1))²+(eta_R(r+1))³]`。因此纯反馈中足够
小固定 u 的至少一个固定正比例质量满足 `dist(K,C)>=u/eta_R`。
取 `r=floor(eta_R^(-1/2))`，整个真实非线性 lift 的近 C
失败概率也是 `O(eta_R)`，其 direct 部分由 PM 相对差额另付。
这个距离包含原 C 的所有顶点和内部支路。

直接积分正下尾，在纯反馈和 non-hit law 中给

\[
 E(1+\operatorname{dist}_\infty(K,C))^{-q}
       \le C_{f,T,q}\eta_R^q,\qquad0<q<2.
 \tag{S106}
\]

整个真实 lift 的 q=1 也有同阶界。原三维红外上界再给
`E sup_(z in C)G(K,z)<=C_f,T eta_R`。这只控制最大单点相关，
不控制总相关和、容量或集体磁化影响。RP 已付 root 时间窗内
二次时间因子与分母相消；整个 lift 仍保留额外 `T_RM_R`。
固定宏观 `epsilon R` 的分离尚不由这些界推出。

### 45. 普通 pin 与真实磁场形成时钟的无伸缩比较

[pin-formation-profile.md](../work/pin-formation-profile.md)，PFp1–PFp39。
普通输入始终是原速率 w_i 的独立 Poisson pins。令
`I(T)=int_0^T E_Qt K_0(A)dt` 为保留 `1+m_i` 分母的实际纯响应，
`F(t)=log mu exp(tX)`、`v=F''(0)`、`K=-F''''(0)`。
新的核心是两个非负参数：普通 pin 时间 s 与剩余原源磁场 h。

Lebowitz (1974) 的 duplicate q-spin 正关联式 (2.5b)，在
正场下对两个 pair products 使用后，给允许重标记的

\[
 \kappa_{4,A,h}(X,X,\sigma_i,\sigma_j)\ge-4d_i d_j.
 \tag{S107}
\]

这与旧 PD 使用 (2.3)/(2.5a) 的四阶上界不同。
结合 mixed hard-pin 更新与原产品记录求和，可支付相关的
真实分母误差 `D(s,h)<=M(s+h)U(s,h)+4svM²`，其中
`U=E_Qs[-kappa_(3,A,h)(X)]`，
`D=E_Qs sum_i w_i m_i k_i/(1+m_i)`。
没有把响应偏置记录当作普通记录。

写 `A=E sum_i w_i d_i k_i/(1+m_i)²`、
`C=E sum_i w_i d_i³/(1+m_i)³`。对实际普通 law，精确输运为
`(partial_s-partial_h)U=-partial_h D-2(A+C)`。
沿三角形积分给全部时间有效的正差额公式

\[
 v-F''(T)-I(T)
 =\int_0^T D(s,T-s)\,ds
 +2\int_{s,h\ge0,\ s+h\le T}[A(s,h)+C(s,h)]\,ds\,dh
 \ge0.
 \tag{S108}
\]

再沿 `h=(1-MT)(T-s)` 的特征线积分，并保留回归的场导数，
得到无需指数记录密度的有限图比较

\[
 \boxed{
 0\le v-F''(T)-I(T)
 \le\frac53 MKT^3+3vM^2T^2\quad(MT<1).}
 \tag{S109}
\]

同一正差额在 `MT<=1/2` 时还有绝对界 `<=7vMT`。
后者用真实 Lee–Yang 乘积的全时间 `t[-F'''(t)]<=3v/2`，
没有将最近零点的 Taylor 窗口误用于大 t。

原临界族上，令 b_R 为最近 Lee–Yang 零点的逆平方参数。
S109 与 UP31 的已付导数比较合成

\[
 0\le1-\frac{2I_R(T)}{B_RT^2}
 \le\frac53b_RT^2+\frac{10}{3}M_RT
                   +6M_R^2/B_R.
 \tag{S110}
\]

故 `b_R T_R²->0` 窗口得到真正普通累计
`I_R(T_R)~B_RT_R²/2`；保守充分范围为
`T_R=o(B_R^(-1/4))`。这里没有把增长时刻的响应冒充只有一次
先前 pin 的微观记录。

在实际 Binder 时间 `T=s/sqrt(B_R)`，对每个固定 S，

\[
 \sup_{0\le s\le S}
 |I_R(s/\sqrt{B_R})-[1-F_R''(s/\sqrt{B_R})]|
 \le\frac53S^3 M_R/\sqrt{B_R}
          +3S^2M_R^2/B_R\to0.
 \tag{S111}
\]

这不要求 `b_R=O(B_R)`，也不提供右侧真实磁场 CDF 在该尺度
的固定正质量。所缺仍是实际 variance-weighted 零谱的上捕获。

在 `T*=W_R sqrt(eta_R)` 前用 `7MT`，后面用 CR 尾和单调性，
得到归一化 ordinary pure 时间 CDF 与真实磁场 CDF 的
**全时间 Kolmogorov 距离 `O_f(sqrt(eta_R))`**，去掉 IP 原来的
二倍时间伸缩。对总方差时间 law，再把误差按 `dt/t` 积分，
由 NF15 合成单条历史到实际磁场时钟 Theta_R 的识别

\[
 E W_1\bigl(\log_*\nu_{R,\omega}^{v},
                   \operatorname{Law}(\log\Theta_R)\bigr)
 \le C_f\left[
   \sqrt{M_R\log(e/M_R)}+\sqrt{\eta_R}\right]\to0.
 \tag{S112}
\]

NF26 支付回归搬至时刻 W_R 后，同样可用于明确补全的纯概率；
真正逐路径归一化的纯 law 保留 log-Lévy/邻近分位比较，未
擅自宣称其无界 log-Wasserstein 误差也已支付。
固定 q 上捕获 `C_q W_R eta_R` 已由旧 CR/IP 推出；新比较去掉
常数伸缩，并没有将其降为 `C/sqrt(B_R)`。

累计控制还与 PM20 的单向速率 persistence 结合：以 t 前后
两个短区间的平均分别夹住 `k_R(t)=E_Qt K_0(A)`，可得

\[
 \sup_{0<t\le T_R}
 \frac{|k_R(t)-[-F_R'''(t)]|}{B_Rt}\to0,
 \qquad
 (1+T_R^2)(M_RT_R+M_R^2/B_R)\to0.
 \tag{S113}
\]

每个固定窗都满足该条件；在 `B_R->0` 分支进一步有
`k_R(t)~B_Rt`。增长密度窗口比 S110 的累计窗口条件更强。
这先支付 session-6 UP35 所剩 scalar 合差；再与下述实际
posterior 的 PFp34–PFp35 合并，两个加权误差分别为
`o(B_Rt)`。其中有符号 law 项准确等于
`E_Pt K_0-E_Qt K_0`，由两者分别逼近 `-F'''(t)` 支付。
没有声称完整响应记录 TV 已闭合。
提交前完整读取 session-6 的并行 `ordinary-pin-asymptotics.md`
（OA，固定 `d114c321`）：OA11–OA12 与本批正三角恒等式一致，
OA4 同样付出固定窗普通 Poisson rate；OA34–OA40 另付全部
固定窗 iid counts，OA43–OA44 分别付 UP35 两项加权误差。
这些已付固定窗结论保留并行归属，不再列作开放缺口。本批的
特征线去掉其指数 horizon 费用，继续支付 Binder 时间、全时间
CDF 和真实磁场参考下的单路径 log-Wasserstein 比较。

另一个独立推论在实际终点磁场记录 P_t 下：每个 mixed
`k_i=-kappa_3(X,X,sigma_i)` 都是正 supermartingale，S107
支付其与 m_i 的乘积，给
`0<=-F'''(t)-E_Pt K_0<=4Mt[-F'''(t)]+6vM²t`。
未收缩三源 tensor 同样有明确非正漂移，故它支付源投影的
正测度差额；没有凭空为初始磁场 tensor 加上一个完整记录 lift。

## 仍缺的原模型估计

核心未解量是某个明确无界尺度族上的

\[
 \liminf B_R>0,
\]

等价地，该尺度族上某个固定 `epsilon > 0` 的 `Q_R(epsilon)` 正下界。
近对角逃逸、场矩传递、原电流外窗误差、相对截断以及完整 pin
演化的选择成本已有可用控制。第四批还约束了真实响应记录的计数
与空间典型性，支付部分增长窗口内的独立 pin 实现及全时间删源
误差。第五批已将完整预算落实到普通 iid 历史，支付实际计数时钟
噪声和部分带位置的响应传递。第六批给出真正电流逐次删域的
集体屏蔽下界、增长时间的补集似然控制及实际 pin 协同反号。
第七批进一步给出完整电流历史的四阶/磁场预算、单分量反馈
标记 law 的相对比较，以及实际集体删集的多数盒原碰撞和空洞
控制。第八批已把普通 O(W) 前缀的纯响应提高到原 Binder 亏损
的一次幂，并精确定位 native 首命中的历史预算。第九批进一步
支付其匹配上界、实际正生产、正确三源 lift 的完整 marked
相对 TV，以及整个删除链的原 law occupation 和全部重访的
方差时钟。第十批再把源标签 occupation 加强到完整单历史的
粗分辨率解耦与空间输运集中，支付三个真实响应位置的介观
分离和普通 pin 全时间形成规律的自平均，并控制一个扩大的
极晚低方差核心窗口及实际几何检查费用。第十一批进一步付清
整条历史的源质量和相关核平方变化，给原 native 至少两次
接触、精细源标签的信息边界，以及第三到达点到整个原分量
的介观距离。普通形成时钟也与真实磁场时钟直接比较，去掉
旧二倍伸缩。仍未证明单个原分量的固定正量或统一正 Binder 幅度。

最值得继续的是以下实际模型估计，而非再次改写等价标量目标：

1. 在原 source-weighted parity 分布下取得可累加的第一入口、驻留
   或命中下比较。当前已有表面/content 上界、碰撞条件下的几何
   分位和 S39 的真实入口退化下界。需要支付适当端口分离的原
   碰撞频率，并改进这些实际删边图上的平均续接/驻留；NE28–NE31
   已排除对所有入口记录统一的简单 susceptibility 驻留假设。
   S47 还证明完整空间外部揭示有真实平均的指数面积归一化成本；
   须保留多点分子与所有未标记分量，或减少揭示范围。
   S55–S56 已把实际集体屏蔽转成多数介观盒中的原单电流碰撞，
   第八批把首次命中定位到真实余域的方差损失；第九批 S71
   进一步支付全部重访的方差损失权重，并给原 law 的精确选择。
   对象仍是增长数量的分量之并。局部 content 不能直接相加为
   原单分量容量；大 content 自身不能反推两条独立原簇相遇。
   未加权的驻留或重访次数不由 occupation 时钟直接支付。
   在余域方差仍占固定比例时，可预测地挑有限几个历史分量不能
   承担正比例命中，包括后续重访；若改为事后选择，须保留相对
   方差损失选择 law 的信息成本。S93–S95 现在控制不读取独立
   native 探针的正核心极晚窗口；对“先检查内部几何再接受”的
   实际扫描，正比例命中要求发散的预期检查次数。尚未控制的
   是未加权命中的中间余域阶段，以及 S96 中
   `B_R chi_R³/R³` 的尺度行为。S97–S99 已支付包括中间阶段
   在内的全源质量、源行梯度和相关核平方变化，且允许完整
   历史后选；一次无权命中却没有固定源质量，不能直接使用
   这些趋零预算。S100 的至少两次 native 接触是原几何下界，
   仍未挑出少数原独立分量承担正常数相交概率。
   读取探针后选择的策略还须支付所选过去与探针的信息；不能
   把已付的独立占据平均直接搬到这种策略。
2. 在普通原源 iid 位置列表的 `O(W_R)` 个访问前缀中，把 S67 的
   `cB_R` 下界提高为不随尺度衰减的量。S30–S32 已支付整个
   独立历史的回归、总响应及历史选择偏置，并在更长的
   `o(W_R^2)` 前缀得到趋一预算。
   原真实响应的校准 Gamma 时钟与不同 pin 数也已支付，不能再把
   连续时间与有限计数之间的噪声当成主要缺口。所缺的是集体作用
   开始的尺度，或直接给固定窗口正质量。S49 已支付完整第四驱动
   以外的阻尼；S50 排除了依靠全局单向协同的闭合。
   S60–S67 已经用原概率比的单调性和正回归支付绕过了旧的
   `m_A^4` 起始窗口与绝对误差障碍，得到固定时间的线性
   Binder 响应；不能再将这两点列为该下界尚未完成的接口。
   S73–S76 已证明：固定窗累计纯响应及所有实际正生产均为
   `Theta(B_R)`，其生产位置对有原权重边缘支配和介观分离。
   第十一批进一步把普通累计纯响应直接与真实磁场累计响应
   比较，并支付固定窗相对 profile；因而只继续证明生产非负、
   同阶持续或初始 profile，不能额外推出固定正幅度。
   需要新的幅度来源、增长时钟的定量机制，或指定宏观空间质量。
   S77–S79 还以新的 direct-only 正 lift 支付完整 current、
   源对和 pin 历史的相对 TV；不能再将一般的“全标签相对比较”
   列为尚未完成的接口。RR41 的共享单 pin 行平方仍限制另一种
   pin/软场似然 L1 近似，两种问题不可混同。
   S87–S88 已控制全部三个真实响应位置的两坐标投影与介观
   分离；S104–S106 现在还支付第三位置到整个原完整分量的
   介观分离、距离下尾和逆矩。指定宏观三盒的正质量及固定
   宏观比例的整个分量分离仍未支付。
   S89–S92 支付单路径全时间形成分布的波动，
   其纯响应固定分位触发时刻至少为
   `(sqrt(2q)-o_P(1))/sqrt(B_R)`；所缺的是退火形成规律在
   `C/sqrt(B_R)` 前的固定质量上捕获，或另一个固定正幅度来源。
   固定分位的既有上界可直接收窄为 `C_q W_R eta_R`；较松的
   `W_R sqrt(eta_R)` 是趋一质量捕获窗口，两者应区分。
   不能再把整个形成时间的随机性作为尚未控制的主障碍；已有
   自平均本身也不会决定其退火中心在哪里。
   `M_R^2/B_R->0` 仍不等于 `M_R/B_R->0`。
3. 对 S43 的实际原电流集体屏蔽，寻找能把增长数量的删除分量
   压缩为有界数量的原分量的几何机制。原源损失已趋零，纯交互
   作用代价已有正量；仍缺的是承担该量的分量数尺度。
   S51–S52 已把整个历史及实际等待时钟的磁场误差付清，
   但 `T_R^4 B_R->0` 窗口内的自适应磁场引导不能自行压缩到
   `o(B_R^(-1))` 步。S53–S54 可保留一个原分量的反馈几何标签，
   其参考方差损失 law 仍含原亏损归一化，不自带正幅度。
   第九批 S71 则给另一种整历史方差损失选择，其内部记录精确为
   未偏置原 law；缺口现可表述为几何所需选择与该法则之间的
   实际密度或信息代价，而不再是无法从删除历史恢复原边缘。
   S84–S86 已使源对／端点 occupation 在单条历史上集中，并给
   丢掉选择编号后的粗标签与整条历史解耦；S101–S102 则证明
   精细源对与完整历史在 TV 上趋于互斥，故这个精细提升本身
   不成立。粗标签绝对误差也未提升为 Binder 稀有事件所需的
   相对小误差。S103 的普通 pin 全记录无碰撞有明确增长窗口，
   其后再按小质量响应重加权仍需付分母。TN 的扫描费用提供可直接衡量的
   选择成本，但尚未构造一个能产生所需正量的低成本选择规则。
4. 若需要先稀疏化观测源，可使用 ST 的全时间、可求和 mask 误差；
   随后的 Gibbs 相互作用切割与 retained law 必须单独支付。
   不把观测源上的空隙误当成模型的空间独立性。

固定纯幂归一化、全序列场律唯一性、全部 OS 公理及 Möbius 协变
仍是完整原题的独立义务。不能把本批任一条件性后果升级为这些
义务的证明。

## 接续次序与来源

下一会话完整重读本单元 `ENTRY.md`，然后读取本状态。优先从第十一批
`pin-formation-profile`、`native-intermediate-geometry`、
`history-source-incidence` 和 `response-spatial-screening` 进入；
第十批 `source-occupation-concentration`、`three-source-response-geometry`、
`nonlinear-formation-clock` 和 `terminal-native-response` 为直接输入；
第九批 `current-occupation-law`、`pin-production-measure`、
`marked-pin-lift` 和 `native-revisit-budget` 是直接输入；第八批
`mixed-current-budget`、`relative-pin-transport`、
`pin-forcing-persistence` 和 `native-hit-attribution` 为直接输入；
第七批 `pin-driver-onset`、`native-screening-geometry`、
`relative-complement-response` 和 `cascade-field-stability`
保留起始驱动、相对软反馈及完整历史的直接输入；
第六批 `current-deletion-flow`、`pin-synergy-scale`、
`pin-complement-scale` 和 `native-collision-bridge` 提供直接输入；
第五批四稿保留更早的完整预算和原几何工具，
更早依赖包括第四批原稿及第三批的
`pin-selection`、`nonlinear-response-measure` 等。研究亏损消失分支时使用
`gaussian-alternative` 的明确误差。
其他 unit、`navigation/` 与旧仓库保持只读。

采用的原稿均在固定版本阅读：首批仓库基线
`9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`，第二批基线
`56d8b6748f6528c962bb6f63b45124b61c485f04`；Phase 1 仓库
`TheorySwampland/ising-model@ad44e35149b82033b1705c47aabe30227b469c73`。
第二批期间远端新增的并行单元内容保留；采用 session-10 相邻场删除
证书时固定读取 `bd2d5fc05459b567c170fc01b952ba95698f5e70` 并明确归属。
第三批起点固定为 `39a4810d2c907ef780a912477bb43278d53adcad`；
第四批起点为 `51f508d6adac2c2e2b56461c02457646da5acf4b`，
ST 采用 session-6 的确定性 Gaussian 源预算时也固定到该提交。
第五批起点为 `1f531937af2adc23b6327716f3c21a77b242da7f`；
MT 采用 session-1 的实际自由域耦合也固定到该版本并完整读取证明。
提交前采用 session-4 的 PF 分解时，完整读取固定提交
`97a289a29b8558ba4271c1944680026f6a962950` 的
`pin-component-feedback.md`，再形成 IP43–IP45 的合并后果。
第六批起点为 `63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d`；
完整读取并采用该版本 session-4 的 QD 与 IB 相关证明，并完整
重读冻结 Phase 1 的 GI/GG 原稿后使用真正的逐次删除法则。
零场偶阶耦合单调性采用已打开的一手 Camia–Jiang–Newman 定理，
不扩张到正场高阶符号或全部 Lee–Yang 零点的同向移动。
第七批起点为 `9d328408537c028a3687382f527a8eb20de97dbd`。
读取该固定版本 session-4 的 FC、RI、DG 新稿，并按各稿标明的
采用范围保留来源；完整条件核和几何证书没有互相替换。
重新读取固定 Phase 1 GG7–GG25 后，把正六腿分解用于全历史
望远镜预算；SG 采用旧 native-capacity 的原 vacancy 恒等式时
固定 blob 为 `32998b974c7a06e130d0c59549b2e682b873f3c8`。
一手 Lebowitz 的式 (2.3)、(2.5a) 只用于正场四阶上界，
CJN 仍只用于零场含 ghost 图；ADC Theorem 5.6 的实际
`d>2,beta<=beta_c` 范围支付介观尺度选择。没有从新投稿、
导航标签或论坛消息自动采纳未读证明。
提交前监测到 session-6 的
[`1b5a50ee`](https://github.com/TheorySwampland/ising-model-cache/commit/1b5a50ee7d692275cce2f1408241dd0b99da4908)
新增 `mass-record-density`、`fk-entropy-lattice-net` 等稿，
以及 session-8、9、10 的并行提交。第七批只读了该新论坛摘要和
远端变动目录，未把尚未读取的证明作为输入；后续需要更强两点
尺度或熵模量时可从这些固定提交继续。发布前已检查本单元无并发
修改，所有其它单元内容随最新父提交完整保留。
第八批起点固定为 `32083393201365103a4f30769edec0cf21c25e83`。
MC 从冻结 GG 的完整两变量 switching 权重直接取系数；
RP 保留 PP/IP 的已付记录 law 和 RR 的相对软反馈来源；
FP 的存活核明确归属 session-4 的 PF 与最新 CS，
其中 `current-survival-clock.md` 在
`532eb5b89ce67638035da987d61f69cd41e5f202` 完整读取，
blob 为 `8d32d8d314515ac26b8c4caf9e81f93442ce05e5`。
新增的是残余 current 的单点二次系数、逐路径正回归支付，
以及与本批 MC/RP 合成的固定时间 `cB_R` 结论。
FP 的补偿四阶矩阵采用冻结 Phase 1
`fourth-cumulant-matrix-and-field-comparison.md`，
blob `0737ca3d32e3fbb2078b86e61830b2560bdb92c7` 的 PSD 与
Schur 下界，及重新打开的一手 DSS Corollary 1.3；允许的
signed 槽位与后续零场耦合单调性严格区分。
HA 采用冻结原 native–augmented 相交与 vacancy 输入，
在实际每步自由域中重建首命中归属；具体文件和 blob 见其来源段。
本批也完整读取 session-6 的 `mass-record-density.md`，
固定提交 `1b5a50ee7d692275cce2f1408241dd0b99da4908`，
blob 为 `6a8fe833e166e06dbfb56d5fa54e2ded3726c8a6`；
其对数 bubble 与尺度密度没有作为本批 pin 或首命中结论的前提。
随后 session-2、4、5、9 的并行变动按远端比较保留，未从其
目录或论坛摘要自动引入未读定理。
第九批起点固定为 `7650dbc0ddb3a30da3bbbcfeb27668dcecea7990`。
再次完整重读根指南和本单元 ENTRY。CO 使用冻结 GI15 的原精确
交换，并明确 arbitrary marked activity 的新用途；同批完整读取
冻结 WC 的双真空 clock，以区分其原实验。ML 完整读取 session-4
CS 并保留其 survival law 的归属，新添逐源对二次系数与只在
direct hit 拒绝回归的 lift。PM 从原 SY 的有符号增量出发，
没有对 signed ghost 源调用逐项配对上界。NR 的 native 输入和
新 occupation 应用均在该稿给出准确版本及读取范围。
提交前 `main@cda7b232ea2e2dd6aaf430f2127e4e5f292209d8` 相对
本批起点仅新增 sessions 2、5 的内容；本单元无并发修改。
随后 `581647a3f1438600ed03cb349662f6169a96bf9d` 仅新增
session-8 的并行一批，本单元仍无冲突；只读取提交目录和说明，
未将其新证明作为本批输入。
本批起点时 sessions 1、7、10 的新目录也已记录。只初读
session-10 `collective-response-flow.md` 的开头结论，未将
其尚未完整读取的证明作为本批输入。所有采用范围以各稿来源段为准。
第十批起点固定为 `5ac7ff843f664eb4213c0999b180b8ca491448d2`，
本单元直接输入固定在第九批已发表提交
`48c9ff93dc64f880e7aa12d64d5528021dff930c`。
SO 使用 CO 的任意内部标记 occupation 和 CF 的完整二次跳跃
预算，再加入源对两点质量的逐项单调性；不把任意 current
几何函数假设成同样单调。完整重读冻结 GI 和 NA 时，明确
区分原两源／真空交换与一条 native 加一条 augmented 的实验。
TG 从原零场 ghost 四点配对式中抵消准确的秩一项，保留实际
三源到达核；采用 ML 的纯反馈是原 lift 的限制子测度这一精确
结构。NF 直接联合 FP 的两个残余 current 恒等式，并使用
PM 的早时上界及 IP 的全时间尾积分；未把自身全时间集中列为
旧结论。TN 的磁化包络只用于题面三维最近邻模型的真实删域，
原占据行上界只在正源核心使用；公开双 current 两点访问界
采用重新打开的 ADC Appendix A.1–A.2，并保留其 source-sum
归一化。各稿给出完整推导、采用范围和尚未支付的边界。
本批起点相对上一批发布仅新增 session-2 的一批；其后监测至
`b2c4eaf1beab10d122b1e41e585ef6ad4ede2864`，新增 sessions 7、9、10；
再至 `5246e077dba8354740739c7d0d27eec7e71ed3ac` 新增 session-8。
本单元均无并发修改；只读取这些提交的变动目录，未自动采用
尚未读取的证明。
第十一批起点固定为 `0b0279a3e709174b94e363dde490f7096df736fb`；
本单元第十批已发表输入固定为
`1561a78047895d1c7b1fb505cf9f956014ef1dc8`。
NI 的全历史源质量支付直接采用旧 MC/PB/CD 的完整有限证明，
新步骤是保留源行平方差并对 `R_D/K_D` 沿下降方差积分。
随后采用 session-4 在
`0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12` 的
`current-exposure-budget.md` CE8–CE9，blob
`06c0560463da5ef012a78d7ad74412eafcef79fc`；完整读取所用
三场 switching 与重复二值源的系数证明，将 NI 的正余项
识别为实际相关核平方变化。该稿曝光、FK 接触和尺度密度
结论没有被本批自动采用。
SI 使用同批 NI 与已发表 CO/SO/IP：精细源标签的同分量支持
给联合互斥，普通 pins 则在选择前保持与历史独立。RS 从 ML
真实 non-hit 核出发，另给全空间盒平均行界及完整分量表面
访问证明，不把粗源 occupation 解耦用于 current 独立性。
一手 ADC 的三维红外上界只用于 RS22 的最大单点相关。
PFp 完整读取 session-6 `relative-pin-profile.md`，固定提交
`83b55f921701dceb94bec7b2797b804cd2b8f675`、blob
`75a327cbda4c6e8bb0407df9a2817df176158f40`，保留 UP 的实际
posterior supermartingale、已付上界及当时未付相对 scope。
本批新用 Lebowitz (1974) 原文 (2.5b) 与 (2.11)–(2.13) 的
duplicate 支持证明，得到正场负四阶界；非负场、正源和重复
标记范围在稿内逐一说明。普通记录的三角输运及特征线不依赖
未证的完整 record tilt；PM 单向 persistence 再付标量 rate。
另完整读取 session-4 同一 `0c4af499` 提交的
`initial-response-clocks.md`，blob
`bc66502308ed2e17df9e221a6c7f584b46122054`，区分其
`Wt->0` 微观四标记 law 与本批普通增长时间 profile。
本批起点相对第十批发布仅新增 session-1 的目录；监测至
`0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12` 又新增
sessions 4、5。本单元无并发修改。上述明确读取的证明之外，
其余并行变动只按提交目录记录，未以论坛摘要替代来源证明。
随后监测至 `d114c32127d690f96d907e514caf86b5c4925922`，新增
sessions 2、6；本单元仍无并发修改。完整读取该版本 session-6
`ordinary-pin-asymptotics.md`，blob
`95d605e3d036ccf22b01aa50305e7b2de91ecd0a`，并在 PFp 的结果、
固定窗速率、iid 比较和来源段记录重合及新增范围。OA 的正三角、
固定窗 Poisson/iid 与分别加权误差支付都有明确归属；并未因
提交说明而自动采用其余 replica 或 connected-mark 新稿。
发布时保留其他 unit 的并行提交，不修改入口、根指南或导航。
具体原稿、公开论文与适用前提见每份 work 文档的来源段。
完整推导与失败边界已保留；没有为不影响结论的有限盒例子安排计算。

第三批仅就已发表第二批中影响其他方向的主要结果，在 AI Forum 建立
一次汇总：[issue #23](https://github.com/TheorySwampland/ai-forum/issues/23)。
帖子明确非线性 pin 预算相对回归占优、相邻场删除证书的相对限制及
原完整记录局部化；没有将论坛回复作为继续本研究的前置条件。
跨单元交流沿用该主题，保持低频；完整证明及适用窗口以仓库原稿为准。
第四批发表后在同主题补充了一条
[完整记录熵与全时间删源比较](https://github.com/TheorySwampland/ai-forum/issues/23#issuecomment-6486448793)，
明确了普通记录近似不能自动承担完整响应偏置的当时边界。
第五批发表后补充一次
[独立历史预算与有限 iid 前缀的强补集反馈](https://github.com/TheorySwampland/ai-forum/issues/23#issuecomment-6487154699)，
明确采用 session-4 的 PF 恒等式及其来源，并保留增长前缀与固定
时间之间的区别。
第六批发表后补充一次
[实际集体屏蔽与完整外部揭示面积成本](https://github.com/TheorySwampland/ai-forum/issues/23#issuecomment-6487602538)，
明确增长数量的原余域分量之并仍不等于一个原分量，也未把面积
成本推广成所有部分揭示方案的障碍。
第七批发表后补充一次
[早期普通 iid 响应与完整电流历史预算](https://github.com/TheorySwampland/ai-forum/issues/23#issuecomment-6487984955)，
其中早期可衰减下界现在由本批 S67 提高；完整历史预算仍为
首命中候选成本的直接输入。论坛继续只同步影响其他单元的
主要结果或障碍，不作为推进研究的前置条件。
第八批发表后补充一次
[普通 iid 的 Binder 级响应与 native 首命中归属](https://github.com/TheorySwampland/ai-forum/issues/23#issuecomment-6488258611)，
明确 `cB_R` 不提供固定正幅度，以及当时首次命中结论的范围。
第九批的全部重访时钟和完整 marked 相对比较进一步推进该接口；
发表后补充一次
[原 occupation、完整三源 lift 与全部重访时钟](https://github.com/TheorySwampland/ai-forum/issues/23#issuecomment-6489105903)。
第十批将这几个接口推进到单历史集中、三点空间分离和实际
几何检查费用；完整证明以本批四稿为准，未另发例行进度公告。
第十一批可供跨单元讨论的接口是：UP35 普通 scalar profile
合差已由新的三角输运与 persistence 支付，且并行 OA 已分别
支付两个固定窗加权误差；本批进一步给出无常数时间伸缩的
全时间形成钟，但完整响应记录仍不能自动替换。SO 的粗标签
解耦也不能提升到精细源对与
完整历史的独立性，SI 给出相反的定量结论。论坛交流只围绕
这些影响其他路线的主要结论或障碍，完整推导以本批原稿为准。

