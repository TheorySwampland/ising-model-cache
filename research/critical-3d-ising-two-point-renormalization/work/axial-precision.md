# 原轴逆协方差的远距系数

取临界零场三维最近邻 Ising 无限自由态，记 $q_n=G(ne_1)=q_{-n}$，
$s_n=\sum_{|m|\le n}q_m,\ s=\lim s_n$。将轴向协方差的 Fourier 符号取倒数，
记其零阶 Fourier 系数为 $k_0$，第 $n\ne0$ 阶为 $-j_{|n|}$。则 $j_n\ge0$，且
$$
 j_n=(1+o(1))\,q_n/s_n^2\qquad(n\longrightarrow\infty).                    \tag{1}
$$
特别地，若 $q_n\sim A/n$，则 $j_n\sim[4A n(\log n)^2]^{-1}$。若 $s<\infty$，则对整个原轴还有定量误差
$$
 \frac{j_n}{q_n}=s^{-2}+O(E_n),\qquad
 E_n=\frac1n\sum_{|m|\le n/2}|m|q_m+\sum_{|m|>n/2}q_m\longrightarrow0.  \tag{2}
$$
特别地，若 $p_*>1$，则 $E_n=O_\eta(n^{1-p_*+\eta})$ 对每个 $\eta>0$ 成立。对 $1<p\le3/2$，一旦其中一种原格读数有纯幂前因子，另一种在同一半径的前因子即由 (2) 确定。此处只反演同一条轴上所有自旋的协方差；在两种轴磁化率分支上，都可只反演一枚真正有限自由盒内长 $8n+1$ 的轴段，见下文。

## 原模型的输入与符号

平面删键所得的 $\chi_r\asymp r^3q_r$、$\chi_l/\chi_R\le C(l/R)^{1+\epsilon}$，
与滑尺度红外界 $\chi_R/\chi_l\le C(R/l)^2$，给出对 $1\le l\le R$ 的统一点态比较
$$
 c(l/R)^{2-\epsilon}\le q_R/q_l\le C l/R.                               \tag{3}
