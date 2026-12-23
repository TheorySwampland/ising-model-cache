# 有限平面线性预测的谱尾

**结论。** 在原 [SQ 选定尺度](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md)与有限观察方块 \(\Pi_R=\{0\}\times[-R,R]^2\) 上，对原 [协方差流](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-2/msg/plane-clearing-covariance-flow.md)的线性预测量，
\[
q_R(\infty)-q_R(T_R)\longrightarrow0\qquad(T_R\longrightarrow\infty)
\]
对固定光滑体源以及原双盒指标源成立。先取自由外盒极限，再变 \(R\)。不需四阶亏损趋零，不用假定协方差切向唯一，也不把有限方块换成整个平面。**未控制实际随机清除的晚期尾项。**

## 频域控制

记 \(h_R\) 为 SQ 轴向比较点的相关值，\(a_R=(R+1)/\chi_R\asymp (R^2h_R)^{-1}\)。写 \(g(x)=G((0,x))\) 为平面二点函数，\(\nu\) 为其正谱测度（傅里叶系数 \(g(x)\)）。令 \(\mu_R=a_RR^2(p\mapsto Rp)_*\nu\)，用 \([-\pi R,\pi R]^2\) 作为基本域。[SQ11–14](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md)、MMS 与[滑动红外界](https://arxiv.org/html/1912.07973v4#S5.SS3)给
\[
g(x)\lesssim
\begin{cases}
h_R(R/(1+|x|_\infty))^{3/2},&|x|_\infty\le R,\\
h_R R/(1+|x|_\infty),&|x|_\infty>R.
\end{cases}
\quad g(x)\gtrsim h_R\quad (|x|_\infty\le R).
\]
第一组上界也支配任意亚临界 \(g_\beta\)。按相同尺度定义 \(\mu_{R,\beta}\)。对频率方向宽度 \(A,B\)，将 \(e^{-p_1^2/A^2-p_2^2/B^2}\) 按 \(2\pi R\) 周期化，其谱积分为常数乘
\[
 a_R A B\sum_{x\in\mathbb Z^2}g_\beta(x)
                    e^{-(A^2x_1^2+B^2x_2^2)/(4R^2)} .
\]
周期化权在所测矩形上有固定正下界。取 \(A=B=L\ge1\)，短程壳求和给 \(\mu_{R,\beta}([-L,L]^2)\lesssim L^{3/2}\)（\(L\ge R\) 用总质量 \(a_R R^2\lesssim R^{3/2}\)）。取 \(A=\epsilon\in(0,1]\)、\(B=C\) 固定，\(|x_1|\le R\) 部分的未乘权和至多 \(O_C(h_R R^2)\)；\(|x_1|>R\) 用远端上界，求和 \(x_2\) 后再积 \(x_1^{-1}e^{-\epsilon^2x_1^2/(4R^2)}\)，至多 \(O_C(h_R R^2(1+\log(1/\epsilon)))\)。故在任何固定频率盒中，宽 \(\epsilon\) 的坐标轴条带质量至多 \(O_C(\epsilon(1+\log(1/\epsilon)))\)，两坐标同理。

用 \(A=B=1\) 的周期高斯，临界积分有固定正下界（只计 \(|x|\le R\)）。多项式质量上界使高斯尾可忽略；周期图像在基本域内、离原点很远时也呈同样指数截尾。因此固定大盒有固定正质量。这在每个 \(R\) 固定、\(\beta\uparrow\beta_c\) 足够近时同样成立。避开两条足够窄的轴带，剩余固定正质量。

[ADC 命题 5.4(1)–(2)](https://arxiv.org/html/1912.07973v4#S5.SS3)在亚临界给结构因子沿每个 \(|p_i|\) 递减，乘相应 \(|p_i|^2\) 后递增。积掉法向动量并重标后，两比较对平面密度仍成立。由上一段可选一个两个坐标绝对值均在 \([\epsilon,C]\) 的密度下界点；从该点逐坐标比较，得到基本域中
\[
 d\mu_{R,\beta}(p)\ \ge\ c\prod_{i=1}^2(1+|p_i|)^{-2}\,dp .
\]
固定 \(R\) 取临界自由极限，谱测度由协方差逐点收敛而在环面弱收敛；下界在基本域内传递。临界绝对连续也可直接用 [HPC7–8](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/hard-plane-linear-energy-continuity.md)：三维谱受可积红外包络支配，再取法向边缘。故没有基本域边界质量。将亚临界密度在基本域外补零，坐标递减给 \(s\in(0,1)\) 时 \((p\mapsto sp)_*\mu_{R,\beta}\le s^{-2}\mu_{R,\beta}\)，固定 \(R\) 的临界极限和任一 \(R\to\infty\) 的模糊极限 \(\mu\) 保留该不等式。

## 有限方块内的变分近似

令 \(K_R=a_R G|_{\Pi_R\times\Pi_R}\)、\(f_R=\sqrt{a_R}\operatorname{Cov}(X_R,\sigma|_{\Pi_R})\)，\(X_R\) 为以原方差归一化的体源。线性预测写成
\[
q_R(T)=\sup_v\{2 f_R^{\mathsf T}v-v^{\mathsf T}K_Rv-T^{-1}\|v\|_2^2\},
\quad
q_R(\infty)=f_R^{\mathsf T}K_R^{-1}f_R\le1 .
\]
真实自由方块协方差严格正定（有限能量，有限坐标）；块矩阵正性给末端上界。对硬预测最优 \(v_R=K_R^{-1}f_R\)，令 \(U_R=R^{-1}\sum_{j\in\Pi_R} v_R(j)\,\delta_{j/R}\)，用平面内二维记号。其能量恰为
\[
v_R^{\mathsf T}K_Rv_R=\int|\widehat U_R(p)|^2\,d\mu_R(p)\le1.
\]
谱下界控制基本域内加权 \((1+|p|^2)^{-2}\) 的积分。其余周期域按 \(\widehat U_R\) 的周期性收回，别名权和至多是原域权的固定倍数。故 \(U_R\) 在 \(H^{-2}(\mathbb R^2)\) 一致有界并支撑于闭方块。

取达到任何待检验尾差上确界的子列，再取 \(U_R\rightharpoonup U\) 与 \(\mu_R\to\mu\)（模糊）子列。固定支撑加 \(H^{-2}\) 界给局部一致的傅里叶收敛（测试 \(e^{-ipx}\) 乘固定紧支撑截断及其 \(p\) 导数）。以非负紧支撑频率截断取极限得
\(\int|\widehat U|^2d\mu\le\liminf_R\int|\widehat U_R|^2d\mu_R\)。
而 \(f_R^{\mathsf T}v_R=\langle U_R,F_R\rangle\)，\(F_R(j/R)=R f_R(j)\)。对固定光滑体源，用原平移不变协方差卷积，把物理导数移到光滑源模板上，给 \(F_R\) 在平面方块邻域内任意固定阶一致有界：各导数卷积至多 \(C\chi_R\)，归一化因子 \(R\sqrt{a_R/V_R}\asymp\chi_R^{-1}\)。乘一个等于一于邻域内的截断，可沿子列令 \(F_R\to F\) 强 \(H^2\)。故目标线性项收敛。

将 \(U\) 向方块内部按 \(s<1\) 收缩，再在留出的边界距离内平滑。频率上的算子 \(\widehat U(p)\mapsto\widehat U(sp)\) 由上面的谱测度伸缩支配在 \(L^2(\mu)\) 有界，并由紧支撑连续函数的稠密性在 \(s\uparrow1\) 时强连续；平滑乘子由支配收敛随后逼近一。因此此操作可用方块**内部**的光滑密度任意逼近 \(U\) 的线性项和能量（线性项也由分布收敛得到）。对每个如此固定的密度 \(w\)，令离散候选 \(v(j)=w(j/R)/R\)：范数有界，线性项是 Riemann 和；Poisson 求和、光滑快速衰减及谱质量多项式上界给能量收敛（非零别名在基本域内一致为任意逆幂误差）。当 \(T_R\to\infty\)，候选的 ridge 项消失。逐步逼近 \(U\) 后，软预测的子列下极限至少等于 \(2\langle U,F\rangle-\int|\widehat U|^2d\mu\)，不小于硬预测的子列上极限。因此尾差趋零。

对双盒指标源，以固定光滑模板逼近，其差的布点数 \(O(\epsilon R^3+R^2)\)；同方差上下界及行和 \(O(\chi_R)\) 在原自旋 \(L^2\) 中给单位归一化源差 \(O(\sqrt{\epsilon+R^{-1}})\)。尾差是此自旋 Hilbert 空间中一个正收缩算子的二次型（在平面协方差特征方向上系数为 \(1/(1+T\lambda)\)，平面正交补为零），故先令 \(R\) 增大再令 \(\epsilon\downarrow0\) 即得同一结论。

## 随机尾仍开放

原协方差流 (60)–(65) 在 \(\delta_R\to0\) 时把真损失 \(\ell_T\) 和确定性 \(q_R(T)\) 配到 \(T_R=\delta_R^{-1/336}\)。结合本节定理，
\[
 E\ell_\infty-q_R(\infty)
 = E(\ell_\infty-\ell_{T_R})+o(1)
 = \int_{T_R}^{\infty}E\|f_t\|^2\,dt+o(1).
\]
剩下的是实际删簇历史上体源剖面的时间尾，而不是初始平面矩阵的小特征值。本证明不把无权剖面收敛或点态 \(1/t\) 上界积分到无穷；不推出平面恢复、Binder 下界或空间自相似。HPC34–35 已有完整平面的线性软硬连续性，这里的增量是 SQ 有限方块内保留支持的变分近似。
