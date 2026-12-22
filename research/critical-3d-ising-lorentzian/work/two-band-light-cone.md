# 两个分离磁盘的中间动量功率在光锥上的迟滞响应

设临界三维最近邻 Ising 自由态的轴向二点为 $q(R)=R^{-1}\ell(R)$，其中 $\ell$ 正慢变，且 $\Lambda_R=1+\sum_{j\le R}q(j)\to\infty$。方差等价规范使三维二点极限为 $1/|x|$。Potter 上界排除接触项，原场的 Coulomb 刚性引理在这支上给全部固定光滑磁化的 GFF 极限，锐时间测试通过切片连续性取得。以下只需这一零温转移族，$D_R=RH$。[该支的原格二点与谱预算](nonconstant-coulomb-response.md) · [原模型 Coulomb 刚性](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md) · [切片的矩识别](sharp-time-trace.md)

在两个不同横向圆盘内取非负非零的 $a,b\in C_c^\infty(\mathbb R^2)$。早、晚两个算符都由同一张横向原自旋切片制备。用 $M_{a,R}(p)=(R^2\sqrt{q(R)})^{-1}\sum_x a(x/R)e^{ip\cdot x/R}\sigma_x$，取非负径向不增 $m\in C_c^\infty$ 在单位盘等于一，在半径二外为零。令
$$
 Q_{a,R}(L)=\int_{[-\pi R,\pi R]^2}m(p/L)|M_{a,R}(p)|^2\,\frac{d^2p}{(2\pi)^2},
 \quad P_{a,R,K}=Q_{a,R}(L_R)-Q_{a,R}(K).
$$
其中 $L_R=R/r_R$，$r_R\to\infty$、$r_R=o(R)$、$\Lambda_{r_R}/\Lambda_R\to0$。先固定 $K$，再令 $R$ 增大，$P_{a,R,K}$ 为非负算符，只取 $K<|p|<2L_R$ 的磁化平方；$b$ 盘作同样选择。两枚功率全部来自趋零的格点动量，其横向支撑始终限制在给定的两个盘。

对任意实 $\varphi\in C_c^\infty(0,\infty)$，以 $B(s)=e^{isD_R}Be^{-isD_R}$ 定义原实时间，则
$$
\begin{split}
 &\lim_{K\to\infty}\lim_{R\to\infty}\int\varphi(s)\,
 \frac{\omega([P_{b,R,K}(s),P_{a,R,K}])}{2i}\,ds\\
 &\hspace{20mm}=-\pi\int_{\mathbb R^2\times\mathbb R^2}
  a(x)^2 b(y)^2\,\frac{\varphi(|x-y|)}{|x-y|}\,d^2x\,d^2y . \tag{1}
\end{split}
$$
若测试在两盘中一组正面积点对的传播时间取正、且全程非负，右侧严格为负。因而足够大的固定 $K$ 就有原格读数的常数下界（取绝对值）。同一格点二点所定义的匹配高斯场，用相同的两枚带功率测得的迭代极限为零。式 (1) 的光锥支撑对应的是每一对局部位置；分开的宏观盘已把传播时间展开成一区间。

## 正能量处的原格向量

令 $Y_{a,R}(L)=(Q_{a,R}(L)-\omega Q_{a,R}(L))\Omega$。对任意固定 $t>0$ 和 $0<\nu<1/2$，已有单带原电流估计给
$$
 \|e^{-tD_R/2}Y_{a,R}(L_R)\|\to0,\qquad
 \|\mathbf 1_{[0,E]}(D_R)Y_{a,R}(L)\|^2\le C_{a,\nu}(1+E)^{2\nu},
 \quad 1\le L\le L_R . \tag{2}
$$
第二式在 $L$ 上一致。把 $Q_{a,R}(L)$ 写成位移 $u$ 处的双自旋之和，系数为 $(R/L)^{-2}\check m(uL/R)$，其绝对行和有共同上界。对每个 $u$，两个跨层 Wick 腿的切片平方和于 $n=\lceil R/E\rceil$ 付 $C_{a,\nu}(1+E)^{2\nu}$，$E>R$ 用零时刻。Lebowitz 及谱正性给任一真实位移向量的同一界，三角不等式给 (2)。第一式另用两份带源电流在 $|u|=O(r_R)$ 的近根处接通概率趋一。对应的高斯向量也满足第二式，可直接取其两条 Wick 腿。[单带的位移展开、原格正热时间与实时间控制](intermediate-momentum-power.md)

