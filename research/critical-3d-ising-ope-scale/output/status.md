# 状态

**尚未证明非高斯标度子列。** 本次接续 `53a5b50ad5299b3499fca139a1bb3eb42612c0aa`，继续深挖同一远端读出的有符号 Green 势。新增两个已闭合的估计：把依赖第二近点的穿孔 Green 核统一成共同占据权重，误差为 \(O(r^{-1})\)；把源依赖的局部补偿和加权游走换成固定局部场与简单游走，误差为 \(O(\rho^2)+O(r^{-1})\)。真正的临界方向性下界仍未证明。

## 新引理：共同 Green 势

完整推导见 [common-green-response](../work/common-green-response.md)。保持原 Ising 态和同一个非负远磁化 \(M_R\)，沿用
\[
F_x=\langle\sigma_xM_R\rangle,\qquad
P(x,z)=\frac{F_z}{\sum_{w\sim x}F_w},\qquad
B_x=\tanh\!\left(\beta\sum_{z\sim x}\sigma_z\right)
-\frac{F_x}{\sum_{w\sim x}F_w}\sum_{z\sim x}\sigma_z.
\]
在近块的三倍缓冲域 \(\Omega\) 内只杀死出界游走。令
\[
G_\Omega=(I-P_\Omega)^{-1},\quad
\nu=G_\Omega^{\mathsf T}\mu,\quad
U=\sum_x\frac{\mu_x}{F_x}\sigma_x,\quad
B_G=\sum_x\frac{\nu_x}{F_x}B_x,
\]
其中 \(\mu\) 是边长 \(r\) 的近块均匀概率。原停时势满足
\[
\boxed{N(r,R)=-\frac12\operatorname{Cov}(B_GU,M_R^2)+O(r^{-1}).}
\]
现在全部第二近点共用同一个正占据权重 \(\nu\)，没有未估计的穿孔核或重复点项。逐块构造后，在固定近父块内均匀平均，上式与误差界仍成立。

关键新增估计是：对任意固定有限支撑的有界偶函数 \(f\)，
\[
|\operatorname{Cov}(f,M_R^2)|
\le C_f\left(\max_{x\in\operatorname{supp}f}F_x\right)^2.
\]
正文明确陈述 Newman 递归 Gaussian 不等式，对两个远自旋各应用一次，再作有限 Walsh 展开。结合 GKS 的邻点比较，得到
\[
|\operatorname{Cov}(1-T_x^2,M_R^2)|\le C_\beta F_x^2.
\]
这项不需要临界指数。它和三维 Green 能量界共同支付条件自旋接触修正；去掉目标点杀死的代价另由 \(0\le N_0-N\le H\le C/r\) 精确控制。

## 固定局部场与平滑远源

[smooth-readout-response](../work/smooth-readout-response.md) 把差分移到同一光滑远源的确定性系数上，证明
\[
|(I-P_0)F_x|\le Ch_R/R^2,\qquad P_0f(x)=\tfrac16\sum_{z\sim x}f(z).
\]
没有假设两点函数的导数或标度极限。使用与远源无关的固定局部奇场
\[
D_x^0=T_x-\tfrac16\sum_{z\sim x}\sigma_z
\]
及共同的简单游走 Green 权重，得到精确式
\[
\eta_{\rm in}=(1+e_F)\eta_{\rm out}^0-N_D^0+d_0,
\qquad |e_F|\le C_F\rho^2,\quad |d_0|\le C/r.
\]
输出仍使用同一 \(M_R\)，且近对距离在 \([r+1,2r]\) 的 \(\ell^\infty\) 壳内。进一步用
\((I-P_0)(Fu_P)=((I-P_0)F)u_P\) 比较调和出口测度，证明
\[
\left|N_D^0+\frac12\operatorname{Cov}(B_GU,M_R^2)\right|
\le C_*\rho^2+C/r.
\]
这避免了对有符号 Green 被积项逐项取绝对值。\(O(\rho^2)\) 在固定 \(\rho\) 下不消失；若仅证明 \(N_D^0\ge\delta\eta_{\rm in}+o(1)\)，还必须满足 \(\delta>C_F\rho^2\)，不能把这一点略掉。

## 实际尝试的失败

[innovation-correction](../work/innovation-correction.md) 完整推导真实条件自旋 innovation 的有限程修正。正确的双 Green 恒等式给出
\[
-\tfrac12\operatorname{Cov}(B_G^2-\Xi_G^2,M_R^2)
=\tfrac12Q(U-U_{\rm out},U-U_{\rm out})+O(r^{-1})
\ge-O(r^{-1}).
\]
它支付补偿后的平方响应，没有支付单 Green 势需要的方向性内积。把 innovation 单独解释成正的双游走相交项，会漏掉这个抵消。实际六叶子 Ising 星图中，对每个 \(\beta>0\)，innovation 有一个主子矩阵
\[
a\begin{pmatrix}1&-\tanh\beta\\-\tanh\beta&0\end{pmatrix},\qquad a>0,
\]
其行列式为负，在真实杀死游走的一个正占据权重上也严格为负。因此不能把线性自旋源的 DSS 正性推广到这些非线性变量。

