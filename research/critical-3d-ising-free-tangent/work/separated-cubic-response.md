# 两项分离响应排除单个平滑三次项的匹配

取零场三维最近邻临界 Ising 无限自由态。以下论证在全部场切向高斯、且一倍率易感率条件失败的反设中进行。后一条件由[洛伦兹条件定理](../../critical-3d-ising-lorentzian/work/stieltjes-four-leg-growth.md)在前一反设下推出。该定理仍待独立复核。目标是在同一原尺度上比较微观三次力和任意倍数的宏观 Wick 三次项，各自允许加质量与最近邻动能反项。

## 两个响应

取[三个动量](three-momentum.md)给出的尺度，进一步抽取联立场切向，记归一协方差谱为 $F(|p|^2)$，$P=1/F$。另取三个预先固定、两两闭包分离的小球，以及依次支撑其中的非零非负 $f,g,h\in C_c^\infty$。置
$$
 u_R=(\chi_R/R^3)^{1/2},\qquad b_R=(R^3\chi_R)^{-1/2},\qquad
 J_R=R^3u_R^4,\qquad X_R(l)=b_R\sum_x l(x/R)\sigma_x .
$$
写 $l_x=l(x/R)$。[原星三次力](fused-curvature.md)给出一个微观 Wick 三次式 $W_x$ 和条件涨落 $E_x=W_x+(B\sigma)_x$，$B$ 为最近邻动能与恒等算子的线性组合，且 $\langle E_x\sigma_y\rangle=\nu\delta_{xy}$，$\nu>0$。记
$$
 N_R(g)=u_R\sum_xg_xW_x,\quad E_R(g)=u_R\sum_xg_xE_x,\quad
 Z_R(f)=\Pi E_R(f),\quad H_R(f)=E_R(f)-Z_R(f),
$$
其中 $\Pi$ 是原态 $L^2$ 中投到**全格**单自旋闭线性张成的投影。

固定光滑非负紧支概率核，以 $p_{x,r}$ 表示格上中心在 $x$、宽度 $r$ 的离散概率核，$S_{x,r}=\sum_y p_{x,r}(y)\sigma_y$。选 $r=\epsilon R$，其中 $\epsilon>0$ 固定且足够小，使 $g$ 的平滑支撑与 $f,h$ 的支撑分离。定义
$$
 M_R(g)=\frac{u_R}{J_R}\sum_x g_x :S_{x,r}^3:,
 \qquad :S^3:=S^3-3\mathbb E[S^2]S .
$$
乘子 $J_R^{-1}$ 使 $M_R$ 按宏观 Wick 三次式归一。因下文允许它前面的系数任取，此规范不限制匹配。

令 $L$ 为正格点 Laplace 算子，$\mathcal V_R$ 为 $X_R(g)$ 和 $b_R\sum_x R^2(Lg)_x\sigma_x$ 张成的二维空间。取
$$
 Y_R=\big(I-\operatorname{Proj}_{\mathcal V_R}\big):X_R(h)^3: .
$$
两个测试 $H_R(f),Y_R$ 都精确消去 $\mathcal V_R$。沿所选共同子列有
$$
 \begin{pmatrix}
 \langle H_R(f),N_R(g)\rangle & \langle H_R(f),M_R(g)\rangle\\
 \langle Y_R,N_R(g)\rangle & \langle Y_R,M_R(g)\rangle
 \end{pmatrix}
 \longrightarrow
 \begin{pmatrix} c_1&0\\0&c_2\end{pmatrix},
 \qquad c_1,c_2>0 .                                             \tag{1}
$$
因此对任意实系数 $a_R$ 及任意 $V_R\in\mathcal V_R$，用 $a_R M_R(g)+V_R$ 替代 $N_R(g)$，两项响应中至少一项有不随尺度消失的误差。事实上，记两列向量为 $n_R,m_R$，则 $\|n_R-a_Rm_R\|_2\ge|\det[n_R,m_R]|/\|m_R\|_2$，而右端趋于 $c_1$。$a_R$ 可以发散。第一测试 $H_R$ 含放大的微观条件涨落；式 (1) 给的是混合响应，其方差未作单位归一，不能把它作为物理磁化的四点下界。

## 第一行及其归一化

$E_x$ 与任一不含 $x$ 的自旋函数正交。分离支撑及 $E$ 的有限协方差程给
$$
 \langle H_R(f),N_R(g)\rangle
 =\langle H_R(f),E_R(g)\rangle
 =-\langle Z_R(f),Z_R(g)\rangle .
