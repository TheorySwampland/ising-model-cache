# 状态

**最小待证命题仍是：存在先固定的 \(\rho>0\)、\(0<\lambda\le1/4\) 和 \(\epsilon_0>0\)，使同一原生有限响应满足**
\[
\boxed{\quad
\overline{(\mathcal T_{\lambda,\tau}(\rho R,R))_+}
\ge\epsilon_0
\quad\text{在无穷多个精确临界 SQ 尺度上。}\quad}
\tag{BT27}
\]
**本轮没有证明这个下界，非高斯标度子列仍未闭合。** 接续 [d38e7b95ac57b4ece5559d5adc81fa557352fe3d](https://github.com/ACACIA0047/ising-model-cache/commit/d38e7b95ac57b4ece5559d5adc81fa557352fe3d)，直接尝试从正对角耗散、原生 Green 放大及精度矩阵的导通率比较得到它。本轮的实质结果是一个匹配的接触引理与一个实际三维最近邻模型的精确符号检验：前者量化这一正项为何不足，后者否定继续使用所需的一条导通率单调性前提。

## 固定对象

沿用原远源 \(M=M_R\)，\(v=\langle M^2\rangle_0\)、\(F_x=\langle\sigma_xM\rangle_0\)、\(s=\lambda/v\)，以及有限倾斜
\[
\langle f\rangle_s=
\frac{\langle f e^{sM^2/2}\rangle_0}{\langle e^{sM^2/2}\rangle_0}.
\]
原生游走 \(P(x,z)=F_z/\sum_{w\sim x}F_w\)、均匀近块源 \(U_\tau\)、三倍缓冲域的出口源 \(U_{{\rm out},\tau}\) 全部冻结在原状态，且两源对 \(M\) 的增益都为一。待证响应仍为
\[
\mathcal T_{\lambda,\tau}
=-\frac1s\left[
\langle(U_\tau-U_{{\rm out},\tau})U_\tau\rangle_s
-\langle(U_\tau-U_{{\rm out},\tau})U_\tau\rangle_0
\right].
\]
目标场始终是未扰动的精确 \(\beta_c\)、零场、无限体积自由态。

## 新引理：接触放大的准确强度

完整推导在 [contact-coercivity-test](../work/contact-coercivity-test.md)。在一个临界 SQ 记录中固定 \(M_R\)，令 \(\mu_\tau\) 为边长 \(r\) 的近块上的均匀概率，\(\Omega_\tau\) 为其三倍缓冲域，\(G_\Omega=(I-P_\Omega)^{-1}\)。对真实原生游走定义
\[
H_\tau(x,y)=\mathbb P_x(T_y<T_{\Omega^c}),
\qquad H_\tau(y,y)=1.
\]
本轮证明，对同一记录内从格距一到 \(cR\) 的全部 dyadic 近尺度，统一地有
\[
\boxed{\quad
\sum_{x,y}\mu_\tau(x)\mu_\tau(y)H_\tau(x,y)
\asymp \mu_\tau^{\mathsf T}G_\Omega\mu_\tau
\asymp r^{-1}.\quad}
\]
没有舍弃重复点，也没有把真实游走换成简单随机游走。

本次实际加入并使用的工具是 **Dirichlet 逆型的 Rayleigh 变分下界**。可逆质量与导通率分别为
\[
m_x=F_x\sum_{z\sim x}F_z\asymp h_R^2,
\qquad c_{xz}=F_xF_z\asymp h_R^2,
\qquad G_\Omega=L_c^{-1}D_m.
\]
取在近块上等于一、在缓冲域外等于零的线性截断函数，其能量至多 \(Ch_R^2r\)。Rayleigh 商因此给 \(c/r\) 的下界；三维对角 Green 有界与傅里叶能量给匹配的上界。这确认了原生 Green 放大的准确量级，排除了原先 \(O(1/r)\) 上界只是粗估而漏掉额外幂次的可能。

它直接作用于固定 \(\lambda\) 的待证响应。已有有限缺口核
\[
K^{(\lambda)}_{xy}
=\frac{(1-\lambda)E_s(\sigma_x,\sigma_y)}{sF_xF_y}
\in[0,1],\qquad K^{(\lambda)}_{xx}=1
\]
在先击中 \(y\) 或退出缓冲域的分解中，完整出口差的显式接触项恰为
\[
H_\tau(x,y)
\left[1-\mathbb E_yK^{(\lambda)}_{X_{T_{\Omega^c}},y}\right]
\in[0,H_\tau(x,y)].
\]
因此它对 \(\mathcal T_{\lambda,\tau}\) 的贡献至多 \(C/[(1-\lambda)r]\)。这里没有先令 \(\lambda\to0\)，也没有另减一个扰动误差。匹配下界属于 \(H\) 的包络；有限出口接触中的额外方括号可能消失，未对它声称匹配下界。

## 所有近层的物理权重仍不足

令 \(g_R(x)=R^{-3}g(x/R)\)，\(V_g=\operatorname{Var}X_R(g)\asymp h_R\)。在有正平台的近父块内，直接用原系数定义接触包络的真实方差归一化贡献
\[
\mathcal C_R(r)=\frac1{V_g^2}
\sum_\tau\sum_{x,y\in\tau}
2g_R(x)g_R(y)F_xF_yH_\tau(x,y).
\]
这是原始系数逐项求和，没有反向使用 Binder 传递不等式。约 \((R/r)^3\) 个近块、每块 \(r^6\) 对点、平均击中概率 \(\asymp r^{-1}\)，给出
\[
\boxed{\qquad
\mathcal C_R(r)\asymp\frac{r^2}{R^3},
\qquad
\sum_{2^j\le cR}\mathcal C_R(2^j)=O(R^{-1})\longrightarrow0.
\qquad}
\]
全部层使用同一个 \(M_R\)。即使容许同一构形在不同层重复计数，仍只有这个上界；固定 \(r/R=\rho>0\) 的单层为 \(\asymp\rho^2/R\)。有限 \(E_s/s\) 的接触贡献至多为上述包络的 \(1/[2(1-\lambda)]\) 倍。

因此，单位对角缺口加上原生 Green 放大，连同任意多近层的累计，都不能独自给 BT27。这一结论只针对显式接触项；**剩余的带符号、非局部 Green 势没有被证明为小量，也没有被舍弃。** 它正是这次直接下界尝试尚未控制的部分。

## 精度比较的精确检验

为继续控制非局部部分，实际检验了一个更强的可用前提：远端铁磁倾斜能否使近端精度算子增加非负导通率，从而允许 Dirichlet 比较。完整计算在 [precision-obstruction](../work/precision-obstruction.md)。

记 \(C_s\) 为真实自旋协方差，\(\mathcal K_s=C_s^{-1}\)。已有 DSS 方程只给
\[
\mathcal K_s'=-ww^{\mathsf T}
+\tfrac12\mathcal K_sQ_s\mathcal K_s,
\qquad M=w^{\mathsf T}\sigma,\quad Q_s\succeq0.
\]
远源支持外的主块为正半定。增加非负导通率还要求非对角增量非正；这条附加前提可以在真正的最近邻 Ising 测度中直接判定。

取自由边界、统一 \(\tanh\beta=1/5\) 的诱导 \(3\times3\times2\) 三维方块，以 \(6i+2j+k\) 编号。远源为中央竖边的 \(M=\sigma_8+\sigma_9\)，倾斜只增强这条实际最近邻边；近端为 \(x=1\)、\(y=17\)。两个近端局部星都不含远源支持。全构形精确算术给
\[
\boxed{\qquad
\frac1{10^9}
<\left.\partial_s(\mathcal K_s)_{1,17}\right|_{s=0}
<\frac{11}{10^{10}}.
\qquad}
\]
两个对角导数相等且大于这个正非对角导数。因此该近端 \(2\times2\) 增量正定，但不具有增加非负导通率所需的符号。一个有效精度耦合确实减弱了。正文另给九点方格的非局部精度条目及有限倾斜的严格分数证书，分别否定与原生局部算子的直接同一化及有限步导通率单调性。

这一检验使尝试有了可判定的失败位置。它不否定精度矩阵本身可能具有 M-matrix 性质，不否定仅依靠二次型的 Rayleigh 比较，也没有构造负的原生 \(\mathcal T\)。这些有限模型不是临界体态反例；临界特定几何是否能控制剩余混合项，仍未解决。

## 已付清的传递与唯一待证项

前次已闭合的 [tilt-binder-transfer](../work/tilt-binder-transfer.md) 保持有效：
\[
B_R(g)\ge c_*\rho^{9/2}
\overline{(\mathcal T_{\lambda,\tau}(\rho R,R))_+},
\qquad 0<\lambda\le1/4.
\]
它没有固定的加性 \(\lambda\) 损失。正 Binder 下界到固定分离正权重构形、去恒等偶通道相对 Wick 缺口，以及利用已继承紧性和矩收敛抽取非高斯子列的传递，也已在该文证明。这些结论仍以 BT27 为条件。

本轮没有提出另一份等价判据。**最关键的剩余不等式就是开头的 BT27。** 已付清的是正对角项经完整原生传播后的量级、全部近层的实际物理权重，以及所尝试精度比较的确切失效位置；尚未付清的是能在真实临界厚窗口中保留固定正量的完整原生混合响应。

## 边界

- **精确临界性。** \(\beta_c\) 用在继承的 SQ 输入：任意大记录中，整个放大近窗的 \(F_x\)、远方差及外包络方差与 \(h_R\) 统一可比。因此一个记录可同时承载任意多近层，而无需假设每个小尺度也为 SQ 记录。Dirichlet 代数和 DSS 正号本身不提供临界严格收缩。
- **亚临界对照。** 固定 \(\beta<\beta_c\)、\(R\gg\xi_\beta\) 时，直接使用 \(H\le1\)、宏观分离的指数衰减及 \(V_g\ge cR^{-3}\)，得到全层接触权重至多 \(C_\beta R^6e^{-2c_\beta R}\)。没有在该区间假定近窗导通率统一可比。点态单位对角仍成立，其物理权重却被截断；允许 \(r,R\ll\xi_\beta\) 的近临界行为，未使用有序侧。
- **同一读出。** 本轮逐层比较和累计始终固定 \(M_R\)。整组 \((r,R)\mapsto(2r,2R)\) 会更换远源，尚未得到该变换下非局部剩余响应的严格复制或收缩。有限模型反例仅检验普适代数前提。
- **OPE 与验收。** 恒等项已通过连通偶响应与四累积量扣除；固定 \(\rho>0\)、\(\lambda\) 后才令 \(R\to\infty\)。微观接触及其全层总和此次被实际证明不足。没有用数值共形谱、现成 CFT、临界指数、消失近对窗口或排除正 Coulomb 分支替代验收条件。

## 核验与来源

已运行并通过 [verify_precision.py](../script/verify_precision.py)：在本 unit 执行

    uv run python script/verify_precision.py

它对九点图的 512 个状态和十八点图的 262144 个状态作整数求和，使用 Fraction 解逆协方差列方程，逐行验证每个方程，并认证正文的精确分数、有限步增量和严格有理区间。接触引理的一般证明在正文，有限枚举不替代临界估计。

临界输入仍只取固定 backend **963928ab8445ebc76d2e48413411afc271d107d8** 及既定 field-interface；主仓给定 ref 无法访问的边界不变。没有采用另一会话的新 backend 推导。本次提交只包含本 unit 的两份新推导、一份验证脚本及本状态页；入口、input 与所有旧 unit 均未修改。
