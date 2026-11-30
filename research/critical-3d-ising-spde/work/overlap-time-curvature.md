# 真实重叠观测的时间曲率与零时预算

2026-11-30，作者推导。有限零场铁磁 Ising 图的两份独立自旋，在逐点普通白噪声中报告真实乘积 \(O_i=\sigma_i\tau_i\)。即使单层图是一棵同耦合树，已解释的互补域协方差 \(L(s)\) 也可在正时间严格违反凹性。因此 \(L'(s)\) 一般没有完整单调、Stieltjes 或全实轴对数凸结构。这个障碍在任意小的原 Binder 缺口也可实现。所有有限铁磁树却都满足零时预算 \((d/2)[-L''(0)]\ge L'(0)^2\)，常数为一。该预算与一条明确的静态两点下界等价，在三维临界格图上仍待证明。

## 有偏二元热信号的出现

取有限星图，中心 \(B\)，一枚目标叶 \(A\) 和 \(m\) 枚辅助叶。每条边同一正耦合 \(K\)，零外场、自由边界。令 \(r=\tanh^2 K=3/4\)，选原探针 \(Y=\sigma_A\)。于是 \(d=3-\mu Y^4=2\)，两枚居中有序读数恰相同，

\[
 f=\mathbb E[(Y_\sigma+Y_\tau)^2/2\mid O]-1
 =1-\mathbb E[(Y_\sigma-Y_\tau)^2/2\mid O]=g=O_A .
\]

所有点给一份独立标准布朗观测 \(dZ_i=O_i\,ds+dW_i\)，固定 \(s>0\) 的充分统计量记作 \(z_i=\sqrt s\,O_i+N_i\)，\(N_i\) 独立标准正态。给定 \(O_B\)，各叶的重叠相互独立，条件均值均为 \(rO_B\)。这是两份独立树 Ising 的边符号分别独立，再逐边相乘的精确规律。令 \(L_m(s)=\operatorname{Var}\mathbb E[O_A\mid z]\)，\(L_\infty(s)\) 表示同一实验中额外给出 \(O_B\) 后的解释方差。给定中心，目标只剩自己的一份原通道。记 \(M_s=\mathbb E[X\mid (sX+W_s)]\) 为单个取值 \(\pm1\)、均值 \(r\) 的输入的条件均值，则

\[
 L_\infty(s)=\mathbb E M_s^2,\qquad
 0\le L_\infty(s)-L_m(s)
      \le4\exp[-m s r^2/(2(1+s))]\qquad(s>0).                       \tag{1}
\]

具体取 \(m\) 个辅助 \(z_i\) 之和的符号估计 \(O_B\)。给定中心，其和的均值为 \(m\sqrt s\,rO_B\)，次高斯方差参数至多 \(m(1+s)\)。得到中心符号误判的指数上界。把这个符号代入知道中心的预测器 \(\tanh[\sqrt s\,z_A+\operatorname{atanh}(r)O_B]\)，与正确预测器的差在误判时绝对值至多二。平方投影的最优性即给 (1)。

真实二元创新给 \(dM_s=(1-M_s^2)dI_s\)，\(M_0=r\)。故

\[
 L_\infty'(s)=\mathbb E(1-M_s^2)^2,\qquad
 L_\infty''(s)=\mathbb E p(M_s),\qquad
 p(x)=(1-x^2)^2(6x^2-2),\qquad p(3/4)=539/2048>0 .                \tag{2}
\]

可直接给一个有限星的大小。写 \(p_0=539/2048,\ u=(p_0/448)^2\)，取

\[
 m\ \ge\ \frac{2(1+3u)}{r^2u}\log\frac{32}{p_0u^2}.
\]

在 \([-1,1]\) 有 \(|p'|\le112\)，而 \(\mathbb E|M_s-r|\le\sqrt s\)。因此在 \([u,3u]\) 有 \(L_\infty''\ge p_0/2\)。其在 \(u,2u,3u\) 的二阶差至少为 \(p_0u^2/2\)，(1) 中两个端点的合计误差至多为 \(p_0u^2/4\)。于是这份**有限**同耦合星的 \(L_m(u)+L_m(3u)-2L_m(2u)>0\)。它有某个正时刻 \(L_m''>0\)。因 \(L_m'\ge0\)、\(\int_0^\infty L_m'\le1\)，正的全轴对数凸函数若在某处增长，右侧至少指数增长，与此积分矛盾。这同时排除 \(L'\) 的全轴对数凸性、完整单调及 Stieltjes 性。[同一实际重叠观测的创新与零时前三阶](complementary-susceptibility.md)

