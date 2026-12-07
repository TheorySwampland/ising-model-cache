# 从原点簇方程得到小质量簇的空间分布

固定原临界自由 FK 律及方差归一 $b_R$。令 $P_*(h)=\mathbb E[\log\cosh(h|C(0)|)/|C(0)|]$、$K_R=b_R R^2(1+\sum_{j\le R}\pi(j))$。本节有两个额外假设：原函数 $P_*$ 在 $0+$ 处以 $1<p<2$ 为指数正则变化，且选取的实际半径列满足 $\sup_R K_R<\infty$。第二项只要求自由单臂。以下结论关乎这条列上原几何的任意联合切线。

选非零非负光滑紧支包络 $h$，用它把各个极限簇化成同一紧集 $K=\operatorname{supp}h$ 上的正测度 $\eta_i$，即 $\eta_i(g)$ 是该簇对 $hg$ 的磁化质量。按总质量 $u_i=\eta_i(1)>0$ 排序。共同紧性可先对可数稠密测试族及各秩抽取，$\eta_i$ 由正性和总质量界延拓，见[共同原窗及确定余量](deterministic-fk-dust.md)。有常数 $0<A<\infty$，等于该联合切线实现列上的 $\lim_R R^3P_*(b_R)$。置
\[
       C_p=\int_0^\infty y^{-p}\tanh y\,dy,\qquad B=A/C_p .
\]
几乎每份极限几何都满足
\[
 t^{-p}\sum_i\delta_{t\eta_i}
 \ \xrightarrow[t\to\infty]{\rm vague}\
 B\int_K h(x)^p\,dx\int_0^\infty p r^{-p-1}\,\delta_{r\delta_x}\,dr .          \tag{1}
\]
空间为 $K$ 上非零有限正测度的弱拓扑，测试函数连续且支撑于总质量有正上下界的区域。特别是在归一质量区间 $[a,b]\subset(0,\infty)$ 内，确定的极限只给集中在单点的空间测度赋权。这是整个小簇群的经验分布，不要求每个小质量簇的几何直径趋零。

## 确定振幅与条件磁压强

令 $A_R=R^3P_*(b_R)$。由[原点簇截断下界 (2)](root-volume-growth.md)和 $b_R\asymp1/v_R$，有 $A_R\ge c>0$。取正窗 $\psi$ 的单位平顶，得到 $\sum_x P_*(b_R\psi_x)\ge c R^3P_*(b_R)$。另一方面，[局部压强比较 (1)](cluster-pressure-locality.md)和 $\log\cosh z\le z^2/2$ 给该和至多 $1/2+C_\psi K_R$。所以 $A_R$ 有有限正上下界。

先在更细的子列取 $A_R\to A$。令 $F_\omega(t;f)$ 为给定切线几何的颜色对数矩母函数，包含可能的高斯尘。对每个固定实紧支光滑 $f$ 与任意实 $t$，有
\[
 \left|\mathbb E F_\omega(t;f)-A|t|^p\int |f|^p\right|\le C_f |t|.           \tag{2}
\]
事实上原格点的条件压强均值与 $R^3\int P_*(t b_R f(x))dx$ 相差至多 $C_f|t|K_R$。除以 $P_*(b_R)$ 后用正则变化；支撑紧且被单调性给出的常数控制。有限秩联合收敛及 $\log\cosh z=z^2/2+O(z^4)$ 在尾秩的可和误差，把原格点的压强均值传到切线，详见[秩与条件压强](color-pressure-rank.md)。令 $t\to\infty$，(2) 识别 $A$，故给定同一联合切线无需再对振幅抽列。

由于 $p<2$，任何探针的非负高斯尘方差均为零。给定几何时，强源下 $F_\omega(t;f)-\mathbb E F_\omega(t;f)=O_{\omega,f}(|t|\log(2+|t|))$，由[有符号原源浓缩](quenched-window-tail.md)在整数源强取可和概率界，再以条件平方质量插值。这与 (2) 和[标量计数的 Tauber 定理 (1)–(3)](color-pressure-rank.md)给
\[
 \lim_{u\downarrow0}u^p\#\{i:|\eta_i(g)|>u\}
                    = B\int_K |h g|^p\,dx .                                 \tag{3}
\]
先对任一固定光滑 $g$ 应用，因为对应的条件压强为 $\sum_i\log\cosh(t\eta_i(g))$。零源同样成立。可同时取包含 $g=1$ 的可数稠密非负光滑族，下文仅需这一个概率一事件。

## 从标量投影识别整个簇形状分布

