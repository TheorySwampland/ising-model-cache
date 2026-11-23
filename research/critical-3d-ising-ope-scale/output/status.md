# 状态

**尚未证明非高斯标度子列。** 本次接续 [3c5b64bd0767f390ead5a49794122831f9d2f49b](https://github.com/ACACIA0047/ising-model-cache/commit/3c5b64bd0767f390ead5a49794122831f9d2f49b)，继续同一远端读出、同一原生出口律的有限扰动线。新增一项已经闭合的传递定理：有限扰动的正方向响应直接下界原场的物理 Binder 量，**不再需要减去固定的加性扰动预算**。真正的临界正响应仍未证明。

## 新引理：有限响应到原场 Binder

完整推导见 [tilt-binder-transfer](../work/tilt-binder-transfer.md)。保持原状态的远源 \(M=M_R\)，记
\[
v=\langle M^2\rangle_0,\quad F_x=\langle\sigma_xM\rangle_0,\quad
\langle f\rangle_s=
\frac{\langle f e^{sM^2/2}\rangle_0}{\langle e^{sM^2/2}\rangle_0},
\quad s=\lambda/v.
\]
扰动只用于测量响应；目标场始终是未扰动的、精确 \(\beta_c\)、零场无限体积自由态。全部源系数和出口概率都冻结在原状态。

对近块 \(\tau\)，用既有原生游走
\(P(x,z)=F_z/\sum_{w\sim x}F_w\)
在其三倍缓冲域的出口律 \(\omega_\tau\)，定义
\[
U_\tau=\sum_{x\in\tau}\frac{\sigma_x}{r^3F_x},\quad
U_{{\rm out},\tau}=\sum_z\frac{\omega_\tau(z)}{F_z}\sigma_z,
\quad\langle U_\tau M\rangle_0
=\langle U_{{\rm out},\tau}M\rangle_0=1,
\]
\[
\mathcal T_{\lambda,\tau}
=-\frac1s\left[
\langle(U_\tau-U_{{\rm out},\tau})U_\tau\rangle_s
-\langle(U_\tau-U_{{\rm out},\tau})U_\tau\rangle_0
\right].
\]
设 \(r=\rho R\)，横线仍为近父块内的均匀 cell 平均。对固定光滑正外包络 \(g\)，
\[
B_R(g)=\frac{-\kappa_4(X_R(g))}{\operatorname{Var}(X_R(g))^2}.
\]
本轮证明了
\[
\boxed{
B_R(g)\ge c_*\rho^{9/2}
\overline{(\mathcal T_{\lambda,\tau}(\rho R,R))_+},
\qquad 0<\lambda\le1/4.
}
\]
常数不随 \(R\)、允许的 dyadic \(\rho\) 或上述范围内的 \(\lambda\) 改变。这里控制的是完整物理四阶缺口，保留了远源自身及全部混合四阶响应；不声称单独的原始 \(2+2\) 条目也满足同样的相对比较。

## 完整推导中的关键付款

首先，Lee–Yang 的有限源乘积表示给出一个定量矩缺口估计。对正线性源 \(S\)、\(V=\langle S^2\rangle\)、\(q=-\kappa_4(S)\)，
\[
0\le(2k-1)!!V^k-\langle S^{2k}\rangle
\le\frac{k(k-1)}6(2k-1)!!qV^{k-2}.
\]
正文从纯虚零点的标准乘积开始，用独立指标碰撞的并集界完整推出它；这只是标量整函数的系数证明，没有引入新的 Ising 采样律。原始来源为 Newman 1975 年论文的 Theorem 1 和 Proposition 2。

其次，取 \(S=aX+M\)。Newman 的正多项式递归不等式保证每个混合 Wick 矩缺口非负；先抽取 \(X^2M^{2n}\) 的二项式系数，再求和，得到
\[
\boxed{
0\le\frac{E_s(X,X)}s
\le\frac{[-\kappa_4(aX+M)]\sqrt{1-sv}}
{12a^2[1-s\operatorname{Var}(aX+M)]^{3/2}},
}
\]
其中
\[
E_s(X,Y)=\langle XY\rangle_0+
\frac{s\langle XM\rangle_0\langle YM\rangle_0}{1-sv}
-\langle XY\rangle_s,
\qquad s\operatorname{Var}(aX+M)<1.
\]
实际配分函数小于 Gaussian 配分函数，产生的归一化修正为负，故可直接舍去；没有另添一个 \(O(\lambda)\) 常数。

再次，原生方向满足精确的一侧比较
\[
s\mathcal T_{\lambda,\tau}
=E_s(U_\tau,U_\tau)-E_s(U_{{\rm out},\tau},U_\tau)
\le E_s(U_\tau,U_\tau).
\]
这利用正源之间的逐项非负性，避免把表面支撑的出口源强行用体积包络逐系数支配。

最后，设 \(A_\tau=\sqrt vU_\tau\)、\(B=M/\sqrt v\)，取
\(S_\tau=\alpha A_\tau+B\)、\(\alpha=c_0\rho^{9/4}\)。已继承的 SQ 预算给
\(\operatorname{Var}A_\tau\le C_0\rho^{-3}\)，从而
\(\operatorname{Var}S_\tau\le9/4\)。统一 cell 平均中，\(k\ge1\) 个近端标签只损失 \(\rho^{-3(k-1)}\)。展开全部五种四阶项并除以 \(\alpha^2\)，最坏两项正好平衡为 \(\rho^{-9/2}\)，得到主引理。它使用原外包络的真实方差，未以交叉增益替代物理归一化。

## 固定分离构形的验收也已支付

若将来主引理右侧保留正下界，则 \(B_R(g)\ge b_*>0\)。本轮还证明：任一指定自旋对满足 \(|x-y|_\infty<dR\) 的四阶贡献至多为
\[
C(d^3+R^{-3}).
\]
关键是扣除同对恒等项后
\[
-\kappa_4(\sigma_x,\sigma_y,\sigma_a,\sigma_b)
\le G(x-a)G(y-b)+G(x-b)G(y-a),
\]
并且同一宽包络的单点响应不超过 \(Ch_R\)。六种近对窗口一起仍可删除，且 \(d>0\) 先固定再取大尺度。

随后对 \(g\) 作有限平滑分割并取一个固定子列，得到四个彼此分离、在重标度坐标中固定的正源 \(g_1,\ldots,g_4\)。它们满足
\[
\operatorname{Cov}(X_R(g_1)X_R(g_2),X_R(g_3)X_R(g_4))
\le(1-\epsilon)W_R,\qquad
\frac{W_R}{\operatorname{Var}(X_R(g))^2}\ge c>0,
\]
其中 \(W_R\) 是两个交叉 Wick 项之和，\(\epsilon,c\) 都不随 \(R\) 缩小。这是某个固定正比例的宏观构形；不声称它就是预先指定的原始近融合窗口，也不声称对任意小比例都成立。继承的紧性和四阶矩收敛随后给非高斯子列。所有这些结论目前仍以临界正响应下界为条件。

## 实际尝试的失败

[relative-tilt-obstruction](../work/relative-tilt-obstruction.md) 精确否定了本轮最先尝试的加强：仅用原始单个混合四阶缺口控制有限倾斜。在连通、同耦合的 U 形最近邻路径上，固定 \(\lambda\) 后，初始归一化混合缺口 \(K_0\to0\)，但有限缺口始终满足
\[
K^{(\lambda)}>\lambda+(1-\lambda)K_0.
\]
完整推导显示，遗漏的是远源及混合四阶响应。该例在固定近远比例下的真实 Wick 权重仍指数趋零；它只否定普适有限律估计，不是临界体态反例。新主引理正是通过保留完整正包络四阶量修复这一点。

[tilt-transport](../work/tilt-transport.md) 沿同一 Riccati 方程得到精确正 Duhamel 表示与两个正方差积分。零初始增益在传输下可漂移；即使完全保持零增益，正平方分解也不给混合积分的正号。六点路径给出严格的混合负值证书，但其比较源不是原生出口源，正文明确限定了反例用途。

[field-mixture-response](../work/field-mixture-response.md) 把同一二次扰动写成正确带配分函数权重的普通正外场混合。真实原生方向严格分解为协方差压低与磁化乘积之差；丢弃后者的预算为
\[
\frac{3\lambda}{2(1-\lambda)^2}.
\]
十二点图、两点均匀起点和真实原生出口律的三个读出自旋检验表明，磁化修正具有两种严格符号，GHS 与相同初始增益不能给出两个读出的排序。第二例的读出与出口有重叠，已明确记录；两例的完整有限响应都为正，**没有把它们误报成负原生响应反例**。该表示中的删项误差不属于主引理的物理传递误差。

## 最关键的一条剩余不等式

本轮选择的充分估计现在是
\[
\boxed{
\overline{(\mathcal T_{\lambda,\tau}(\rho R,R))_+}
\ge\epsilon_0>0
\quad\text{在无穷多个真实临界 SQ 尺度上},
}
\]
其中某个 \(\rho>0\) 与 \(0<\lambda\le1/4\) 先固定，\(\epsilon_0\) 不随 \(R\) 缩小。全部源、出口律、扰动大小和平均权重已经指定。**这个下界尚未证明。** 原来 C20 的导数方向性下界也仍未证明；此处给出的是同一有限扰动线对最终目标的新充分判据，不宣称两个判据等价。

若框内成立，主引理直接给
\[
\limsup_R B_R(g)\ge c_*\rho^{9/2}\epsilon_0>0,
\]
无需再减去固定 \(2\lambda/(1-\lambda)\)。固定构形的正权重、恒等项扣除和非高斯子列转移已在正文全部支付。

## 物理边界

- **精确临界性。** 只在原生近增益、远方差、外包络方差均与 \(h_R\) 可比，且 susceptibility 预算可在任意大记录中使用时，主引理的常数才具有所述统一性。有限模型的 Lee–Yang、DSS、GHS 正号本身不构成临界严格收缩。
- **非临界对照。** 固定 \(\beta<\beta_c\)、\(R\gg\xi_\beta\) 时，逆增益源的系数可指数增大，临界系数比较失效，物理 Wick 权重仍指数截断。点态或增益归一化的有限响应不能恢复它。允许 \(r,R\ll\xi_\beta\) 的近临界行为；本轮不使用有序态。
- **同一读出与自相似。** 每个近尺度比较保持同一个 \(M_R\)。整组 \((r,R)\mapsto(2r,2R)\) 改变远源。旧的有限层权重复制仍有效；跨远源的有符号比较和任意长统一严格迭代仍未证明。
- **OPE 与极限。** 先在固定参数、有限支撑下取自由热力学极限，再固定 \(\rho\)、\(\lambda\)，再取 \(R\to\infty\)。分离窗口阈值在一个拟证的统一缺口之后选定，并在子列上固定。没有用消失近对窗口、\(\lambda\uparrow1\)、数值共形谱、已有 CFT 或临界指数替代目标；结论也不局限于排除正 Coulomb 振幅分支。

## 核验与来源

本轮实际运行并通过三份新程序：

- [verify_tilt_binder.py](../script/verify_tilt_binder.py)：独立枚举 4096 个自旋构形，检查到十二阶的标量及全部混合矩缺口、二项式系数提取、冻结原生出口，以及用有理端点和正量平方认证实际有限倾斜上界。
- [verify_relative_tilt.py](../script/verify_relative_tilt.py)：三个真实诱导 U 形路径的完整自旋求和，核验混合缺口、有限倾斜及固定外包络的真实方差和消失权重。
- [verify_field_mixture.py](../script/verify_field_mixture.py)：两组三自旋读出的原生出口、正场协方差分解、全场符号公式与精确 Gaussian 混合重构；不用数值积分充当证明。

在本 unit 中执行 uv run python script/对应文件名.py。程序只用标准库整数和 Fraction；实际非有理扰动参数均保留为其正确函数值，仅通过明确标注的有理上下界认证。一般证明、全阶求和与宏观权重在正文，有限图算术不替代临界下界。

新增经典输入只限于正文核对并引用的 Lee–Yang 正源定理及标准乘积表示。临界好尺度、截断、紧性与矩收敛仍只采用既定 backend **963928ab8445ebc76d2e48413411afc271d107d8** 及其 field-interface；未读取另一会话在 backend 的新推导作为本轮输入。主仓给定 ref 无法访问的边界仍保留。入口、两份 input 和所有旧 unit 均未修改；本轮全部推导只写此新 unit。
