# 一个固定稀疏格点集重建原磁化场

记 $G$ 为原晶格临界零场二点，$X_r(f)=b_r\sum_x f(x/r)\sigma_x$，$\alpha_r=r^3b_r^2\asymp\chi_r^{-1}$。采用[反射电流给出的三维下界](axial-current-window.md) $\chi_r/r^{4/3}\to\infty$。存在同一个显式确定格点集 $A\subset\mathbb Z^3$ 和固定非负权 $w_x$，满足
$$
 |A\cap B_r|\le C(1+r)^{5/3},\qquad
 Y_r(f)=b_r\sum_{x\in A}w_x f(x/r)\sigma_x,\qquad
 E|Y_r(f)-X_r(f)|^2\le C_f r^{4/3}/\chi_r\longrightarrow0 .     \tag{1}
$$
这里读的是正在被重建的同一个原场构型，每个测试所需的自旋仍在其原支撑内。格点及权重均与场律、方差和起始尺度无关。

## 规则子格的红外误差

设 $q$ 支撑在半径 $CS$ 的球内，光滑延拓满足 $|\partial^\beta q|\le C_\beta S^{-|\beta|}$，$1\le m\le S$ 为整数。令
$$
 Z(q,m)=\sum_x q(x)(m^3\mathbf1_{m\mathbb Z^3}(x)-1)\sigma_x .
$$
则 $E|Z(q,m)|^2\le C S^3m^3$。确实，$\widehat q(k)$ 在动量环面上由分部求和满足 $|\widehat q(k)|\le C_M S^3(1+S|k|)^{-M}$，距离取到倒格原点的最短距离。差分权的傅里叶变换为 $\sum_{\omega\ne0}\widehat q(k-\omega)$，其中 $\omega$ 遍历网距 $2\pi/m$ 的倒格。因 $S\ge m$，这些格点的 $(1+S|k-\omega|)^{-M}$ 之和一致有界。Cauchy–Schwarz 故将傅里叶变换的平方控制在 $C S^6\sum_{\omega\ne0}(1+S|k-\omega|)^{-M}$ 内。原晶格红外界把每项所得积分控制为
$$
 C\int\frac{(1+S|k-\omega|)^{-M}}{|k|^2}\,dk
       \le C S^{-3}|\omega|^{-2}.
$$
在 $|k|\ge|\omega|/2$ 用核的积分，在其余部分用 $|k-\omega|\ge|\omega|/2$ 和 $S|\omega|\gtrsim1$ 即得。三维中 $\sum_{\omega\ne0}|\omega|^{-2}\le C m^3$，证明所需估计。

取固定非负光滑单位分解 $\sum_{j\ge0}\eta_j=1$，其中 $\eta_0$ 在原点附近，其余 $\eta_j$ 支撑在 $|x|\asymp S_j=2^j$ 的壳层，导数具有相应尺度界。置 $m_j=\max(1,\lfloor S_j^{4/9}\rfloor)$，
$$
 A=\bigcup_j (m_j\mathbb Z^3\cap\operatorname{supp}\eta_j),\qquad
 w_x=\sum_j m_j^3\mathbf1_{m_j\mathbb Z^3}(x)\eta_j(x).
$$
计数由 $\sum_{S_j\lesssim r}(1+S_j/m_j)^3=O((1+r)^{5/3})$ 给出。对 $q_j(x)=\eta_j(x)f(x/r)$ 应用子格估计，只有 $S_j\le C_f r$ 出现。用 $L^2$ 三角不等式对各壳层求和，未归一误差至多 $C_f\sum_{S_j\le C_f r} S_j^{3/2}m_j^{3/2}\le C_f r^{13/6}$。乘回 $b_r$ 得 (1)。

