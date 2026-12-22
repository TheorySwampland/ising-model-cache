# 空间分离的四点响应在扩散时间内的保持

2026-11-30。作者推导。固定[题面](../input/problem.md)的无限体积临界自由态 \(\mu\) 与同一方差归一化。本稿把静态分离四点累积量传递到两种热浴观测量。第一种采用可直接采样的棋盘热浴，在时间 \(n=o(R^2)\) 上给出指数误差。第二种使用原逐点速率一热浴，先对两边的观测量作局域修正，再把频率截到 \((\log R)/R^2\)。已有的原态碰撞下界可给第一种观测量严格的 \(cR^{-2}\) 信号。尺度一致的正下界仍开放。

## 棋盘热浴的空间估计

记 \(E\) 为条件于全体奇自旋时的期望，\(O\) 为条件于全体偶自旋时的期望。在 \(L^2(\mu)\) 上取 \(K=EOE=(OE)^*(OE)\)。一次 \(K\) 更新依次重抽偶、奇、偶三个子格。它保持 \(\mu\)，且谱在 \([0,1]\)。有限圆柱观测量经过一层更新，其格点支撑最多向外扩大一个最近邻步长，因为给定另一子格后，同一子格各自旋条件独立。以下的整数时间以一次 \(K\) 更新为单位。

取实圆柱观测量 \(F,G\)，其坐标支撑的格点图距离为 \(d\ge1\)，令 \(m=\lfloor(d-1)/3\rfloor\)。对次数至多为 \(m\) 的多项式 \(p\)，有
\[
\langle F,p(K)G\rangle_\mu=p(1)\langle F,G\rangle_\mu . \tag{1}
\]
实际上，计算 \(K^jG\) 时，每一层只需在当时的有限支撑上作若干单点条件期望。若 \(j\le m\)，这些中心均在 \(G\) 的 \(3j\) 邻域，均在 \(F\) 的支撑以外。将每个单点条件期望移到内积左边，它都固定 \(F\)。对 \(K^j\) 求线性组合得到 (1)。该证明推广了仓库已有的单自旋有限传播域恒等式。[局域修正原稿，式 (11)](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-2/msg/dynamic-block-corrector.md)

对一切 \(n\ge1\)，有
\[
\left|\langle F,(K^n-I)G\rangle_\mu\right|
\le 4 e^{-(m+1)^2/n}\|F\|_2\|G\|_2 . \tag{2}
\]
令 \(S_{2n}\) 为 \(2n\) 个独立公平符号之和，\(T_j\) 为第一类 Chebyshev 多项式。由简单随机游走特征函数，对 \(0\le x\le1\) 有
\[
 x^n=\mathbb E\,T_{|S_{2n}|/2}(2x-1).
\]
的确，置 \(2x-1=\cos\theta\)，右边等于 \(\cos^{2n}(\theta/2)\)。将该式代入 \(K\) 的谱演算。\(|S_{2n}|/2\le m\) 的每项在 (1) 中完全抵消，其余每项误差至多 \(2\|F\|_2\|G\|_2\)，因为 \(|T_j|\le1\) 于 \([-1,1]\)。Hoeffding 界给 \(\mathbb P(|S_{2n}|\ge 2(m+1))\le 2e^{-(m+1)^2/n}\)，得到 (2)。所有常数与临界指数、谱隙、体积无关。

(2) 也给出一个带源实验。若 \(X\) 是位于远区的非负系数、方差一的中心磁化，先准备 \(e^{sX}\mu/\mathbb E e^{sX}\)，随后撤去磁场并以 \(K\) 更新。只要读出 \(G\) 与 \(X\) 相隔 \(d\)，时间 \(n\) 的平均读数与撤场瞬间相差至多 \(4e^{s^2-(m+1)^2/n}\|G\|_2\)。这是将 (2) 用于 \(F=e^{sX}/\mathbb E e^{sX}\)，并使用正探针的高斯矩母函数上界与 \(\mathbb E e^{sX}\ge1\)。该陈述涉及原态的局部磁源。对含全局二次倾斜项的自旋边缘测度，单个奇偶子格的条件律会发生耦合，(1) 的有限传播域论证需要另外处理。

## 分离四点量的真实长时滞

