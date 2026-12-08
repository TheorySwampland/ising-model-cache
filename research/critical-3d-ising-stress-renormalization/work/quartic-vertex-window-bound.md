# 任意方差受控的有号磁腿均留下介观四次顶角

对[交叉三次条件槽的力](quartic-translation-force.md)保留两只局部槽，允许把 $k_{b,i}$ 换成格球 $|v|\le b$ 内任意实系数：
$$
 \sum k(v)=0,\qquad \sum v_jk(v)=-\delta_{ij},\qquad
 D_b={b^5\over\chi_b}\operatorname{Var}\!\left(\sum_v k(v)\sigma_v\right).
$$
在 $D_b\le D<\infty$ 下，存在仅由 $D$ 及原模型决定的有限组 $\theta_1,\ldots,\theta_m\in\mathbb R^3$，使对所有充分大的 $b$，
$$
 \max_j b\,|V_{b,i}(\theta_j/b,\theta_j/b,\theta_j/b,-3\theta_j/b)|
                                      \ge c(1+D)^{-1/2}.                \tag{1}
$$
$V$ 是[齐次四次多项式的对称 Fourier 顶角](quartic-force-fluctuation.md)，$c>0$ 为模型常数，所需 $|\theta_j|\le C(1+D)$。格核可依原二点选择、可在相邻格点大幅振荡，结论不要求格点总变差或奇性。对于星内有重叠的系数，这里只考察先约去 $\sigma^2=1$ 后的实际顶角。原稿的全磁阶 Ward 定标另有其已陈明的环形核条件。

## 频率三倍关系及其能量代价

写 $F_b(\xi)=b\sum_v k(v)e^{i\xi\cdot v/b}$，$F_b(0)=0$、$\nabla F_b(0)=-i e_i$。用[原格有号平移窗的谱下界 (2)–(3)](optimal-magnetic-translation-window.md)，在基本胞 $|\xi_j|\le\pi b$，
$$
 D_b=\int |F_b(\xi)|^2w_b(\xi){d^3\xi\over(2\pi)^3},\qquad
     w_b(\xi)\ge c_0\prod_{j=1}^3(1+\xi_j^2)^{-1}.
$$
此稿从三方向正原转移和真实协方差切线得到 $c_0$ 在充分大的 $b$ 上共同为正。它还给支在闭单位球的 $f_b=b\sum k(v)\delta_{v/b}$ 以 $H^{-3}$ 范数界 $C\sqrt{D_b}$。因而 $F_b$ 的二阶导数在单位频球内至多 $C\sqrt D$，在任一 $|\xi|\le L$ 上 $|F_b|+|\nabla F_b|\le C(1+L)^3\sqrt D$。这些界只需让带固定支撑截断的 $e^{i\xi\cdot x}$ 及其频率导数作 $H^3$ 测试。

令 $B=1+D$，$E_L=\sup_{|\xi|\le L}|3F_b(\xi)+F_b(-3\xi)|$。反复三倍比较：对 $1\le |\xi|\le L$ 和 $3^m\ge|\xi|$，
$$
 |F_b(\xi)+i\xi_i|
       \le C 3^m E_L+C B^{1/2}|\xi|^2 3^{-m}.
$$
事实上递推 $F_b(\xi)=-3F_b(-\xi/3)+O(E_L)$，在最小频率作一次 Taylor；每次误差的绝对值由几何级数求和。若 $0<E_L\le c_1 B^{-1/2}$，取 $3^m$ 为首个至少 $B^{1/4}|\xi|/\sqrt{E_L}$ 的三幂，则右侧至多 $C B^{1/4}|\xi|\sqrt{E_L}$。$E_L=0$ 时直接令 $m\to\infty$。取 $c_1$ 足够小，则在沿 $e_i$ 的实频管 $2\le\xi_i\le L/2$, $|\xi_{j\ne i}|\le1/2$ 上有 $|F_b(\xi)|\ge c|\xi_i|$。该管中 $w_b\ge c/(1+\xi_i^2)$；只要格胞容纳它便得 $D_b\ge c' L$。取 $L=C_1 B$ 且 $C_1$ 充分大，矛盾证明 $E_L>c_1 B^{-1/2}$。按前面的 $\nabla F_b$ 界，半径 $L$ 的球有一个仅依 $D$ 的有限网，能将此下界的一半固定在网点上。

## 回到真实四次局部顶角

对该有限频区，[固定核顶角的分配公式](quartic-force-fluctuation.md)给
$$
 b V_{b,i}(p,p,p,-3p)
 =6s_{3,*}[3F_b(\theta)+F_b(-3\theta)]+o_D(1),\qquad p=\theta/b .
$$
说明一致误差。把各组三只局部槽的相位改为一，花 $O_D(1/b)$，$A$ 的一次磁乘子趋于 $\alpha$，$A_*$ 的乘子为 $O_D(b^{-2})$，上述频区中的 $F_b$ 统一有界。若远端恰与近星某格点相等，原四次单项在约去平方后消失；这种偏移至多固定个数。其对 $bV$ 的影响至多 $C b\max_v|k(v)|=o_D(1)$：逐次冻结二色子格给 $\sum |k|^2\le C\operatorname{Var}(\sum k\sigma)$，再用 $\chi_b\le C b^2$ 即得 $C_D b^{-1/2}$。$s_{3,*}>0$ 是标量混合三次槽固定的最高次系数之和，遂得 (1)。

所以若一个校准的核族在每一固定 $\theta$ 把上述 $bV$ 都送到零，则其方差同最优阶 $\chi_b/b^5$ 之比必须趋于无穷。这个判断只约束四次原格算符的系数级散度及普通磁腿方差，并未排除利用同一 Gibbs 律在重整化混合分布意义下取得应力。