$$
由单自旋线性回归的精确谱表示 (4)，并用 $u_R^2R^3=\chi_R$，后一个内积趋于 $\nu^2\langle f,P(-\Delta)g\rangle$。为核对尾部，归一谱 $\widehat G(p/R)/\chi_R$ 的倒数由 $C\prod_i(1+p_i^2)$ 上盖，适用于整个放缩 Brillouin 区。平滑测试的周期 Fourier 和一致快速衰减。离坐标平面，归一谱局部一致趋于 $F$，故可用支配收敛。对于不交的球，$P$ 的局域项无贡献，非局域项的负核为 $J_P(z)=\int t e^{-\sqrt t|z|}\kappa(dt)/(4\pi|z|)$。于是
$$
 c_1=\nu^2\iint f(x)J_P(x-y)g(y)\,dx\,dy>0 .
$$
逆谱在 $[1/16,16]$ 的定量份额给出显式正下界。这里的 $J_P$ 与归一因子 $J_R$ 各自定义如上。[全格投影与倒谱上盖](../../critical-3d-ising-lorentzian/work/microscopic-shell-prediction.md) · [逆谱份额 (4)](three-momentum.md)

$Z_R(f)$ 可以在 $L^2$ 中以固定形状的线性磁化逼近。对任一 Schwartz 实测试 $l$，由上一步、$u_Rb_R=R^{-3}$ 和精确的单点配对，
$$
 \lim_R\|Z_R(f)-X_R(l)\|_2^2
  =\int |\nu P(|p|^2)\widehat f(p)-\widehat l(p)|^2
                   F(|p|^2)\,\frac{d^3p}{(2\pi)^3}.
$$
先截断极小、极大动量再光滑逼近，可使右端任意小。对固定 $\epsilon$，$M_R(g)$ 的二阶矩一致有界。确实，$S_{x,\epsilon R}/u_R$ 是方差有界的平滑场探针，Ising 的六阶 Wick 上盖支付每项；归一后对 $x$ 只剩 $R^{-3}$ 黎曼和。其与每个 $X_R(l)$ 的混合矩收敛到一阶与三阶 Wick 多项式的高斯配对，因而为零。这里各阶矩收敛来自原场紧性。平滑核的平移在紧参数集上一致连续，离散归一的 Riemann 误差在同一方差上盖下趋零，因此可先在固定有限网格上取极限再积分。由于 $E_R(f)$ 对 $M_R(g)$ 精确正交，得到第一行右项为零。[场矩接口](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

## 第二行与自由系数

$\mathcal V_R$ 的两测试趋于 $g,-\Delta g$，它们在极限协方差下线性无关。因为 $F>0$，若两者线性相关，则 $(c+d|p|^2)\widehat g(p)$ 几乎处处为零，这与非零 $g$ 矛盾。$ :X_R(h)^3:$ 与这两个测试的配对在高斯反设下都趋零，故投影的两个系数均趋零。由支撑分离，$\langle :X_R(h)^3:,E_R(g)\rangle=0$；两个被投影掉的磁化量与 $E_R(g)$ 的配对由单点公式统一有界。于是
$$
 \langle Y_R,N_R(g)\rangle
 =\langle Y_R,E_R(g)\rangle \longrightarrow0 ,
$$
其中 $N_R(g)-E_R(g)\in\mathcal V_R$，它的两个系数可随尺度改变。

投影对 $\langle Y_R,M_R(g)\rangle$ 的影响趋零。设 $\rho_{z,\epsilon}$ 为中心在 $z$ 的连续平滑核，$C$ 为切向协方差。高斯 Wick 公式和同一黎曼和论证给
$$
 c_2=6\int g(z)\,C(h,\rho_{z,\epsilon})^3\,d^3z>0 .
$$
(3) 的正逆谱曲率排除了纯接触协方差，非零 Stieltjes 传播部分在所有正距离严格为正。即使另有体接触项，这两个分离测试的协方差仍为正。以上计算也允许将 $:S^3:$ 换成按同一核平滑原星三根所得的 Wick 三次式。格距尺度的中心位移在固定 $\epsilon$ 下消失，所得极限只多一个系数 $15t^2-5t^3>0$。

## 能推广到的宽度

取任何可数 $\epsilon_j\downarrow0$，均保持支撑分离。$c_1$ 与宽度无关，$c_2(\epsilon_j)$ 趋于 $6\int g(z)C(h,z)^3 dz>0$，因为分离协方差在两球的差集上连续。逐一对固定宽度取充分迟的尺度并抽取对角列，使 $r_j=\lfloor\epsilon_jR_j\rfloor\to\infty$，(1) 在这列收缩的相对宽度上仍成立。此选择没有给出对所有介观宽度的统一误差。

[早期 SPDE 估计](../../critical-3d-ising-spde/work/cubic-equation.md)已用远端三磁测试区分原三次力与预定系数的平滑三次力。这里额外利用逆谱的有限质量份额，得到两项响应的非退化行列式，容许平滑三次的系数以及两项线性反项同时自由变化。要由此推出非高斯子列，仍需一条独立的原格估计，强迫近高斯尾部的两项响应可以匹配，或直接上盖第一行左项中的有限带非局域部分。单点条件公式自身容许 (1)。
