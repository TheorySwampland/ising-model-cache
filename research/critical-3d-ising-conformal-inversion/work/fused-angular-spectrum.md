# 单融合四点函数的联合导数界与伸缩频谱

取该问题中一个实际候选极限，记二点函数为 $g(r)=Ar^{-2\Delta}$，双融合参数为 $\lambda$，$b=2(1-\lambda)A^2$。中心 $x$ 的两个自旋先作单融合，余下端点为 $z,w$。置 $r=|x-z|,s=|x-w|,v=\log(r/s),t=\widehat{z-x}\cdot\widehat{w-x}$，并记
$$
 J_v(t)=(rs)^{2\Delta}\lim_{x_1,x_2\to x}
 [S_4(x_1,x_2,z,w)-g_{12}g_{zw}],\qquad
 P(v,t)=2A^2-J_v(t),\quad p=P/(2A^2).
$$
项目的融合 Gram 表示给出 $0\le p\le\lambda$。$P(v,t)$ 是 $\mathbb R\times S^2$ 上伸缩平移、空间旋转不变的 Gram 核。以下的频率与 $v$ 对偶。

## 联合导数界

在开集 $v\in\mathbb R,-1<t<1$ 上，$p$ 局部 Lipschitz。置 $K=\cosh v-t$，几乎处处有
$$
 0\le Kp_t\le2\Delta p,\qquad
 |p_v+\sinh(v)p_t|
 \le\min\{2\Delta p-Kp_t,\ 2\Delta(1-p)+Kp_t\}.                 \tag{1}
$$
为证明此式，以相似变换固定 $|z-w|=1$，令 $h=g(r), k=g(s)$，于是
$$
 h=A(2K)^\Delta e^{-\Delta v},\qquad k=A(2K)^\Delta e^{\Delta v}.
$$
四点缺口 $U=\sum g_{ij}g_{kl}-S_4$ 的融合值为 $F(h,k)=2hkp$。固定 $k$ 改变 $h$ 时，在三点平面的单位法向上将中心对分至 $x\pm\eta n/2$。两条变动边的二点值均为 $h_\eta=g(\sqrt{r^2+\eta^2/4})$。每条对应的不相交边值为 $k_\eta\le k$，内边和外边均固定。原模型的边比较界 $0\le \partial_{g_e}U\le g_{\bar e}$ 因此给出
$0\le F(h',k)-F(h,k)\le2k(h'-h)$ 对局部可行的 $h'>h$ 成立，这里用了 $0\le d h_\eta/dh\le1$ 并令 $\eta\downarrow0$。交换 $h,k$ 得另一方向。严格三角形构成开集，故 $F$ 局部 Lipschitz。置 $H=F_h/(2k), B=F_k/(2h)$，几乎处处 $H,B\in[0,1]$。固定 $r,s$ 增大 $t$ 时，外边二点值增加，其余边二点值固定，故 $p_t\ge0$。链式法则给出
$$
 Kp_t=\Delta(2p-H-B),\qquad p_v+\sinh(v)p_t=\Delta(B-H).
$$
由 $|B-H|\le\min(H+B,2-H-B)$ 即得式（1）。

## 总角能量

记 $\langle f\rangle=\frac12\int_{-1}^1 f(t)\,dt$，$L_\ell$ 为 $L_\ell(1)=1$ 的 Legendre 多项式，$b_\ell(v)=\langle L_\ell P(v,\cdot)\rangle$。有
$$
 \int_{\mathbb R}\!\langle(1-t^2)P_t^2\rangle\,dv
 =\sum_{\ell\ge1}(2\ell+1)\ell(\ell+1)\int_{\mathbb R}|b_\ell(v)|^2\,dv
 \le64\Delta^2\lambda^2 A^4.                                      \tag{2}
$$
由式（1），$P_t\le4\Delta\lambda A^2/K$。所需的几何积分为
$$
 \int_{\mathbb R}\int_{-1}^1\frac{1-t^2}{(\cosh v-t)^2}\,dt\,dv=8 .
