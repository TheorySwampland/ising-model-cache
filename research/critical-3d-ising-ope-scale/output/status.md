# 状态

**尚未证明非高斯标度子列。** 本次接续提交 [7029e9348213992063efc4f991e0628813b6f674](https://github.com/ACACIA0047/ising-model-cache/commit/7029e9348213992063efc4f991e0628813b6f674)，继续沿同一个远端读出的有符号共同 Green 势推进。新引理把其无穷小响应改写成一个有限的远端铁磁耦合扰动，并给出不随近块大小增长的显式误差；同时证明任意零初始交叉增益线性源的真实有限方差下降。平方损失尚未给出目标要求的方向性正下界。

## 新引理：有限远端扰动

完整推导见 [quadratic-tilt-response](../work/quadratic-tilt-response.md)。固定原状态的非负远源 \(M=M_R\)，令 \(v=\langle M^2\rangle_0\)、\(F_X=\langle XM\rangle_0\)，并定义辅助测度
\[
\langle f\rangle_s=
\frac{\langle f e^{sM^2/2}\rangle_0}{\langle e^{sM^2/2}\rangle_0},
\qquad \lambda=sv\in(0,1).
\]
它只增加远源支撑内部的铁磁两体耦合；近区条件自旋律不变。所有源系数、初始增益和出口测度均冻结在原状态。目标仍是未扰动的、精确 \(\beta_c\) 最近邻无限体积自由态。

设 \(C_s\) 为包含各源的有限站点集上的两点矩阵，\(w\) 为 \(M\) 的系数，\(f=C_0w\)。证明了矩阵估计
\[
\boxed{C_s\preceq C_0+\frac{s}{1-sv}ff^{\mathsf T}.}
\]
证明使用 DSS 对任意外场的逐项截断相关上界：先以非负 \(w_iw_j\) 求和，再对任意有符号场方向二次求导，得到
\(Q_s=-\kappa_{4,s}(\sigma_i,\sigma_j,M,M)\succeq0\)。随后直接积分
\[
C_s'=C_sww^{\mathsf T}C_s-\tfrac12Q_s,
\qquad (C_s^{-1})'\succeq-ww^{\mathsf T}.
\]
没有把 DSS 的逐项结论假装成外场协方差矩阵序，也没有把有限边际当成另一个两体 Ising 模型。

对正线性源另由 GKS、Lebowitz 得到
\[
0\le\langle XY\rangle_s-\langle XY\rangle_0
\le\frac{sF_XF_Y}{1-sv},
\qquad F_X\le F_X(s)\le\frac{F_X}{1-sv}.
\]
因此有限扰动余量
\(E_s=C_0+sff^{\mathsf T}/(1-sv)-C_s\)
既半正定又逐项非负。归一化后的核
\[
K^{(\lambda)}_{ij}
=\frac{1-\lambda}{sF_iF_j}E_s(i,j)
\]
仍有对角元一、取值在 \([0,1]\)，且六点响应估计给出
\[
\boxed{|K^{(\lambda)}_{ij}-K_{ij}|\le\tfrac32\lambda.}
\]
这个误差不含小交叉增益的倒数，也不随 \(R\) 增大。

## 同一个 Green 势的有限变化

继续使用 [common-green-response](../work/common-green-response.md) 的原生游走及完整出口律：
\[
P(x,z)=\frac{F_z}{\sum_{w\sim x}F_w},\qquad
U=\sum_x\frac{\mu_x}{F_x}\sigma_x,\qquad
U_{\rm out}=\sum_z\frac{\omega_z}{F_z}\sigma_z,
\qquad R_U=U-U_{\rm out}.
\]
其中 \(\mu\) 是边长 \(r\) 的近块均匀起点，\(\omega\) 是其三倍缓冲域的出口概率。两源的初始交叉增益均为一，因此 \(F_{R_U}=0\)。令
\[
\mathcal T_\lambda(r,R)
=-\frac v\lambda
\left[\langle R_UU\rangle_{\lambda/v}-\langle R_UU\rangle_0\right].
\]
新引理证明
\[
\boxed{
|\mathcal T_\lambda-N_0|\le\frac{2\lambda}{1-\lambda},
\qquad
|\mathcal T_\lambda-N|\le\frac{2\lambda}{1-\lambda}+\frac Cr.
}
\]
这里 \(N_0=\tfrac12Q(R_U,U)\) 是完整出口势，\(N\) 是原目标点停时势；第二式仅在已有临界 SQ 几何上使用 \(0\le N_0-N\le C/r\)。对近父块作规定的均匀平均后误差不变。

证明的关键是保留两个交叉增益的六点估计
\[
0\le\operatorname{Cov}_s(XY,M^4)
\le12F_X(s)F_Y(s)\langle M^2\rangle_s.
\]
它由 Newman 的正多项式递归不等式两次推出。结合精确二阶导数，两个正源相关的二阶响应均位于
\([-v/(1-sv)^3,3v/(1-sv)^3]\)，故相减后可直接积分端点变化。逐个内部 Green 项取绝对值会留下 \(O(r^2)\) 占据时间；本引理避免了这一损失。

矩阵引理还给出真实的
\[
\operatorname{Var}_s(R_U)\le\operatorname{Var}_0(R_U).
\]
但是 \(\mathcal T_\lambda=E_s(R_U,U)/s\) 是混合矩阵元。半正定性只控制它的绝对值，不能给出所需正号或固定严格因子。此区别是本次已闭合引理与未闭合临界目标之间的边界。

## 实际尝试及失败项

[critical-flux-response](../work/critical-flux-response.md) 沿同一远端扰动检验临界有限集通量。若自由有限集避开远源，其受限配分函数及穿界耦合完全不变，通量本身的扰动导数为零。若改用全态 Simon 差值，精确 Green 加权响应为
\[
N_D^0=
\frac{(\mathcal F_R^\circ)'(0)-(6t_c-1)\mathcal C_R/2}{6t_c}
+O(r^{-1}),
\qquad \mathcal C_R\ge0.
\]
两大项分别只有 \(O(r^2)\) 控制，必须保留它们的抵消。\(\mathcal C_R\) 已经扣除同对恒等项，不能再当作真空项删掉。

该尝试还得到实际临界窗口中的定量磁性余量：平滑远源给出
\[
\frac{t_c\sum_{z\sim x}F_z}{F_x}-1
=6t_c-1+O(R^{-2})\ge\frac15-O(R^{-2}).
\]
正文以自避免路径展开和 GHS 证明 \(t_c\ge1/5\)，没有使用数值临界耦合。原磁性比较并未渐近饱和，不能先扔掉余量再求导；即使另行得到通量导数非负，交叉 Wick 响应也可完全支付该正号。仍需超出显式协方差项的方向性余量。

[block-projection-response](../work/block-projection-response.md) 对同一 \(N_0\) 积分掉整个近块。设外部条件均值 \(V=E[U\mid\mathscr F]\)，条件方差 \(v_\Omega=\operatorname{Var}(U\mid\mathscr F)\)，则严格有
\[
N_0=-\tfrac12\operatorname{Cov}(v_\Omega,M^2)
+\tfrac12Q(V-U_{\rm out},V).
\]
一般混合边界场下，第一项的正号未被假设。进一步构造真实最近邻诱导矩形环：即使第一项符号有利且 \(V=U_{\rm out}\) 精确成立，规定的增益归一化均匀近源仍满足
\[
\eta_{\rm in}\longrightarrow\frac{1-t^2}{2(1+t^2)}>0,
\qquad \frac{N_0}{\eta_{\rm in}}=O_t(L^{-2})\longrightarrow0.
\]
固定 \(L/R\) 且保留宏观缓冲也成立。正文逐项计算其条件协方差核、出口律与外包络真实方差，并证明物理交叉 Wick 权重至多为 \(C_t t^{2R+L}\)。该有限薄图没有三维临界 SQ 性质，**不是目标态的反例**；它说明仅靠块条件化及有利平方符号仍不能取得严格因子。

[residual-sign](../work/residual-sign.md) 还补上同一局部三次尝试的全温度证书：三个真实叶子组成的零交叉增益补偿奇场 \(Z_{ijk}\) 满足
\(\operatorname{Cov}(Z_{ijk}\sigma_4,M^2)=t^3R_x(4)<0\)
对所有 \(0<t<1\) 成立。整数高温多项式给出完整因子化。这排除补偿后保留孤立三次 Wick 正项的普适下界；不排除临界宏观 Green 平均的抵消。

## 已付清的项

| 项 | 已证明的预算或边界 |
| --- | --- |
| 共同 Green 权重 | 穿孔核换为同一出口核的代价 \(O(r^{-1})\)。 |
| 重复点与条件自旋接触 | 局部偶函数协方差 \(\le C_f\max F_x^2\)，结合三维 Green 能量给 \(O(r^{-1})\)。 |
| 固定局部场和简单游走 | [smooth-readout-response](../work/smooth-readout-response.md) 的 \(O(\rho^2)+O(r^{-1})\)；固定 \(\rho\) 下第一项必须保留。 |
| 有限远端扰动 | 本次误差 \(2\lambda/(1-\lambda)\)，不含 Green 占据时间因子；固定 \(\lambda\) 时它不是 \(o_R(1)\)。 |
| 恒等项 | 所有偶响应均从 \(\operatorname{Cov}(XY,M_R^2)\) 定义。 |
| 物理四阶权重 | [critical-scale-weight](../work/critical-scale-weight.md) 给 \(B_R(g)\ge c\rho^3(1-\eta_{\rm in})\)，使用一个固定光滑外包络的真实方差。 |
| 消失近对窗口 | 删除 \(|x-y|<\alpha r\) 的损失 \(O(\alpha^3)+O(r^{-3})\)；可在固定 \(\alpha>0\) 的壳中保留已有正缺口。 |

此前的 [innovation-correction](../work/innovation-correction.md) 与 [two-walk-response](../work/two-walk-response.md) 已说明非线性 innovation 的 DSS 误用、双 Green 平方与混合方向的区别及双游走出口几何的缺失；本轮没有把这些未付款重新当作输入。

## 最关键的一条剩余不等式

横线表示同一父块内的规定均匀近块平均。继续以同一个已指定的 \(B_G,U,M_R\) 为对象，剩下
\[
\boxed{
-\frac12\overline{\operatorname{Cov}(B_GU,M_R^2)}
\ge\delta\,\eta_{{\rm in},\beta_c}(\rho R,R)+o(1),
\qquad\delta>0.
}
\]
这里 \(B_G=\sum_x\nu_xB_x/F_x\)、\(\nu=(I-P_\Omega)^{-\mathsf T}\mu\)，局部补偿 \(B_x\) 及全部权重见共同 Green 引理。要求一个固定 \(\rho>0\)、无穷多个真实临界 SQ 尺度和不随 \(R\) 缩小的 \(\delta\)。框内只是选定的充分估计，**尚未证明**。

本次引理给出可直接核验的充分有限变化版本：对某个固定 \(0<\lambda<1\)，证明
\[
\overline{\mathcal T_\lambda}
\ge\delta\eta_{\rm in}+\frac{2\lambda}{1-\lambda}+o(1).
\]
这仍是同一个方向性缺口的下界，不是另加一个独立的研究目标；显式扰动误差不能省略。

若框内估计成立，原精确停时式给出 \(\eta_{\rm in}\le(1+\delta)^{-1}+o(1)\)，继而
\[
\limsup_R B_R(g)\ge c\rho^3\frac{\delta}{1+\delta}>0.
\]
固定近对壳中保留正缺口后，继承的紧性与矩收敛给非高斯子列。这个推论不限制假想高斯协方差的形状，也不只排除正 Coulomb 振幅分支。当前尚不能去掉其条件。

## 物理边界

- **临界性。** 精确 \(\beta_c\) 用在任意大 SQ 窗的 \(F_x\asymp h_R\)、远方差 \(v_R\asymp h_R\)、外包络方差 \(V_R(g)\asymp h_R\) 及统一电导比较。新增矩阵与有限扰动引理本身对其他温度也成立。固定 \(\beta<\beta_c\)、\(R\gg\xi_\beta\) 时，分离构形的真实 Wick 权重仍被 \(Ce^{-cR/\xi_\beta}\) 截断；固定 \(\lambda<1\) 最多把交叉增益放大 \((1-\lambda)^{-1}\)，无法恢复宏观权重。允许 \(r,R\ll\xi_\beta\) 的近临界行为，未使用有序态。
- **自相似。** 近尺度比较冻结同一 \(M_R\)，一端出口保持 \([r+1,2r]\) 的壳。整组 \((r,R)\mapsto(2r,2R)\) 改变远源。已有任意预先固定层数的权重复制，常数允许依赖层数；跨远源的有符号比较及任意长统一严格迭代仍未证明。DSS 或有限方差下降的正号不计作严格收缩。
- **OPE 与极限。** 先在固定参数、有限支撑下取自由热力学极限，再固定 \(\rho>0\) 和本次辅助 \(0<\lambda<1\)，然后 \(R\to\infty\)。以后才可讨论 \(\rho\downarrow0\)。不令 \(\lambda\uparrow1\) 随 \(R\) 追赶奇点，不输入数值谱、已有 CFT 或临界指数。
- **验收。** 必须同时取得固定比例、固定正缺口和正方差归一化权重。有限图严格符号、条件方差下降、消失窗口差异及小分母中的点态比值均不单独满足验收。

## 核验与来源

本次实际运行并全部通过：

- [verify_tilt.py](../script/verify_tilt.py)：4096 个原始自旋构形、整数倾斜权重、独立有理重加权公式、一阶与二阶响应、冻结的原生出口律、实际有限方差下降及完整十一维零初始增益子空间的精确半正定性。真实扰动参数为 \(s=\operatorname{arctanh}(1/10)\)；程序仅对标明的较弱有理包络 \(s_{\rm upper}=10/99\) 检查完整 Gaussian 上界，没有把 \(s\) 当成有理数。
- [verify_block.py](../script/verify_block.py)：三个实际诱导矩形环的全部自旋求和，核验条件核含对角项、远读出、均匀源的调和出口、响应恒等式及固定外包络方差。
- [verify_response.py](../script/verify_response.py)：原局部与接触恒等式、64 种邻域 Walsh 展开；新增全温度三次反例的整数高温多项式及原测度独立有理核验。

运行方式是在本 unit 内执行 uv run python script/对应文件名.py。程序仅用标准库整数和 Fraction，不使用 Monte Carlo。一般引理的证明在正文，小图算术仅作独立代数检查与反例证书。此前已通过的 [verify_innovation.py](../script/verify_innovation.py) 和 [verify_two_walk.py](../script/verify_two_walk.py) 本轮未修改。

DSS、Newman 递归不等式与 Duminil-Copin–Tassion 有限集判据均在推导处给出原始来源。临界好尺度与高温截断仍只使用固定 backend **963928ab8445ebc76d2e48413411afc271d107d8**；紧性与矩收敛沿用该快照的 field-interface。主仓指定的 **4883f0d3...** ref 返回无法找到提交，未从无法固定的来源新增输入。入口、两份 input 与旧 unit 全部只读；本次推导和核验只写此新 unit。
