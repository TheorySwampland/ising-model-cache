# 一枚普通磁根的加权站数与固定时钟

在有限零场铁磁图取非负磁源 $Y=\sum f_x\sigma_x$，写 $G=G_H$、$F_x=G(x,Y)$、$V=G(Y,Y)$、$D=-\kappa_4(Y)$、$d=D/V^2$。在 $f_x>0$ 处预先固定 $a_x=f_x/F_x$ 和 $\pi_x=f_xF_x/V$，其余处钟率为零。以 $f_bf_cG(b,c)/V$ 抽两端，取原 $bc$ 源加一份独立真空的完整磁根 $K$。只测它在原窗的真实站数，以已知两点加权：
$$
             W=\sum_{x\in K}a_x,\qquad E W=1.                       \tag{1}
$$
这里各站的权在原图校准一次。下文给出二访和指数矩相对于均值一指数律的双侧偏差。与只给预定格面施加同位键、取两端 Perron 源所得的定性指数律相比，这里在原体窗的每个尺度有确定误差，还可让剂量随尺度增长。[原磁根的一、二访及两段重接](current-concatenation-kinetic.md) · [面上的 Perron 取样及其适用范围](antisymmetric-plane-transport.md)

## 把两访的差额精确读成普通真空根的平方损

对一枚普通双无源根 $C_y$ 写 $Q_C=V-G_{H-C}(Y,Y)$、$L_{C,x}=F_x-G_{H-C}(x,Y)$，删去站上的磁腿以零延拓。令 $U_{xy}=-\kappa_4(\sigma_x,\sigma_y,Y,Y)$。每个固定 $x,y$ 均有
$$
 \begin{aligned}
 V\,P_{ff,0}(x,y\in K)&=2F_xG(x,y)F_y-E_{00}L_{C_y,x}^2,\\
 G(x,y)U_{xy}&=E_{00}L_{C_y,x}^2+E_{00}[\mathbf1_{x\in C_y}Q_{C_y}].
 \end{aligned}                                                        \tag{2}
$$
第一式从 $x$ 的一访磁权 $F_x^2$ 扣去 $x$ 在源根而 $y$ 不在的部分。后者先揭不带源的 $C_y$，再在补图测一访，恰等于 $E_{00}(F_x-L_{C_y,x})^2$。代准确的一次删域均值 $E_{00}L_{C_y,x}=G(x,y)F_y$。第二式也可只用零场：在[单根四阶恒等式 (2)](critical-vacuum-root-radius.md)中用测试 $sY+t\sigma_x$，取 $s^2t^2$ 的系数。硬自旋给 $-\kappa_4(\sigma_y,\sigma_x,\sigma_x,Y)=2G(x,y)F_x$、$-\kappa_4(\sigma_x,\sigma_x,Y,Y)=2F_x^2$；在删域同样成立并用零延拓。一次项相消，余下即为所示等式。

令 $\mathcal N_0=2-EW^2$，并记
$$
  \Lambda_0=\frac1V\sum_{x,y}a_xa_yG(x,y)U_{xy},\qquad
  \frac{d^2}{8}\le\mathcal N_0
  =\frac1V\sum_{x,y}a_xa_y E_{00}L_{C_y,x}^2\le\Lambda_0\le2.      \tag{3}
$$
等号及上盖由 (2)；$U_{xy}\le 2F_xF_y$。单个 $C_y$ 有 $Q_C^2=(\sum_x f_x L_{C,x})^2\le V\sum_x a_x L_{C,x}^2$，故左端来自[整窗平方损率的两侧界 (1)](vacuum-erasure-magnetic-time.md)。若分别只对相隔宏距的两子窗 $A,B$ 求和，则 $2G(f_A,f_B)/V-E(W_AW_B)$ 恰为 (3) 的平方损限在 $x\in A,y\in B$ 的值，$W_A,W_B$ 是同一份 $K$ 的两次读数。对原立方指示源，其上盖为 $C_{A,B}d$，因为各 $F_x\asymp u_R$、跨窗 $G(x,y)\lesssim h_R=u_R/R^3$，且 $U_{xy}$ 的总和等于 $D$。这个跨窗误差逐尺度成立，振幅可任意振荡。

