# 对数半径上的磁场布朗极限

采用[共同方差规范](../input/foundation.md)、实际候选的全律相似协变及 $g(x,y)=A|x-y|^{-2\Delta}$，其中 $0<2\Delta<3$。记 $\lambda$ 为[双融合](double-fusion.md)中的交叉接通概率极限。以下控制一次带符号的磁场读数，也适用于任意有限族读数的线性组合。

## 任意源的四阶误差

记 $U=H_4-S_4\ge0$。对固定的两处非负标记，原格的 $-\kappa_4$ 在另外两个位置上给出正半定核。先将四个端点分别用正小窗代替，对两对位置依次用 Gram 不等式，再以双融合处理各对角读数，得到
$$
 U(1,2,3,4)\le 2\lambda
 \sqrt{g_{13}g_{14}g_{23}g_{24}}.                                      \tag{1}
$$
具体地，先以上界 $[U(1,1,3,4)U(2,2,3,4)]^{1/2}$ 控制左端，再将每一因子用两个双融合值的几何平均控制。重复点按连续候选磨光后取融合极限。输入的有限图矩阵定理及标记范围见[原格证明索引](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-3/work/native-scale-comparison.md)。

对实紧支测试 $f$，令 $q=Q(|f|,|f|)$，并在 $L^2(dx)$ 上取 Hilbert–Schmidt 核
$$
 D_f(x,y)=|f(x)f(y)|^{1/2}g(x,y)^{1/2}.
$$
于是 $\operatorname{Tr}D_f^2=q$，对 (1) 乘 $|f|^{\otimes4}$ 积分得到 $2\lambda\operatorname{Tr}D_f^4$ 的上界。固定任意复数 $z$，有
$$
 \left|\mathbb E e^{z\Phi(f)}
       -e^{z^2Q(f,f)/2}\right|
 \le \frac{\lambda |z|^4}{8}\operatorname{Tr}D_f^4\,e^{|z|^2q/2}.       \tag{2}
$$
事实上，对任意 $2n\ge4$，原格 Wick 配对和减去 $S_{2n}$ 介于零与 $\tfrac32\sum_{|J|=4}U(x_J)S_{2n-4}(x_{J^c})$ 之间。该有限图不等式与维数无关，随后才在连续子列上取极限。对带符号测试差取绝对值后，四个位置用上式的迹，剩余位置用 Wick 和。第 $2n$ 阶的上界是 $\tfrac32\binom{2n}{4}(2\lambda\operatorname{Tr}D_f^4)(2n-5)!!\,q^{n-2}$。乘 $|z|^{2n}/(2n)!$ 求和即得 (2)。这一论证用高阶**矩**与 Wick 和之间的比较。[Aizenman 与 Duminil-Copin，第 5.3 节式 (5.43)](https://www.unige.ch/~duminil/publi/20194dising.pdf)

对 $Kf(x)=|x|^{-2(3-\Delta)}f(x/|x|^2)$，$D_f$ 与 $D_{Kf}$ 经坐标换元的 $L^2$ 酉变换互相对应。两个方差 $Q(f,f),q$ 也分别不变。所以 (2) 的两倍直接控制完整复矩母函数的 Kelvin 差。$\operatorname{Tr}D_f^4\le q^2$；保留迹本身能计算同一总方差分布于许多尺度时的增益。

## 整段对数环带上的速度

令 $x=e^s\omega$，$d\omega$ 为单位二球的面积元。取实有界轮廓 $F_L(s,\omega)$，其 $s$ 支撑在长度不超过 $L$ 的区间内，$\|F_L\|_\infty\le M$，$L\ge1$。取
$$
 f_L(e^s\omega)=L^{-1/2}e^{-(3-\Delta)s}F_L(s,\omega).
$$
固定 $L$ 时可先取光滑源，再由 Riesz 配对上盖逼近有界轮廓。以 Jacobian 平方根作酉换元，$D_{f_L}$ 的核为
$$
 \frac{\sqrt A}{\sqrt L}
 \sqrt{|F_L(s,\omega)F_L(t,\nu)|}
 [2(\cosh(s-t)-\omega\cdot\nu)]^{-\Delta/2}.
$$
该圆柱核去掉源之后的行积分有限，其平方的行积分也有限。在局部三维对角，后者至多是距离的 $-2\Delta$ 次幂，在远对数距离上指数衰减。因此 Schur 估计给 $\|D_{f_L}\|\le C M/\sqrt L$，而迹平方 $\operatorname{Tr}D_{f_L}^2\le C M^2$。这给出
$$
 \operatorname{Tr}D_{f_L}^4\le C M^4/L,\qquad
 \left|\mathbb E e^{z\Phi(f_L)}-\mathbb E e^{z\Phi(Kf_L)}\right|
 \le C\lambda L^{-1} |z|^4M^4 e^{C|z|^2M^2}.                          \tag{3}
$$
常数对区间位置和轮廓一致。径向快速振荡、角度符号变化以及每层选择不同角轮廓均可。Kelvin 在柱坐标中将 $s$ 换成 $-s$。

## 时间反转与独立性

固定有界角测试 $a_1,\ldots,a_m$。在 $u\in[0,1]$ 定义 $B_L^j(u)=\Phi(f_{L,j,u})$，其中 $F_{L,j,u}(s,\omega)=\mathbf1_{[0,Lu]}(s)a_j(\omega)$。则 $(B_L^j)_{1\le j\le m}$ 在 $C([0,1],\mathbb R^m)$ 中收敛为中心布朗运动，其单位时间协方差矩阵为
$$
 \Sigma_{ij}=
 A\int_{\mathbb R}\iint_{S^2\times S^2}
   \frac{a_i(\omega)a_j(\nu)}
        {[2(\cosh h-\omega\cdot\nu)]^\Delta}\,d\omega\,d\nu\,dh .
$$
例如 $a_1=1$ 时 $\Sigma_{11}>0$。积分核在时间上还具有有限的一阶绝对矩，因此两个时间区间的协方差等于其缩放后交长乘 $\Sigma_{ij}$ 加 $O(L^{-1})$。这来自将一条区间平移 $h$ 时交长至多改变 $2|h|$。对固定有限个时刻的任意线性组合，式 (2)–(3) 与该协方差估计给特征函数以 $O(L^{-1})$ 趋向相应的高斯值。Wick 上盖给 $\mathbb E|B_L^j(v)-B_L^j(u)|^4\le C_j|v-u|^2$，因为正包络的方差受 $C_j|v-u|$ 控制。Kolmogorov 判据给连续修正与紧性。Kelvin 反向读取的累计过程具有同一极限；在整个正、负两个半轴上同时累计时，两侧极限是独立的布朗增量。

该布朗运动还与原磁场的每个固定有限记录渐近独立。先取支撑在固定对数区间的固定测试 $h$。圆柱协方差的行可积性给 $Q(|f_L|,|h|)\le C_{h,M}/\sqrt L$。Ising 正关联的分量 Lipschitz 协方差界，对正负源分解后的两组有界特征函数给出 $O(L^{-1/2})$ 的乘积分解误差，见[格点正关联的连续形式](annular-upper.md)。对一般 Schwartz 源按 $Q$ 均方截去原点及无穷远，再取极限，即得联合特征泛函分解。原场固定、布朗过程紧，故也可在原场与连续路径的乘积空间取联合弱极限。这些累计读数保有非零方差，同时将固定环带中可能存在的非高斯反演差平均至式 (3) 的尺度。
