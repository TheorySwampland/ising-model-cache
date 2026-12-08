# 用单站热浴的两时二点响应控制静态 Binder 缺口

固定非负入口窗 $\psi\in C_c^\infty(D)$ 与一个有界立方 $D$，$\Lambda=RD\cap\mathbb Z^3$。设 $X_R(f)=b_R\sum_{x\in\Lambda} f_x\sigma_x$，$\psi_x=\psi(x/R)$，$E X_R(\psi)^2=1$，$B_R=3-E X_R(\psi)^4$。场的静态律始终是原三维最近邻零场临界无限体积态在 $\Lambda$ 上的边缘。以下动态观测只需平衡态下一枚线性源在两个时刻的协方差。它的线性基准可由静态二点矩阵与单站更新率精确求出。

在 $\Lambda$ 上使每站以速率一按其**边缘律的单站条件分布**重抽，记可逆生成元为 $L$。内点条件均值恰为 $m_x=\tanh(\beta_c\sum_{y\sim x}\sigma_y)$。边点使用真实边缘的条件均值 $m_x=E[\sigma_x\mid\sigma_{\Lambda\setminus\{x\}}]$；这避免冻结盒外自旋在时间协方差中制造静止分量。置 $V_x=1-m_x^2$、$v_x=EV_x$，$v$ 为内点的共同值。有限能量给所有 $v_x$ 以共同正下界。定义
$$
 (f,h)_R=R^{-3}\sum_{x\in\Lambda} f_x h_x,\qquad
 C_R=R^3b_R^2\big(G(x-y)\big)_{x,y\in\Lambda},\qquad
 T_R=(vR^3b_R^2)^{-1}\asymp\chi_R .
$$
固定 $s>0$，取 $g_x=(v/v_x)(C_R\psi)_x$，$S=X_R(\psi)+s X_R(g)$。以 $(\sigma(t))$ 记上述平衡态链，定义
$$
 J_R(s)=\int_0^\infty e^{-st}E[S(\sigma(0)) S(\sigma(T_Rt))]dt
             -\big(s(g,C_Rg)_R+((v_x/v)g,g)_R\big).                 \tag{1}
$$
对于所有充分晚的 $R$，有 $J_R(s)\ge c_{s,D,\psi} B_R^2$。特别在[固定纯幂的无平方和逃逸列](pure-power-bubble-threshold.md)上，若接入原四电流反泡下界，$J_R(s)$ 一致离开零。若 $J_R(s)\to0$，则同列全部入口方差归一的场切线高斯。式 (1) 使用真实临界边缘与其明确定义的有限状态动力学。

## 线性试探的精确极值

令 $\mathcal E(F,H)=T_R\langle F,-LH\rangle$，$\langle\cdot,\cdot\rangle$ 为真实边缘的 $L^2$ 内积。单站重抽给
$$
 \mathcal E(X_R(f),X_R(h))=((v_x/v)f,h)_R,qquad
 E[X_R(f)X_R(h)]=(f,C_Rh)_R .
$$
故 $X_R(g)$ 正好最大化 $2E[SF]-sE[F^2]-\mathcal E(F,F)$ 在所有线性 $F$ 上的值，该值即 (1) 括号内的量。在所有可测 $F$ 上取极值则为 (1) 的 Laplace 积分，这是正算子 $s-T_RL$ 的平方配方。因而 $J_R(s)\ge0$。若把有限维边缘换成具有同一正定协方差的高斯向量，并以它自己的条件均值和条件方差作相同校准，单站条件均值线性，整个线性子空间在该生成元下不变；上述两个极值完全相等。

写 $F=X_R(\psi)^3$。从线性最优值再沿 $F$ 作一维优化，得
$$
 J_R(s)\ge
 \frac{|E X_R(\psi)^4-\mathcal E(X_R(g),X_R(\psi)^3)|^2}
      {sE X_R(\psi)^6+\mathcal E(X_R(\psi)^3,X_R(\psi)^3)}.         \tag{2}
$$
分母一致有界。具体地，令 $w_x=b_R\psi_x$，$U_x=X_R(\psi)-w_x\sigma_x$；更新 $x$ 时 $F$ 的两个可能值的半差为 $w_x(3U_x^2+w_x^2)$。用 $V_x\le1$，$EU_x^4\le C$ 以及 $T_Rb_R^2\sum\psi_x^2\le C$ 即得。六阶矩由 Wick 上界控制。

## 最近邻条件方差只产生一个二点量级的误差

有
$$
 \mathcal E(X_R(g),X_R(\psi)^3)
      =(vR^3)^{-1}\sum_x g_x\psi_x E[V_x(3U_x^2+w_x^2)]
      =3+O(\chi_R/R^3).                                               \tag{3}
$$
只有 $\psi_x\ne0$ 的内点参与。$V_x$ 是六个邻点的有界偶函数，因而有固定有限的偶单项式展开。对任何这样的非空偶指标集 $A$，当 $y,z$ 互异且均在 $A$ 外时，电流交换给
$$
 0\le \operatorname{Cov}(\sigma_A,\sigma_y\sigma_z)
 \le C\sum_{i,j\in A}G(i-y)G(j-z).
