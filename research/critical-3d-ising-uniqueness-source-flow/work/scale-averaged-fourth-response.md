# 多尺度磁化的特征函数与单尺度高斯切线

取同一份三维临界无限自由态自旋。令 $U_j=X_{2^{-j}}(\psi)$，其均值为零、方差为一。$I=[m,m+N-1]\cap\mathbb Z$ 为连续二幂尺度，$m\ge0$。记
$$
 S_I=\sum_{j\in I}U_j,\qquad W_I=\mathbb E S_I^2,\qquad T_I=S_I/\sqrt{W_I},
 \qquad d_j=3-\mathbb E U_j^4 .
$$
所有交叉项都取自同一配置。令 $a_I=N^{-1}\sum_{j\in I}d_j$。当 $N$ 足够大时特征函数在频率一为正，而且
$$
 L_I=N[-\log\mathbb E\cos T_I-1/2],\qquad
 c\,a_I\le L_I\le C\,a_I(1+\log_+(1/a_I))^3.                 \tag{1}
$$
右端在零点按连续性赋值。常数对起始尺度统一。于是原题面有高斯全场切线，**当且仅当**存在 $m_i\to\infty,\ N_i\to\infty$ 使 $L_{[m_i,m_i+N_i-1]}\to0$。这个判据允许协方差随子列改变。

## 两个不同尺度的磁化

写 $G(x)=\langle\sigma_0\sigma_x\rangle$，$\chi_r=\sum_{|x|_\infty\le r}G(x)$，$H(s)=\widehat G(se_1)$。对 $1\le r\le R$，$\chi_R/\chi_r\le C(R/r)^2$ 由 $\chi_R\asymp H(1/R)$ 和轴上的滑动红外界得到。题面的窗方差为 $\asymp r^3\chi_r$。两个紧支窗在同一中心时，原格协方差的未归一分子至多 $C r^3\chi_{C R}$，只需对小窗内每个点求大窗那一行之和。故
$$
 0\le C_{ij}:=\mathbb E U_iU_j\le C2^{-|i-j|/2},\qquad N\le W_I\le CN.       \tag{2}
$$
同一上盖适于任意两个固定有界紧支窗按各自半径用题面的 $b$ 归一，取绝对权即可。[轴谱和盒磁化率的比较](relative-momentum-profile.md) · [固定窗归一及矩接口](../input/foundation.md)

## 四源的尺度求和

