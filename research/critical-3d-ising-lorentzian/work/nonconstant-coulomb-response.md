# 轴向振幅可趋零时的径向接通与实时间融合

令 $q(r)=G(re_1)$、$\Lambda_r=1+\sum_{j=1}^r q(j)$。在精确临界三维最近邻无限自由态，先假设各充分大尺度都满足 $q(r)\ge c\chi_r/r^3$。对固定不同根 $a,c$（也允许随尺度移动），设 $r=\max(2,1+|a-c|_\infty)$、$R=\min(|b-c|_\infty,|d-c|_\infty)$，且 $r\le R/8$。在配对 $ab\mid cd$ 的原两有源电流中记真实四端接通率为 $p$。则
$$
 \begin{aligned}
 \Theta(r,R)&=\sum_{i=r}^{\lfloor R/4\rfloor}\frac{q(i)}{\Lambda_i},\\
             1-p&\le C\,[1+\Theta(r,R)]^{-1/2},\qquad
                    p\ge c'\frac{\Theta(r,R)}{1+\Theta(r,R)} . \tag{1}
 \end{aligned}
$$
两端常数依赖二点与易感率的比较常数。$\Theta$ 与 $\log(\Lambda_{\lfloor R/4\rfloor}/\Lambda_{r-1})$ 上下可比。因三维红外界给 $\Lambda_R-\Lambda_{\lfloor R/4\rfloor}\le C$，若 $\Lambda_R\to\infty$ 且 $\Lambda_{r-1}/\Lambda_R\to0$，则 $p\to1$。这里估计的是未增广的两电流概率。

## 选取适于原二点的径向权

MMS、假设及滑动红外界给 $c\chi_s/s^3\le q(s)\le C\chi_s/s^3$，从而
$$
 q(j)\le C(i/j)q(i)\quad(j\ge i\ge1),\qquad
       q(\lfloor s/4\rfloor)\le C q(3s).
