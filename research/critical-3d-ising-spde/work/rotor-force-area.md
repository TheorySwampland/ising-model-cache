# 恢复力与噪声之间的有向面积

2026-11-30，作者推导。在原无漂移圆旋子的磁化方程中，真实鞅噪声和积分恢复力在增长时窗内趋于同一布朗过程。沿它们的两条实坐标计算有向面积，却会得到非零的确定量。同一物理轨迹按固定时隔取样，保留下来的面积有严格介于零和一之间的比例，可以从微观恢复力的时间谱计算。将一条磁化读数换成其平方后，面积还可在单段平稳记录上还原原宏观磁化的随机值。

记 \(H=-L\)，\(Z=\sum_i a_i(\pi/2)\sin(2\pi w_i)\) 为题面正探针的单谐波，\(S=\sum_i a_i^2\asymp\chi_R^{-1}\)，\(dZ=dM-HZ\,dt\)，\(\vartheta=\pi^4 E c_i\)。设物理时长 \(T=T_R\to\infty\)，\(k=\sqrt{TS}\)。对一个光滑实函数 \(g\)，把原过程 \(g(Z)\) 的鞅、恢复力、状态差分别记为
\[
 N^g_u=k^{-1}\int_0^{uT}g'(Z_s)\,dM_s,\qquad
 A^g_u=k^{-1}\int_0^{uT}H[g(Z)](w_s)\,ds,\qquad
 D^g_u=\frac{g(Z_{uT})-g(Z_0)}{k}=N^g_u-A^g_u .
 \tag{1}
\]
在 \(g(z)=z\) 时省略上标。下文先取 \(g',g''\) 有界。有限阶多项式用相位端口的足够多阶配矩及截断，所有涉及的矩在各尺度一致有界。[原旋子与矩的校准](rotor-spin-diffusion.md) · [力过程、积分和使用的红外输入](rotor-force-limit.md)

## 同一条连续轨迹上的面积

用 \(\mathcal A(U,V)=\tfrac12\int_0^1(U\,dV-V\,dU)\) 表示两个从零起始的实坐标所夹的有向面积。这里每对都有一条实际有限变差的坐标，连续观测时两种随机积分约定相同。定义对称的交叉读数 \(L_R(g)=\mathcal A(N,A^g)+\mathcal A(N^g,A)\)，因此线性情形是所夹面积的两倍。从 (1) 逐项分部积分，得到
\[
 \begin{split}
 L_R(g)-[N,N^g]_1={}&
       \int_0^1 D^g\,dN+\int_0^1 D\,dN^g
              -\tfrac12(N_1 D^g_1+N_1^gD_1),\\
 L_R(g)={}&\frac{\vartheta}{T}\int_0^T g'(Z_s)\,ds+o_{L^2}(1).
 \end{split} \tag{2}
\]
第二行在已有的 \(\chi_\ell=o(\ell^2)\) 条件下适用于每个 \(R,T_R\to\infty\) 的联合极限。该红外输入来自本项目，尚待独立复核。为见误差，记 \(C_R(t)=E[Z_0 Z_t]\)。任一 \(s\le T\) 的增量满足 \(E(Z_s-Z_0)^2\le2[C_R(0)-C_R(T)]=o(TS)\)：这是空间分块传播和谱正性给出的真实增量界。其归一增量在任意固定高阶 \(L^p\) 一致有界，可用可逆前后鞅和有界的归一括号。插值使 \(\sup_{u\le1}\|D_u\|_p=o(1)\) 对任意所需的固定 \(p\) 成立。再用 \(|D^g_u|\le\|g'\|_\infty |D_u|\) 的绝对值界、BDG 及 Hölder，(2) 首行右端趋零。真实瞬时噪声强度 \(d[M]_s/(S\,ds)\) 的均值为 \(\vartheta\)，标准差至多为 \(C/R\)，并有确定上界。时间平均后，[N,N^g] 与第二行的差在 \(L^2\) 消失。对多项式，以上涉及 \(g\) 的因子可用稳态矩界和 Hölder 逐项处理；同一证明可以使误差在任一所需的固定 \(L^p\) 消失。[平稳逐点括号与磁化增量](rotor-magnetic-clock.md)

特别地 \(2\mathcal A(N,A)\to\vartheta\)，即使两条坐标在一致路径拓扑中已合并。其有限尺度的期望还有准确值
\[
        E\,2\mathcal A(N,A)=\vartheta-
               \frac{2[C_R(0)-C_R(T)]}{TS}.
 \tag{3}
\]
确实 \(E\int A\,dN=0\)，而可逆性使积分恢复力同 \(Z_T-Z_0\) 的协方差恰为零。实际鞅括号和磁化均方位移直接给出这笔面积。

## 按固定物理时隔取样

将 (2) 中的每条坐标都换成通过取样点的折线，并将所得读数记为 \(L_R^{\delta}(g)\)。先设有 \(n\) 个等长物理区间，\(\delta=T/n\)。一次真实短步两端之间的运动全部隐藏。设
\[
 \mathfrak g_R(\delta)=\frac{2[C_R(0)-C_R(\delta)]}{S\delta},\qquad
 K_R(t)=S^{-1}\langle HZ,P_t HZ\rangle,\quad K_R(t)\longrightarrow K(t).
\]
对线性读数，折线的准确期望为 \(\mathfrak g_R(\delta)-\mathfrak g_R(T)\)。这是从整段面积减去各步内部面积并对每一步应用 (3) 得到的。当 \(0<\delta_R\to\delta<\infty\)，设
\[
 \mathfrak g(\delta)=\vartheta-2\int_0^\delta(1-t/\delta)K(t)\,dt .
 \tag{4}
\]
根据有限尺度的谱式积分两次，\(\mathfrak g_R(\delta_R)\to\mathfrak g(\delta)\)。\(K(0)>0\)、\(K(t)\) 完全单调且 \(\int K=\vartheta/2\)，故 \(\mathfrak g\) 严格下降，从 \(\mathfrak g(0)=\vartheta\) 趋于 \(\mathfrak g(\infty)=0\)。每个固定正微观时隔仍有效。对于 \(\delta_R\to\delta\in[0,\infty]\) 的任一等距取样，都有
\[
      L_R^{\delta_R}(g)-
       \mathfrak g(\delta)\frac1T\int_0^T g'(Z_s)\,ds
                   \longrightarrow0 \quad\text{于 }L^2 .
 \tag{5}
\]

给出逐路径取样的证明。用 \(\Delta\) 表示一格内 (1) 归一坐标的差。对折线逐段分部积分，和 (2) 同样的鞅和端点误差仍趋零，余下为
\[
     L_R^{\delta_R}(g)
       =\tfrac12\sum_j(\Delta D^g_j\Delta N_j+
                         \Delta D_j\Delta N^g_j)+o_{L^2}(1).
 \tag{6}
\]
对于出现在误差中的离散鞅积分，取每个步首的 \(D,D^g\) 并用同一个 BDG 界即可。若 \(\delta_R\to\infty\)，\(\sum_jE|\Delta D_j|^2=\mathfrak g_R(\delta_R)\to0\)，由任意增长时窗的分块估计，而 \(\sum E|\Delta N_j|^2=\vartheta\)。在 (6) 用 Cauchy–Schwarz，先得 \(L^1\) 趋零。每个取样增量有界的高阶归一矩（按 \(\sqrt{\delta_R S}\) 归一）给整个和一致的更高阶矩，再作插值。若 \(\delta_R\downarrow0\)，每步丢失的内部面积的 \(L^2\) 范数至多为 \(C S\delta_R^{3/2}/(TS)\)。为此，在每步重置起点后，未归一恢复力的全变差在 \(L^p\) 至多为 \(C_p\delta_R\sqrt S\)，相应鞅的上确界为 \(C_p\sqrt{\delta_R S}\)。这里 \(HZ/\sqrt S\) 的等时高阶矩有统一界，可由 \(\Gamma(Z,HZ)/S\) 的确定上界及逐次分部积分得到，\(H[g(Z)]=g'HZ-g''\Gamma(Z,Z)\)。分部积分估计每个混合面积即给所称界，求和损失 \(O(\sqrt{\delta_R})\)。

余下考虑 \(0<\delta<\infty\)。在固定长微观时窗内，\(M/\sqrt S\) 与 \(HZ/\sqrt S\) 有联合高斯极限，前者有独立增量，后者为协方差 \(K\) 的平稳过程。证明只需在[固定时窗力的证明 (2)–(3)](rotor-force-limit.md)的反向预测鞅中，再加任意固定时间区间的 \(dM/\sqrt S\) 积分。新的交叉括号仍是同类有界局域梯度的遍历空间平均，初态 Stein 项保持原式。写 \(\mathcal N\) 为极限鞅，\(\mathcal J\) 为极限微观力，则
\[
 E[(\mathcal N_v-\mathcal N_u)\mathcal J(t)]
       =2\int_u^v\mathbf1_{\{s\le t\}}K(t-s)\,ds\qquad(u<v).
 \tag{7}
\]
有限尺度以终端 \(P_{t-s}HZ\) 同磁化鞅作 Itô 等距即可，配对为 \(2S^{-1}{\cal E}(Z,P_{t-s}HZ)=2K_R(t-s)\)。因 \(K(t)\to0\)，定步长的噪声与力积分所组成的连续块增量是一个离散平稳高斯向量列，相隔 \(m\) 个块的两组协方差在 \(m\to\infty\) 时趋零。因此其中二次乘积的时间平均在 \(L^2\) 收敛到其均值，直接用 Wick 配对即可。

具体地，令 \(V_j=(Z_{(j+1)\delta_R}-Z_{j\delta_R})(M_{(j+1)\delta_R}-M_{j\delta_R})/(S\delta_R)\)。由上述可逆等式，其均值为 \(\mathfrak g_R(\delta_R)\)。对于任意固定 \(m\)，最初 \(m\) 格的 \(V_j\) 联合趋于上述高斯增量的二次乘积，并有足够的统一矩。故这 \(m\) 格的中心化均值之 \(L^2\) 范数，在先取 \(R\to\infty\) 再取 \(m\to\infty\) 后趋零。整个增长时间窗分成连续 \(m\) 格一组，由平稳性和三角不等式，各组之间无需混合速率。对于 \(g\) 的读数，Taylor 余项和鞅等距先把 (6) 换成 \(n^{-1}\sum_j g'(Z_{j\delta_R})V_j\)，误差 \(O(\sqrt{S\delta_R})+o(1)\)。在一组的固定 \(m\) 格内还可以将 \(g'\) 固定到组首，其余量因该段磁化均方增量 \(O(m\delta_R S)\) 而消失。应用组内平均后留下 \(\mathfrak g(\delta)\) 乘以 \(g'\) 的真实时间平均，证明 (5)。所有高阶误差可用同样的分组、插值与矩界处理。

## 同一观测窗中读原磁化

取 \(T_R\to\infty,\ T_R S=O(1)\)。在这一物理时间内，未归一的 \(Z_s-Z_0\) 在均方中一致趋零。因此选 \(g(z)=z^2/2\) 及任一固定物理采样时隔 \(0<\delta<\infty\)，两套实际线性和二次磁化的鞅、恢复力给出
\[
      L_R^{\delta_R}(z^2/2)/\mathfrak g(\delta)-Y_R(0)
                       \longrightarrow0\quad\text{于 }L^4 .
 \tag{8}
\]
单谐波与硬磁化的 \(L^4\) 替换先用已知 \(L^2\) 误差 \(O(\sqrt S)\)，再用更高的统一矩。面积的校准系数也可以由同一段线性面积 (5) 测得，在趋零的小分母事件截断即可。平方测试所用的力是 \(Z\,HZ-\Gamma(Z,Z)\)，鞅是 \(\int Z\,dM\)，故这套仪器需要真实的二次磁化通道。若只保留线性通道，面积趋于 (4) 的确定常数。若两套仪器的采样时隔本身发散，则尽管完整的连续记录仍满足 (2)，折线面积已趋零。由 (8) 的二、四阶矩可以读出题面 \(D_R\) 至 \(o(1)\) 的绝对误差。其在无界尺度上是否留下固定正数仍待证明。
