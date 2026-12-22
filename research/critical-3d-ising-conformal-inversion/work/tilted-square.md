# 中心化平方的联合场律

沿用[双融合](double-fusion.md)的同一磁场、共同归一化、Riesz 协方差 $g(x)=A|x|^{-2\Delta}$ 和非负紧支单位质量磨光核 $\rho$。记 $M_x=\Phi(\rho_{\epsilon,x})$、$C_\epsilon(x,y)=\mathbb E M_xM_y$，$E_\epsilon(f)=\int f(x)[M_x^2-\mathbb E M_x^2]dx$。这里先对固定磨光宽度取已选原格极限，再缩小磨光宽度。下文中 $f$ 为实光滑紧支测试。关键估计保留磨光后的二点核。

## 两侧的指数矩

先在有限自由图上取非负自旋源 $M_i=\sum_x m_i(x)\sigma_x$，$m_i(x)\ge0$。给定 $d_i\in\mathbb R$、$Y=\sum_i d_i M_i^2$ 及 $C_0(i,j)=\langle M_iM_j\rangle$，置 $V_{ij}=\sqrt{|d_i d_j|}C_0(i,j)$。则
$$
\log\langle e^{t(Y-\langle Y\rangle)}\rangle
\le \frac12\sum_{k\ge2}\frac{(2|t|)^k}{k}\operatorname{Tr}V^k,
\quad 2|t|\|V\|<1.                                      \tag{1}
$$
取铁磁参考扰动 $s\sum_i|d_i|M_i^2$，$s\ge0$；平方中的对角项为常数。允许将原来没有相互作用的顶点对作为零耦合边。参考两点函数的加权矩阵记 $V_s$。GKS 与两个交叉配对上界给逐项微分不等式 $0\le V_s'\le2V_s^2$。因矩阵项非负，有限维合作微分方程比较给出
$$
 0\le V_s\le W_s:=V(I-2sV)^{-1}\quad\text{逐项}.
$$
例如用 $W_s$ 的方程与非负右端作首穿越比较，先将初值和比较方程的右端作严格正扰动再取极限。对带符号的实际扰动，其边耦合绝对值逐条受正参考控制。在同一正参考下，任意两对自旋的协方差绝对值由两个交叉二点乘积上盖。见[任意有限图的带符号能量乘积比较](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md)及[端点矩阵证明](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-defect/work/spatial-score-concentration.md)。直接对每个 $M_i$ 的非负系数求和，得沿任一方向的扰动方差至多 $2\operatorname{Tr}W_s^2$。积分两次即得 (1)。这个比较在读数 $i$ 上实施，两个端点的磨光均保留。如果某两个系数组对应不相交的读数组 $I,J$，组间协方差的绝对值同理至多
$$
  2\|1_I W_s1_J\|_{\rm HS}^2.                            \tag{2}
$$
这里实际各扰动系数绝对值至多 $s|d_i|$；被测量的两个组分别以 $|d_i|$ 加权，可以带符号。

对固定 $\epsilon$，以源 $\rho_{\epsilon,x_i}$ 和积分的正求积权应用上述估计，含符号的测试值并入 $d_i$。有限盒、固定格距、所选连续子列、求积加密的次序均可逐次进行。在固定有限记录下，弱收敛给有界连续函数的收敛，(1) 在稍大参数上的界给所用指数的可积一致性；也可先在开参数区间内部工作。固定 $\epsilon$ 的连续候选样本磨光后连续，求积逐样本收敛；二点核连续使求积矩阵的 Hilbert–Schmidt 范数收敛，算符范数可由将求积核作分片常数近似得到。因而 $V$ 的相应极限为核
$$
 V(x,y)=\sqrt{b(x)}C_\epsilon(x,y)\sqrt{b(y)},\qquad b=|f|
$$
的积分算符，多个组取相应的正权之和。$C_\epsilon$ 在固定紧集的行积分一致有界，故 $\|V\|\le C_f$。对 $4\Delta<3$，有 $C_\epsilon\to g$ 于局部 $L^2$，于是 $\operatorname{Tr}V^2$ 也一致有界。式 (1) 给 $E_\epsilon(f)$ 在零附近一致的双侧指数矩。由双融合的强 $L^2$ 收敛及此一致可积性，$E_\epsilon(f)\to E(f)$ 在同一场空间中对每个有限 $p\ge1$ 强 $L^p$ 收敛。对有限个平方源及任意磁场源使用 Hölder 不等式，得到所有混合矩收敛；每个有限记录的联合矩母函数在原点邻域存在，故决定其律。此结论也包括双融合常数 $\lambda=1$ 时每个含至少一次该平方插入的混合矩归零。