[two-walk-response](../work/two-walk-response.md) 检验两个近点都移动的尝试。移动碰撞确实可支付为 \(O(r^{-1})\)，但首次出界不再保证较大近对距离。更重要的是，十二点最近邻 Ising 图中的一个正乘积平均精确给出
\[
\mathcal N_2=-\frac{50676500}{1036951232967}<0.
\]
同一图中固定局部场还有
\[
\operatorname{Cov}(D_7^0\sigma_6,M^2)=\frac{95616}{75503616125}>0,
\]
排除相应的普适点态负号。正文也直接展开三自旋场的六点矩，显示表面上有利的三阶 Wick 项已和同阶局部四点 Ursell 项配对，现有上界不给所需的正下界。

这些有限图证书排除的是具体局部或纯代数定号步骤，**不排除**无限体积精确临界态的宏观平均下界。

## 最关键的一条剩余不等式

横线表示同一父块内的均匀近块平均。沿本线剩下
\[
\boxed{
-\frac12\overline{\operatorname{Cov}(B_GU,M_R^2)}
\ge\delta\,\eta_{{\rm in},\beta_c}(\rho R,R)+o(1),\qquad\delta>0,
}
\]
其中 \(\rho>0\) 先固定，\(R\) 取无穷多个真实临界 SQ 尺度，\(\delta\) 不随 \(R\) 缩小。全部 Green 核、采样权重和 \(F_x\) 因子均已指定。框内是选定的充分估计，尚未证明；不宣称所有非高斯极限都必须满足它。

共同 Green 引理和原精确停时式会给 \(\eta_{\rm in}\le(1+\delta)^{-1}+o(1)\)。再用已支付的[固定比例物理权重](../work/critical-scale-weight.md)，
\[
B_R(g)\ge c\rho^3(1-\eta_{\rm in}),\qquad
\limsup_R B_R(g)\ge c\rho^3\frac{\delta}{1+\delta}>0.
\]
这里使用一个固定光滑磁化包络的真实方差归一化。删除 \(|x-y|<\alpha r\) 后仍保留正缺口，其中 \(\alpha>0\) 固定；继承的场紧性与矩收敛随后给出非高斯子列。这一结论仍以框内下界为条件。

## 物理边界

- **临界性。** 精确 \(\beta_c\) 用在任意大 SQ 窗的 \(F_x\asymp h_R\)、外包络方差 \(V_R\asymp h_R\) 和统一电导比较。局部恒等式本身在其他温度也成立。固定 \(\beta<\beta_c\)、\(R\gg\xi_\beta\) 时，物理 Wick 权重受 \(Ce^{-cR/\xi_\beta}\) 截断；点态比值中的小分母不能补回权重。允许 \(r,R\ll\xi_\beta\) 的近临界行为，未使用有序态。
- **自相似。** 近尺度比较保持同一个远读出和一端移动的壳几何。整组 \((r,R)\mapsto(2r,2R)\) 改变远源。原[有限层复制](../work/critical-scale-weight.md#finite-dilation-chain)支付任意预先固定层数的物理权重，常数可依赖层数；跨远源的有符号比较和任意长统一严格迭代仍未支付。
- **OPE。** 所有 \(\eta\) 从 \(\operatorname{Cov}(XY,M_R^2)\) 定义，同对恒等项已扣除。先取自由热力学极限，再固定 \(\rho>0\)，再令 \(R\to\infty\)；\(\rho\downarrow0\) 不是先行假设。没有输入数值共形谱、已有 CFT 或临界指数。
- **验收。** 只有固定 \(\rho\)、固定缺口和正归一化权重的联合估计才交付目标。接触估计、平方正性和有限图反例都不计作目标成立；也未把排除正 Coulomb 振幅分支当作交付。

## 核验与来源

三份精确程序分别核对原局部方程、双游走反例与 innovation 修正：

- [verify_response.py](../script/verify_response.py)：原十二点图全部自旋求和、接触恒等式、六十四种局部 Walsh 展开及高温多项式证书。
- [verify_two_walk.py](../script/verify_two_walk.py)：新远源下的局部势、双游走精确停时分解与负的正权平均。
- [verify_innovation.py](../script/verify_innovation.py)：innovation 稀疏恒等式、星图负行列式与占据权重、修正的有理反例及固定局部场的错误点态符号。

三份程序均已通过 `uv run python script/<文件名>.py` 的实际执行；全部新增证明与状态页的相对链接也已核对。程序使用标准库精确有理数，没有 Monte Carlo。数学证明在正文；小图计算只承担恒等式交叉核验与反例证书，不代替临界标度论证。

新增推导只在本 unit。好尺度与高温截断继续只采用可访问的固定 backend `963928ab8445ebc76d2e48413411afc271d107d8`；紧性与矩收敛采用该快照中的 `field-interface`。主仓给定的 `4883f0d3...` ref 返回无法找到提交，未额外引入无法固定来源的结论。入口、两份 input 和所有旧 unit 保持原样。
