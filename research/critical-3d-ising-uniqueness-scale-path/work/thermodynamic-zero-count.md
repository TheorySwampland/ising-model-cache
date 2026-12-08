# 热力学 Lee–Yang 零点对原轴指数的检验

考虑原三维最近邻临界 Ising 模型的均匀磁压 $P(h)=p(h)-p(0)$ 和磁化 $m=P'$。将有限体积 $n$ 个自旋的、以 $e^{2h}$ 为变量的 Lee–Yang 零点写为 $e^{2i\theta_j}$，按重数给 $s_j=|\sin\theta_j|\in[0,1]$ 各放质量 $1/n$。记热力学极限测度为 $\nu$，$N(x)=\nu([0,x])$。这是均匀场配分函数的每站零点计数；本文的结论直接作用于无限体积计数函数。

## 两个实磁场夹住一个零点计数

引入实变量 $x=\sinh h$，以及
$$
 D(x)=\frac{x}{\sqrt{1+x^2}}m(\operatorname{arsinh}x)
     =\int_{[0,1]}\frac{x^2}{x^2+s^2}\,d\nu(s).
$$
事实上将有限体积配分多项式的共轭零点配对即得 $P_n(h)=\tfrac12\int\log(1+\sinh^2h/s^2)d\nu_n(s)$。正实场处压强的凸收敛与可微性给出导数收敛。零点测度在紧区间上的任一弱聚点因而给出相同的上述 Stieltjes 变换，故测度唯一。由 $D(x)\le x$ 得 $\nu(\{0\})=0$。对小 $x$，GHS 给 $D(x)\asymp x m(x)\asymp P(x)$，所用关系是 $m$ 非负递增且凹，以及 $\operatorname{arsinh}x\asymp x$。

对一切 $0<v\le x\le1$，有如下带常数的区间界
$$
              D(v)-2(v/x)^2D(x)\ \le\ N(x)\ \le\ 2D(x).             \tag{1}
$$
右界来自 $s\le x$ 时 $x^2/(x^2+s^2)\ge1/2$。左界把 $D(v)$ 的积分在 $x$ 处分开；在外区其核至多为 $2(v/x)^2x^2/(x^2+s^2)$。

临界磁化的均场下界 $m(h)\ge c h^{1/3}$ 和三维临界磁化的连续性 $m(h)\to0$ 立即给出原模型的全小尺度结论
$$
                N(x)\gtrsim\frac{x^2}{m(x)^2},\qquad
                \lim_{x\downarrow0}\frac{N(x)}{x^2}=\infty.           \tag{2}
$$
在 (1) 取 $v=a(x/m(x))^{3/2}$，用均场下界选固定小 $a>0$ 保证 $v\le x$。正项至少为 $c a^{4/3}(x/m(x))^2$，扣项至多为 $C a^2(x/m(x))^2$，故得第一式。若采用本单元从全尺度磁化率边际增益推出的 $m(h)/h^{1/3}\to\infty$，则更有 $N(x)m(x)^2/x^2\to\infty$：同一代入的正项除以 $(x/m(x))^2$ 趋于无穷。[临界磁化连续性](https://arxiv.org/abs/1311.1937) · [临界均场界](https://www.ihes.fr/~duminil/publi/2016EMS_proceedings.pdf) · [仓内边际增益](pressure-normalization.md)

## 不假定幂律的两个零点指数

记 $a_M=\liminf_{h\downarrow0}\log m(h)/\log h\in[0,1/3]$，$p_*=\liminf_n[-\log G(ne_1)]/\log n$。则
$$
 \liminf_{x\downarrow0}\frac{\log N(x)}{\log x}=1+a_M,\qquad
 \limsup_{x\downarrow0}\frac{\log N(x)}{\log x}\le2(1-a_M).        \tag{3}
$$
先由 (1) 的上界比较下指数得到左式的 $\ge$ 方向。若零点下指数严格超过 $1+a_M$，选位于两者之间且小于二的 $b>0$。于是 $N(s)\le C s^b$ 对一切 $s\le1$ 成立；把 $D(x)$ 按 $s\le x$ 与二倍外壳分解，即由 $b<2$ 得 $D(x)\le C' x^b$，与磁化下指数矛盾。右式用 (2) 及任意 $\epsilon>0$ 时 $m(x)\le x^{a_M-\epsilon}$ 于充分小的 $x$。

两点单元以 Aizenman–Fernández 磁化界建立了 $a_M<1/3\iff p_*<3/2$。因此 $p_*<3/2$ 当且仅当零点计数的下指数严格小于 $4/3$。在另一个端点 $p_*=3/2$，(3) 两端相合，直接给出全体 $x\downarrow0$ 上的 $N(x)=x^{4/3+o(1)}$。若同时采用仓内边际增益，则 $\limsup N(x)/x^{4/3}=\infty$，否则上段的二倍外壳求和会给 $m(x)=O(x^{1/3})$。这些结论不要求磁化、零点计数或轴向二点函数正则变差。[原轴与磁化的指数比较](majority-decay-exponent.md)

## 一个有限压力半径控制所有较低磁场

令 $H_R=P^{-1}(R^{-3})$，$K_R=R^3P(b_R)$，并取任一已经验证的滑动增长指数 $\kappa>0$，即 $\chi_S/\chi_R\ge c(S/R)^\kappa$ 对所有 $S\ge R\gg1$ 成立。本单元接入的平面删键估计允许取某个 $\kappa>1$。只要原半径 $R$ 满足 $K_R\le M$，则同时对 **所有** $0<a\le1$ 有
$$
              c_M a^{3/\kappa}\le R^3N(a\sinh H_R)\le C a.          \tag{4}
$$
常数亦可依赖所取 $\kappa$ 及其滑动界。特别，在该场强附近，每 $R^3$ 个格点有常数量级的热力学零点，部分必落在 $[c_M\sinh H_R,\sinh H_R]$。这不要求有限体积边长为 $R$ 的单个样本已经逼近热力学计数。

令 $V_R=H_R^2\operatorname{Var}\sum_x e^{-|x/R|^2/2}\sigma_x$。由单位压力归一化知 $V_S\le C$ 对所有尺度成立，而 $K_R\le M$ 给出 $V_R\ge c_M$。对 $t\le1$，取 $S=P(tH_R)^{-1/3}\ge R$。由热窗方差可比于 $S^3\chi_S$，
$$
 C\ge V_S/V_R\gtrsim_M t^2(S/R)^{3+\kappa},\qquad
 P(tH_R)/P(H_R)\gtrsim_M t^q,\qquad q=6/(3+\kappa)<2.
$$
左式常数可依赖 $M$。令 $h_0=\sinh H_R$。由 $D(x)\asymp P(x)$、磁压的凸性与 GHS 固定倍数比较，上式给 $D(t h_0)\gtrsim_M R^{-3}t^q$，且 $D(a h_0)\lesssim R^{-3}a$。在 (1) 中取 $x=a h_0$、$v=t h_0$，于是 $R^3N(a h_0)\ge c_M t^q-Ct^2/a$。令 $t=\epsilon_M a^{1/(2-q)}$，因 $q\ge1$ 可使 $t\le a$；取固定小 $\epsilon_M$ 使正项胜过扣项。由 $q/(2-q)=3/\kappa$ 得下界，上界直接用 (1)。[单位磁压方差](pressure-normalization.md) · [滑动增长与有限压力半径](pressure-endpoint-occupation.md)