$$
可缩小 $\epsilon>0$。这一步把尺度信息固定在给定的原轴上。[临界平面删键定理](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)；[Aizenman–Duminil-Copin，式 (5.24)](https://arxiv.org/pdf/1912.07973)

格面及半格面反射正性给出 $q_n=\int_{[0,1)}y^n\,d\mu(y)$（$n\ge0$）。
$\mu$ 是概率测度，(3) 排除 $y=1$ 的原子。置 $\lambda=2(1-\cos\theta)$，有
$$
 S(\lambda)=\int\frac{1-y^2}{(1-y)^2+y\lambda}\,d\mu(y),\qquad K(\lambda)=1/S(\lambda).
$$
Poisson 核的 Fourier 系数正是 $q_n$，亦可在 $s=\infty$ 时先作 Abel 正则化。$S(4)>0$，$S(0)=s$。
$S$ 是 Stieltjes 函数，包括 $y=0$ 的常数贡献。其倒数为完全 Bernstein 函数，故
$$
 K(\lambda)=s^{-1}+b\lambda+\int_{(0,\infty)}\frac{\lambda}{\lambda+\tau}\,\rho(d\tau),
 \qquad b\ge0,\quad \int(1+\tau)^{-1}\rho(d\tau)<\infty .
$$
这里 $1/\infty=0$。写 $\tau=2(\cosh h-1)$，由一维格 resolvent 的等比 Fourier 级数，
$$
 j_n=b\mathbf1_{\{n=1\}}+\int\tanh(h/2)e^{-nh}\rho(d\tau),\qquad
 K(2(1-\cos\theta))=k_0-2\sum_{n\ge1}j_n\cos(n\theta).
$$
系数绝对可和，因为 $\sum_{n\ge1}\tanh(h/2)e^{-nh}=1/(e^h+1)$ 与 $(1+\tau)^{-1}$ 可比。于是
$k_0-2\sum j_n=1/s$。正谱与倒数表示分别见 [Qiu，推论 2.2](https://arxiv.org/html/2611.35889v1#S2.SS2) 与 [Schilling–Song–Vondraček《Bernstein Functions》第 6.2、7.3 定理](https://doi.org/10.1515/9783110269338)。

## 局部轴磁化率控制跳跃系数

以下所有非常数倍率均显式保留在 (3) 中。对 $n\ge2$，置 $\lambda_n=n^{-2}$，有
$$
 S(\lambda_n)\asymp s_n,\quad -\lambda_n S'(\lambda_n)\asymp nq_n,\quad
 D_n:=\lambda_n K'(\lambda_n)\asymp nq_n/s_n^2.                          \tag{4}
$$
第一式中 $s_n\asymp\int\min(n,(1-y)^{-1})d\mu(y)$。在 $1-y\ge1/n$ 两个核可比，其余谱质量对 $s_n$ 的贡献至多 $C n q_n\le C$，由 $S(4)>0$ 吸收。

为证第二式，在 $y\ge1/2$ 真导数的核与 $n x/(1+x^2)^2$ 可比，$x=n(1-y)$。
存在固定大 $A$ 使 $A^{-1}\le x\le A$ 的 $\mu$ 质量与 $q_n$ 可比：在 $x<A^{-1}$ 有
$\int y^nd\mu\le C q_{\lfloor An\rfloor}\le Cq_n/A$；在 $x>A$ 此积分至多
$C e^{-A/2}q_{\lfloor n/2\rfloor}$，由 (3) 控制。在余下的紧带内 $y^n$ 有正下界。这给导数下界。上界将 $x\le1$ 的质量直接用 $Cq_n$ 控制，对 $2^{k-1}<x\le2^k,\ y\ge1/2$ 用 $Cq_{\max(1,\lfloor n/2^k\rfloor)}$ 控制质量，与核的 $Cn2^{-3k}$ 相乘后由 (3) 可求和。$y<1/2$ 的导数贡献 $O(n^{-2})$，由 (3) 可吸收。第三式用 $K'=-S'/S^2$。固定偏移的实半径或取整仅改变常数。

由上式证明 $n j_n\asymp D_n$。在 $\tau\ge\lambda_n$，有
$n\tanh(h/2)e^{-nh}\le C\lambda_n\tau/(\lambda_n+\tau)^2$ 对 $n\ge2$ 成立；
在 $\tau\le1$ 可用 $h\asymp\sqrt\tau$，在 $\tau>1$ 用 $e^{-h}\asymp(1+\tau)^{-1}$ 和 $h\ge h(1)>0$。
在 $4^{-k-1}\lambda_n<\tau\le4^{-k}\lambda_n$，左边至多 $C2^{-k}$，且该段的 $\rho$ 质量至多 $C D_{2^k n}$，因为真导数核
$\lambda\tau/(\lambda+\tau)^2$ 在匹配尺度上有正下界。由 (3)、(4) 及 $s_n$ 单调，
$D_{2^kn}\le C D_n$，对 $k\ge0$ 求和得上界。

反向选固定大 $A$，置 $\Lambda=A^2\lambda_n$。线性项 $b\lambda_n$ 与 $\tau>\Lambda$ 的导数项合计至多 $4A^{-2}\Lambda K'(\Lambda)$。
由 (3)、(4) 及 $s_n/s_{\lfloor n/A\rfloor}\le1+C\log A$（逐点 $q_m\le C/m$），此量至多
$C A^{-1-\epsilon}(1+\log A)^2 D_n$。故可令其不超过 $D_n/2$，再取 $n$ 充分大。
在剩下 $\tau\le A^2\lambda_n$ 上，
$\lambda_n\tau/(\lambda_n+\tau)^2\le C_A n\tanh(h/2)e^{-nh}$；在 $\tau\downarrow0$ 时左边按 $n^2\tau$ 消失，右边按 $n\sqrt\tau$ 消失。
这给余下的下界，并先得到 (1) 的两侧常数比较。

## 发散的轴磁化率仍有单位前因子

设 $s=\infty$。将 $S(\lambda)=a+\int(\tau+\lambda)^{-1}\sigma(d\tau)$
的测度改记为 $\rho_q(d\tau)=\sigma(d\tau)/\tau$；无 $1/\lambda$ 的原子项，因为 $q_n\to0$。
$K$ 的测度记作 $\rho_j=\rho$。设
$$
 F_x(z)=\frac{xz}{(x+z)^2},\qquad H_n(\tau)=n\tanh(h/2)e^{-nh},\quad \tau=2(\cosh h-1).
$$
精确 Fourier 系数满足 $nq_n=\int H_n\,d\rho_q,\ n j_n=\int H_n\,d\rho_j$（$n\ge2$）。
两个谱在同一导数核下分别给 $-\lambda S'(\lambda)=\int F_\lambda\,d\rho_q$ 与
$\lambda K'(\lambda)=b\lambda+\int F_\lambda\,d\rho_j$。

对每个固定 $x>0$，$S(x/n^2)=s_n+O_x(1)$。取满足 $2(1-\cos\theta)=x/n^2$ 的正 $\theta$。
在原余弦级数中，$|m|\le n$ 以一代余弦的费用至多
$C_x n^{-2}\sum_{m\le n}m^2q_m=O_x(1)$，用 (3)；$|m|>n$ 由 $q_m$ 递减及余弦部分和给
$O(q_n/|\sin(\theta/2)|)=O_x(1)$。因 $s_n\to\infty$，这些符号与 $s_n$ 的比都趋一。

将两测度按 $z=n^2\tau$ 推前，再分别除以 $nq_n$ 与 $nq_n/s_n^2$，记为 $\nu_q^n,\nu_j^n$。
对每个固定 $x>0$，两者的 $F_x$ 积分有界且其差趋零；这是
$K'=-S'/S^2$、$S(x/n^2)/s_n\to1$、(4) 以及 $s_n^2 n^{-2}/(nq_n)\to0$ 的直接结果。
最后一项用 $s_n\le C\log(2n)$、(3) 的下界。两族测度在 $(0,\infty)$ 局部一致有界。

为使变换确定全部聚点，需控制谱的两端。给定 $M>1$，在 $z\ge M$ 上
$F_1(z)\le4F_M(z)/M$，在 $z\le 1/M$ 上 $F_1(z)\le4F_{1/M}(z)/M$。
由 (3)–(4)，两个谱的前一尾部积分上极限至多
$C M^{-(1+\epsilon)/2}(1+\log M)^2$，后一尾部至多 $C/M$；
这里先固定 $M$ 再令 $n\to\infty$，固定 $x$ 的 $F_x$ 与 $F_1$ 全轴可比。
沿任何共同模糊聚点遂有相同的 $F_x$ 积分，对每个 $x>0$ 成立。这些积分唯一确定测度：
除以 $x$，用 $(x+z)^{-2}=\int_0^\infty w e^{-w(x+z)}dw$，先对 $w$ 再对 $z$ 使用 Laplace 唯一性（对两正测度分别用 Tonelli，再作比较）。

同一聚点也可用于求系数。紧集上 $H_n(z/n^2)\to\sqrt z\,e^{-\sqrt z}/2$ 一致。
在 $z\ge M\ge1$ 上由上节的估计 $H_n(z/n^2)\le C F_1(z)$。
在 $4^{-k-1}<z\le4^{-k}$ 上则至多 $C2^{-k}$，两个归一测度在此环的质量均至多常数，因 (3)–(4) 给 $\int F_{4^{-k}}d\nu^n\le C$ 对 $k\ge0$ 统一。于是尾部同样可去掉。每条子列的共同子聚点在两系数上给同一极限，而第一系数归一后恒为一，得到 $s_n^2 j_n/q_n\to1$。当 $s<\infty$，下节的 (2) 直接给 (1)。

## 由精确卷积恢复前因子

设 $s<\infty$，置 $\pi_0=0,\ \pi_m=j_{|m|}/k_0$ 对 $m\ne0$。逐 Fourier 系数取 $KS=1$ 得
$$
 q=k_0^{-1}\delta_0+\pi*q,\qquad \sum_m\pi_m=1-\frac{1}{k_0s}.
$$
特别地 $\pi_m\le q_m$，由非负性和 $q_0=1$ 直接得到。正指数混合给 $l\ge2$ 上
$$
 |q_{l+1}-q_l|+|\pi_{l+1}-\pi_l|\le C q_{\lfloor l/2\rfloor}/l.
$$
对混合中的每一项使用 $(1-z)z^{l/2}\le C/l$，再用 $\pi\le q$。于 $[n/2,3n/2]$ 右边至多 $Cq_n/n$。

在 $(\pi*q)(n)$ 的 $|m|<n/2$ 部分，将 $q_{n-m}$ 换为 $q_n$；在 $|n-m|<n/2$ 部分，将 $\pi_m$ 换为 $\pi_n$。上述梯度给总误差至多 $Cq_n n^{-1}\sum_{|m|\le n/2}|m|q_m$。两者以外，两个因子距各自原点均至少 $n/2$，用 $\pi_m\le q_m$、$q_{\lfloor n/2\rfloor}\le Cq_n$，得误差至多 $Cq_n\sum_{|m|\ge n/2}q_m$。把两枚主项扩充为完整和的代价同样如此；恰在 $n/2$ 的单点亦由 $E_n$ 的第一项吸收。故
$$
 q_n=q_n\sum_m\pi_m+s\pi_n+O(q_n E_n).
$$
代入缺陷概率的精确值即得 (2)。只需原矩阵的系数关系、点态倍径比较与模型的正谱。若 $p_*>1$，在 $E_n$ 中代入 $q_m\le C_\eta m^{-p_*+\eta}$ 即得所述速度。

## 一枚有限自由盒的真正逆矩阵

对 $I=[-4n,4n]\cap\mathbb Z$，令 $Q_I=(q_{i-j})_{i,j\in I}$。$s<\infty$ 时无限轴协方差及精度均为有界可逆算子，精度下界 $1/s$。将无限轴的精度分成 $I,E=\mathbb Z\setminus I$ 两块，
$Q_I^{-1}=K_{II}-K_{IE}(K_{EE})^{-1}K_{EI}$。由 $K_{EE}=k_0(I-\pi_{EE})$ 与 $\sum\pi<1$，其逆逐项非负且算子范数至多 $s$。所以
$$
 0\le -(Q_I^{-1})_{0n}-j_n
 \le s\Big(\sum_{m\in E}j_{|m|}^2\ \sum_{m\in E}j_{|m-n|}^2\Big)^{1/2}
 \le Cq_n\sum_{|m|\ge2n}q_m .
$$
最后一步用 $j_l\le k_0q_l$ 和 $q_l\le q_n$ 对 $l\ge n$。有限轴段在与位移相同的量级已保留远距逆元的前因子。

当 $s=\infty$，同一条轴段也足够。对全轴精度先加 $\delta I$，$\delta>0$，其逆及外部主块的逆由非负的几何路径展开给出。外部谱的每条路径也是全轴路径，故相应逆元逐项不超过 $(K+\delta I)^{-1}_{xy}\le q_{x-y}$。最后一式可直接令 $\delta\downarrow0$：路径展开单调，而 Fourier 符号 $1/(K+\delta)$ 由可积的 $S$ 支配并趋于 $S$，极限系数恰是 $q$。固定有限段 $I$ 的协方差矩阵在此极限下逐项收敛，逆也收敛。对正则化矩阵取 Schur 补再送 $\delta\downarrow0$，得
$$
 0\le -(Q_I^{-1})_{0n}-j_n\le\sum_{x\notin I}j_{|x|}
                            \sum_{y\notin I}q_{x-y}j_{|y-n|}.
$$
由 (1) 的常数比较及 $s_l-s_{l-1}=2q_l$，望远镜求和给 $\sum_{l\ge n}j_l\le C/s_n$。
置 $w=|x-n|\asymp |x|\ge3n$。在 $|x-y|\ge w/2$ 处有 $q_{x-y}\le Cq_w$，
而 $y\notin I$ 保证 $|y-n|\ge3n$；此内和至多 $Cq_w/s_n$。
在 $|x-y|<w/2$ 处有 $|y-n|\asymp w$，由 (1) 及定倍径比较 $j_{|y-n|}\le Cq_w/s_w^2$，局部的 $q_{x-y}$ 总和至多 $s_w$。因此整个内和至多 $Cq_w/s_n$。外层由 (3) 得
$$
 0\le -(Q_I^{-1})_{0n}-j_n
   \le \frac C{s_n^3}\sum_{|x|>4n}(nq_n/|x|)^2
   \le C j_n\,\frac{nq_n}{s_n}=o(j_n).
$$
这里 $nq_n$ 有界。因而轴段长度只需与位移成固定比例，甚至在全轴精度没有正谱隙时亦成立。

最后在临界自由盒 $[-W,W]^3$ 实测 $I e_1$ 上的协方差矩阵 $Q_I^W$，取 $W=\lceil n^5\rceil$。
[无限自由态与自由盒的镜像误差](cylinder-resolvent.md)逐项给 $|(Q_I^W-Q_I)_{ij}|\le C/W$，将中心移到第 $i$ 个站，并用域单调性夹入半径 $W-4n$ 的自由盒即可。故矩阵算子误差至多 $Cn/W$。
因 $Q_I\ge S(4) I$ 一致，逆矩阵扰动仍为 $O(n/W)$。由 $q_n\ge cn^{-2}$、$s_n\le C\log(2n)$ 得有限自由盒的相对扰动为 $O(n^{-2}\log^2(2n))$，故所有分支均有 $-[(Q_I^W)^{-1}]_{0n}\sim q_n/s_n^2$。特别地，在 $s<\infty$ 时有
$$
 -\big[(Q_I^W)^{-1}\big]_{0n}/q_n=s^{-2}+O(E_n+n^{-2}).
$$
该式控制原盒轴段的非对角精度。以其相反数除以同一行的对角精度即得相应的线性回归系数。估计包含删去轴段外其余所有站点的代价。对这些直接系数的空间幂次仍需独立的 Ising 估计；(1)–(2) 本身不选择固定振幅或严格端点。