## 白噪声分支

在 $4\Delta>3$ 时置 $c_\epsilon=\epsilon^{(4\Delta-3)/2}$，在 $4\Delta=3$ 时置 $c_\epsilon=[\log(1/\epsilon)]^{-1/2}$。写 $Z_\epsilon(f)=c_\epsilon E_\epsilon(f)$，以下 $V$ 的核为 $c_\epsilon\sqrt{|f(x)f(y)|}C_\epsilon(x,y)$。有 $r_\epsilon=\|V\|=O_f(c_\epsilon)\to0$。又有
$$
 \lim_{\epsilon\downarrow0}\operatorname{Tr}V^2=B_\rho\int f^2,\qquad
 B_\rho=
 \begin{cases}
 \int_{\mathbb R^3} C_1(0,y)^2dy,&4\Delta>3,\\
 4\pi A^2,&4\Delta=3 .
 \end{cases}                                                \tag{3}
$$
第一式用 $C_\epsilon(0,y)=\epsilon^{-2\Delta}C_1(0,y/\epsilon)$ 及 $C_1(0,y)\sim A |y|^{-2\Delta}$。严格大于阈值时核平方可积并形成近似恒等，等号时固定紧集上的对数积分由相同尾项决定。式 (1)、(3) 给任意子列极限 $Z(f)$ 的次高斯上界 $\log\mathbb E e^{t Z(f)}\le B_\rho t^2\int f^2$，且每个固定实 $t$ 的指数矩沿律收敛子列收敛。其实际协方差由双融合稿确定为 $v\int fh$，其中 $v=\int\operatorname{Cov}(M_{1,0}^2,M_{1,u}^2)du>0$（$4\Delta>3$）；临界等号时 $v=4\pi b_0$，$b_0=2(1-\lambda)A^2$。以下独立性论证识别更高阶。

取紧支且支撑相隔正距的 $f,h$，在正权 $c_\epsilon(|f|+|h|)$ 下记 $I,J$ 为各自支撑。原核组间 $\|1_I V1_J\|_{\rm HS}=O(c_\epsilon)$。在有界实倾斜矩形 $t Z_\epsilon(f)+s Z_\epsilon(h)$ 上取 $T\ge\max(|t|,|s|)$，注意
$$
 \|W_T-V\|_{\rm HS}\le
 \frac{2T r_\epsilon}{1-2T r_\epsilon}\|V\|_{\rm HS}=o(1).
$$
式 (2) 使两组读数在所有这些倾斜下的协方差趋零。这里可在有限盒和求积层面直接积分协方差的上界，再作上述固定 $\epsilon$ 的极限；无需构造连续场的倾斜电流。对矩形积分混合二阶导数即得
$$
 \log\mathbb E e^{tZ_\epsilon(f)+sZ_\epsilon(h)}
 -\log\mathbb E e^{tZ_\epsilon(f)}
 -\log\mathbb E e^{sZ_\epsilon(h)}\longrightarrow0 .        \tag{4}
$$
有限个两两相隔正距的源只需逐组使用 (4)。

为确定极限，固定一个光滑源 $f$。可在任意极限子列上再对下述可数分块测试对角取列。把 $f$ 以小立方体分割，在每个方块内部取光滑截断，使块间有正距，删去的薄层的 $L^2$ 质量趋零。每个固定分割在极限中由 (4) 给出独立中心化变量，实际方差为 $v\|f_i\|_2^2$，由 (1)、(3) 四阶矩至多 $C B_\rho^2\|f_i\|_2^4$。以方块直径趋零，四阶矩之和趋零；方差之和趋于 $v\|f\|_2^2$。由独立三角阵列的 Lindeberg 判据，分块和趋于相应高斯变量。薄层余项的极限方差为 $v\|f-\sum f_i\|_2^2\to0$。故 $Z_\epsilon(f)$ 的任意极限律均为 $N(0,v\|f\|_2^2)$。$v=0$ 时由方差即得零。对测试作线性组合，这证明全部有限记录收敛到强度 $v$ 的中心高斯白噪声，且所有混合矩随之收敛。