也可取一条有界度的一维最近邻链。末端 \(A\) 与下一个点 \(B\) 以 \(K\) 相连，从 \(B\) 往后延伸的 \(m\) 条边取同一个大耦合 \(H\)。当 \(H\to\infty\)，这些点严格复制 \(B\)，上述判中心误差中的 \(r^2\) 可换为一。固定已经使三点二阶差严格为正的 \(m\)，有限自旋先验依总变差收敛，Gaussian 通道不改变该收敛。有界目标的 Bayes 平方风险对联合律的总变差连续，预测器可截在 \([-1,1]\)，故某个有限 \(H\) 已保留严格符号。进一步取 \(k\) 份独立星，对 \(k\) 枚目标自旋求和并除以 \(\sqrt k\)。各分支独立且条件于其重叠后仍可全翻转两层，跨分支的条件磁化乘积均值为零。因此 \(f=g=k^{-1}\sum_j O_{A_j}\)、\(d=2/k\)、\(L=L_m/k\)，同一个正二阶差在任意小 \(d\) 仍存在。这组图的静态标尺与三维严格记录不同。

## 以原两点表述时零问题

对一般零场有限图和正探针 \(Y=\sum_i a_i\sigma_i\)，取 \(\mu Y^2=1\)、\(F_i=\mu(Y\sigma_i)\)。在实际观测子集 \(I\) 记 \(z_i=F_i^2,\ Q_{ij}=G_{ij}^2,\ P_{ij}=G_{ij}\operatorname{Cov}(Y^2,\sigma_i\sigma_j)\)，\(G_{ij}=\mu(\sigma_i\sigma_j)\)。若观测速率统一为 \(1/J\)，零时系数有

\[
 L'(0)=\|z\|^2/J,\qquad
 -L''(0)=(2z^{\mathsf T}Qz+\|P\|_{\rm HS}^2)/J^2,\qquad
 2z^{\mathsf T}Qz\le-J^2L''(0)\le6z^{\mathsf T}Qz .               \tag{3}
\]

