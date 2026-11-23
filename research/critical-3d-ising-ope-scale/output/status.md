# 状态

**精确临界点的非高斯标度子列仍未闭合。** 最小待证命题仍为同一个 BT27：存在先固定的 \(\rho>0\)、\(0<\lambda\le1/4\)、\(\epsilon_0>0\)，使
\[
\boxed{\quad
\overline{(\mathcal T_{\lambda,\tau}(\rho R,R))_+}\ge\epsilon_0
\quad\text{在无穷多个临界 SQ 尺度上。}\quad}
\]
源、出口律和平均方式都沿用 [tilt-binder-transfer](../work/tilt-binder-transfer.md)。本轮接续 [7f6b75c](https://github.com/ACACIA0047/ising-model-cache/commit/7f6b75cc1df1bea19122320afa1ada1b9484ea09)，直接尝试用条件方差损失控制剩余的非局部混合响应，未更换验收判据。

本轮证明了一个可用于混合边界场的协方差比较，并实际用它解决了任意双端口块的条件响应符号；另证明了所有顶点度数下的单点热方差单调性。向多端口厚块推广的两个具体步骤已经过精确检验，其中一个被有限模型反例否定，另一个被连通齐次图族否定。

## 新引理及本轮用途

[conditional-variance-loss](../work/conditional-variance-loss.md) 完整证明：对任意有限铁磁 Ising 图，
\[
H_i\ge |h_i|\quad\forall i
\quad\Longrightarrow\quad
C_h(i,j)\ge C_H(i,j)\quad\forall i,j.
\]
这里是逐项自旋协方差比较，允许对两个指标作正线性组合；未声称任意有符号方向上的矩阵序。

实际增加的工具是**两个副本的颜色分解及其占据集上的 FKG**。混合场 \(h\) 与非负场 \(H\) 的两份系统，变成场分别为 \(h+H\)、\(H-h\) 的两个正场颜色系统。正文用连续占据参数证明顶点集配分函数的对数超模性，处理了缺席自旋的模因子，再由 FKG 控制两色均值的交叉协方差。全过程只使用有限模型的 GKS、FKG；没有在混合场中误用正场定理。

这一工具已用于真实的块积分。若一个连通近块与外部仅经两个自旋端口 \(a,b\) 相连，其内部可以有分支和回路。记
\[
v_+=\operatorname{Var}(U\mid\sigma_a=1,\sigma_b=1),
\qquad
v_-=\operatorname{Var}(U\mid\sigma_a=1,\sigma_b=-1)
\]
为固定端口赋值下的方差。新引理给 \(v_-\ge v_+\)。对同一正远源 \(M\) 的平方倾斜，
\[
E_0\operatorname{Var}(U\mid\mathscr F)
-E_s\operatorname{Var}(U\mid\mathscr F)
=\frac{v_--v_+}{2}
\left[\langle\sigma_a\sigma_b\rangle_s-
      \langle\sigma_a\sigma_b\rangle_0\right]\ge0.
\]
更强的逐项平均条件协方差单调性也已证明，且允许增强任意外部铁磁边。

当全图、远源和均匀近起点具有交换两端口的对称性时，真实条件均值恰好等于原生出口源：
\[
E[U\mid\mathscr F]=U_{\rm out}
=\frac{\sigma_a+\sigma_b}{2F_a}.
\]
于是同一个原生有限响应满足
\[
\boxed{\quad
\mathcal T_\lambda
=\frac{v_--v_+}{2s}
\left[\langle\sigma_a\sigma_b\rangle_s-
      \langle\sigma_a\sigma_b\rangle_0\right]\ge0.
\quad}
\]
这解决了上述非路径块的方向性符号。它没有给出随块尺寸统一的严格正因子，三维立方体的边界也不能直接当成这两个端口。

## 单点热项的符号现已付清

[thermal-variance-sign](../work/thermal-variance-sign.md) 证明：保持与 \(x\) 相连的耦合不变，增强任何外部铁磁边都会使
\[
E A_x,\qquad
A_x=1-\tanh^2\!\left(\sum_zJ_{xz}\sigma_z\right)
\]
不增。因此对任何不含 \(x\) 的正远源，
\[
\operatorname{Cov}_s(A_x,M^2)\le0
\]
沿整个正平方倾斜成立，包括原来不能判号的六邻居情形。

证明只展开外部 FK 边。给定其簇划分，内部自旋为均匀二元变量，各外部簇给出条件独立的二元观测。簇合并后的观测可以通过正文的显式随机核生成合并前的观测，所以平均条件方差下降。再用从边条件概率直接推出的 FK 单调耦合，回到原 Ising 测度。内部自旋的先验在比较前后相同，外部配分函数没有被漏掉。

实际应用到原生有限响应后，得到精确的一侧估计
\[
\mathcal T_{\lambda,\tau}
=-\frac{\langle B_GU\rangle_s-\langle B_GU\rangle_0}{s}
+I_{\lambda,\tau},
\qquad
\boxed{\quad
0\le I_{\lambda,\tau}\le\frac{C}{(1-\lambda)r}.
\quad}
\]
全部 Green 权重、源系数和增益都固定在原状态；中间积分准确为 \(s/(1-\lambda)\)。没有加性 \(O(\lambda)\) 预算。旧的热修正现在有确定符号，但在固定 \(r/R=\rho>0\) 下仍为消失的接触量，不能承担 BT27 的正下界。

## 多端口推广的实际失败

第一项检验针对“先固定其余端口，再逐个合并”的方法。六自旋模型中，固定其余两个端口为异号后，合并剩余端口使平均条件方差增加
\[
\frac9{13}-\frac{33}{49}=\frac{12}{637}>0.
\]
正文还给出十顶点齐次最近邻诱导树的实现：对每个 \(0<t=\tanh\beta<1\)，该增加量为
\[
\frac{4t^{10}(1-t^2)}
     {(1+t^4)(1+2t^2+3t^4)}>0.
\]
所有中间顶点均在被积分的近块内。这精确否定了该条件化步骤。保留其余端口在真实零场测度下的分布时，六自旋例子的完整平均仍下降 \(656/3185\)；没有把它误报成完整平均单调性的反例。总方差分解明确显示，非线性条件均值的方差变化抵消了一部分已知协方差损失。

第二项检验针对“用小 Binder 支付非线性条件均值误差”。[conditional-mean-obstruction](../work/conditional-mean-obstruction.md) 构造了连通、同耦合、诱导于 \(\mathbb Z^3\) 的梳状树族，含 \(N\) 个六度中心。其全协方差精度为 M-matrix，最优外部线性预测有正系数，并且恰好等于同一远源下、均匀起点的原生出口预测。所有这些前提和常增益归一化均已明确证明。

然而在固定 \(t=1/5\) 下，每个中心的非线性条件均值误差为
\[
d=\frac{964}{384605}>0.
\]
平均后的相对误差保持不消失，而原正源及包含近远两源的正包络均满足
\[
\frac{\|E[U_N\mid\mathscr F]-W_N\|_2^2}
     {\operatorname{Var}U_N}\ge\frac d{C_t}>0,
\qquad
B(S_N)=O(N^{-1})\longrightarrow0.
\]
这里 \(U_N\) 是中心自旋的均匀平均，\(W_N\) 是其最优线性外部预测，\(C_t=1+2t^8/(1-t^4)\)。全尺寸 Binder 界从树的四点累积量逐项求和证明，包含重复标签；没有以中心极限定理代替所需估计。

这个例子的**原生有限响应还精确等于零**：条件于整条远源所在的主链，
\[
E[(U_N-W_N)U_N\mid\text{主链}]
=\frac{1-6bt}{N}
\]
为常数，其中 \(b=t/(1+5t^2)\)，故任意远源平方倾斜都不改变它。这说明持久的静态非线性误差本身也不能充当正响应。

该族的近域由孤立中心组成，缺少增长的厚缓冲；所选宽主链读出与近源在重标度后重合。它没有三维体密度。真正相隔宏观距离的子窗口则有指数消失的归一化 Wick 权重。正文区分了这两种情况，没有对宽主链读出错误声称其总交叉权重消失。

## 最关键的剩余项

对真实临界多端口块，令
\[
V=E[U\mid\mathscr F],\qquad
v_\Omega=\operatorname{Var}(U\mid\mathscr F).
\]
原生响应中的两个部分仍为
\[
\mathcal T_\lambda
=\frac{E_0v_\Omega-E_sv_\Omega}{s}
-\frac{E_s[(V-U_{\rm out})V]-E_0[(V-U_{\rm out})V]}s.
\]
这只是指出本轮尝试停在哪里，不另计为一项结果：一般相互作用厚块的完整平均条件方差单调性尚未证明；其非线性均值项也不能由已证正性或小 Binder 直接控制。即使仅取得第一项的非负号，仍不足以得到固定的正下界。

**唯一保留的目标不等式是开头的 BT27。** 前次传递
\[
B_R(g)\ge c_*\rho^{9/2}
\overline{(\mathcal T_{\lambda,\tau})_+}
\]
及从正 Binder 下界抽取固定分离、正归一化权重 Wick 缺口的步骤保持有效。这些传递已付清；真实临界窗口中的不消失正响应尚未付清。

## 物理边界与核验

所有局部和双端口符号定理都在各温度成立。精确 \(\beta_c\) 用在无限大 SQ 记录的统一近增益、远方差、外包络方差及 Green 预算；有限图的符号不能替代该临界尺度上的严格性。固定 \(\beta<\beta_c\)、\(R\gg\xi_\beta\) 的分离物理权重仍受指数截断，允许 \(r,R\ll\xi_\beta\) 的近临界行为。

本轮固定同一个 \(M_R\) 和原生出口律。没有得到整组 \((r,R)\mapsto(2r,2R)\) 更换远源后的严格迭代。目标仍先固定正 \(\rho\) 再令 \(R\to\infty\)，恒等项仍在原连通偶响应中扣除；未使用数值共形谱、已有 CFT、临界指数或有序混合态。

两份新精确程序均已运行通过：

- [verify_conditional_loss.py](../script/verify_conditional_loss.py)：颜色协方差恒等式、全部占据集超模不等式与均值排序、真实双端口环块的原生退出和有限响应、六自旋分数表、齐次十自旋反例。
- [verify_conditional_mean.py](../script/verify_conditional_mean.py)：128 状态六邻居星的精确误差、条件于连接自旋的零响应恒等式、\(N=1,2,4\) 的诱导树几何与精度、常增益及重复标签四累积量。一般 \(N\) 的界在正文证明。

在本 unit 使用 uv run python script/对应文件名.py。全部断言使用整数和有理数；实际倾斜参数保留正确函数关系。

临界输入仍固定于 backend **963928ab8445ebc76d2e48413411afc271d107d8** 及既定 field-interface。主仓给定 ref 无法访问的限制不变，未导入并行会话的新 backend 推导。本轮仅提交本 unit 的三份推导、两份验证程序及本状态页；入口、input 与所有旧 unit 均未修改。