对非负光滑包络 $g\ge|f|$，$X_r(g)$ 与 $Y_r(g)$ 的二阶矩一致有界，正权 Lee–Yang 矩界控制它们的任意固定阶矩。对符号可变的差，用偶次矩展开与格里菲斯正性，将各权的绝对值控制在 $(1+w_x)g(x/r)$；这个正包络场的方差亦一致有界。因此 (1) 在每个固定 $L^q,1\le q<\infty$ 中都给出差趋零。可同时在不同半径、不同探针取有限乘积，包括半径比趋零或无穷的情形，只需各半径都趋于无穷。以 $Y_r(\psi)$ 的真实方差自行校准，也给出相同场律和混合矩的子列极限。

## 同一份样本上对全部实半径的控制

令 $D_r(f)=Y_r(f)-X_r(f)$。在 $r\in[R,2R]$ 上按 $u=\log(r/R)$ 求导，只增加 $D_r(-x\cdot\nabla f)$ 和 $(\partial_u\log b_r)D_r(f)$。参考方差和导数窗的二阶矩给出 $|\partial_u\log b_r|\le C_\psi$。因此区间基本定理把 (1) 提升为该段上确界依 $L^2$ 趋零。若预先将 $m_j$ 改为 $\max(1,\lfloor(S_j^{4/3}/(1+j)^{1+\epsilon})^{1/3}\rfloor)$，同一几何求和将第 $j$ 个二进段上确界的均方减为 $O((1+j)^{-1-\epsilon})$。Borel–Cantelli 给出 $D_r(f)\to0$ 对几乎每个原样本沿所有实 $r$ 成立。此固定确定集合在 $B_r$ 中使用 $O(r^{5/3}(\log(2+r))^{1+\epsilon})$ 个自旋。

用一个永久固定的随机稀疏布局只需再乘一个迭代对数。各格点独立按
$$
 p_x=\min\big(1,(1+|x|)^{-4/3}\log\log(e^e+|x|)\big)
$$
保留，取 $w_x=\mathbf1_{\{x\ {\rm 保留}\}}/p_x$。给定整个原构型，$D_r(f)$ 是独立中心化变量的加权和。在 $r\in[R,2R]$，令 $\ell_R=\log\log(e^e+R)$。该和及其对数半径导数的条件方差至多
$$
 v_R=C_f R^{4/3}/(\chi_R\ell_R)=o(1/\ell_R),
 \qquad \text{每项大小至多 }a_R=C_f b_R R^{4/3}/\ell_R .
$$
这里用 $\sup_{|x|\le C_fR}p_x^{-1}\le C_f R^{4/3}/\ell_R$ 和固定倍数的尺度比较。由 $\chi_R\gtrsim R^{4/3}$，$a_R\lesssim R^{-5/6}/\ell_R$。对固定 $u$ 的条件 Bernstein 指数矩界为 $E_A e^{t|D|}\le2e^{C t^2v_R}$，$0\le t\le c/a_R$，对导数也成立。将上确界以左端点及导数绝对值的区间积分控制，先 Cauchy–Schwarz 再 Jensen，在调整常数后得到同样的指数矩界。因此对每个 $\delta>0$，
$$
 P_A\!\left(\sup_{R\le r\le2R}|D_r(f)|>\delta\,\middle|\,\sigma\right)
 \le 2\exp[-c\min(\delta^2/v_R,\,\delta/a_R)] .
$$
对 $R=2^j$ 右边可和，因为该指数除以 $\log j$ 趋于无穷。Fubini 表明几乎每个永久固定布局都使该重建对几乎每份原自旋样本、全部充分晚的实半径误差趋零。$B_r$ 中的读取数几乎必然最终为 $O(r^{5/3}\log\log(e^e+r))$，由独立格点计数的均值和二项型尾界在二进尺度求和即可。以上所有几乎必然结论同时适用于任意预先指定的可数测试族。此构造保留原场的起点漂移，尚未判定其是否消失。

[同一构型上用空间平移估计原场矩](majority-sample.md) · [两组稀疏格点的多数票](sparse-majority.md)

## 同一稀疏阵列上的不交原始多数票

若最终只保留普通多数票，还可把全部试验放在一张固定且同样稀疏的阵列上。令 $m_j=2^{\lfloor 4j/9\rfloor}$，取
$$
 A'=\bigcup_{j\ge0}\big(m_j\mathbb Z^3\cap B_{2^j}\big).