最后一步用 GKS 和 Lebowitz 给 \(0\le P_{ij}\le2G_{ij}F_iF_j\)。因此尺度无关的 \( (d/2)[-L''(0)]\ge c L'(0)^2\) 与原模型的纯静态下界

\[
          d\ \ge\ c'
          \frac{(\sum_{i\in I}F_i^4)^2}
               {\sum_{i,j\in I}F_i^2G_{ij}^2F_j^2}                  \tag{4}
\]

等价，观察时钟的任何统一重标都从中消去。星的非凹性保留了 (4) 的可能性。事实上单点目标 \(Y=\sigma_A\) 时 \(Q\succeq zz^{\mathsf T}\)，因为 \(z_i=\operatorname{Cov}(O_A,O_i)\)、\(\operatorname{Var}(O_A)=1\)，故 (4) 对星及任意图上的此类目标本身成立。

(4) 的比值确能由真实电流的二次矩得到。先以 \(a_xa_y G_{xy}\) 抽一对源，再抽各有一份的 \(\{x,y\}\) 有源流和独立空流。在两流并图中取包含源的分量 \(C\)，\(x=y\) 时取包含这个点的分量。换源给 \(\mathbb P(i\in C)=F_i^2\)，两点同时访问的上界为 \(\mathbb P(i,j\in C)\le2F_iG_{ij}F_j\)。对两份独立的 \(C,C'\)，\(N=|C\cap C'\cap I|\) 正好有 \(\mathbb EN=\sum F_i^4,\ \mathbb E N^2\le4z^{\mathsf T}Qz\)。故 (4) 右侧的四分之一由这份加了空流的相遇概率下盖。原 \(d\) 的换源恒等式用两份有源流的并图接通，无各自独立的额外空流。从后一接通到前一相遇的反向概率比较仍需原图输入。[Aizenman–Duminil-Copin，命题 A.3 的一访与二访式](https://arxiv.org/html/1912.07973v4#A1.SS2) · [原生分量与四点缺口的区分](endpoint-bubble.md)

## 树上的零时预算及割点公式

在任意有限零场铁磁树上，时零不等式本身有常数一。以下 \(Q=G\circ G\) 取整图，\(z_i=F_i^2\)，\(d=-\kappa_4(Y)\) 暂允许未归一的 \(Y\)。删掉一条边 \(e=uv\) 得两侧，令 \(\theta_e=\tanh K_e\)、
\[
 A_e=\sum_{x\ {\rm 在}\ u\ {\rm 侧}}a_xG_{ux},\qquad
 B_e=\sum_{x\ {\rm 在}\ v\ {\rm 侧}}a_xG_{vx}.
\]
则
\[
 \begin{aligned}
 d/2&=\sum_i a_i F_i^3+
     \sum_e\theta_e(1-\theta_e^2)(A_e^3B_e+A_eB_e^3),\\
 z^{\mathsf T}Q^{-1}z&=d/2+
     \sum_e\frac{4\theta_e^2(1-\theta_e^2)}{1+\theta_e^2}\,A_e^2 B_e^2,
 \qquad d/2\le z^{\mathsf T}Q^{-1}z\le d .                          \tag{4a}
 \end{aligned}
\]

第一式可直接对实源 \(tY\) 的树消息求导。从 \(u\) 沿 \(e\) 送入 \(v\) 的场是 \(H_{u\to v}=\operatorname{atanh}(\theta_e\tanh h_{u\setminus v})\)，\(h_{u\setminus v}=t a_u+\sum_{w\ne v}H_{w\to u}\)。\(h'_{u\setminus v}(0)=A_e\)，三个导数给 \(H'''_{u\to v}(0)=\theta_e h'''_{u\setminus v}(0)-2\theta_e(1-\theta_e^2)A_e^3\)。在每个点读完整场的 \(\tanh\)，自身三阶项给 \(-2F_i^3\)。边上三阶项向 \(v\) 侧的每个读出 \(i\) 传递时乘上从 \(v\) 到 \(i\) 的边系数积 \(G_{vi}\)，再按 \(a_i\) 求和正好是 \(B_e\)。交换两侧并对全部读出求和得第一式。

树协方差 \(G_{ij}\) 是两点唯一路径上的 \(\theta_e\) 之积，故 \(G^{-1}\) 的对角元是 \(1+\sum_{e\ni i}\theta_e^2/(1-\theta_e^2)\)，边上是 \(-\theta_e/(1-\theta_e^2)\)，其它元为零。可逐列相乘验证。将 \(\theta_e\) 换成 \(\theta_e^2\) 即得 \(Q^{-1}\)。在 \(F^{\circ3}\cdot G^{-1}F=\sum_i a_i F_i^3\) 与 \(z^{\mathsf T}Q^{-1}z\) 的逐边差中代入 \(F_u=A_e+\theta_e B_e,\ F_v=B_e+\theta_e A_e\)，得到第一式的该边项再加第二式的显式余项。因为 \(2\theta_e/(1+\theta_e^2)\le1,\ 2A_e^2B_e^2\le A_e^3B_e+A_eB_e^3\)，余项之和不超过 \(d/2\)。对 \(w_i=z_i\mathbf1_{i\in I}\) 用 \( (w\cdot z)^2\le(w^{\mathsf T}Qw)(z^{\mathsf T}Q^{-1}z)\)，代入 (3) 得
\[
                         (d/2)[-L''(0)]\ \ge\ L'(0)^2.               \tag{4b}
\]
若每点使用不同的确定测量速率 \(\lambda_i\ge0\)，只需取 \(w_i=\lambda_i z_i\)。星图因此同时满足 (4b) 和 (1)–(2) 的正时间反例。

一般有限图中，这份线性投影量与四点量的差还沿割点精确相加。设两张图仅共享一个点 \(x\)，写 \(Y=Y_1+Y_2\)，\(Y_j\) 分别支持于两块，根上的源系数可任意非负拆分。令 \(A=\mu(Y_1\sigma_x)\)、\(B=\mu(Y_2\sigma_x)\)。写 \(E_{\mathcal G}(Y)=z^{\mathsf T}Q^{-1}z-d(Y)/2\)，则
\[
 E_{\mathcal G}(Y)=E_{\mathcal G_1}(Y_1+B\sigma_x)
                     +E_{\mathcal G_2}(Y_2+A\sigma_x).               \tag{4c}
\]

给定 \(\sigma_x\) 后两块独立，跨块 \(G_{ij}=G_{ix}G_{xj}\)。故上述两枚有效源恰给各块的整图磁腿，\(Q\) 的跨块元也经 \(x\) 因子化。块消元表明两块的 \(z^{\mathsf T}Q_j^{-1}z\) 相加时重复的根项是 \(z_x^2=(A+B)^4\)。对于四点量，记 \(m_j(t)=\mu_{tY_j}\sigma_x\)，给定根的两份权相乘给精确母函数 \(\mu e^{tY}=(\mu e^{tY_1})(\mu e^{tY_2})(1+m_1(t)m_2(t))\)。取对数的四次系数，令 \(k_j=-\kappa(Y_j,Y_j,Y_j,\sigma_x)\)，得 \(d(Y)=d(Y_1)+d(Y_2)+4Bk_1+4Ak_2+12A^2B^2\)。利用 \(\sigma_x^2=1\) 展开两枚有效源的四点量，正好相差 \(2(A+B)^4\)。两份根扣项在 \(E\) 中相消，得 (4c)。在有环的图中，它把所需控制定位到按割点分解后的二连通块内。

## 沿真实观测的协方差上界

另有不需要 \(L\) 凹性的正结果。以下将 \(J=1\)，任意统一时钟随后可以恢复。令 \(P_s=\operatorname{Cov}(O_I\mid Z_s)\)、\(S=\|Q\|_{\rm op}\)，\(w=z/\|z\|\)。如果 \(\|P_s w\|^2\) 在真实植入资料下的期望至多 \(C^2 S^2\)，至少从零到 \(s_0=\|z\|^2/(4C^2 S^2\|f\|_2^2)\)，则

\[
                     d\ \ge\ \frac1{512 C^4\|f\|_2^6}
                                  \left(\frac{\|z\|^2}{S}\right)^4 .
                                                                         \tag{5}
\]

确实 \(T=w\cdot O\) 的条件均值鞅给 \(\operatorname{Var}(\pi_sT)=\int_0^s\mathbb E\|P_u w\|^2du\)。故在 \(s_0\) 有 \(\operatorname{Cov}(\pi_{s_0} f,\pi_{s_0}T)\le\|z\|/2\)，全协方差给 \(\|\mathbb E\operatorname{Cov}(f,O_I\mid Z_{s_0})\|\ge\|z\|/2\)。将它代入保留两份独立热信号的同噪声不等式 \((s\|\mathbb E\operatorname{Cov}(f,O_I\mid Z_s)\|^2)^2\le 2\|f\|_2^2d\)，即得 (5)。在三维严格记录上 \(\|z\|^2/S\) 及 \(\|f\|_2^{-1}\) 都有固定正下界。因此 (5) 的输入只问沿真实植入资料的一枚指定方向，对可能非常规的确定场无需另作限制。[同噪声下的有序资料不等式 (1)](overlap-observation.md)

任意有限零场铁磁树在此有 \(C=1\)。选择根后，两份单层独立边符号逐边相乘，故重叠本身是自由 Ising 树，边耦合满足 \(\tanh K_e^{\rm ov}=\tanh^2K_e\)。给定全部资料只加普通实场，即使只读某些顶点也成立。DSS 对所有实场给逐项 \(0\le (P_s)_{ij}\le Q_{ij}\)，所以 \(\|P_s\|_{\rm op}\le S\)。星中 (5) 与非凹性同时成立。[Ding–Song–Sun 的任意实场关联上界](https://arxiv.org/abs/2107.09243)

## 带圈原自旋的重叠没有普遍 Lee–Yang 性

取完全图 \(K_{64}\) 上相同的零场铁磁耦合，令 \(n=64,\ e^{-2K}=63/65\)。记 \(T=\sum_{i=1}^n O_i\)。精确有限和给

\[
                         0.437 < \kappa_4(T)/n^2 < 0.439 .             \tag{6}
\]

可以用整数复算。令 \(p_k\) 正比于 \(\binom nk63^{k(n-k)}65^{n^2/4-k(n-k)}\)，归一至和为一。\(\mu_j=\sum_k p_k(n-2k)^j\)，\(c=3n^2-2n,\ e=4n(n-1)+6n(n-1)(n-2),\ b=n(n-1)(n-2)(n-3)\)。不同点的二点、四点分别为 \(g=(\mu_2-n)/(n(n-1)),\ h=(\mu_4-c-eg)/b\)。两份独立原层给重叠二点 \(g^2\)、四点 \(h^2\)，从而

\[
 \kappa_4(T)=c+eg^2+bh^2-3[n+n(n-1)g^2]^2 .
\]

逐项整数求和并交叉相乘可得 \(128783/10^6<g<128784/10^6\)、\(32262/10^6<h<32263/10^6\)，直接代回即有 (6)。Lee–Yang 的纯虚零点对称变量必有非正四阶累积量。这里不仅此性质失败，均匀实重叠场 \(h_0T\) 的真实热方差也满足 \(\operatorname{Var}_{h_0}T=\operatorname{Var}_0T+\tfrac12h_0^2\kappa_4(T)+O(h_0^4)>\operatorname{Var}_0T\) 对充分小的非零 \(h_0\) 成立。该均匀场保持完整 MTP2。它排除照搬树上的逐场单位常数上界，仍容许 (5) 需要的平均常数比较。三维临界原记录的 (4) 与 (5) 中的方向上界均未证。[Lee–Yang 定理与四点符号](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf)