## 冻结钟率后的磁腿及整个指数矩

在另一份原双无源图，对各站独立放速率 $a_x$ 的 Poisson 钟，至剂量 $s$ 删除所有被响钟触及的完整分量。在其余域 $H_s$ 的零场两点上仍以原分母定义
$$
   T_s(x,y)=G_{H_s}(x,y) f_y/F_x,\qquad u_s=T_s\mathbf1,\qquad
   c_s=(1+s)^{-1},\qquad L(s)=E_{ff,0}e^{-sW}.
$$
$T_s$ 在 $\ell^2(\pi)$ 上对称半正定，行和至多一。给已揭分量而不读其余图，下一跳仍按当前图的普通双无源律；若改在 $ff+0$ 上取首碰，未触源的权为余图普通两点。因此 $L(s)=E\langle\mathbf1,T_s\mathbf1\rangle_\pi$。这里初始并预先固定的钟率与[每跳重算的半方差时钟](vacuum-erasure-magnetic-time.md)不同。

一访给 $u_s$ 的条件漂移为 $-T_su_s$。令 $e_s=u_s-c_s\mathbf1$，其漂移准确为 $-(T_s+c_s I)e_s$。平方跳长的条件率是
$$
  \mathcal N(H_s)=\frac1V\sum_{x,y}a_xa_y
          E_{00,H_s}[G_{H_s}(x,Y)-G_{H_s-C_y}(x,Y)]^2 .
$$
所有钟率和内积保持初始值。在每一余图用 (2) 和未归一负四阶的增键单调性，得 $\mathcal N(H_s)\le \Lambda_0$。记 $E_s=E\|e_s\|_\pi^2$。取迹与条件漂移分别给
$$
 \begin{split}
 E_s'&=-2E\langle e_s,(T_s+c_s I)e_s\rangle_\pi+E\mathcal N(H_s),\\
 c_s-L(s)&=\frac1{(1+s)^2}\int_0^s(1+t)^2E_t\,dt
 \le \frac{(1+s)^4-1-4s}{12(1+s)^2}\Lambda_0 .                    \tag{4}
 \end{split}
$$
因为 $L'(s)=-E\|u_s\|^2_\pi$、$c'_s=-c_s^2$，给出第二行等式。由 $T_s\succeq0$ 积分第一行，有 $E_s\le\Lambda_0[(1+s)^3-1]/[3(1+s)^2]$，得上盖。

反向对每张剩余图写 $D_s=-\kappa_{4,H_s}(Y)$、$V_s=G_{H_s}(Y,Y)$。沿余图实际取 [单根占站证明 (4)](critical-vacuum-root-radius.md) 的 $H_y(C)=\sum_{x\in C} f_x/G_{H_s}(y,x)$。其未偏二矩至多 $2V_s$，故由 $D_s/2\le\sum_y f_y E_{00,H_s}[Q_C H_y]$ 及 Cauchy，有 $\sum_y a_y E Q_C^2\ge D_s^2/(8V_s V)$，这里以原 $F_y$ 作次一因子权。配合 (3) 证明中的平方损比较便有 $\mathcal N(H_s)\ge D_s^2/(8V^4)$。删尽时取零。固定钟率至多是已揭图上重算的 $f_y/G_{H_s}(y,Y)$，而每次删除的负四阶损非负。故由重算钟的生成元式 (2)，现在也有 $E D_s\ge e^{-4s}D$。再由 $0\preceq T_s\preceq I$ 及 Jensen，$E_s'\ge-4E_s+e^{-8s}d^2/8$，于是
$$
 E_s\ge \frac{d^2}{32}e^{-4s}(1-e^{-4s}),\qquad
 c_s-L(s)\ge\frac{d^2}{32(1+s)^2}
           \int_0^s(1+t)^2e^{-4t}(1-e^{-4t})\,dt .                 \tag{5}