令 $B(P,Q,H,J)=-\kappa_4(P,Q,H,J)$。对非负自旋线性组合，逐格换源恒等式给出 $0\le B(P,Q,H,J)\le 2\,\mathbb E(PJ)\,\mathbb E(QH)$。确切的右边还乘着两份相应有源电流并图的四端接通概率，再按各端权求和。对有重复的形式端点，该上盖也成立，可直接用自旋平方为一或用[叶自旋](gaussian-orbit-isolation.md#逐格-wick-配对的旁观者)。另一方面，
$$
 B(P_1,P_2,P_3,P_4)\le\prod_{\ell=1}^4 B(P_\ell,P_\ell,P_\ell,P_\ell)^{1/4}.   \tag{3}
$$
事实上对非负 $H,J$，零场使 $\operatorname{Cov}_h(H,J)$ 在任意实磁场方向取极大，故 $B(v,v,H,J)\ge0$。先分别对两对槽使用半正定形式的 Cauchy–Schwarz 得到四项 $B(P_i,P_i,P_j,P_j)$ 的四次根之积。对两种源 $P,Q$，再用 $B(P,P,Q,Q)^2\le B(P,P,P,Q)B(P,Q,Q,Q)$，以及 $B(P,P,P,Q)^2\le B(P^4)B(P,P,Q,Q)$ 和交换后的式子，就得 (3)。这里 $B(P^4)$ 简记对角值。有限体积的界取自由热力学极限即保持。[四端换源，定理 4.3](https://arxiv.org/html/2509.02850v1#S4.SS3) · [Ding–Song–Sun，推论 1.3](https://arxiv.org/html/2107.09243v3#S1)

对 $i\le j\le k\le l$，(2) 给 $B(U_i,U_j,U_k,U_l)\le 2 C_{il} C_{jk}\le C2^{-(l-i)/2}$。固定起点与跨度 $b=l-i$，中间指标有 $O((1+b)^2)$ 种。故 $0\le B(S_I^4)\le CN$。对定量上盖取整数截断 $h\ge0$。跨度大于 $h$ 的贡献除以 $N$ 后至多 $C(1+h)^2 2^{-h/2}$。跨度至多 $h$ 时用 (3) 及算术几何均值界，每个指定指标在任一槽至多出现 $C(1+h)^3$ 次。因此
$$
 a_I\le B(S_I^4)/N
 \le C(1+h)^3a_I+C(1+h)^2 2^{-h/2}.                              \tag{4}
$$
下盖只保留四个槽同指标的项。若 $0<a_I<1$，可取 $h=\lceil 2\log_2(1/a_I)\rceil$；$a_I\ge1$ 用统一上盖。若 $a_I=0$，(3) 给全部四点为零。

## 在一个固定频率读首项

设 $\delta_I=B(T_I^4)=B(S_I^4)/W_I^2\le C/N$。$T_I$ 是单一非负格点源的磁化，其 Lee–Yang 乘积可写成
$$
 \log\mathbb E e^{zT_I}
 =g z^2/2+\sum_\ell \log(1+t_\ell z^2),\qquad
 g+2\sum t_\ell=1,\quad t_\ell\ge0,\quad 12\sum t_\ell^2=\delta_I .
$$
有限体积极限允许高根贡献 $g\ge0$。固定圆盘上 $\max t_\ell\le\sqrt{\delta_I/12}$，故对大 $N$ 可展开同一支对数，三次以上余项由 $C_z\sum t_\ell^3\le C_z\delta_I^{3/2}$ 控制。在 $z=i$ 实部有
$$
 -\log\mathbb E\cos T_I-1/2=\delta_I/24+O(\delta_I^{3/2}).
$$
各因子 $1-t_\ell$ 为正，且 $-\log(1-t_\ell)-t_\ell\ge t_\ell^2/2$。联系 (2)、(4) 即得 (1)。不放大时 $T_I$ 沿任意增长的长窗都趋于标准高斯，判据用的是乘以 $N$ 的修正项。[原正源的 Lee–Yang 坐标及有限根误差](../input/README.md#本路线原稿)

## 从一个窗回到场律

若 $L_{I_i}\to0$，则 $a_{I_i}\to0$，每个区间可选一点 $j_i$ 使 $d_{j_i}\le a_{I_i}$。由矩紧性，任何提取的场切线在 $\psi$ 上四阶缺口为零。任意光滑非负紧支测试可由有限个参考窗的正平移和支配，(3)、逐点正性与平移不变性使它的四阶缺口也为零。单源 Lee–Yang 乘积于是给每个正源高斯律。取正测试的正线性组合，用矩的多项式恒等式极化，继而取带号测试及 Schwartz 紧支逼近，便得全场高斯性。[修正的高斯检测及矩接口](../input/foundation.md#子列与矩)

反之，若沿实半径 $R_i$ 得到高斯切线，令 $j_i=\lfloor\log_2 R_i\rfloor$，提取使 $R_i/2^{j_i}$ 收敛。由归一化尺度流在紧倍率集的连续性，所得二幂切线仍高斯，任意固定步数的前移也仍高斯。因此 $d_{j_i+k}\to0$ 对每个固定 $k\ge0$ 成立；对角选取越来越长的连续窗使其中最大 $d$ 趋零，再用 (1)。区间上的正修正控制区间内的缺口平均值。即使有高斯切线，区间外仍可能出现非高斯尺度。同理，不存在高斯切线等价于存在 $c>0,m_0,N_0$ 使每个 $m\ge m_0,N\ge N_0$ 的区间均有 $L_I\ge c$。

## 对远尺度有符号外场的统一稳定性

(2) 对全特征响应还有一个适用于非零磁场的结论。固定有限体积、无量纲格点实磁场 $h,h'$ 及实线性观测 $X=\sum_x f_x\sigma_x$。在同一单调热浴耦合中，用 $h\wedge h'$ 和 $h\vee h'$ 的配置夹住两份自旋。坐标的期望绝对差至多两极端磁化之差。在线段上积分一阶磁化导数，Ding–Song–Sun 的任意磁场协方差上界遂给
$$
 W_1(\operatorname{Law}_h X,\operatorname{Law}_{h'} X)
 \le\sum_{x,y}|f_x|G(x-y)|h_y-h'_y| .                            \tag{5}
$$
这里可用无限体积零场自由态的 $G$ 支配有限自由盒的二点函数。对无限自由态的两份有限支撑外场倾斜，取盒极限即得 (5)。固定目标 $X=X_{2^{-j}}(f)$。若磁场之差是在 $|k-j|\ge L$ 的任意有限批二幂尺度上施加固定窗 $X_{2^{-k}}(\psi)$，每层系数绝对值至多 $Z$，则 (2)、(5) 给右边 $\le C_f Z 2^{-L/2}$。界与层数、符号及公共背景场大小无关，同样控制有界频率下目标特征函数的变化（乘以频率绝对值）。该界去掉了任意多远层磁场的影响。在一个固定倍率邻域内，原磁化场自身的尺度漂移仍须从模型估计。[任意磁场的协方差上盖](https://arxiv.org/html/2107.09243v3#S1)