$$
对 $v\ne0$ 先沿 $t$ 分部积分得到内积分 $\int_{-1}^1 2t/(\cosh v-t)\,dt$。用 $t=\cos\theta$ 和
$\int_{\mathbb R}dv/(\cosh v-\cos\theta)=2(\pi-\theta)/\sin\theta$，所得绝对积分有限，带符号的积分等于 $4\int_0^\pi(\pi-\theta)\cos\theta\,d\theta=8$。Legendre 的 Dirichlet 形式 Parseval 等式给出式（2）。

## 等半径偶极给出的低频下界

设 $d(v)=b_1(v)$。角单调性给出 $d(v)\ge0$。对 $\ell\ge1$，
$$
 |b_\ell(v)|\le d(v),\qquad
 d(v)=\tfrac14\int_{-1}^1(1-t^2)P_t(v,t)\,dt .
$$
首式可由分部积分、$\int_t^1 L_\ell(u)du=(1-t^2)L_\ell'(t)/(\ell(\ell+1))$ 及 $ |L_\ell'|\le L_\ell'(1)=\ell(\ell+1)/2$ 得到。$v=0$ 时取连续极限。由有界性及联合导数界，对全体 $v$ 有
$$
 d(v)\le D e^{-|v|},\qquad D=\lambda A^2\max\left\{e/2,\frac{8\Delta}{3(1-e^{-1})^2}\right\}.
$$
事实上 $d\le\lambda A^2/2$，而 $|v|\ge1$ 时上式中的积分给出 $d(v)\le 4\Delta\lambda A^2/[3(\cosh v-1)]$。各 $b_\ell$ 的正定性由融合 Gram 核投影至球谐子空间得到。故 $\ell\ge1$ 的 Bochner 测度均有密度
$$
 m_\ell(\xi)=\frac1{2\pi}\int_{\mathbb R}e^{-i\xi v}b_\ell(v)\,dv .
$$
密度在 $|\operatorname{Im}\xi|<1$ 全纯，在实轴非负，并满足 $m_\ell(\xi)\le m_1(0)$。由式（2）和 Plancherel，
$$
 2\pi\sum_{\ell\ge1}(2\ell+1)\ell(\ell+1)\int_{\mathbb R}m_\ell(\xi)^2\,d\xi
 \le64\Delta^2\lambda^2 A^4.
$$
任何有权重的角动量分量在每个非空开频段均有正质量，因为非零全纯函数的零点孤立。

还能直接以等半径 $d_0=d(0)$ 控制偶极低频谱。若 $\lambda>0$，置 $L=8\Delta\lambda A^2$。则
$$
 m_1(\xi)\ \ge\ \left[\frac{d_0^2}{2\pi L}-\frac{D}{\pi}\xi^2\right]_+ .        \tag{3}
$$
由式（1）得 $|p_v|\le2\Delta\lambda[1+|\sinh v|/K]$。对 $v\ne0$，取 $y=e^{-|v|}$，有 $\langle |\sinh v|/K\rangle=(1-y^2)\operatorname{artanh}(y)/y\le1$。积分并用连续性穿过 $v=0$，即得 $d$ 为 $L$-Lipschitz。因此 $\int d(v)dv\ge\int[d_0-L|v|]_+dv=d_0^2/L$。利用 $d(v)=d(-v)$，用 $1-\cos(\xi v)\le\xi^2v^2/2$ 及上述指数界给出 $m_1(0)-m_1(\xi)\le D\xi^2/\pi$，证明式（3）。

只要某半径比有角依赖，就有 $d_0>0$。确实，由正定性 $d(v)\le d_0$，而角单调函数的偶极为零迫使其为常数。因而式（3）从实际等半径四点读数给出整个低频区间的正下界。反之，只要偶极的任一开频带质量为零，就消去所有半径比处的全部非标量角分量。$\lambda=0$ 时 $P\equiv0$。上述结论仍允许标量分量 $b_0(v)$ 随 $v$ 变化；完整单融合反演还需 $J_v\equiv b$。
