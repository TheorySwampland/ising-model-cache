# 真实边界划分的增广代价

**结论。** 将 ordinary wired 与无限自由态单臂之比写成真实外域划分上的一个有界指数平均。可对每个外域划分选择自己的合并顺序，但不能把合并顺序选成依赖未揭示的内域边。未得到三维的一致上界。

## 固定外域划分

固定有限原始边集 \(\mathcal E\)、边界点集 \(B\) 和根点 \(x\)（在应用中为内块的点）。\(A_x\) 表示仅利用 \(\mathcal E\) 中的开放边首次抵达 \(B\)；不把任何外加或商图的边计入这条路。在一个边界划分 \(\xi\) 下写 \(p_\xi(x)=\phi^\xi(A_x)\)。若将 \(\xi\) 的两个块 \(u,v\) 合并为 \(\xi'\)，令 \(D_{uv}\) 表示合并前这两个块已通过内域开放边连通（允许利用 \(\xi\) 既有的识别）。对固定物理边配置，合并仅在 \(D_{uv}^c\) 上令簇数减一。在 \(q=2\) 下，归一化以后，
\[
\frac{d\phi^{\xi'}}{d\phi^\xi}
=\frac{1+\mathbf 1_{D_{uv}}}{1+\phi^\xi(D_{uv})},
\qquad
\log\frac{p_{\xi'}(x)}{p_\xi(x)}
=\log\frac{1+\phi^\xi(D_{uv}\mid A_x)}{1+\phi^\xi(D_{uv})}.
\tag{1}
\]
对连接正概率的根和边界，右端非负（FKG）；它介于
\(\tfrac12[\phi^\xi(D_{uv}\mid A_x)-\phi^\xi(D_{uv})]\)
和该差本身之间。相继合并直到全 wired，故时刻 \(j\) 的**单臂条件下的两块连通增量**总和与
\[
L_x(\xi)=\log(q(x)/p_\xi(x)),\qquad q(x)=\phi^{\rm wired}(A_x)
\]
在绝对常数内相当。任意合并顺序的总对数都相同。不能用未条件化的块数或单点连通密度直接替代这个总和。

## 无限自由态，而不是完全自由的有限盒

在原始无限体积自由 FK 态中揭示外部，令 \(\Xi\) 为外部在实际外邻边界 \(B\) 上诱导的划分，\(\pi\) 为它的未条件化分布。空间 Markov 性给实际单臂 \(p(x)=\mathbb E_\pi p_\Xi(x)\)。对内块均匀取根，令 \(\pi_q\) 是由密度 \(q(x)/\mathbb E_x q(x)\) 对均匀根重加权、再独立抽取 \(\Xi\sim\pi\) 的分布。则
\[
\frac{p_R}{q_R}=\mathbb E_{\pi_q} e^{-L_x(\Xi)}.
\tag{2}
\]
因此在同一无穷好尺度集上 \(q_R/p_R\) 有界，当且仅当存在固定 \(K<\infty,\delta>0\) 使 \(\pi_q(L_x(\Xi)\le K)\ge\delta\)。若比值上界为 \(C\)，取 \(e^{-K}\le1/(2C)\)，由 (2) 得概率至少 \(1/(2C)\)；反之显然。这允许典型外域的一部分已经足够，不要求有限完全自由盒与 wired 比较，也不要求外域平均代价有界。根权 \(q(x)\) 在 (2) 中不能随意换成均匀权。

## 全根簇删除给出的另一种代价

在任一确定 \(\xi\) 的商图 \(G\) 中，记 \(B'\) 为当前边界块集合；令 \(\pi_G(S)=\Pr_G(\sigma_s=+\ \forall s\in S)\)，其中 \(G\) 上零场自由。条件 \(B'\) 同为 \(+\) 使边边缘变为全 wired，因为给开放配置的簇着色时，该事件概率是 \(2^{-k_{B'}}\)。揭示当前自由 FK 的整个根簇 \(C\) 与其闭边界，令 \(T=C\cap B'\)。在 \(A_x\) 上，由余域自由性，
\[
\frac{q(x)}{p_\xi(x)}
=\mathbb E_{\phi^\xi}\left[\frac{\pi_{G\setminus C}(B'\setminus T)}{2\pi_G(B')}\;\middle|\;A_x\right]
\le \mathbb E_{\phi^\xi}[2^{|T|-1}\mid A_x].
\tag{3}
\]
上界用 GKS 扩大分子所在图，再用 FKG 给 \(\pi_G(B')\ge 2^{-|T|}\pi_G(B'\setminus T)\)。其指数代价意味着只知道接触数的均值不够。

具体可拆掉粗上界：令 \(S=B'\setminus T\)，在 \(G\) 中把穿过 \(C\) 的割边耦合乘 \(t\in[0,1]\)，不动两侧内部边。因为 \(t=0\) 时两侧自旋独立，
\[
\log\pi_G(S)-\log\pi_{G\setminus C}(S)
=\int_0^1 \sum_{uv\in\partial_E C} J_{uv}
  \big(\langle\sigma_u\sigma_v\rangle_{t,S+}
       -\langle\sigma_u\sigma_v\rangle_{t,0}\big)\,dt.
\tag{4}
\]
各项非负，由零场加非负场的 GKS。若要走 (3)，必须估计真实根簇切割支付的 (4)，不能直接丢掉它。现有论证未给这个积分的下界，也未证明 (2) 中的有界子水平概率。

## 维度检查

仅用空间 Markov、FKG、(1) 或 (3) 的维度无关结论不可能自动给比值有界：[van Engelenburg 等](https://arxiv.org/html/2510.23423v2#S1.SS1) 的定理 1.2 和 1.7 给 \(d>6\) 的临界最近邻同类模型里 wired 单臂为 \(R^{-1}\) 量级、无限自由单臂为 \(R^{-2}\) 量级。该模型的代价至少在相关尺度上真实增长。这不是三维反例，而是对下一步必须使用的模型信息的限制。

## 只比较实际穿越质量的边缘律

在原始无限自由 Edwards–Sokal 联合律中，令 \(K_B\) 是与真实外邻层 \(B\) 相交的**完整** FK 簇数，\(W\) 是内块中经物理内域到达 \(B\) 的根数。给定自由 FK，边界全加事件的概率为 \(2^{-K_B}\)。条件边界全加以后，内域自旋是普通加号盒（最近邻 Gibbs 性质），内域物理边的边缘是同一个盒的 fully wired；故
\[
\mathbb E^{+}F(W)=
\frac{\mathbb E^{\rm free}[F(W)2^{-K_B}]}{\mathbb E^{\rm free}[2^{-K_B}]}
\tag{5}
\]
对任意有界 \(F\) 成立。边界点之间在原始无限图中经内域或外域连通都可减少 \(K_B\)，不能用单一侧的物理块数代替它。

令 \(\nu,\nu^+\) 为自由／wired 的 \(W/\sqrt{V_R}\) 两个边缘律，\(d=u_R-p_R/\ell_R\ge0\) 为均值差。若沿某组尺度两律的 Hellinger affinity \(\sum_z\sqrt{\nu(z)\nu^+(z)}\) 有固定正下界，则 \(d\) 有界；配合自由侧的有界 \(p_R/\ell_R\) 即付清 wired 放大。定量地，对充分大的 \(d\)：
\[
\sum_z\sqrt{\nu(z)\nu^+(z)}
\le e^{-c d\sqrt{\log d}}+e^{-c d^2}.
\tag{6}
\]
证明：按两均值中点将质量轴切两半，分别用 Cauchy–Schwarz 界 affinity 为自由高尾概率的平方根加 wired 低尾概率的平方根。自由用 [穿越质量 (4)](crossing-mass.md)，Chernoff 取 \(t=\sqrt{\log d}\)；wired 用 [WM2](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/wired-mass.md) 的次高斯低尾。这里不声称均值差有界蕴含 affinity 有正下界，也不需控制整张 FK 图的重叠。由 (5)，边缘似然比恰是 \(\mathbb E[2^{-K_B}\mid W]/\mathbb E2^{-K_B}\)；若采用此路线，应研究其在真实 \(W\) 典型值上的变化，而不是证明全边界条件事件本身有大概率。

## 同一物理振幅不能用软边界代替硬边界

对任意已有外部划分 \(\xi\)，给实际边界点 \(b\in B\) 加非负无量纲场 \(h_b\)，令 \(H=\sum_B h_b\)。每个边界商点的场为其原点场之和。给定物理 FK 边，簇 \(C\) 的权重是 \(2\cosh H_C\)，其中 \(H_C=\sum_{b:[b]\in C}h_b\)；根簇的条件自旋均值是 \(\tanh H_C\)。根簇有边界点，当且仅当有物理首次抵达事件 \(A_x\)：任何商点识别都只能在首次抵达后使用。于是
\[
 0\le \langle\sigma_x\rangle_{\xi,h}
       \le \tanh(H)\,\phi_{\xi,h}(A_x)
       \le \tanh(H)\,q(x).
\]
最后一步见条件单边比：若当前端点属于两个不同物理商簇，开边相对关边的簇权重因子为 \((1+\tanh H_C\tanh H_D)/2\)。两簇都触边时全 wired 已识别二者，因子为 1；否则原因子为 \(1/2\)，也不超过 wired 因子。已连通时因子为 1。递增的全 wired 条件开率因此支配软场的物理边律。

在当前盒几何中 \(|B|\lesssim R^2\)，而已有 \(V_R\gtrsim R^{13/3}\)（见[割面记录尺度](cut-face-geometry.md#同一批好尺度上的平面方差)）。所以任意 \(0\le h_b\le T/\sqrt{V_R}\) 的非均匀边界场，求和后都满足
\[
 \sum_{x\in B_R}\langle\sigma_x\rangle_{\xi,h}
    \ \le\ C T R^{-1/6} M_R^+ .
\]
这是精确目标模型里的振幅障碍：把体内方差归一化的源原样放到表面，软磁化至多是硬边界磁化的消失份额。调整同一总场预算的空间分配不能改变该界。它不约束用更大总场的实验，或单独重加权的随机硬 pin。


还有绝对响应界。设 \(h\) 固定，或由外域记录选择但满足固定包络 \(0\le h_b(\Xi)\le g_b\)。先按原自由律抽实际外域划分 \(\Xi\)，只在给定划分的内域加场，不改变外域权重。GHS 积分给
\(\langle \sigma_x\rangle_{\Xi,h}\le\sum_b g_b\langle\sigma_x\sigma_b\rangle_{\Xi,0}\)。
由空间 Markov 性，右侧对 \(\Xi\) 平均还原全空间二点函数。对 \(x\in B_R,b\in B\)，距离至少 \(R\)，由 MMS 和固定比例的 \(\chi_R\) 比较有 \(G(x-b)\lesssim\chi_R/R^3\)。因此
\[
 \frac{\mathbb E_\Xi \sum_{x\in B_R}\langle\sigma_x\rangle_{\Xi,h}}
       {\sqrt{V_R}}
    \lesssim \frac{\sqrt{V_R}}{R^3}\sum_b g_b .
\]
对确定性场，全空间真正加场后直接用全空间 GHS，也得同一上界，不需比较被重新加权的外域划分。若 \(g_b=T/\sqrt{V_R}\)，该归一化信号至多 \(CT/R\)；若想得到常量级信号，固定总预算须至少达 \(R^3/\sqrt{V_R}\) 量级。这里不能把固定包络换成随外域选择的总预算：选择的点会与条件二点函数相关。