写 $\Pi_t$ 为 (1) 左侧，$\nu$ 代表其测度空间中的一点，$r=\nu(1)$。由 (3) 在 $g=1$，
$\Pi_t\{r>v\}\le C_\omega v^{-p}$ 对所有 $v,t>0$ 成立（大阈值处用最大质量有限）。质量闭区间上的有限正测度空间紧，故 $\Pi_t$ 在远离零处模糊相对紧。对 $g\ge0$ 取 $\Phi(y)=e^{-y}-1+y$。由 (3) 及其标量尾界，分层积分给
\[
 \int\Phi(\nu(g))\,d\Pi_t\longrightarrow
 B\int |h g|^p dx\int_0^\infty(1-e^{-v})v^{-p}dv.                           \tag{4}
\]
这里 $g$ 取上述稠密族。积分在 $r<\epsilon$ 的贡献由 $C_{g,\omega}\epsilon^{2-p}$ 控制，在 $r>L$ 的贡献由 $C_{g,\omega} L^{1-p}$ 控制，均由 $g=1$ 的尾界得到。因此在每个模糊聚点上也有 (4)。截断在紧质量区间后对 $g$ 一致逼近，再去截断，这一恒等式延拓到 $C(K)$ 的所有非负探针。

(1) 右边的测度以 $r\,\delta_x$ 代入即有 (4)。为见唯一性，对 (4) 给出的泛函在 $g+1+s$ 处对常数 $s$ 求二阶导数并取 $s=0$，得到 $\int e^{-\nu(g)}r^2e^{-r}\,d\Pi$。微分由上述尾界与指数衰减支配。这是一份有限正测度在所有 $g\in C(K)_+$ 上的 Laplace 泛函，唯一确定 $r^2e^{-r}\Pi$（对一切有限族求联合 Laplace 变换，再取可数稠密族）。权在 $r>0$ 严格正，故 $\Pi$ 唯一，证 (1)。

## 小簇颜色的独立高斯极限

对 $0<u\downarrow0$，(1) 还有带空间标记的平方质量极限
\[
 u^{p-2}\sum_{u_i\le u}\eta_i(g)\eta_i(k)
      \longrightarrow \frac{pB}{2-p}\int_K h^p g k\,dx .                     \tag{5}
\]
将 $\nu(g)\nu(k)\mathbf1_{r\le1}$ 在 $\Pi_{1/u}$ 上积分即可；$r=1$ 无极限质量，$r\downarrow0$ 的误差由 $O(\epsilon^{2-p})$ 控制。特别地 (5) 控制的是实际带秩标签的平方质量，包含所有交叉源。

在这份几何上用原有簇颜色 $\varepsilon_i$，对有限个连续测试 $g$，把
\[
 Z_u(s,g)=u^{(p-2)/2}\sum_{u_i\le u s^{1/(2-p)}}\varepsilon_i\,\eta_i(g),
 \qquad 0\le s\le1
\]
作为从零开始的过程。符号级数按平方可和在零端收敛，鞅最大不等式给右连续版本。给定几何后，过程趋于中心高斯布朗过程，协方差为 $(s\wedge t)pB\int h^p gk/(2-p)$。事实上 (5) 给每一时刻的累计协方差，由单调性对二次型提升为一致收敛。每一单簇跳幅至多 $\|g\|_\infty u^{p/2}$；若同一质量并列，先按独立符号分开，整组方差由累计方差的一致收敛知为 $o(1)$。单段符号和的四阶矩和鞅最大不等式给过程紧性，同[完整体积截断的过程论证](cluster-volume-clock.md)。这是几乎每份几何上的条件弱收敛。除去 $u_i\le u$ 的颜色在未放大的原窗场中均方趋零（逐几何平方可和），其余颜色与这组条件独立。因此该高斯过程也与原切线几何及原包络内的整个磁化场联合渐近独立。

若 $K_R$ 在全实半径有界，$A_R\asymp1$ 及正则变化同时给 $\chi_R=R^{6/p-3+o(1)}$。由红外上界和[原模型磁化率上增长指数下界](root-volume-growth.md)，得 $6/5\le p\le4/3$。此处的空间振幅仍由 $A$ 决定。即便给定此振幅，小质量谱的选择仍留有限头部簇的联合律待定。

## 同时取格距和门槛极限

还可在原 FK 图中一次取极限，避免先固定簇秩再取切线。令 $\eta_{C,R}=b_R\sum_{x\in C} h(x/R)\delta_{x/R}$，保留 $\eta_{C,R}(1)>0$ 的簇。在上述两个假设下，对**任意** $b_R\ll u_R\ll1$，置 $z_R=b_R/u_R$、$L_R=R^3 P_*(z_R)$。则无须选择场切线或要求 $A_R$ 收敛，已有
\[
 \frac1{L_R}\sum_C \delta_{\eta_{C,R}/u_R}
 \ \xrightarrow{\ \mathbb P,\ {\rm vague}\ }\
 \frac1{C_p}\int h(x)^p\,dx\int_0^\infty p r^{-p-1}\,\delta_{r\delta_x}\,dr .  \tag{6}
\]
原归一的小簇颜色和 $\sum_{\eta_{C,R}(1)\le u_R}\varepsilon_C\,\eta_{C,R}(g)$ 除以 $u_R\sqrt{L_R}$ 后，给定原键的极限为白噪声，方差 $p\int h^p g^2/[(2-p)C_p]$。用门槛 $u_R s^{1/(2-p)}$ 同时得到上一节的布朗过程（此时 $B=1/C_p$）。这项收敛对几何概率成立，并与同列原磁场的任何子列极限联合渐近独立。