## 与原磁场独立

固定非负光滑紧支源 $f,h$，记 $L=\Phi(h)$。在有限盒求积中考察 $tZ_\epsilon(f)+aL$ 的联合倾斜，先取 $t,a\ge0$。二次倾斜只添加铁磁边，线性倾斜是非负外场。以 $\langle\cdot\rangle_{t,a}$ 表示该期望，令 $q_t(x)=\langle M_xL\rangle_{t,0}$。零外场时磁化为零。GHS 给出 $\operatorname{Cov}_{t,a}(M_x,L)\le q_t(x)$ 及 $\langle M_x\rangle_{t,a}\le a q_t(x)$。GKS 第二不等式和三阶截断矩的 GHS 符号遂给
$$
 0\le\operatorname{Cov}_{t,a}(M_x^2,L)
 \le 2\langle M_x\rangle_{t,a}\operatorname{Cov}_{t,a}(M_x,L)
 \le 2a q_t(x)^2 .                                             \tag{5}
$$
这些不等式先对点自旋应用，再对各非负源系数求和。[Lebowitz 的有限图 GHS 证明](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf)

$q_t$ 可在不施加磁外场时控制。令 $B_t$ 为以 $c_\epsilon f$ 加权的参考两点矩阵，即上文的 $V_t$；设 $u_t=\sqrt{c_\epsilon f}\,q_t$，求积权吸收到该平方根。两个交叉配对的上界给 $0\le u_t'\le 2B_t u_t$，而 $B_t\le W_t$ 逐项成立。解比较方程得
$$
 u_t\le(I-2tV)^{-1}u_0\quad\text{逐项},\qquad
 c_\epsilon\int f q_t^2\le
 \frac{c_\epsilon\int f q_0^2}{(1-2t\|V\|)^2}.
$$
固定 $\epsilon$ 先通过原格及求积极限。$q_0(x)$ 是 Riesz 核对 $h$ 及单位质量磨光核的卷积，在 $f$ 的支撑上一致有界。式 (5) 对 $t,a$ 的固定正矩形积分给
$$
 0\le\log\frac{\mathbb E e^{tZ_\epsilon(f)+a L}}
                    {\mathbb E e^{tZ_\epsilon(f)}\,\mathbb E e^{aL}}
 \le \frac{t a^2 c_\epsilon\int f q_0^2}{(1-2t\|V\|)^2}
 =O_{t,a,f,h}(c_\epsilon).                                    \tag{6}
$$
固定有限记录的极限可在积分后的不等式中取。式 (1) 在稍大参数的界和磁读数的次高斯界经 Hölder 控制所需的联合指数矩。

有限族非负平方源与非负磁源的任意正线性组合仍适用 (6)。每个实光滑紧支源可写成两项此类非负源之差。联合子列极限有原点邻域的指数矩，其 Laplace 变换在正参数开集上分解，唯一性遂给全部有限记录的联合极限 $(\Phi,\sqrt v\,W)$，其中标准白噪声 $W$ 与原磁场独立。取稍大参数的一致界也给混合矩收敛。$4\Delta=3,\lambda=1$ 时此规范下第二分量为零；更细规范需要 $k(u)$ 的进一步衰减信息。

此结论还给出 $\mathcal S'(\mathbb R^3)$ 上的一对随机分布的联合弱收敛。原磁场磨光后是至多多项式增长的光滑样本，故固定宽度的平方定义温和分布。对 $4\Delta>3$，协方差核为非负近似恒等核，总质量 $v$，因而 $\mathbb E|Z_\epsilon(f)|^2\le v\|f\|_2^2$。对等号情形，将核按 $|x-y|\le1$ 和其补集分开，前者积分一致有界，后者逐点一致有界，故二阶矩至多 $C(\|f\|_2^2+\|f\|_1^2)$。用紧支截断将特征泛函收敛推广到 Schwartz 测试，再对两个边缘使用温和分布的 Lévy 连续性定理得紧性；已确定的联合特征泛函识别每个联合极限。[Biermé、Durieu 与 Wang 的连续性定理](https://arxiv.org/abs/1706.09326)

标准白噪声按尺度维数 $3/2$ 具有全律共形协变，因为其特征泛函只含测试的 $L^2$ 范数，保角换元的半密度权保持该范数。该独立分量在阈值以上由同一磁场的中心化平方产生；磁场自身的反演比较仍需分离点的输入。
