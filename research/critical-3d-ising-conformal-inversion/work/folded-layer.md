# 自由半空间二点与四点反射差

点自旋的共同归一化取 $s_x=b(a)a^{-3}\sigma_{x/a}$。同一场收敛子列上的格点二点、四点在互离点紧集一致收敛，见[原格高阶关联的式 (1)–(2)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md)。

令 $H=\{x_3>0\}$，$P=\partial H$，$\theta$ 为关于 $P$ 的反射。考虑本单元的相似协变候选，二点 $g(x,y)=A|x-y|^{-2\Delta}$，取 $0<\Delta<1$。在同一最近邻临界格上去掉 $P$ 及负半空间，正半空间取自由边界。$G^f_{H,a}$ 表示这个独立系统的二点，乘与全空间磁自旋相同的平方归一化。记
$$
 D(x,y)=g(x,y)-g(\theta x,y),\qquad
 R_H(x,y)=\liminf_{a\to0}G^f_{H,a}(x_a,y_a)-D(x,y)
$$
（沿给定候选子列，$x_a,y_a$ 逼近 $H$ 内两个不同点）。则 $0\le R_H\le g(\theta x,y)$。若候选四点 Wick 缺口 $U=\sum gg-M_4$ 非零，对于在 $P$ 上投影不同的**每一对** $x,y$ 都有 $R_H(x,y)>0$。所以在一个这样的形状上，自由表面二点若沿子子列趋于镜像差 $D$，就能推出候选全体分离四点的 $U=0$，由本单元的磁矩判据得到高斯分支。此判据在非高斯共形场上也要求严格的表面修正。

## 原格的表面响应

先在对称自由盒中记整个面自旋为 $\tau$。以下格点自旋均已乘共同归一化，写成 $s_i$。给定 $\tau$，正负半盒独立，正半盒的条件律是在自由开半盒上加入由面自旋产生的磁场。令
$$
 C_{xy}(\tau)=\operatorname{Cov}(s_x,s_y\mid\tau),\qquad
 D_a=\langle s_xs_y\rangle-\langle s_{\theta x}s_y\rangle .
$$
FKG 给出下界，Ding–Song–Sun 的任意外场截断二点比较给出上界，反射条件独立性给出均值。因而
$$
 0\le C_{xy}(\tau)\le G^f_{H,a}(x,y),\qquad
 \mathbb E C_{xy}=D_a,\qquad
 \operatorname{Var}C_{xy}\le D_a\,[G^f_{H,a}(x,y)-D_a].             \tag{1}