$$
在 $2^{j-1}\le r\le2^j$，早期各网贡献的点数由 $\sum_{i<j}(1+2^i/m_i)^3$ 控制，后期各网在 $B_r$ 内全部落入 $m_j\mathbb Z^3$，故 $|A'\cap B_r|\le C(1+r)^{5/3}$。给定有限组非负紧支光滑测试，取 $j$ 使 $2^j$ 刚好容纳测试在原格上的支撑及邻近一个网格间距，记 $m=m_j\asymp_f r^{4/9}$。在该单一子格上，设 $\tau_y=\sigma_{my}$。其动量协方差为原晶格谱的折叠，
$$
 g_m(k)=m^{-3}\sum_{\omega\in(2\pi/m)\mathbb Z^3/(2\pi\mathbb Z^3)}
      g(\omega+k/m)\ \le\ C\big(1+m^{-1}|k|^{-2}\big).
$$
零项由原红外界产生右侧第二项，余项由三维倒格上的倒平方和控制。

若有 $d$ 个测试，各自乘一个不改变符号的正常数，使上确界小于 $1/d$。在每条子格行上每 $d$ 点成组，对每个测试累加本组测试值之和，整数部分上升时选择这一组内该测试专用的剩余类。所得 $d$ 个点集 $A_1(r),\ldots,A_d(r)\subset A'$ 全部不交。对各测试 $f$，
$$
 E\left|b_r m^3\sum_{x\in A_i(r)}\sigma_x-X_r(f)\right|^2
 \le C_f\left(\alpha_r m^3+(m/r)^2\right)=o(1).                 \tag{2}
$$
事实上，子格行的任意前缀取整误差为 $O_d(1)$，每行总误差平摊在一个边长 $\asymp r/m$ 的包围格盒内，剩余部分为一阶差分且其原函数有界。由 $g_m(k)|e^{ik_1}-1|^2\le C$ 和 Parseval，差分项的归一方差至多 $C b_r^2 m^6(r/m)^3$。平摊余项逐点为 $O(m/r)$，其方差由正关联控制在常数倍 $(m/r)^2$ 乘上包围格盒的子格光滑磁窗的方差。该方差一致有界，因为子格光滑窗与原格窗之间的均方误差由第一节的子格估计控制在 $C_f\alpha_r m^3$。三步相加即得 (2)。

因此，[正磁窗异票率的全场判据](positive-majority-pair.md) 所需的每对试验，都可在一张确定的零密度阵列 $A'$ 中实施。采用逼近的两张不加权原自旋多数票即可，无需向试验输入 $b_r$。若原归一化场有不同切线，则任一指定开球内，阵列上存在两组不交的实际格点，其异票概率在那两条实现列上有不同极限。平票误差由单窗切线无原子性和 (2) 消失。

## 原格上的最优线性读取误差

令 $K_r=r^3/\chi_r$，固定入口窗口 $\psi$，$X=X_r(\psi)$。若只允许读取 $N$ 个确定格点，但位置和实线性权重均可优化，则对某个固定 $c_0>0$ 有
$$
 \inf_{|D|\le N,\ t\in\mathbb R^D}
 E\left|X-\sum_{x\in D}t_x\sigma_x\right|^2
 \asymp_\psi \frac1{1+N/K_r},\qquad 1\le N\le c_0 r^3 .          \tag{3}
$$
因此，要以线性观测在原构型上重建方差一的磁窗至均方误差趋零，格点预算须满足 $N/K_r\to\infty$，该条件也足够。上界来自第一节的整窗子格估计：取使支撑内 $m\mathbb Z^3$ 的点数至多 $N$ 的 $m\asymp_\psi r/N^{1/3}$，误差至多 $C_\psi\alpha_r m^3\lesssim K_r/N$。当 $N$ 小到不足以作此选取时使用零估计量，误差为一。和这同一平凡上界取小即得 (3) 的上界。

