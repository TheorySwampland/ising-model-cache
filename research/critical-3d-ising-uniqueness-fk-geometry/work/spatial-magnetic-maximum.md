# 一个临界自旋样本中窗磁化的空间最大值

固定题设方差为一的正窗 $\psi$。在无限原自由临界态上写 $X_z=b_R\sum_x\psi((x-z)/R)\sigma_x$，令 $H(t)=\log\mathbb E e^{tX_0}$。在正向 $m\times m\times m$ 个、相距 $\lceil R\rceil$ 的整数格中心测量，$M=\max_z X_z$，$a=\log(m^3)$。以下一切半径都可取实数。定义
\[
       x_H(a)=\inf_{t>0}\frac{a+H(t)}{t}.
\]
当 $m\to\infty$、$a=o(R)$，任一固定 $D>0$ 均有
\[
 \Pr\!\left(\left|\frac{M}{x_H(a)}-1\right|
                >C_D\sqrt{\frac{\log a}{a}}\right)\le C_D a^{-D}.              \tag{1}
\]
常数与实际 $R$ 无关。换作 $\max_z|X_z|$ 同式成立。每条实际场切线上的单位窗、整数平移也满足 (1)，可对 $m$ 任意趋大，常数对切线一致。$x_H$ 是单窗真实压强的 Legendre 变换在高度 $a$ 的逆。原样本的各窗允许重叠、共享原簇；(1) 的两侧采用同一个 $a$，故保留了独立试验在首阶会给出的常数。

## 只用正源倾斜控制相距较远的窗

正场 GHS 使 $H''(t)$ 在 $t\ge0$ 非增、$H(t)\le t^2/2$；令 $I(t)=tH'(t)-H(t)=\int_0^t v H''(v)dv$。方差严格正。$I(t)=b$ 有解时 $x_H(b)=H'(t)$，且 $H'(t)\le\sqrt{2b}$，后者由 $H(u)\le u^2/2$ 的 Legendre 下界。对充分大的 $b\le a$，该解 $t_b$ 存在且
\[
                t_b\le C b^{5/2},\qquad c b^{1/6}\le x_H(b)\le\sqrt{2b}.
                                                                            \tag{2}
\]
这里用[原正窗尾下界 (2)](quenched-window-tail.md)，在 $x_0\le u\le c\sqrt R$ 有 $\Pr(X_0>u)\ge\tfrac12 e^{-Cu^6}$，对切线无右端限制。取 $u=2\sqrt{2b}$，使 $H(t)\ge tu-C' b^3$，故在 $t=C''b^{5/2}$ 有 $H'(t)\ge H(t)/t>\sqrt{2b}$，于是 $I(t)>b$。对 $u=c_1 b^{1/6}$ 缩小 $c_1$，同一尾下界使 $H(t)\ge tu-b$，证 (2) 的另一侧。

