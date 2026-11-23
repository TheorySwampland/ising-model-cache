# 状态

**BT27 仍未证明，精确临界点的非高斯标度子列仍未闭合。** 本轮从 [61a3f73](https://github.com/ACACIA0047/ising-model-cache/commit/61a3f7301ad75bae7ed305e35d52d7fdb3368817) 继续停尺度线，固定同一个远源、正近远比及倾斜参数，在真实三维临界厚块中联合估计条件方差损失与条件均值变化。没有另换验收条件。

最小待证命题保持为：存在先固定的 \(\rho>0\)、\(0<\lambda\le1/4\)、\(\epsilon_0>0\)，使
\[
\boxed{\quad
\overline{(\mathcal T_{\lambda,\tau}(\rho R,R))_+}\ge\epsilon_0
\quad\text{在无穷多个临界 SQ 尺度上。}\quad}
\]
条上平均是原先近父块内的均匀 cell 平均；\(U_\tau\)、原生出口源 \(W_\tau=U_{{\rm out},\tau}\) 和同一 \(M_R\) 的定义均沿用 [tilt-binder-transfer](../work/tilt-binder-transfer.md)。本轮实际增加的是联合预算、明确的抵消精度，以及对完整响应中一项几何比较的失败检验。

## 厚块联合引理

完整证明见 [thick-block-budget](../work/thick-block-budget.md)。在每个边长 \(r=\rho R\) 的近 cell 外保留其三倍厚缓冲 \(\Omega\)，不删去任何物理最近邻耦合。令
\[
v_R=\langle M_R^2\rangle_0,\qquad s=\lambda/v_R,\qquad
V=E[U\mid\mathscr F_{\Omega^c}],\qquad
v_\Omega=\operatorname{Var}(U\mid\mathscr F_{\Omega^c}).
\]
远源平方倾斜只改变外部边界的分布，所以这两个条件函数固定不变。原始两项为
\[
\mathcal L=\frac{E_0v_\Omega-E_sv_\Omega}{s},\qquad
\mathcal H=\frac{E_s[(V-W)V]-E_0[(V-W)V]}s,
\qquad \mathcal T_\lambda=\mathcal L-\mathcal H.
\]

前次的混合场比较在本轮用于整个厚块：记 \(b_0,b_+\) 分别为同一冻结正源 \(U\) 在 \(\Omega\) 内自由边界、全正边界下的方差。CV1、DSS 与 GKS 给出
\[
b_+\le v_\Omega(\eta)\le b_0\quad\text{对每个外部赋值 }\eta,
\qquad
0\le D_\Omega:=b_0-b_+\le\min\{b_0,m_+(U)^2\}.
\]
这是多端口相互作用厚块的条件方差范围，没有把它当成双端口模型，也没有假定平均条件方差下降。

对任何值域宽度为 \(D\) 的可观测量，正平方倾斜的精确凸混合表示及 Gaussian 矩控制给出
\[
\frac{|E_sf-E_0f|}{s}
\le\frac{v_RD}{1+\sqrt{1-\lambda}}.
\]
因此，记 \(a_{\tau,R}=v_RD_\Omega\)，本轮付清
\[
\boxed{\quad
|\mathcal L_\tau|\le
\frac{a_{\tau,R}}{1+\sqrt{1-\lambda}},
\qquad
a_{\tau,R}\le C\rho^{-3}.
\quad}
\]
后一式使用真实临界 SQ 的增益与易感率预算。证明没有留下 \(1/\lambda\) 的伪发散，但固定 \(\rho\) 时，\(C\rho^{-3}\) 仍是常数级上界，并非随 \(R\) 消失的余项。另一有效界为
\[
a_{\tau,R}\le
C\min\{\rho^{-3},(m_{\tau,\Omega}^+)^2/h_R\};
\]
现有输入没有给出最后这个比值的消失速率或所需正下界。

## 被抵消的具体项及精度

令 \(E_s\) 为已证的有限倾斜 Gaussian 缺额矩阵，并设
\[
d_\tau=E_s(U,U)/s,\qquad
e_\tau=E_s(W,U)/s,\qquad
f_\tau=E_s(W,W)/s,\qquad c_\lambda=(1-\lambda)^{-1}.
\]
两个正源的初始交叉增益均为一，故
\[
0\le d_\tau,f_\tau\le c_\lambda,
\qquad 0\le e_\tau\le\sqrt{d_\tau f_\tau},
\qquad \mathcal L_\tau-\mathcal H_\tau=d_\tau-e_\tau.
\]
这些约束在本轮推出完整响应的新下界及两侧预算：
\[
\boxed{\quad
d_\tau-\sqrt{c_\lambda d_\tau}
\le\mathcal T_{\lambda,\tau}\le d_\tau,
\qquad
\mathcal T_{\lambda,\tau}\ge-\frac{c_\lambda}{4}.
\quad}
\]
这里没有把 DSS 用在非线性的 \(V\) 上。

将 BT8、BT21 直接用于尚未减去混合项的 \(d_\tau\)，得到
\(\overline d\le C\rho^{-9/2}B_R(g)\)。因此
\[
\boxed{\begin{aligned}
\overline{(\mathcal L-\mathcal H)_+}
&\le C\rho^{-9/2}B_R(g),\\
\overline{|\mathcal H-\mathcal L|}
&\le C\rho^{-9/4}\sqrt{B_R(g)},\\
\overline{|\mathcal H|}
&\le\frac{\overline a}{1+\sqrt{1-\lambda}}
  +C\rho^{-9/4}\sqrt{B_R(g)}.
\end{aligned}}
\]
第一行是既有正部传递所用的上界；本轮新增的第二、三行控制两个真实条件响应的完整差及非线性均值项。无需用体源系数支配表面出口源。

抵消来自条件均值平方的增量，而非已经付清的局部接触项。确切地，
\[
\boxed{\quad
\frac{E_sV^2-E_0V^2}{s}
=\mathcal L+c_\lambda-d_\tau,
\qquad
\frac{E_s(WV)-E_0(WV)}s=c_\lambda-e_\tau.
\quad}
\]
前者包含同一个 \(\mathcal L\)，后者扣掉共同的 Gaussian 增量 \(c_\lambda\)。物理平均误差分别为
\[
\overline d\le C\rho^{-9/2}B_R(g),\qquad
\overline e\le C\rho^{-9/4}\sqrt{B_R(g)}.
\]
于是，在尚未排除的 \(B_R(g)\to0\) 分支中，\(\mathcal H\) 必须跟踪 \(\mathcal L\) 到上述趋零精度。即使另行取得一个非消失的条件方差损失，也不能独立删去条件均值变化。这里没有断言真实临界 Binder 趋零，更没有断言真实完整响应非正。

## 对完整响应的实际几何检验

[thick-block-cluster-test](../work/thick-block-cluster-test.md) 先合并 \(\mathcal L-\mathcal H\)，再使用标准 FK 簇的独立自旋符号。这个步骤消掉条件双副本中的逆块配分函数，使原本不能直接使用的 FK 关联不等式可以用于两个正源配对。保留 \(D=W-U\)，对任意线性源定义
\[
A_{XY}=\sum_CX_CY_C,
\quad I_{ab}=\mathbf1_{a\leftrightarrow b},
\quad J_{XY}^{ab}=X_{C_a}Y_{C_b}+X_{C_b}Y_{C_a}
\]
（若两个远端已连通，令 \(J=0\)）。精确公式是
\[
\operatorname{Cov}_u(XY,\sigma_a\sigma_b)
=\operatorname{Cov}_{\phi_u}(A_{XY},I_{ab})
  +E_{\phi_u}J_{XY}^{ab}.
\]
增强远边不仅直接合并两个簇，还会重新加权原来的簇分布；正文从有限边增量算出了这一重加权密度，未遗漏第一项。

对同一个完整 \(M_R^2\) 的所有远对按 \(w_aw_b\) 求和，并在 \(0\le u\le s\) 积分，分别记两项为 \(\mathfrak C_{XY},\mathfrak J_{XY}\)。实际使用 FK 关联不等式与既有正源倾斜界后，对 \((X,Y)=(U,U),(W,U)\) 得到
\[
0\le\mathfrak C_{XY},\mathfrak J_{XY},\qquad
\mathfrak C_{XY}+\mathfrak J_{XY}\le c_\lambda.
\]
所以完整响应为
\[
\mathcal T_\lambda
=(\mathfrak C_{WU}-\mathfrak C_{UU})
 +(\mathfrak J_{WU}-\mathfrak J_{UU}).
\]
两个带符号差均只有常数级预算。重加权误差没有被误算成 \(o_R(1)\)。

随后实际检验“簇离开厚块，便有足够原生出口质量”的逐簇比较。正文在完整临界最近邻格点中构造了一个有限 FK 柱事件：两个近簇各含近 cell 的固定正体积分数，却各自只经过一个原生出口权重至多 \(Cr^{-2}\) 的顶点；它们再分别连接包含完整远源正质量的两个远区。所有物理耦合和整个厚块均保留，只指定这一次 FK 实现的边状态。其完整远源方向满足
\[
\sum_{a<b}w_aw_bJ_{DU}^{ab}\le-c h_R^{-2}<0.
\]
这否定了所尝试的逐簇几何比较，没有以双端口图代替厚块。

这个见证的概率严格为正，却满足
\[
e^{-CR^3}\le\phi_0(\mathcal E_R)\le e^{-cr^3}.
\]
正文还付清逆增益：\(v_R\ge\sum_aw_a^2\ge cR^{-3}\) 与 SQ 给 \(h_R^{-2}\le CR^6\)，故该事件在基态完整远源方向的规范化直接贡献至多
\(CR^6e^{-cr^3}\to0\)。它只排除逐簇捷径，不能反驳 BT27，也不能当成正归一化权重上的负响应。未将这个基态事件的概率界移用到整个倾斜区间。

## 尚差的量

本轮没有得到 \(\overline{(\mathcal T_{\lambda,\tau})_+}\) 的正下界。已付与未付的差别是：

| 项 | 已证控制 | 对 BT27 仍不足之处 |
|---|---|---|
| 条件方差损失 \(\mathcal L\) | \(\lvert\mathcal L\rvert\le a/(1+\sqrt{1-\lambda})\le C\rho^{-3}\) | 未证正号或正下界；该预算也不随 \(R\) 消失 |
| 条件均值变化 \(\mathcal H\) | 与 \(\mathcal L\) 的平均绝对差至多 \(C\rho^{-9/4}\sqrt{B_R(g)}\) | 小 Binder 分支强迫抵消，不能支付一项独立的小均值误差 |
| 完整响应 \(\mathcal T\) | \(-[4(1-\lambda)]^{-1}\le\mathcal T\le(1-\lambda)^{-1}\) | 下界仍允许负值；正部平均的已证下界仍为零 |
| FK 重加权和直接合并 | 每个正源配对的两份非负预算之和至多 \((1-\lambda)^{-1}\) | 两个空间配对间的差没有确定方向；逐簇比较已失败 |

因此缺少的是**同一真实临界厚块内，两项联合响应在规定平均下留下固定正间隔**。唯一保留的待证不等式仍为本页开头的 BT27。没有用新的等价表述替换这一缺口，也没有把上界、稀有事件或局部符号当成非高斯性证明。

既有物理传递
\[
B_R(g)\ge c_*\rho^{9/2}
\overline{(\mathcal T_{\lambda,\tau})_+}
\]
以及从正 Binder 下界抽取固定分离、正归一化权重 Wick 缺口的步骤保持有效。紧性和四阶矩收敛仍只用于该条件性结论。

## 边界与核验

精确 \(\beta_c\) 用在无限大 SQ 记录的共同增益、远方差、易感率及物理外包络方差预算。固定 \(\beta<\beta_c\)、\(R\gg\xi_\beta\) 时，宏观分离的原始 Wick 权重仍被指数截断；有限倾斜恒等式不恢复该权重。允许 \(r,R\ll\xi_\beta\) 的近临界行为，未使用有序混合态。

本轮先取自由热力学极限，再固定 \(\rho,\lambda\) 沿 SQ 令 \(R\to\infty\)。所有近块比较保持同一个远源；未更换远源来迭代严格收缩。原始连通偶响应已扣除近对恒等项，未输入 CFT、数值共形谱或临界指数。

两份推导均完成独立复核。[verify_thick_block.py](../script/verify_thick_block.py) 使用独立的自旋枚举和 FK 边枚举，检查重加权项、完整多自旋平方的所有远对系数、有限边增量与 Gram 下界的代数。验证用有限立方体和有理耦合仅作恒等式核验；不是精确 \(\beta_c\) 的数值替代，也不验证 BT27 的尺度下界。在本 unit 执行：

    uv run python script/verify_thick_block.py

输入仍固定于 backend **963928ab8445ebc76d2e48413411afc271d107d8**。主仓给定 ref 无法访问的限制不变，未导入并行会话的新 backend 内容。本轮只改当前 unit 的两份新推导、一份验证程序及本状态页；所有旧 unit 只读。