$$
最后一式由 $C_{xy}^2\le G^f_{H,a}C_{xy}$ 得到；去掉铁磁边使二点减小，故 $G^f_{H,a}\le G_a$。自由盒耗尽可直接用于下列含条件投影的恒等式或不等式：先对每个固定格距和窗口比较有限盒全空间、半空间的无条件矩，再取盒极限。这里使用最近邻性的位置是条件律的图恰为去掉壁面的开半盒。一条越过壁面的相互作用会在固定 $\tau$ 后仍联系两侧。[Ding–Song–Sun, Corollary 1.3](https://arxiv.org/abs/2107.09243) · [短程性的跨尺度传递](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/short-range-transport.zh.md)

设 $f,k$ 是 $P$ 上支撑分离的光滑紧支测试。以 $Z_f,Z_k$ 表示从体场逼近得到的面磁窗，取 $B=Z_fZ_k$。定义
$$
 I(f,k)=\int_{P^2} f(z)k(w)
 [U(x,y,z,w)-U(\theta x,y,z,w)]\,dz\,dw .
$$
则
$$
 |I(f,k)|^2\le D(x,y)\, R_H(x,y)\,\operatorname{Var}(B).            \tag{2}
$$
方差只用全空间的二点与四点。已知的[六边不等式](hinge-comparison.md)使非负 $f,k$ 的 $I$ 非负。式 (2) 把其实际大小传到独立自由半空间的二点下界。

## 从有厚度的壁面探针取极限

对整个面上任一平方可积 $F(\tau)$，有限盒有
$$
 \mathbb E[C_{xy}F]=\mathbb E[(s_x-s_{\theta x})s_yF].
$$
格上不必假定单层磁化的归一化矩收敛。先用半径 $\epsilon$ 的体积窗 $X,Y$ 分别逼近 $x,y$，取非负、积分为一的窗权，支撑在不相交的正半空间小球内。$C_{XY}=\operatorname{Cov}(X,Y\mid\tau)$。有
$$
 \lim_{\epsilon\downarrow0}\limsup_{a\to0}\|C_{XY}-C_{xy}\|_2=0 .     \tag{3}
$$
逐项证明如下。写 $m(V)=\mathbb E[V\mid\tau]$。对正侧可观测量，$\langle m(V)m(W)\rangle=\langle V\,\theta W\rangle$。将 $V=W=XY-s_xs_y$，右边展开的每个四点矩都是互离的，两个球及其镜像之间有正距离。沿候选子列先取分离矩极限，再令 $\epsilon\downarrow0$，得 $m(XY)-m(s_xs_y)\to0$ 于 $L^2$；同法对单点得 $m(X)-m(s_x),m(Y)-m(s_y)\to0$ 于 $L^2$，这些单点投影的 $L^2$ 范数有界。两投影乘积之差故在 $L^1$ 趋零。$C_{XY}$ 是 $C_{ij}$ 的非负加权和，由 (1) 及分离二点上盖，$C_{XY},C_{xy}$ 一致有界，所以 $L^1$ 逼近提升至 (3)。所有范数估计都可先保持有限盒，用所列无条件分离矩作上界，再取自由盒极限。

在负侧厚度 $\delta$ 的薄层用平滑概率法向权（支撑在距面 $[\delta/2,\delta]$）分别磨光 $f,k$，两窗乘积记为 $B^-_\delta$，镜像为 $B^+_\delta$。对于 $F_\delta=m(B^-_\delta)$，有精确公式
$$
 \|B^-_\delta-F_\delta\|_2^2
    =\tfrac12\|B^-_\delta-B^+_\delta\|_2^2 .
$$
固定 $\delta$ 先过格距极限，再令 $\delta\downarrow0$，右边趋零，两窗乘积的方差趋于 $\operatorname{Var}(B)$。每个二、四点函数用 Wick 配对积控制，把端点正交投到壁面只会缩短距离。二维面上 $|z-w|^{-2\Delta}$ 局部可积，故二、四点积分均可用支配收敛，极限只有分离点值。

对窗 $X,Y$ 的反射恒等式减去均值，$-\operatorname{Cov}(C_{XY},F_\delta)$ 就是
$D_a(X,Y)\mathbb EB^-_\delta-\mathbb E[(X-\theta X)YF_\delta]$。将末项的 $F_\delta$ 换作 $B^-_\delta$，误差至多 $\|(X-\theta X)Y\|_2\|B^-_\delta-F_\delta\|_2$，前一因子在固定 $\epsilon$ 时有界。过格距、再取壁厚极限后，所得即体窗平均的 $I(f,k)$，因为其余两种 Wick 配对在墙上反射相消。另一侧用
$$
 |\operatorname{Cov}(C_{XY},F_\delta)|\le
 [\sqrt{D_a(G^f_{H,a}-D_a)}+\|C_{XY}-C_{xy}\|_2]\sqrt{\operatorname{Var}(B^-_\delta)} .
$$
沿实现下极限的子子列先取格距极限，再依次送 $\delta,\epsilon$ 到零，(3) 给出 (2)。两个自由端点始终取原格同一对 $x_a,y_a$；这个证明不需要自由半空间在法向上的等度连续性。

## 一个表面形状的饱和条件

若 $R_H(x,y)=0$，则对所有上述 $f,k$ 有 $I(f,k)=0$。取正的局部窗并用分离点连续性，得到任意互异墙点 $z,w$ 的两处 $U$ 相等。相似协变给出这一组点的所有共同伸缩也取等。过直线 $zw$ 转动 $x$ 只改变 $g_{xy}$；沿 $x$ 至 $\theta x$ 的整个可行边长区间，$U$ 对这一变量单调，故在区间内部 $\partial_{g_{xy}}U=0$。

为说明这些等式覆盖六边空间的开集，将给定的一对及其伸缩写成
$x=(-t,0,k_1t),\ y=(t,0,k_2t)$，$t,k_1,k_2>0$，其中 $k_1,k_2$ 固定。置 $c_0=(k_2^2-k_1^2)/4$，取墙点 $z=(c_0t+c,u,0),\ w=(c_0t+d,v,0)$。两组交叉边的平方差分别为 $4tc,4td$。在 $c=d=0$，余下三条独立平方距离可取为
$$
 (K t^2+u^2,\ Kt^2+v^2,\ (u-v)^2),\qquad K=(1+c_0)^2+k_1^2>0 .
$$
它们对 $(t,u,v)$ 的 Jacobian 行列式为 $8Kt(u-v)^2$。取 $u\ne v$，五个固定边长于是有开像。初始四面体非共面，因为线 $zw$ 在 $xy$ 的垂直平分面及壁面内，而 $xy$ 与其垂直平分面只在正高度的中点相交；两线也不平行。距初值稍远的一段内部铰链长度因此提供独立的第六个坐标。$\partial_{g_{xy}}U$ 在非空开集消失；互异非共面四点的六个平方边长由正定 Gram 锥参数化，连通且 $U$ 实解析，故该导数在整个锥为零。置换端点后六个偏导均为零，二次齐次性给出 $U=0$。

例如单位正四面体可取两点在高度 $1/\sqrt2$ 的一条平行壁面边上，另两点在墙上。此时 $D=A(1-3^{-\Delta})$。若 $U(T)>0$，由置换对称及 Euler 恒等式，正四面体每条边满足 $g_e\partial_{g_e}U=U(T)/3$。反射使这条边长从 $1$ 变为 $\sqrt3$，故在两个墙顶点周围取足够小的非负探针就有 $I>0$。式 (2) 给 $R_H\ge I^2/[D\operatorname{Var}(B)]$。一般非竖直点对的开集论证只保证存在这样的墙上探针。真实最近邻临界候选的表面修正及相对边响应之差的取值仍待确定。