$$
后式也直接来自 $\chi_{\lfloor s/4\rfloor}\le\chi_{3s}$。所以 $G(z)$ 在每个固定比的穿孔环与同阶轴向二点可比，并有 $|\nabla G(z)|\le C G(z)/|z|$。[滑动红外界，定理 5.6 与格点梯度](https://arxiv.org/html/1912.07973v4#S5)

把 $c$ 平移至零，在红色原生奇边源路径经过的第 $i$ 层选 $z_i$。冻结红路径，独立用蓝色 $0d$ 电流加真空的源分量 $K$ 查询，令 $p_i=P(z_i\in K)$。由一访换源，$p_i=G(z_i)G(d-z_i)/G(d)\asymp q(i)$。用 $X=\sum_i\Lambda_i^{-1}{\bf1}_{z_i\in K}$，于是 $EX\asymp\Theta$。当 $i\le j<2i$，两访上界至多 $Cq(i)q(j-i)$，这里 $q(0)=1$，且 $\Lambda_j\ge\Lambda_i$。近对全部贡献至多 $C\sum_i q(i)\Lambda_i^{-2}\sum_{k\le i}q(k)\le C\Theta$。当 $j\ge2i$，在两种访问顺序中用相对梯度及 $q(j)/q(i)\le Ci/j$，得协方差至多 $C(i/j)p_i p_j$。具体，第一种顺序除以 $p_i p_j$ 后有 $G(z_j-z_i)G(d)/(G(z_j)G(d-z_i))\le1+Ci/j$；另一种顺序至多 $Ci/j$。用 $i q(i)\le\Lambda_i$，每行累积的额外因子 $(1/j)\sum_{i\le j/2} i q(i)/\Lambda_i$ 有共同上界。因此 $\operatorname{Var}X\le C\Theta$。先用 Cauchy–Schwarz 下界命中率，再用 $1-h\ge(1-p)^2$ 从单侧查询率 $h$ 转回原四端概率，就得到 (1)。[一访、两访及真实源比较](native-ray-recurrence.md)

若 $q(r)\sim c/[r(\log r)^\alpha]$，$0\le\alpha<1$，则在 $r\le R^\theta$、$0<\theta<1$ 时，$\Theta$ 的下极限至少为 $(1-\alpha)\log(1/\theta)$。若 $\alpha=1$，相应尺度为 $r\le\exp[(\log R)^\theta]$，下极限至少为 $\log(1/\theta)$。这些计算用 $\Lambda_r$ 的积分渐近，且 $q(i)/\Lambda_i\to0$。固定宏观距离比仍不能使 (1) 的下界成为常数。

## 单份原场的正时间读数

再设 $q(r)=r^{-1}\ell(r)$，$\ell$ 是正慢变函数，且 $\sum q(r)=\infty$。前节所需 $q(r)\ge c\chi_r/r^3$ 由 MMS 及 Karamata 求和给出。协方差的径向极限定理、离对角紧性与 $q(\lfloor tR\rfloor)/q(R)\to t^{-1}$ 给
$$
                    \frac{G(\lfloor Rv\rfloor)}{q(R)}
                         \longrightarrow \frac1{|v|_2}
$$
在穿孔紧集上一致。局部 Potter 上界排除三维接触。这些都是原二点的结论。[原最近邻协方差的径向性](positive-shell-jump.md)

选三枚分离横向小盘支撑上的非负非零 $f,g,h$ 和预定正时间开窗 $I$，使 $x\in\operatorname{supp}f,y\in\operatorname{supp}g,z\in\operatorname{supp}h$ 满足 $|x-y|<s<|x-z|$，$s\in\bar I$，且两边有固定余量。取 $k_R=|v_R|_\infty\ge1$，$v_R$ 在空间平面，满足 $\Lambda_{k_R}/\Lambda_R\to0$ 且 $k_R=o(R)$。$k_R$ 可以趋于无穷。在格点上定义
$$
 A_R(g)=\frac{\sum_y g(y/R)\sigma_y}{R^2\sqrt{q(R)}},\qquad
 F_R=\frac{\sum_x f(x/R)[\sigma_x\sigma_{x+v_R}-G((0,v_R))]}{R^2q(R)},
 \qquad B_R=A_R(g)A_R(h)-\omega(A_R(g)A_R(h)).
$$
这两种规范分别对应单次与两次磁化插入，且与题面的切片规范及其平方仅差有正极限的标量。时间演化取原 $RH$。以 $W_R^{\rm pair}$ 记 $\omega(B_R(s)F_R)$ 的两项实际二点跨组 Wick 配对，对每枚非零 $0\le\varphi\in C_c^\infty(I)$ 有
$$
 \lim_R\int\varphi(s)
  \left[\frac{\omega([B_R(s),F_R])}{2i}-\operatorname{Im}W_R^{\rm pair}(s)\right]\,ds
 =2\int\frac{\varphi(s)f(x)g(y)h(z)\,ds\,d^2x\,d^2y\,d^2z}
 {\sqrt{s^2-|x-y|^2}\sqrt{|x-z|^2-s^2}}>0. \tag{2}
$$
因此即使 $\ell(R)\to0$，在原方差尺度上仍能读出这个融合信号。近端两枚自旋在放缩坐标中重合。

说明为何允许 $\ell$ 变化。对任意固定 $0<\nu<1/2$，在所需的固定倍数范围内 $G(z)/q(R)\le C_\nu[R/(1+|z|)]^{1+\nu}$。令 $Y_R=F_R\Omega$。在 $n/R\to t>0$ 的热时间，(1) 对每个四标记的两种远近配对使真实避让率一致趋零，因为 $\Lambda_{c_t R}/\Lambda_R\to1$。交叉 Wick 积有界；于是 $\langle Y_R,e^{-nH}Y_R\rangle\to0$。远端的 $B_R\Omega$ 有一致范数，由二维平面一次核的可积上界和四矩界得到。为控制未截断的高能，用真实协方差的交叉两腿上盖和上述 Potter 界。在 $n=\lceil R/L\rceil$、$1\le L\le R$ 时，归一的平面位移和至多
$$
 C_\nu R^{2\nu}\sup_{u\in\mathbb Z^2}
                 \sum_{|z|\le CR}[(1+n)^2+|z+u|^2]^{-1-\nu}
      \le C_\nu(1+L)^{2\nu}.
$$
若 $L>R$ 取 $n=0$，仍得相同上界。错位配对的两个核先用 Cauchy–Schwarz，若跨距超过 $CR$ 则用固定倍数的 MMS 上界。由谱正性，这也上盖 $[0,L]$ 上的原近源谱质量。Wick 的双副本张量近向量有相同的预算，故快降时间 Fourier 测试一致控制全部高能尾。剩下两个二点配对在固定正热时间由上面的 Coulomb 核与黎曼和识别。Laplace 唯一性和严格避开光锥的边值给 (2)。这沿用正 Coulomb 振幅情形的原转移构造，去掉了其归一化对非零剩余振幅的要求。[实时间次序、张量积和边值证明](fused-retarded-observable.md)