在 $t=t_b$ 的倾斜律下，$t(X_0-H'(t))$ 在 $|u|\le1/2$ 的对数矩母函数上界为 $Cbu^2$。确实 $v^2H''(v)\le2I(v)$，且对 $t/2\le v\le t$ 有 $I(v)\le b$；对 $v\ge t$ 用 GHS。故 $\sup_{t/2\le v\le3t/2} t^2H''(v)\le8b$，Taylor 积分即得。取 $w=C_D'\sqrt{b\log b}$ 并用 Chernoff，可使落在 $|t(X_0-x_H(b))|>w$ 的倾斜概率至多 $b^{-D-2}$。另一方面，对正窗的两个平移，GHS 在两个非负源的矩形上积分给
\[
 \mathbb E\exp(t X_z+t X_{z'}-2H(t))\le
       \exp(t^2K(z,z')),\qquad K(z,z')=\mathbb E X_zX_{z'} .                   \tag{3}
\]
在格点上逐点外场微分即可，所有倾斜截断二点均由零场值上盖。原格远窗的 $K\le C R/|z-z'|$ 见[滑动红外界](fk-response-law.md)。对任意切线先固定窗强和中心，用共同指数矩传递 (3)；远中心界变为 $C/|z-z'|$。

给每个中心赋非负随机量
\[
        Z_z=e^{t X_z-H(t)}\mathbf1_{\{|t(X_z-x_H(b))|\le w\}} .
\]
有 $1-b^{-D-2}\le\mathbb E Z_z\le1$，且 $\mathbb E Z_z^2\le e^{b+w}$。在中心网格各方向每隔 $\lceil a^{D+9}\rceil$ 个位置取一个，所留 $N$ 个中心满足 $\log N\ge a-C_D\log a$。因 $t^2\le C a^5$，不同中心由 (3) 得 $\mathbb E Z_z Z_{z'}\le1+C a^{-D-2}$。取 $b=a-C_D''\sqrt{a\log a}$，常数大到使 $N^{-1}e^{b+w}\le a^{-D-2}$。于是 $\mathbb E|(\sum Z_z)/N-1|^2\le C_Da^{-D-1}$（可提高 $w$ 中的常数）。除所示小概率外，至少一窗满足 $X_z\ge x_H(b)-w/t_b$。$x_H$ 是非负、从零开始的凹函数，且 $t_b x_H(b)\ge b$，故此值至少为 $x_H(a)(1-C_D\sqrt{\log a/a})$。上界直接对全网格用 Chernoff 及 $t_a x_H(a)\ge a$，得到超出 $(1+\delta)x_H(a)$ 的概率至多 $e^{-\delta a}$。翻号对称再付一倍给绝对值最大值。

## 原窗零点与峰高的关系

对格点或切线，正窗 Lee–Yang 乘积写成
\[
 H(t)=g t^2/2+\sum_j\log(1+w_jt^2),\qquad
 w_j=1/|z_j|^2>0,\quad g+2\sum_jw_j=1,
\]
其中每对虚轴零点取一个、计重数。$g\ge0$ 是整个变换的二次指数因子；正窗四阶缺口为 $12\sum_jw_j^2$。来源及共同矩传递见[原窗零点积](magnetic-zero-profile.md)。设 $S(a)=\sum_j w_j\min(1,a w_j)$。在 (1) 的尺度上有
\[
       cS(a)\le 1-x_H(a)/\sqrt{2a}\le C S(a).                               \tag{4}
\]
确实 $v-\log(1+v)\asymp v\min(1,v)$。在 $t_0=\sqrt{2a}$ 代入 $x_H$ 的上界即得左式。在 $t\le2t_0$ 有 $H(t)\ge(t^2/2)(1-CS(a))$，并且 $H'(2t_0)\ge 2t_0(1-CS(a))$，由乘积直接微分。当 $S(a)$ 充分小时后者大于 $\sqrt{2a}$，因此 $t_a<2t_0$，在此区间用上述二次下界最小化给 $x_H(a)\ge t_0(1-CS(a))$。$S(a)$ 较大时增大常数即可。这定量指出，接近高斯峰高需要在 $1/a$ 的零点逆平方权重门槛上控制多少原谱质量。

对任一固定切线，$H(t)/t^2\to g/2$。若 $g>0$，上下二次比较（小 $t$ 不参与大 $a$ 极小化）给 $x_H(a)/\sqrt{2a}\to\sqrt g$；若 $g=0$，对任意 $\delta>0$ 在充分大 $t$ 有 $H(t)\le\delta t^2/2$，由此该比趋零。对 $m=2^k$ 在 (1) 取 $D>2$，Borel–Cantelli 再用网格最大值单调性及 $x_H$ 凹性填满所有整数 $m$。所以同一切场样本几乎处处有
\[
 \lim_{m\to\infty}\frac{\max_{z\in\{1,\ldots,m\}^3}X(\psi(\cdot-z))}
                         {\sqrt{6\log m}}=\sqrt g .                           \tag{5}
\]
若接线臂满足[局部化条件 (3)](wired-window-pressure.md)，则右侧等于 $\sqrt c\,\|\psi\|_2$，$c$ 是协方差的接触系数。若该切线的 $H(t)\sim A t^p$，$1<p<2$，则有更精确的峰高
\[
 M\sim p(p-1)^{-(p-1)/p}A^{1/p}(3\log m)^{(p-1)/p}\quad\text{几乎处处}.
\]
它来自对 $At^p$ 上下夹逼后取极小；适用的一组原模型输入见[切场体压强 (8)](wired-bulk-pressure.md)。不设压强指数时，(1)–(2) 仍给出全切线的 $c(\log m)^{1/6}$ 下界。

还有小窗形式。固定实际切线 $X$ 与一个开球，取球中一固定立方，在格距 $s$ 的规则网格观测 $X(\psi((\cdot-z)/s))$，各值除以 $\sqrt{\operatorname{Var} X(\psi(\cdot/s))}$。这是 $T_s\mathcal L(X)$ 的单位窗网格，$m\asymp1/s$；平移不变性允许移动整组中心。因 (1) 对切线一致，在一份样本上沿 $s=2^{-k}$ 几乎处处，这些峰值与相应伸缩律的 $x_{H_s}(\log(m^3))$ 之比趋一，连同 (4) 可判别该尺度零点质量是否给出高斯峰高。本结论控制最大值的首阶，下一阶的尺度及分布仍待估计。

## 改变观测体积可以反演哪些零点

取一列实际格点窗 $R_j$ 及 $a_j\to\infty$、$a_j=o(R_j)$，允许格点零点同时随 $j$ 变化。在 $[0,\infty]$ 上取概率测度
\[
        \nu_j=g_j\delta_0+\sum_l 2w_{l,j}\delta_{a_jw_{l,j}} .
\]
对于每个固定 $\lambda>0$，在同一原样本上把上层网格取到 $m_j=\lfloor e^{\lambda a_j/3}\rfloor$，读出相应最大值 $M_j(\lambda)$。下列两件事等价：

* $\nu_j$ 弱收敛。
* 对每个正有理 $\lambda$，$M_j(\lambda)/\sqrt{2a_j}$ 依概率趋于一个确定值。

前者成立时后一项对所有实 $\lambda>0$ 都成立，且由整条峰高曲线唯一恢复极限 $\nu$，包括零及无穷的原子。设极限峰高为 $m(\lambda)$，则
\[
 P(h)=\int_{[0,\infty]}\frac{\log(1+2h^2u)}{2u}\,\nu(du),\qquad
 2m(\lambda)=\inf_{h>0}\frac{\lambda+P(h)}h,\qquad
 P(h)=\sup_{\lambda>0}\{2h m(\lambda)-\lambda\}.                              \tag{6}
\]
核在 $u=0,\infty$ 分别取 $h^2,0$。事实上在 $\nu_j\to\nu$ 的任一子列，$H_j(\sqrt{2a_j}h)/a_j$ 的零点公式给第一项，收敛在 $h$ 紧集一致（核连续且参数等度连续）。这些函数凸，故可把极小化也传到极限：若近极小值的位置 $h_j\to\infty$，则由凸性在每个固定 $H>0$ 上商的下极限至少为 $P(H)/H$，再送 $H\to\infty$；$h_j\to0$ 被正的 $\lambda$ 排除。格网取整造成的 $o(1)$ 对数误差由 $x_H$ 凹性吸收，(1) 将结论传给实际峰值。

极限 $P$ 凸且 $P(0)=P'(0)=0$。在 $h>0$ 处以 $\lambda=hP'(h)-P(h)\ge0$ 作支持线，得到 (6) 的反向公式；$\lambda=0$ 取右极限（或直接用 $P(h)\le h^2$）。$m(\lambda)$ 在正轴上凹而连续，稠密读数已足够。再对 $h^2$ 微分，
\[
    \frac{dP}{d(h^2)}=\int_{[0,\infty)}(1+2h^2u)^{-1}\nu(du).
\]
这个 Stieltjes 变换唯一确定全部有限 $u$ 上的测度，总质量一再给无穷处质量。因此任意两个聚点有相同峰高数据便相等。有限正 $u$ 记录 $|z_l|\asymp\sqrt{a_j}$ 的原零点，$u=0$ 还包括更远零点积累的方差。整个证明只用单个自旋样本的空间平移，选择各实际格距的场律仍须比较相应的未缩放零点及协方差。