对下界，任意格边相邻的点具有相反奇偶性，给定所有奇点后偶点条件独立，每个自旋的条件方差至少 $\operatorname{sech}^2(6\beta_c)$。交换奇偶再相加，给出所有有限实系数的谱下界 $\operatorname{Var}\sum v_x\sigma_x\ge c\sum v_x^2$。另有
$$
 0\le E(X\sigma_x)\le C_\psi b_r\chi_r,\qquad x\in\mathbb Z^3.
$$
在窗旁可将正二点函数于一个半径 $C_\psi r$ 的球内求和，再用固定倍数的磁化率比较。在远处，径向核加 $O(|y|^{-3})$ 的原格估计给出 $G(y)\le C\chi_r/r^3$ 对 $|y|\ge c r$ 成立：连续核径向非增，半径 $c r$ 处的核值由内壳层求和控制。于是同一界也适用于所有远处的单点。给定 $Z=\sum_D t_x\sigma_x$，$\delta=E|X-Z|^2$，有
$$
 1-\sqrt\delta\le E(XZ)
 \le C b_r\chi_r\sum_D |t_x|
 \le C b_r\chi_r\left(\sqrt{N\delta}+N b_r\|\psi\|_\infty\right).
$$
最后一步用了谱下界对残差系数的控制。因 $b_r^2\chi_r\asymp r^{-3}$，取 $c_0$ 充分小即可吸收 $CN/r^3$，并得到所需下界。

即使允许非线性算法逐步根据已读符号选择下一个格点，在 $N=o(K_r)$ 时也无法解释目标方差的固定比例。更精确地，记 $\mathcal F_N$ 为 $N$ 次查询的全部记录（可含独立随机种子），则
$$
 \operatorname{Var}E[X\mid\mathcal F_N]\le C_\psi\,N/K_r .
$$
给定历史，尚未读取的新查询自旋具有一致正的条件方差。因其只有两个取值，读它所增加的条件均值鞅的二阶增量，给定历史的期望恰是 $\operatorname{Cov}(X,\sigma_x\mid\mathcal F)^2/\operatorname{Var}(\sigma_x\mid\mathcal F)$。固定历史等价于在已查询格点上钉住所读符号（给定种子后自适应选择不改变这一点）。由 Ding–Song–Sun 的任意有符号外场比较，条件截断二点函数逐点受原零场二点函数支配：可先取有限盒，并把钉住的自旋作为趋于无穷的外场。由于 $\psi\ge0$，分子中的协方差至多为 $C_\psi b_r\chi_r$。重复查询的增量为零。各步正交求和即得。[Ding–Song–Sun 的外场比较](https://arxiv.org/abs/2107.09243)

式 (3) 的线性下界与最后的自适应下界针对不同预算区间；当 $N/K_r$ 趋于一个较大有限正数时，自适应非线性最优误差的正下界仍待证明。

## 采用较强原格壳估计时的点数

上面的确定格阵只用反射电流给出的 $R^{4/3}=o(\chi_R)$。若使用相邻源流单元更强的原格估计，则存在 $\sigma>0$ 使
$\chi_R/[R^{3/2}(\log\log R)^\sigma]\to\infty$。在 (1) 的确定格阵取
$m_j^3\asymp S_j^{3/2}(\log\log(e^e+S_j))^\sigma$，在普通多数票阵列 $A'$ 中用相邻的二次幂取整，使网格间距非减且整除下一格间距。两处证明均原样适用：归一误差平方至多 $C_f m_j^3/\chi_{S_j}$ 的同阶整窗上界，计数按二进环几何求和。故在 $B_r$ 内至多 $C r^{3/2}/(\log\log r)^\sigma$ 个永久固定格点已足以在均方中重建原场，并以不交的无权多数票区分切线。若只采用 $\chi_R/R^{3/2}\to\infty$，可取 $O(r^{3/2})$ 个格点。两种加强分别继承相邻工作的折叠壳及加权树图、清除估计的证明状态。[原格全尺度振幅定理 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/2467757261e98671404edc2fefc2df05cc296e83/research/critical-3d-ising-uniqueness-source-flow/work/all-scale-marginal-amplitude.md)
