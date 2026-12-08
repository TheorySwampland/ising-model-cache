# 端点要求磁化正交分量在多少个尺度上有远距关联

沿用[原格翻转分数的正交分解](local-score-projection.md)。在固定最近邻临界态本身设 $n(z)=E[N_0 N_z]$，其中 $N_x=(1-P)S_x$。$N$ 由原自旋律决定，对平移协变。固定两个有正间距的非零非负光滑窗 $f,g$，置
$$
 D_R=A_R E[N_R(f)N_R(g)],\qquad A_R=(R^3b_R^2)^{-1}\asymp\chi_R .
$$
若轴向下衰减指数 $p_*>1$，则存在 $\eta>0$，使
$$
 \liminf_{T\to\infty}
 \frac1{\log T}\int_1^T {\bf1}_{\{D_R>\eta\}}\frac{dR}{R}>0 .            \tag{1}
$$
因此在争议的 $p_*=3/2$ 端点，两个分离窗在正的下对数密度尺度上具有严格的抵消信号。它不要求齐次协方差、场高斯性或已经得到非高斯场。若窗口间距为 $\delta>0$、两窗联合直径小于 $M$，这些尺度还满足
$$
             \sum_{\delta R\le |z|\le MR}|n(z)|\ \ge\ c/A_R .             \tag{2}
$$
这是因为原格协方差的每个位移权 $R^{-3}\sum_x f(x/R)g((x+z)/R)$ 绝对值一致有界。

写 $H(R)$ 为归一前的正轴 Laplace 核，$H(n)\sim nG(ne_1)$，$q(R)=\log[H(R)/H(eR)]$。$H$ 非增，滑动壳比较给 $0\le q(R)\le B$；原轴切线和原场切线可沿同一尺度列识别。以 $R=e^t$ 写 $\int q(e^t)dt$，平移一个单位后中间消去，两端用 $B$ 控制，则
$$
 \liminf_{T\to\infty}\frac1{\log T}\int_1^T q(R)\frac{dR}{R}
     =\liminf_{T\to\infty}\frac{-\log H(T)}{\log T}=p_*-1 .
$$
取 $0<h<p_*-1$。$\{q(R)\ge h\}$ 的下对数密度至少为 $(p_*-1-h)/(B-h)$。存在统一的 $\eta>0$ 使该集上所有充分晚的 $R$ 均有 $D_R>\eta$。否则可抽出一条场收敛列，$q(R)\ge h$ 保证其协方差的轴核在 $1$ 和 $e$ 之间严格下降，故不同于无质量自由协方差。[分离双窗公式 (1)](local-score-projection.md)使该列 $D_R$ 的极限严格为正，矛盾。[原轴与实际场切线的对应](axial-supporting-spectrum.md)

## 由正交协方差的远尾约束磁化指数

另有直接按加权可和性表述的充分条件。若对某个 $0<\gamma\le2$ 有
$$
           \sum_{z\in\mathbb Z^3}(1+|z|^\gamma)|n(z)|<\infty,
$$
则 $\chi_R\gtrsim R^\gamma$ 且 $p_*\le3-\gamma$。当 $\gamma<2$ 时还有 $\chi_R/R^\gamma\to\infty$。因而只要加权可和性能延伸到某个 $\gamma>3/2$，就排除了端点。若二阶绝对矩有限，则原场沿全部尺度收敛到无质量高斯自由场。

确实，设 $K(k)$ 是原单站分数的谱，$\widehat n(k)=K(k)-1/g_0(k)$。$g_0(k)\to\infty$，$K$ 在零处有二阶展开。由于 $\widehat n(0)=K(0)$，$\widehat n$ 的偶性及 $|1-\cos u|\le C_\gamma |u|^\gamma$ 给 $1/g_0(k)\lesssim |k|^\gamma$。当 $\gamma<2$ 时相应余量为 $o(|k|^\gamma)$，由绝对可和和支配收敛即得。再由 $g_0(e_1/R)\asymp\chi_R$ 和 $G(Re_1)\asymp\chi_R/R^3$ 得结论。$\gamma=2$ 时 $\chi_R\gtrsim R^2$ 使 $H(R)$ 下有正界；单调性给 $H(\infty)>0$，故全部原格轴距比选定库仑核，并由原场识别给无质量自由场。[无质量场选择](axial-dilation-ratio.md)

若 $p_*>1$，则对小 $k$ 还可直接读取磁化指数：
$$
 K(0)-\widehat n(k)=\frac{1+o(1)}{g_0(k)},\qquad
 p_*=3-\limsup_{r\downarrow0}
          \frac{\log[K(0)-\widehat n(re_1)]}{\log r}.
$$
这里 $\widehat n$ 取谱代表，无需预设 $n$ 可和。误差是 $O(|k|^2)g_0(k)=o(1)$，因为 $p_*>1$ 给出 $\chi_R/R^2\to0$。相比仅由二点平方和作幂计数，这里用到了原分数协方差严格限于一步键，从而把相同的指数落实到对磁化线性空间正交的观测。实际 $n$ 的加权可和性仍待估计；(1) 与 (2) 给出端点假设下该估计必须面对的原格信号。
