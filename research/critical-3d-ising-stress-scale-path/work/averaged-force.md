# 平移接触力的磁梯度平均及其精确方差阶

取真正原临界 Ising 律的单站条件因子
$$
     B_x=(\sigma_x-m_x)/(1-m_x^2),\qquad
     m_x=\tanh(\beta_c\sum_{z\sim x}\sigma_z).
$$
原条件积分给 $\langle B_x(A+\sigma_x C)\mid\sigma_{x^c}\rangle=C$。在这个等式中可用一圈许多磁格点的平均差分代替一格中心差。其普通方差由原磁化率上下同时控制，还保留重叠磁窗的全阶接触。

## 同一原层的收缩平均

取固定光滑径向 $\psi\ge0$，支撑在 $1/2<|z|<1$ 且非零。令
$$
 K(z)=-z_\nu\psi(z),\qquad a_m(v)=c_m m^{-4}K(v/m),\qquad
 D_x=\sum_v a_m(v)\sigma_{x+v}.
$$
选 $c_m>0$ 使 $\sum_v v_i a_m(v)=-\delta_{i\nu}$。由立方对称及 Riemann 和，所有充分大 $m$ 都可这样取，$c_m$ 有正有限极限。核为奇，在中心完整最近邻星外，$\sum|a_m|\le C/m$。取 $J_m(h)=\sum_x h(x/R) B_x D_x$。在 $A_R^2=R^3\chi_R$ 单位，任一固定阶普通紧支光滑磁积 $F=\prod_l X_R(f_l)$ 满足
$$
 \left|R\langle J_m(h) F\rangle-
     \sum_l\left\langle X_R(\partial_\nu(h f_l))
                     \prod_{k\ne l}X_R(f_k)\right\rangle\right|
       \le C\left[(m/R)^2+R/(m\chi_R)\right],\quad m=o(R).              \tag{1}
$$
按[原单站条件接触公式](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md)，一次命中 $x$ 的项付 $f_l(x/R)D_x/A_R$；把其余磁腿补回及所有重复命中每站至多 $C A_R^{-2}/m$，因 $\|D_x\|_\infty\le C/m$ 及共同磁矩界。和后给第二项。一次命中项中把偏移 $v$ 移到 $hf_l$，奇性与精确一次矩给导数；三阶 Taylor 余项乘 $R$ 至多 $Cm^2/R^2$。原磁正包络传递系数误差。证明允许 $m$ 随 $R$ 任意缓慢逼近其物理上限，只要求 $m/R\to0$。整个向量位移可逐分量相加。

## 原态方差的上下界

写 $v_m=\mathbb E D_0^2$。对充分大 $m$ 和任意有限实系数 $h_x$，原律有与格距、系数无关的双边估计
$$
  c v_m \sum_xh_x^2\;\le\;
  \operatorname{Var}\!\left(\sum_xh_x B_xD_x\right)
                   \;\le\; C v_m\sum_xh_x^2,\qquad
                  v_m\asymp\chi_m/m^5.                                 \tag{2}
$$
对非近邻 $x\ne y$，精确条件积分两次给
$$
              \langle B_xD_x B_yD_y\rangle=a_m(x-y)a_m(y-x).
$$
确实 $B_y$ 不读 $x$，故第一次积分给 $a_m(x-y)\langle D_xB_y\rangle$，第二次再提取线性系数。不必将依赖邻域面积计作相关数。近邻与对角由有限能量、Cauchy–Schwarz 给 $Cv_m$。在全格协方差二次型上有 $\operatorname{Var}\sum a_v\sigma_v\ge c\sum a_v^2$：在黑白两色中保留系数平方和较大的独立色，对另一色条件化，使用各单点条件方差的统一下界。故非近邻核的每行绝对和 $\le\sum a_m^2\le C v_m$。这给 (2) 上界，甚至对任意有限确定系数成立。

为得下界，取七点星 $T_x=\{x,x\pm e_i,1\le i\le3\}$，置
$$
        Y_x=2^{-7}\prod_{z\in T_x}\sigma_z/
                          \mathbb P(\sigma_{T_x}\mid\sigma_{T_x^c}),
               \qquad W_x=D_xY_x .
$$
$Y_x$ 一致有界，条件插入提取整颗星的 Walsh 系数。[格室力](cell-force.md)对一格方向差使用六点星；这里 $D_x$ 完全在星外，故用七点。$B_x=\sigma_x\cosh^2(\beta_c\sum_{z\sim x}\sigma_z)-\tfrac12\sinh(2\beta_c\sum_{z\sim x}\sigma_z)$ 的最高七点系数为 $b_* =\sinh^6(2\beta_c)/2>0$。其它锚 $y\ne x$ 的最近邻星与 $T_x$ 至多共两点，乘一条线性腿 $D_y$ 仍不能含完整 $T_x$。因此
$$
       \langle W_x\sum_y h_y B_yD_y\rangle=b_* h_x v_m,
                         \qquad \mathbb E W_x^2\le C v_m .
$$
若两锚相隔超过固定格距，则 $Y_y$ 不读 $T_x$，而 $D_y$ 在 $T_x$ 至多一次；给 $T_x^c$ 后仍被整星系数严格消去，得 $W_x,W_y$ 正交。按固定格距作有限染色，在 $\sum h_x^2$ 最大的一色用 Bessel 不等式，即得下界。此处低次磁矩也可不见这些体噪声：若外磁积少于七腿，$\langle W_x F\rangle=0$。

最后 $v_m=c_m^2\chi_m m^{-5}\mathbb E X_m(K)^2$ 为恒等式。最后因子上下均匀：上界由基础磁窗控制。若有趋零子列，将锐盒单位换成可比较的单窗单位，再用[原磁紧性与固定矩收敛](../input/foundation.md)抽取实际非零切线。其协方差为白接触与正 Yukawa 混合的和，至少一项非零；每个非零紧支光滑 $K$ 的方差严格正（两种传播子的 Fourier 密度均在几乎处处严格正）。矛盾。比较单位仅用于正下界，未将振幅认成相等。

对非零固定宏观权，(2) 给**未乘 $R$ 的**方差阶 $R^3\chi_m/m^5$。特别取 $m=\lfloor R/\log(2+R)\rfloor$，由原红外上界 $\chi_m\le C m^2$，未放大方差至多 $C\log^3(2+R)$，而 (1) 对全部固定阶、含重叠窗仍给消失误差。Ward 单位的方差须再乘 $R^2$。这比只投影一格差的近面积估计进一步削减了噪声，改动是确切地将磁梯度换成了半径 $m$ 的平均。对任何读数避开 $x$ 的外磁源，$B_xD_x$ 的一次读数仍逐锚为零。因此方差压低后保留的是原接触力；在实际源外用 $\operatorname{sym}\nabla h$ 测出局部通量的困难仍在。