对固定 $K$，两个中心化带向量在正热时间的内积可逐槽换成 $-Y_{a,R}(K),-Y_{b,R}(K)$，误差由 (2) 与 Cauchy–Schwarz 趋零。两个负号相乘为正。固定宏观动量的磁化四矩给其极限。写 $C_t(x-y)=(|x-y|^2+t^2)^{-1/2}$，对两盘的两个独立动量作 Wick 收缩。两个收缩在 $q\mapsto-q$ 的积分下相同，于是固定 $K$ 时的热极限为
$$
 2\iint m(p/K)m(q/K)
  \left|\iint e^{i(p\cdot x+q\cdot y)}
                  a(x)b(y)C_t(x-y)\,d^2x\,d^2y\right|^2
                  \frac{d^2p\,d^2q}{(2\pi)^4}.
$$
两次 Parseval 给整个迭代极限的正热核
$$
 S_{ab}(t)=2\iint\frac{a(x)^2 b(y)^2}{|x-y|^2+t^2}\,d^2x\,d^2y. \tag{3}
$$
若只有一个槽用带功率、另一个槽用固定磁模式平方，相应 Wick 收缩前留一个负号。这里不需要给通常 Wick 平方的锐面零热时间方差赋予有限值。

对匹配的高斯场，$Y_{a,R}(L_R)$ 在正热时间的收缩由两条未经减弱的磁腿给出。位移核是宏观近似恒等算子，在固定正热距离先取有界格位移窗 $|u|\le T r_R$，再用绝对行和控制尾；两条磁腿在此处有界且一致连续于标度极限。故两个 $L_R$ 槽的收缩直接趋 (3)。一槽为 $K$ 时保留该槽的 $m(p/K)$，另一槽作完整收缩；都为 $K$ 时为上式中的双截断。四项的差在 $K\to\infty$ 后为零。此计算也允许两盘形状相同，用于下文谱正性。

## 光锥及双粒子阈值

对任意一对带向量，其交叉谱测度的总变差在 $[0,E]$ 上由两枚对角谱质量的几何平均支付。(2) 给 $O((1+E)^{2\nu})$，对 $R,K$ 一致。正热时间的谱 Laplace 变换因而在每一层极限都唯一确定测度；可先取局部弱聚点并用指数尾，再用唯一性去掉子列。对光滑紧支撑实时间测试，Fourier 尾在这些测度上一致可积。因此 (3) 确定 (1) 在整个开半线的分布，包括传播时间穿过支撑的情形。相同推理将高斯的零热核极限传到其光滑实时间读数。

实际真空次序 $\omega(P_b(s)P_a)$ 是将正热时间延到 $t=\epsilon+is$。在 $s>0$ 有 $\operatorname{Im}(r^2+(\epsilon+is)^2)^{-1}\to-\pi\delta(r^2-s^2)$。两盘有正间距，对 $s$ 先积分给 $-\pi\varphi(r)/(2r)$，再乘 (3) 的两份收缩即得 (1)。

同一读数在能量空间有连续阈值。约定三维 Fourier 为 $\widehat f(k)=\int e^{-ikx}f(x)\,d^3x$。局部核 $2/|x|^2$ 的 Fourier 变换为 $4\pi^2/|k|$，可由径向正则化积分得到。由 $\int_0^\infty\lambda^{-1/2}(s+\lambda)^{-1}d\lambda=\pi/\sqrt s$，相应质量平方测度为 $4\pi\,d\lambda/\sqrt\lambda$。因此横动量 $k\in\mathbb R^2$ 上的时间 Laplace 谱为
$$
 \mathbf1_{\{E>|k|\}}\,\frac{4\pi\,dE}{\sqrt{E^2-|k|^2}},
 \quad k\ne0, \tag{4}
$$
两端分别以 $\widehat{a^2},\widehat{b^2}$ 作横向涂抹，横动量积分用 $d^2k/(2\pi)^2$。这识别了两枚真实带功率在固定能量中共同留下的双粒子谱。对角盘在任意正能区间有正质量；匹配格高斯场的同一带在这些区间的质量在迭代极限中趋零。对固定有限组时间测试或有界能窗，可作对角选择使 $K_R\to\infty$、$K_R=o(L_R)$ 同时实现读数。此时所有固定宏观相对动量最终都已移出测试。两盘内部的四个线性磁化因子仍由随格距改变的带权耦合；(1) 的正量尚不能推出固定四测试的磁化场非高斯。