$$
固定任一 $s>0$，只测初始普通磁根的 $e^{-sW}$ 就能给原四阶的上盖。原四阶反过来控制同一读数，还需磁端分布在空间上分散。独立无键的单位自旋给 $W=1$，即说明这个空间条件的作用。

## 三维真体窗中可以到达的短根尾

取 $Y=\sum_{Q_R}\sigma_x$。在 $u_j/j^{3/2}$ 的前缀纪录，或 $q(j)\asymp j^{-3/2}[\log(2+j)]^\alpha$、$\alpha\ge0$ 的支，均有 $u_r/u_R\lesssim(r/R)^{3/2}$、$q(r)/h_R\lesssim(R/r)^{3/2}$ 于 $1\le r\le R$。分开 $|x-y|_\infty\le r$ 与其余项，(3) 给 $\Lambda_0\lesssim u_r/u_R+d\,q(r)/h_R\lesssim\sqrt d$，取 $r\asymp R d^{1/3}$。在剩余平方边际 $d=R^{-o(1)}$ 已使所用 $r$ 发散。在这些尺度，$d\to0$ 时普通磁根 $W$ 依分布趋于均值一的指数律；由 (5)，$d$ 若保住正常数，在每个固定正参数的 Laplace 变换就有严格差额。两端均在原体窗中按实际零场两点抽取。

还可同时增加 $s$。在第一行 (4) 的近对噪声中保留真实的 $u_t(x)u_t(y)$，由 (2) 的余图 $U_{xy}\le2G_{H_t}(x,Y)G_{H_t}(y,Y)$，以及近距 $T_t$ 矩阵的 $\ell^2(\pi)$ 算子范数至多 $C u_r/u_R$，得到
$$
 E\mathcal N(H_t)\le C\!\left[\frac{u_r}{u_R}E\|u_t\|_\pi^2
                                   +d\,\frac{q(r)}{h_R}\right].
$$
这里使用近距矩阵非负、可逆且最大行和受控；即使截近后不再半正定，Schur 上盖仍成立。$-L'(t)=E[W e^{-tW}]\le C(1+t)^{-2}$，因为 (4) 先给 $L(t/2)\le(1+t/2)^{-1}$，小剂量直接用 $EW=1$。取 $(r/R)^{3/2}\asymp(1+t)\sqrt d\le1$。故 $E\mathcal N(H_t)\le C\sqrt d/(1+t)$，再积分 (4) 给
$$
 E_t\le C\sqrt d,\qquad
 0\le(1+t)^{-1}-L(t)\le C\sqrt d\,t^2/(1+t)
                   \qquad(0\le t\le c\,d^{-1/2}).                   \tag{6}
$$
特别在 $1\le s\le c_1d^{-1/4}$（固定 $c_1>0$ 取小），任一体内固定正份额的锚窗 $A$ 都能给出
$$
 P_{ff,0}\{x\in A,\ |x-y|_\infty\ge c_2 R s^{-2/3},
                     \ |K\cap Q_R|\le C_2 u_R/s\}\ge c_3/s.          \tag{7}
$$
常数可依锚窗份额。确实 $E_{xf,0}e^{-sW}=E u_s(x)$，由 (6) 和 Jensen，该量在 $\pi$ 上距 $(1+s)^{-1}$ 的均方误差至多 $C\sqrt d$。故在 $A$ 上的未归一积分至少 $c_A/s$；$c_1$ 可依 $c_A$ 取小。$W>C_2'/s$ 的这笔积分至多 $e^{-C_2'/2} L(s/2)$。至 $|x-y|_\infty<c_2 R s^{-2/3}$ 的端点总率至多 $C_A c_2^{3/2}/s$。两者均能吸收，余下记录的普通概率不小于其加权质量，且 $F_z\asymp u_R$ 于整个窗。这证明 (7)。取 $A$ 在深处时，原一色源已有一段跨过所示格距的真实路径，其在 $Q_R$ 内使用的站数受同一上盖。这个短根频率是待与三维原路径的独立下尾上盖所比较的量；在 $R s^{-2/3}$ 的尺度，站数门槛仍有 $u_R/s$。
