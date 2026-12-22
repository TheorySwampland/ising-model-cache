# 重叠配分函数在原点的解析性与首个反演缺陷

设 $X,Y$ 是独立球面场，场律分别取 $\mu$ 或其反射像 $\nu=R_*\mu$。沿用球面体积、Poisson 磨光 $P_r$ 和 Riesz 协方差 $G$ 的归一化。写 $X_r=P_rX$，$Y_r=P_rY$，$C=P_rGP_r$，$V_r=\operatorname{Tr}C^2$。以下使用 $g_*=\|G\|_{\rm op}<\infty$、$\operatorname{Tr}G^4<\infty$、原模型的正核铁磁比较、有限图的有符号边能量比较，以及已建立的实亚临界配分函数界与极限。结论对该实极限已建成的尺度维数范围成立。

存在与 $r$ 无关的 $\epsilon>0$，使
\[
 Z^{\#}_{\alpha\beta,r}(z)=e^{-z^2 V_r/2}\,\mathbb E_{\alpha\otimes\beta}e^{z\langle X_r,Y_r\rangle}
\]
在 $|z|<\epsilon$ 一致有界且全纯。随 $r\uparrow1$，它在圆盘的每个紧子集上一致收敛，所有阶导数也在紧子集上一致收敛。这里 $\alpha,\beta$ 可各自取 $\mu,\nu$。特别地，对 $D=Z^{\#}_{\mu\mu}-Z^{\#}_{\mu\nu}$ 有
\[
 D(t)=\frac{t^4}{48}\|c_{4,\mu}-c_{4,\nu}\|_{L^2((S^3)^4)}^2+O(t^6).
\tag{1}
\]
若首个不同的矩张量出现在偶数阶 $n$，则 $M_{n,\mu}-M_{n,\nu}\in L^2((S^3)^n)$，且
\[
 D(t)=\frac{t^n}{2n!}\|M_{n,\mu}-M_{n,\nu}\|_2^2+O(t^{n+2}).
\tag{2}
\]
式 (2) 中的平方范数严格为正。两个配分函数在原点均为一，故 (1)、(2) 也给出 $\log Z^{\#}_{\mu\mu}-\log Z^{\#}_{\mu\nu}$ 的同一首项和余项阶数。本文不作反演对称性假设。

## 有符号二次型的指数控制

本节的 $X,Y$ 暂指 $X_r,Y_r$。固定小的正实数 $s$，以 $e^{s\langle X,Y\rangle}$ 倾斜两层概率律，以 $\mathbb E_s$ 记其归一化期望。对一层定义
\[
 q(X)=\langle X,C X\rangle-\operatorname{Tr}C^2,\qquad
 H(X)=\langle X,C^3 X\rangle+\operatorname{Tr}C^4.
\]
有 $s_0,\eta_0,K>0$ 与 $r$ 无关，使 $0\le s\le s_0$ 时
\[
 \mathbb E_s\exp\{\eta_0(|q(X)|+|q(Y)|+H(X)+H(Y))\}\le K.
\tag{3}
\]

$C,C^3$ 都是逐点非负的空间积分核以及非负自伴算子。求 (3) 时，先指定两层的 $q$ 符号，再沿实参数 $0\le\eta\le\eta_0$ 加上 $\eta(\pm q(X)\pm q(Y)+H(X)+H(Y))$。物理层间源为 $sI$，每层额外能量核的逐点绝对值由 $\eta(C+C^3)$ 控制。在有限格点实现中，所有读数的磨光权重均非负。采用全图、零外场、任意实边耦合的[有符号能量乘积比较](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md)。其精确结论是当 $J_e\ge|\kappa_e|$ 时，$|\operatorname{Cov}_{\kappa}(\sigma_a\sigma_b,\sigma_c\sigma_d)|$ 至多为 $G_J(a,c)G_J(b,d)+G_J(a,d)G_J(b,c)$。端点允许重合。证明把有同一耦合的两个副本等价改写为四态钟模型，以和、差两个实特征函数的期望表示能量协方差和交叉积之和，再用奇偶类的平方和逐个比较归一化的实特征函数。

记 $C_0=\operatorname{diag}(C,C)$，$D_0=\operatorname{diag}(C+C^3,C+C^3)$。正参考的二点函数逐项受
\[
 W=C_0(I-T C_0)^{-1},\qquad T=2\eta D_0+\begin{pmatrix}0&sI\\sI&0\end{pmatrix}
\]
控制。沿 $\lambda T$ 对二点函数求导，两个交叉积给出逐项微分不等式 $C'(\lambda)\le C(\lambda)T C(\lambda)$，然后用非负 Picard 级数或矩阵比较方程。二次型中两个同层端点的次序给出因子 $2$。取 $b=s_0g_*+2\eta_0(g_*^2+g_*^4)<1$。有符号能量比较把沿 $\eta$ 的对数配分函数二阶导数界为
\[
 2\operatorname{Tr}(D_0 W D_0 W)
 \le \frac{4(1+g_*^2)^2\operatorname{Tr}G^4}{(1-b)^2}.
\]
第一步仅以逐点非负核控制四端点积分。第二步在同时对角化的正参考算子上使用谱范数。

在 $\eta=0$ 时，同层二点核夹在 $C$ 与 $C(I-s^2C^2)^{-1}$ 之间，前者来自 GKS，同层均值的上修正核是非负卷积。把差乘正核 $C$ 积分，得到 $0\le\mathbb E_s q(X)\le s^2\operatorname{Tr}G^4/(1-s^2g_*^2)$。同样 $\mathbb E_s H(X)\le (1+(1-s^2g_*^2)^{-1})\operatorname{Tr}G^4$。对两层分别使用这些界，积分二阶导数，再对两个符号求和即得 (3)。

上述比较可先在固定磨光、有限读数与正权求积上应用于原格点自旋，再取格距趋零和求积极限。各有限读数的正参考二点矩阵收敛至相应的 $C$ 矩阵。固定 $r$ 时 $C,C^3$ 连续，取分片常数正权逼近后参考算子范数及上式所需的迹收敛。可把 $s_0,\eta_0$ 稍缩小，使近似中也保留 $b<1$ 的余量。倾斜期望的传递用稍大的同号参数对指数作一致可积控制，或先把估计用于相应有限配分函数之比，再以 Fatou 和已知的实层间配分函数收敛传下 (3)。后者无需预设有符号倾斜的无限维相关函数。

## 可嵌套的高斯通道

取 $C$ 的实正交本征基，记本征值 $g_i$（含重数）。定义
\[
 u_i(z)=\frac{2z}{1+\sqrt{1+4g_i^2z^2}},\quad b_i(z)=g_i u_i(z),\quad d_i(z)=z b_i(z),\quad
 f_z(X)=\exp\!\left[\frac12\sum_i d_i(z)(X_i^2-g_i)\right].
\]
平方根在正实轴取正支。对实 $s>0$ 令 $L_s(h\alpha)$ 为 $h$ 加权的输入场经下列条件独立通道所得的测度，以标准高斯积测度 $\gamma$ 为参考：
\[
 W_i=\sqrt{u_i(s)}X_i+\sqrt{1-b_i(s)}\,\xi_i,\qquad \xi_i\sim N(0,1).
\]
固定 $r$ 时 $\operatorname{Tr}C<\infty$，$X\in\ell^2$ 几乎处处。$\sum b_i^2<\infty$ 且 $\sup_i b_i<1$，故逐坐标条件密度的有限乘积在 $L^2(\gamma)$ 收敛，对每个这样的 $X$ 给出通道密度。以下也以 $L_s$ 记密度。

两个条件高斯密度的内积在第 $i$ 坐标上为
\[
 (1-b_i^2)^{-1/2}\exp\{sX_iY_i-\tfrac12 d_i(s)(X_i^2+Y_i^2)\},
\]
这里用了 $s=u_i(s)/(1-b_i(s)^2)$。以两层输入积分，得到对非负 $h$ 的精确公式
\[
 \|L_s(h\alpha)\|_2^2 = D_r(s) Z^{\#}_{\alpha\alpha,r}(s)\,
 \mathbb E_s\!\left[\frac{h(X)}{f_s(X)}\frac{h(Y)}{f_s(Y)}\right],
\tag{4}
\]
\[
 \log D_r(z)=\sum_i\left[-\tfrac12\log(1-b_i(z)^2)-d_i(z)g_i+\tfrac12z^2g_i^2\right].
\]
等式 (4) 允许两边同时取无穷。对两个不同输入律也有相同双线性式。求积可先对每个输入对直接计算条件密度内积，再用 Tonelli。在原点的小圆盘，级数每项为 $O(|z|^4g_i^4)$，由四次迹得到 $D_r,D_r^{-1}$ 的一致界。

记 $H_k$ 为高斯积空间归一化的 Hermite 基，多指标 $k$ 有限支撑。在固定小实数 $s$ 的参考通道，定义
\[
 a_{\alpha,k}(z)=\langle L_s(f_z\alpha),H_k\rangle .
\]
因为 $d_i(z)=z^2g_i+O(|z|^4g_i^3)$，在 $|z|\le cs$ 有
\[
 |f_z(X)|\le f_s(X)\exp[C s^2|q(X)|+C s^4 H(X)] .
\]
对 $s$ 充分小，右端的正通道密度由 (3)、(4) 及已知 $Z^{\#}(s)$ 的一致上界控制在 $L^2$ 中。故 $\sum_k |a_{\alpha,k}(z)|^2$ 一致有界。每一项关于 $z$ 全纯，可对条件密度积分使用上述正上界及 Cauchy–Schwarz，进而在复围线上使用 Fubini 与 Morera。

对于 $0<t<s$，在参考输出端以系数 $\sqrt{u_i(t)/u_i(s)}$ 各自施加 Ornstein–Uhlenbeck 收缩，正好得到 $t$ 通道的条件均值与方差。于是
\[
 Z^{\#}_{\alpha\beta,r}(z)=D_r(z)^{-1}\sum_k
 \left[\prod_i\left(\frac{u_i(z)}{u_i(s)}\right)^{k_i}\right]
 a_{\alpha,k}(z)a_{\beta,k}(z).
\tag{5}
\]
实正 $z$ 时 (5) 是双线性 (4) 与 Hermite 正交性。令 $c$ 充分小，则 $|z|<cs$ 时所有乘子的绝对值均至多一。Cauchy–Schwarz 控制任意部分和，并给出逐点绝对收敛。Vitali 定理使右端全纯，且对 $r$ 一致有界。有限 $r$ 的左端原本在这一区域全纯，来自 $\mathbb E e^{cs|\langle X,Y\rangle|}<\infty$ 及自旋翻转对称性。全纯恒等定理给出 (5)。结合已知实正耦合的截断极限，再用一次 Vitali 定理和 Cauchy 公式，得到圆盘内的紧致一致收敛以及逐阶求导。

## 整个亚临界实区间

上述局部全纯收敛实际上覆盖 $|t|<1/g_*$。给定 $0<t_0<1/g_*$，先选取包含 $t_0$ 且紧含于该正区间的一段 $K$。取 $s=t_0+\delta\in K$。式 (3) 在 $s\in K$ 上有共同的正指数余量，只需按 $\sup K$ 选择 $\eta_0$。由 $u_i(t)$ 的显式公式，它在 $K$ 上的实导数对 $g_i\in[0,g_*]$ 有严格正的共同下界，其复导数在邻域内一致有界。因此在 $|z-t_0|<c_K\delta$ 的圆盘上 $|u_i(z)|\le u_i(s)$。同一区域内 $\partial_z(d_i(z)-z^2g_i)=O_K(g_i^3)$，故
\[
 |f_z/f_s|\le\exp[C_K\delta(|q|+H)].
\]
选 $\delta$ 使该误差小于 (3) 的余量，(4)–(5) 的证明照用。$\log D_r(z)$ 的每项在此邻域内为 $O_K(g_i^4)$，由在 $g=0$ 处的二阶项相消及参数紧性得到。负实轴由配分函数的偶性覆盖。各邻域的全纯极限在重叠处由恒等定理相容，对数配分函数在实线上也局部实解析，因为各实亚临界极限严格为正。

## 四点系数和首个不同的矩

令 $P_1,P_2,P_3$ 表示四个端点的三种二点乘积，$W=P_1+P_2+P_3$。记 $c_{4,\alpha}=M_{4,\alpha}-W$。零场四点随机流恒等式对每种配对将 $-c_{4,\alpha}$ 写成 $2P_j$ 乘以相应的连通概率，故 $-2\min_jP_j\le c_{4,\alpha}\le0$。因此 $c_{4,\alpha}\in L^2$，并且 $W c_{4,\alpha}$ 绝对可积，后一结论对每个 $P_i$ 选择与其不同的 $P_j$，用 $\int P_iP_j=\operatorname{Tr}G^4$。固定截断的四次系数中，$W_r^2$ 的三个相同配对项正好抵消减除项，六个不同配对的积分各为 $\operatorname{Tr}C^4$。从而
\[
 Z^{\#}_{\alpha\beta}(t)=1+t^4\left[\frac14\operatorname{Tr}G^4+
 \frac1{24}\int_{(S^3)^4}\!\left(W(c_{4,\alpha}+c_{4,\beta})+c_{4,\alpha} c_{4,\beta}\right)\right]+O(t^6).
\tag{6}
\]
对数配分函数有相同四次系数。这里 $c_{4,\alpha,r}=P_r^{\otimes4}c_{4,\alpha}$ 强 $L^2$ 收敛；磨光四点流界仍给出 $|c_{4,\alpha,r}|\le2\min_j P_{j,r}$，因为端点均以正核分别积分。用 $C(x,y)\le C_1 G(x,y)$（球面 Riesz 核的 Poisson 磨光界），即可用交叉配对的可积乘积支配 $W_r c_{4,\alpha,r}$，在几乎处处收敛子列上应用支配收敛。各子列的极限相同。此处 $C_1$ 与 $r$ 无关。

最后，固定 $r$ 的两个自配对相等。展开指数后，两种配对的差精确写作
\[
 \frac12 e^{-t^2 V_r/2}\sum_{m\ge0}\frac{t^m}{m!}
 \|P_r^{\otimes m}(M_{m,\mu}-M_{m,\nu})\|_2^2 .
\]
这一步只在固定截断使用。若 $n$ 以下所有矩相同，$n$ 次系数即为式 (2) 所示截断平方范数除以 $2n!$。前述一致全纯收敛保证该系数有有限极限。球谐展开中 Poisson 乘子 $r^{\sum_j\ell_j}$ 单调增至一，Parseval 因而给出原矩差的平方可积性及范数收敛。取 $n=4$ 得 (1)，四阶以下候选矩由零场对称性和共同二点函数完全固定。若四点碰巧相同，(1) 的右边四次系数即为零。

## 全阶 Wick 矩的阶乘加权可和性

取充分小的固定实数 $s>0$。由上述 $f_s$ 展开，$1/f_s\le\exp[C s^2|q|+Cs^4 H]$。在 (4) 中令 $h=1$，(3) 因而给出未加权通道密度的一致 $L^2(\gamma)$ 界。选取
\[
 0<\lambda_0\le\min_{0\le g\le g_*}\frac{2s}{1+\sqrt{1+4s^2g^2}}.
\]
在参考输出端再作系数 $\sqrt{\lambda_0/u_i(s)}$ 的 Ornstein–Uhlenbeck 收缩，所得条件高斯输出为 $\sqrt{\lambda_0}X_r+(I-\lambda_0 C)^{1/2}\xi$，其密度仍满足相同的 $L^2$ 界。令 $r\uparrow1$，球谐坐标的任意有限维边缘都收敛至 $\sqrt{\lambda_0}X+(I-\lambda_0 G)^{1/2}\xi$ 的相应边缘。利用 $L^2(\gamma)$ 弱紧性并用这些边缘识别极限，该无限维输出亦有 $L^2$ 密度 $B_{\lambda_0,\alpha}$。对 $0<\lambda<\lambda_0$ 再作常系数收缩得到 $B_{\lambda,\alpha}$。

对柱函数参数 $w$，以 $\mathbb E_\alpha\exp(\langle w,X\rangle-\langle w,Gw\rangle/2)$ 的 $n$ 阶导数定义 Wick 矩张量 $T_{n,\alpha}=\mathbb E_\alpha[:X^{\otimes n}:_G]$。条件高斯积分把 $B_{\lambda,\alpha}$ 的 Hermite 生成函数化为上述生成函数在 $\sqrt\lambda\,w$ 的值。先在有限个坐标作 Parseval，再逐个加入球谐坐标，得到
\[
 \sum_{n\ge0}\frac{\lambda_0^n}{n!}\|T_{n,\alpha}\|_2^2
 =\|B_{\lambda_0,\alpha}\|_{L^2(\gamma)}^2<\infty,\qquad
 \frac12\|B_{\lambda,\mu}-B_{\lambda,\nu}\|_2^2
 =\frac12\sum_{n\ge0}\frac{\lambda^n}{n!}\|T_{n,\mu}-T_{n,\nu}\|_2^2.
\tag{7}
\]
各张量范数取在 $(S^3)^n$。当 $0<\lambda<\lambda_0$，右式截断至 $n=N$ 的误差至多 $(\lambda/\lambda_0)^{N+1}\|B_{\lambda_0,\mu}-B_{\lambda_0,\nu}\|_2^2/2$。这里每一阶都是非负贡献。全部贡献同时为零等价于两个输入场律相同，因为每个有限维边缘的特征函数都可从其输出特征函数除去严格正的高斯因子并作伸缩恢复。

式 (7) 还给出原场加独立高斯白噪声后的可观测差异。设 $\xi$ 为单位白噪声，令 $\alpha_\tau$ 为 $X+\sqrt\tau\,\xi$ 的律。对两种输入使用同一可逆球谐乘子 $(\tau I+G)^{-1/2}$，总变差距离保持。白化后的第 $i$ 个坐标对应保留参数 $\lambda_i=(\tau+g_i)^{-1}$。当 $\tau^{-1}\le\lambda_0$ 时，这是由 $B_{\lambda_0}$ 逐坐标收缩得到的输出。其密度之差的 $m$ 阶分量为
\[
 \frac1{m!} I_m\!\left(\big[(\tau I+G)^{-1/2}\big]^{\otimes m}(T_{m,\mu}-T_{m,\nu})\right),
\]
其中 $\mathbb E_\gamma I_m(K)^2=m!\|K\|_2^2$。若首个不同矩为 $n$ 阶，则该阶 Wick 矩差也等于 $\delta M_n=M_{n,\mu}-M_{n,\nu}$。零场偶性消去奇数阶。(7) 给出 $m\ge n+2$ 的正交余项 $L^2$ 范数为 $O(\tau^{-(n+2)/2})$；第 $n$ 阶乘子与 $\tau^{-n/2}I$ 相差 $O(\tau^{-(n+2)/2})$ 的算子范数。因此
\[
 d_{\rm TV}(\mu_\tau,\nu_\tau)=\frac{\mathbb E_\gamma|I_n(\delta M_n)|}{2n!}\,\tau^{-n/2}
 +O(\tau^{-(n+2)/2}),\qquad \tau\to\infty .
\tag{8}
\]
该系数严格为正，因为非零的 $\delta M_n$ 有非零的 Wiener 混沌范数。