为证 (6)，记左侧经验测度为 $\Xi_R$。Potter 界及 $A_R\asymp1$ 给 $u_R L_R\to\infty$、$u_R^2L_R\to0$，因为 $1<p<2$。对任意固定 $\lambda>0$、光滑 $g\ge0$，
\[
 \int\log\cosh(\lambda\nu(g))\,d\Xi_R(\nu)
       \ \longrightarrow\ \lambda^p\int (h g)^p\,dx\quad\text{依概率}.           \tag{7}
\]
左边是原配置在格点场强 $\lambda z_R$ 的颜色压强除以 $L_R$。由[原压强集中及求积误差 (2)](cluster-pressure-locality.md)，它与 $R^3\int P_*(\lambda z_R h g)/L_R$ 的差是 $O_{\mathbb P,g,\lambda}((K_R+1)/(u_R L_R))$，余由正则变化。因此就 (6) 而言可将 $K_R$ 有界放宽为 $(K_R+1)/(u_R L_R)\to0$。

对任一子列，再取一列使 (7) 对可数稠密的正 $\lambda,g$ 以及 $g=1$ 同时几乎处处成立。由 $g=1$，远离零的紧质量区间有一致质量界。对小质量 $r\le\epsilon$ 用 $r^2\le C\epsilon^2\log\cosh(r/\epsilon)$；对 $r>M$ 用 $r\le C M\log\cosh(r/M)$。故两端的二阶、一次截断误差的上极限分别至多 $C\epsilon^{2-p}, CM^{1-p}$，先沿有理阈值即可。这允许将 (7) 传给每个模糊极限 $\Xi$，并通过质量截断延拓到所有连续 $g\ge0$ 和 $\lambda>0$。

对支撑不交的非负 $g_1,g_2$，(7) 在 $g_1+g_2$ 的右端是两项之和，但 $\log\cosh(a+b)-\log\cosh(a)-\log\cosh(b)$ 在 $a,b>0$ 时严格为正，任一为零时为零。故对 $\Xi$ 几乎每个 $\nu$，它不可能同时给两个不交基开集中的紧支正探针正积分。可数基给 $\nu=r\delta_x$。对任一开集 $O\subset K$，以 $0\le g_n\uparrow\mathbf1_O$ 代入，得到空间位置在 $O$ 内的径向测度 $\xi_O$ 满足
\[
 \int\log\cosh(\lambda r)\,d\xi_O(r)=a_O\lambda^p,\qquad
 a_O=\int_O h^p,\quad \lambda>0 .
\]
用积分分层，它唯一决定 $\xi_O((v,\infty))=a_Ov^{-p}/C_p$。具体地，用[标量 Mellin 核](color-pressure-rank.md)的记号，$n(x)=e^{-px}\xi_O((e^{-x},\infty))$ 有界并满足 $k*n=a_O$ 在全实轴成立，$\int k=C_p$。$k$ 的 Fourier 变换处处非零，Wiener 的平移稠密定理使 $n-a_O/C_p$ 与一切 $L^1$ 函数的卷积恒零，故几乎处处为零，单调尾的右连续性给每个阈值的等式。开集决定空间测度，证 (6)。

将 (6) 用于质量 $\le1$ 上的二次函数，借刚证的小端截断界，即得条件协方差在门槛 $u_R s^{1/(2-p)}$ 的确定极限。单簇最大跳幅 $O_g(1/\sqrt{L_R})\to0$。用前节的单调网格与四阶鞅界，得到整个颜色过程。原磁化归一中总删去协方差是 $O_{\mathbb P}(u_R^2L_R)=o_{\mathbb P}(1)$，条件 Chebyshev 即可删去这部分。对支撑越出 $h$ 的一组原场探针，可取另一个覆盖其绝对值的光滑包络 $h'$。沿任一几何联合切线，(2) 对 $h'$ 也使其高斯尘为零，故固定头部 $J$ 枚 $h'$-簇对这些原磁化的均方逼近误差，先取格距极限再令 $J	oinfty$ 时趋零。这来自联合秩、条件总平方质量的收敛与统一矩界，漏掉的绝对协方差由 $h'$ 的尾平方和控制。在放大的 $h$-过程内删掉这 $J$ 枚原簇，整段的差至多 $C_g J/sqrt{L_R}	o0$；剩余符号与头部原磁化的符号条件独立。先固定 $J$ 再令 $J	oinfty$，即得与任意原场子列极限的联合独立。若只采用 (7) 的放宽误差条件，可直接得到 (6)；整场独立性还需要相应的删簇或尾协方差控制。