固定四个非负紧支撑光滑探针 \(f_i\)，取 \(X_i=\Psi_R(f_i)\)，使第四个支撑与前三个支撑之并的格点距离 \(d_R\ge\delta R\)，其中 \(\delta>0\) 固定。令 \(C_{ij}=\mathbb E_\mu X_iX_j\)，
\[
 F=X_1X_2X_3-C_{12}X_3-C_{13}X_2-C_{23}X_1,\qquad G=X_4 .
\]
二者都中心化，且 \(\|F\|_2\|G\|_2\le B_{\boldsymbol f}<\infty\) 一致于大 \(R\)，由六阶矩控制和 Hölder 不等式即得。[固定探针的矩界 FI2–FI4](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

在平稳 \(K\) 链上，\(\kappa_R(n)=\langle F,K^nG\rangle\) 正是前三个探针在时间零、第四个探针在时间 \(n\) 的四阶联合累积量。三个 Wick 扣除项都使用实际两时间二点函数。因此
\[
 |\kappa_R(n)-\kappa_R(0)|\le 4 B_{\boldsymbol f}
       \exp[-\delta^2 R^2/(9n)]. \tag{3}
\]
此处 \(\lfloor(d_R-1)/3\rfloor+1\ge d_R/3\)。在任何指定的无界尺度上，\(n_R=o(R^2)\) 的时滞四点量和静态四点量相差 \(o(1)\)。特别地，若能从动态方法证明前者有非消失的负幅度，则紧性与同子列矩收敛将一个非零连通四点量送入极限场。

这个估计已经能应用于原模型中一个已付的信号。使用既有电流研究选出的四个固定反射窗口及其无界尺度序列，保持该文的正包络方差；其 WC22 给 \(-\kappa_R(0)\ge bR^{-2}\)，其中 \(b>0\)，在这串尺度上成立。任选 \(0<q<\delta^2/18\)。对所有充分大的上述 \(R\)，(3) 给出
\[
 -\kappa_R(n)\ge \tfrac b2 R^{-2},
 \qquad 1\le n\le qR^2/\log R . \tag{4}
\]
因为误差至多 \(4B_{\boldsymbol f}R^{-\delta^2/(9q)}=o(R^{-2})\)。这里继承了 WC22 的特定探针、尺度、自由态和物理归一化；新结论是该符号与幂次在接近扩散阶的时滞内保留。\(R^{-2}\) 下界仍容许标度极限高斯。[四个反射窗口与 WC22](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md)

## 逐点热浴的低频观测量

记 \(H=-L\) 为原逐点速率一热浴，\(\mathcal E(U,U)=\langle U,HU\rangle\)。这与前述棋盘链属于两种动力学。给定 \(d_R\)，取 \(m=\lfloor(d_R-1)/6\rfloor\ge1\)。采用已推导的局域修正
\[
 Q_m(x)=x[U_{m-1}(\sqrt{x})/m]^2,\qquad
 \widehat F=Q_m(K)F,\quad \widehat G=Q_m(K)G ,
\]
其中 \(U_j\) 为第二类 Chebyshev 多项式。它满足 \(0\le Q_m\le1\)、\(Q_m(1)=1\)、\(\deg Q_m=m\)，并对每个圆柱 \(V\) 满足 \(\mathcal E(Q_m(K)V,Q_m(K)V)\le 36m^{-2}\|V\|_2^2\)。后一个常数来自最多六个相邻的非交换单点更新。前一单元将此能量估计用于磁化，一并给出了适用于圆柱函数的证明；此处保留其半群与归一化。[局域修正原稿，式 (6)–(10)](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-2/msg/dynamic-block-corrector.md) · [磁化响应时间的原有应用 RS3–RS8](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/response-scales.md)

本稿把修正同时用于整个三次扣除量和远区线性探针。将 (1) 用于次数 \(2m\) 的 \(Q_m^2\)，得到 \(\langle\widehat F,\widehat G\rangle=\kappa_R(0)\) 精确成立。令 \(\Pi_\lambda=\mathbf1_{[0,\lambda]}(H)\)。利用高频尾的谱估计和正交分解，
\[
 \left|\kappa_R(0)-\langle\Pi_\lambda\widehat F,\Pi_\lambda\widehat G\rangle\right|
 \le \frac{\sqrt{\mathcal E(\widehat F,\widehat F)
                         \mathcal E(\widehat G,\widehat G)}}{\lambda}
 \le \frac{36B_{\boldsymbol f}}{m^2\lambda}. \tag{5}
\]
取 \(\lambda_R=(\log R)/R^2\)，误差为 \(O_{\boldsymbol f,\delta}(1/\log R)\)。类似地，由 \(1-e^{-tH}\le tH\)，\(\langle\widehat F,e^{-tH}\widehat G\rangle\) 与静态值的误差至多 \(36tB_{\boldsymbol f}/m^2\)。这个逐点热浴结论对经修正的两个观测量成立。\(Q_m(K)\) 作用于整个 \(F\)，其中的三次乘积不能逐个因子修正后直接相乘。

## 尚缺的估计

一个可用的充分条件是，在无界尺度上让式 (5) 的低频内积小于固定的负数；另一选择是在 (3) 的时滞内取得同号的常数阶幅度。前三个线性探针的乘积与其 Wick 扣除要以同一组实际二点函数配对。大量低频二点谱权重只保证慢的线性响应，不能决定这个三次响应的符号或幅度。例如在三维格点无质量高斯自由场中，二分子格的条件律仍为乘积，线性探针经棋盘热浴仍有线性的条件均值，故由 Wick 公式 \(\kappa_R(n)=0\) 对所有 \(n\) 成立。现有 Ising 几何输入能支付 (4)，(3) 和 (5) 定位了仍须产生常数幅度的动态观测量。
