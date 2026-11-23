# 状态

**尚未证明非高斯标度子列。** 本轮沿同一远源的偶通道尺度比较，证明了原模型的一个停时尺度引理；完成接触项、固定比例物理权重与有限层复制的估计，并用精确有限 Ising 反例排除了一条实际尝试的点态定号。严格临界收缩只剩下文明确指定的有符号非线性下界，尚未闭合。

## 新引理

完整推导见 [stopped-scale-response](../work/stopped-scale-response.md)。固定同一个非负远磁化 \(M_R\)，记
\[
F_x=\langle\sigma_xM_R\rangle,
\qquad K_{xy}=\frac{-\kappa_4(\sigma_x,\sigma_y,M_R,M_R)}{2F_xF_y}\in[0,1].
\]
以真实六邻居定义
\[
H_x=\sum_{z\sim x}F_z,\quad
P(x,z)=\frac{F_z}{H_x},\quad
B_x=\tanh\!\left(\beta\sum_{z\sim x}\sigma_z\right)
       -\frac{F_x}{H_x}\sum_{z\sim x}\sigma_z.
\]
于是 \(\langle B_xM_R\rangle=0\)，并且对 \(x\ne y\)，
\[
(I-P)_xK_{xy}
=-\frac{\operatorname{Cov}(B_x\sigma_y,M_R^2)}{2F_xF_y}.
\]
这来自原始条件自旋公式，使用原态的真实归一化；没有替换随机电流采样律。可逆边电导恰为 \(F_xF_z\)。\(B_x\) 的线性 Walsh 部分精确抵消，正文把它写成二十个补偿三自旋场与六个补偿五自旋场的显式组合。

近块取 \([0,r-1]^3\)，游走停在重复点 \(y\) 或三倍缓冲域 \([-r,2r-1]^3\) 的外面。均匀平均起点、\(y\)，再均匀平均父块内所有近块，得到精确比较
\[
\boxed{\eta_{\rm in}=(1-H)\eta_{\rm out}-N.}
\]
这里 \(\eta\) 均已扣除同对恒等项；\(\eta_{\rm out}\in[0,1]\) 是相同远源下、近对距离落在 \([r+1,2r]\) 的正权响应。\(N\) 是正文 (N11) 的原模型非线性协方差的有符号 Green 平均。外侧权重仅用于 \(\eta_{\rm out}\le1\)，没有把表面命中分布偷偷当成宏观体源。

## 已付清的项

- [接触估计](../work/contact-bound.md)：在继承的临界好尺度上，\(F_x\asymp h_R\) 支付统一电导比较。对任何密度不超过 \(Ar^{-3}\) 的近源，命中单点的平均 \(H\le C/r\)。因此固定 \(r=\rho R\) 时，重复自旋只能贡献 \(O(R^{-1})\)。证明使用 Dirichlet 形式比较及三维 Fourier 积分，不使用临界指数。
- [物理权重](../work/critical-scale-weight.md)：近父块的均匀分块平均 \(\overline D_r=1-\eta_{\rm in}\) 满足
  \[
  B_R(g)\ge c\rho^3\overline D_r
  \]
  对一个固定非负光滑紧支撑 \(g\) 成立。原归一化分母始终是这个 \(g\) 的真实磁化方差。若 \(\overline D_r\) 有正下界，删除 \(|x-y|<\alpha r\) 后仍保留正缺口，其中 \(\alpha>0\) 固定；不能由消失的近对窗口独自供给结果。
- [有限层复制](../work/critical-scale-weight.md#finite-dilation-chain)：对任意预先固定的层数 \(K\)，可在一列临界记录内同时支付 \((r,R)\mapsto(2r,2R)\) 的各层权重。常数允许依赖 \(K\)。没有证明不同远源下的 \(N\) 或 \(\eta\) 可比较，也没有把该结果提升成无限层统一收缩。

## 最关键的一条剩余不等式

对某个固定小正比例 \(\rho\)，在无穷多个真实临界好尺度上证明
\[
\boxed{N_{\beta_c}(\rho R,R)
       \ge\delta\,\eta_{{\rm in},\beta_c}(\rho R,R)+o(1),
       \qquad\delta>0\text{ 与 }R\text{ 无关}.}
\]
它会直接给
\[
\eta_{\rm in}\le(1+\delta)^{-1}+o(1),\qquad
\limsup_R B_R(g)\ge c\rho^3\frac{\delta}{1+\delta}>0.
\]
随后用固定输入的方差归一化紧性与矩收敛，就能交付非高斯子列。**本轮没有证明框内的下界。** 它是这条线选定的充分估计，不宣称所有非高斯极限都必须满足它。

## 实际尝试怎样失败

先尝试以 \(\operatorname{Cov}(B_x\sigma_y,M_R^2)\le0\) 把 \(K\) 变成超调和核。这一普适符号不成立。[符号反例](../work/residual-sign.md) 使用三乘三平面网格加三个自由叶子，使根具有完整六邻居。其残差对所有 \(\beta>0\) 严格为正；因而在该有限图上取精确的 \(\beta_c(\mathbb Z^3)\) 也不能挽救局部符号。另在 \(\tanh\beta=1/5\) 时，保持图、根与同一远源，只改变 \(y\)，残差分别为
\[
\frac{48710304}{7726134030839}>0,
\qquad -\frac{106804512}{7726134030839}<0.
\]
这排除局部定号步骤，不排除无限体积临界态的宏观有符号平均。

再尝试用 DSS 平方正性及真实键的热响应估计 Green 和。它们给无符号能量控制，但当前逐点界只有 \(|(I-P)K|\le1\)。取绝对值会留下 \(O(r^2)\) 的 Green 时间预算，无法得到所需的固定正号。补偿三、五自旋场中的相减也使逐项 GKS 不够。完整失败账本在主稿 §4、§7。

## 物理边界

精确 \(\beta_c\) 已在“任意大 SQ 窗内，\(F_x\) 与外包络方差均可比于同一个 \(h_R\)”这一步使用；尚缺的有符号下界必须进一步使用临界原模型结构。对固定 \(\beta<\beta_c\)、\(R\gg\xi_\beta\)，相同分离源的物理 Wick 权重仍被 \(Ce^{-cR/\xi_\beta}\) 截断，不能用点态比值消掉该损失。允许 \(r,R\ll\xi_\beta\) 的近临界行为。本轮没有使用有序态。

极限次序为：固定格点参数的自由热力学极限；固定 \(\rho>0\)；沿好尺度令 \(R\to\infty\)。没有预设 Coulomb 正振幅、临界指数、数值共形谱或已有 CFT。\(\rho\downarrow0\) 不是当前推导的先行步骤。

## 核验与来源

[精确程序](../script/verify_response.py) 用标准库 `Fraction`，无 Monte Carlo。`uv run python script/verify_response.py` 已通过：十二点图的全部自旋构形求和；全部目标点的局部方程及重复点接触；DSS 平方恒等式；全部六十四个邻居构形的 Walsh 展开；以及十二条网格边的高温奇偶多项式证书。数学证明在正文，有限计算用于交叉核验与严格反例证书。

新增推导只在本 unit。好尺度与高温截断使用可访问的固定 backend `963928ab8445ebc76d2e48413411afc271d107d8`；紧性与矩收敛使用该快照中的 `field-interface`。主仓给定的 `4883f0d3...` ref 本次返回无法找到提交，未从无法固定的本地副本额外引入结论。入口与两份 input 保持原样。