$$
事实上在源为 $A\cup\{y,z\}$ 与空源的双电流中，协方差对应无法分出源 $\{y,z\}$ 的事件，此时 $y$ 的连通分量包含 $A$ 的某点 $i$。对连接 $y\leftrightarrow i$ 交换，所得权为 $G(i-y)\langle\sigma_{A\setminus\{i\}}\sigma_z\rangle$；Wick 上界中 $z$ 必再连到 $A$ 中一点。若 $y$ 或 $z$ 在 $A$，用 $G(i-i)=1$ 及消去重复自旋后的同一 Wick 界；$y=z$ 的协方差为零。常数只依赖局部指标个数。于是
$$
  |\operatorname{Cov}(V_x,X_R(\psi)^2)|\le C b_R^2 \chi_{C_D R}^2
                \le C_D\chi_R/R^3 .
$$
同理 $V_x\sigma_x$ 的展开只含局部奇单项式，给 $|E[V_x\sigma_x X_R(\psi)]|\le C b_R\chi_R$，换 $X_R(\psi)^2$ 为 $U_x^2$ 的误差为 $O(b_R^2\chi_R+b_R^2)$。最后 $g$ 非负且一致有界，由 $R^3 b_R^2\chi_{C_D R}\le C_D$ 及有限能量得出。$R^{-3}\sum_x g_x\psi_x v_x/v=(C_R\psi,\psi)_R=1$ 给出 (3) 的首项。以上使用真正最近邻条件函数的有限支撑；一般长程模型的单站条件方差不具有这个六邻点展开。

还可以在全宽度上将 (3) 的误差吸收到 $B_R$ 中。置 $Z_R=\chi_R/R^{3/2}$、$h_R=\|\psi\|_\infty b_R/\sqrt{B_R}$。由[正源压强与临界等温线比较](majority-decay-exponent.md)，$h_R\le C/\chi_R\to0$ 且 $m(h_R)/h_R^{1/3}\gtrsim(Z_R^2/B_R)^{1/3}$。代入 $b_R\asymp R^{-9/4} Z_R^{-1/2}$ 得
$$
                \frac{\chi_R}{R^3B_R}\ \lesssim\ m(h_R)^2\to0 .        \tag{4}
$$
末步是原三维最近邻临界磁化连续性。因此即使原窗非常接近高斯，近邻条件方差的修正仍是 $o(B_R)$。把 (3)、(4) 代入 (2) 即得所称 $J_R(s)\gtrsim B_R^2$。高斯切线的判断用入口正窗的现有四阶判据。

## 多项式接近线性极值时的严格指数

若某列 $R_j\to\infty$ 满足 $J_{R_j}(s)\le C R_j^{-2d}$，$d>0$，则同列 $B_{R_j}\lesssim R_j^{-d}$。采用仓内的[全宽度边际增益](../../critical-3d-ising-uniqueness-source-flow/work/all-scale-marginal-amplitude.md)，$Z_R\to\infty$；(4) 因此要求 $d<3/2$。轴向下指数满足
$$
                  p_*\le1+\frac{9-2d}{18+2d}<3/2 .                    \tag{5}
$$
同一公式直接适用于任意给出 $B_{R_j}\lesssim R_j^{-d}$ 的静态记录。为证 (5)，写 $k=4d/(27-6d)$。上述等温线界给 $m(h_R)/h_R^{1/3}\gtrsim R^{d/3}Z_R^{2/3}$，而
$$
 h_R^{-k}\lesssim R^{(9/4-d/2)k} Z_R^{k/2}
                 = R^{d/3}Z_R^{k/2}.
$$
$k/2\le2/3$，故磁化下指数 $a_M=\liminf_{h\downarrow0}\log m(h)/\log h$ 至多 $1/3-k$。对 $p_*>9/7$ 使用前引 Aizenman–Fernández 比较 $a_M\ge(7p_*-9)/(9p_*-9)$，解得 (5)；$p_*\le9/7$ 时因 $d<3/2$ 亦满足。

于是 $p_*=3/2$ 时，对每个 $\epsilon>0$ 都有 $R^\epsilon J_R(s)\to\infty$。另一方面，一旦在任意子列上出现固定幂级的极值饱和，(5) 给出的 $p_*<3/2$ 使 $\chi_r/r^{3/2+\eta}$ 对某个 $\eta>0$ 无界。取刷新此前最大值的宽度，就有 $\chi_l/\chi_r\le(l/r)^{3/2+\eta}$，$1\le l\le r$。壳求和使 $r^3\mathcal B_r/\chi_r^2$ 一致有界；采用仓内尚待独立复核的[原四点反泡下界及其输入](participation-ratio.md)，这批宽度的 $B_r$ 及 $J_r(s)$ 都有共同正下界。因此一条幂级饱和列同时预言另一条保持固定正差的真实宽度列。本判据尚未确定实际模型是否有饱和列。
