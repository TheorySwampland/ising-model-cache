# 一个均匀正场能否把原磁源响应局部化

固定 $h>0$，记无限体积均匀正场的磁化为 $m(h)$，截断二点函数为 $C_h(z)=\langle\sigma_0;\sigma_z\rangle_h\ge0$。定义
$$
 A_R(h)=R^3 b_R m(h),\qquad
 D_R(h)=\frac{1}{\chi_R}\sum_z C_h(z)\min(1,|z|_\infty/R).
$$
$D_R$ 允许先以非负级数定义。在每个正场下可用磁化率有限性；以下上界即使取扩展值也成立。$A_R$ 测量施加该场引起的归一化磁化；$D_R$ 测量该场下由不同物理位置承担的协方差。用同一个 $h$ 同时检验二者，保持原 $b_R$。

令 $L_R(f)=\log\mathbb E_0 e^{X_{1/R}(f)}$。对任一非负紧支光滑 $f$，有原格距的压力比较
$$
 \left|L_R(f)-\sum_x[P(h+b_R f(x/R))-P(h)]\right|
 \le C_f\,[A_R(h)+D_R(h)].                                               \tag{1}
$$
更进一步，若 $A_R,D_R\le1$，则对任一固定有符号紧支光滑探针 $f$ 及固定 $t$ 有
$$
 \left|\mathbb E_0e^{itX_{1/R}(f)}
 -\exp[-t^2\|f\|_2^2/(2\|\psi\|_2^2)]\right|
 \le C_{f,t}[A_R^{2/3}+D_R^{1/2}+R^{-1}].                               \tag{2}
$$
本节估计对任意真实格距成立，不假设均匀压力有幂律。各格距可自选 $h$。

## 与真正均匀的正场比较

记 $L_{R,h}(f)=\log\mathbb E_h e^{X_{1/R}(f)}$。在沿非负源从零到 $f$ 的插值中，添入均匀场 $h$ 使任一格点的磁化变化介于零与 $m(h)$ 之间。下界为 GKS，上界来自 GHS：在非负的已有源上沿整个均匀场插值时，每个协方差导数至多仅有该均匀背景时的相应导数。由有限自由盒取穷尽得
$$
 0\le L_{R,h}(tf)-L_R(tf)\le t b_R m(h)\sum_x f(x/R)\qquad(t\ge0). \tag{3}
$$
给定源位置 $x$，把不均匀场 $h+t b_R f(y/R)$ 沿直线改为处处等于 $h+t b_R f(x/R)$。整条路径在每个格点均不低于 $h$，GHS 使其协方差逐项至多 $C_h$（有限盒证后取极限时，可先只改有限区域的源，再让区域趋于全空间；均匀正场的连接函数可由相应无限态线性响应、可和性及 GHS 支配传极限）。磁化在 $x$ 的差至多
$$
 t b_R\sum_y C_h(y-x)|f(y/R)-f(x/R)|.
$$
乘以 $b_R f(x/R)$ 并在 $0\le t\le1$ 积分求和，利用 $|f(y/R)-f(x/R)|\le C_f\min(1,|y-x|/R)$、$b_R^2 R^3\asymp\chi_R^{-1}$，再用 (3) 即得 (1)。

## 分块与原窗校准

取立方体分区，边长为整数 $k$ 个格点，物理宽 $\delta=k/R\in[R^{-1},1]$。令 $f_i=f\,1_{Q_i}$。在 $h$ 背景下逐个加入非负源，GKS、GHS 及两次实源插值给出
$$
 0\le L_{R,h}(t f)-\sum_i L_{R,h}(t f_i)
 \le t^2 b_R^2 \sum_{i<j}\sum_{x\in Q_i,y\in Q_j} f(x/R) f(y/R) C_h(y-x).
$$
对给定位移 $z$，同一固定物理盒内跨越格胞面的起点数至多 $C_f R^3\min(1,|z|_\infty/k)$：若 $|z|<k$，只需数各轴每个胞面附近厚 $|z|$ 格层内的起点。由 (3) 对各个分源求和，回到零磁场，有
$$
 0\le L_R(t f)-\sum_iL_R(t f_i)
 \le C_f[t A_R+t^2 D_R/\delta].                                         \tag{4}
$$
下界在零外场由 FKG 得到。此处分块估计甚至只需在 $|z|\le C_f R$ 的范围内计算 $D_R$，因为两端均在源的固定物理支集内。

单个胞变量的原方差至多 $C_f\delta^3$，由非负关联、格点数 $k^3$、$\chi_{Ck}\le C\chi_R$ 与原窗归一化而来。记
$$
 v_{R,\delta}=\delta^{-3} b_R^2\operatorname{Var}_0\sum_{x\in Q_i}\sigma_x \le C .
$$
它不依赖 $i$。正源的 Lee–Yang 乘积给 $0\le t^2 V_i/2-L_R(t f_i)\le t^4 B_{i}/24$，其中 $B_i$ 是未除方差的四阶缺口且 $0\le B_i\le2 V_i^2$。求和四次余量至多 $C_f t^4\delta^3$。在每个胞内以角点测试值代替 $f$，该胞方差误差为 $O_f(\delta^4)$，由逐项乘积差 $O_f(\delta)$ 乘胞方差界即可，全部胞总误差为 $O_f(\delta)$。角点 Riemann 和给出 $\sum_i V_i=v_{R,\delta}\int f^2+O_f(\delta)$。因此
$$
 \left| L_R(tf)-\tfrac12 t^2 v_{R,\delta}\int f^2\right|
 \le C_f[t A_R+t^2(D_R/\delta+\delta)+t^4\delta^3].
$$
整源的 Lee–Yang 二次近似另有统一的 $O_f(t^4)$ 代价。除以 $t^2$，取 $t=A_R^{1/3}$（为零时取极限），然后选格步 $k$ 使 $\delta$ 约为 $\sqrt{D_R}+1/R$，得
$$
 |V_R(f)-v_{R,\delta}\int f^2|
 \le C_f[A_R^{2/3}+\sqrt{D_R}+1/R].
$$
同一 $k$ 用于 $f=\psi$ 可由 $V_R(\psi)=1$ 校准 $v_{R,\delta}$。一般实光滑 $f$ 可写为两个非负紧支光滑源之差，对两者及其和使用此式极化即可恢复其方差。

高阶部分也可直接控制。对 $f=\psi$ 的原格胞分割，(4) 和各胞 Lee–Yang 余量给
$$
 \left|L_R(t\psi)-\tfrac12t^2\sum_i V_i\right|
 \le C[tA_R+t^2D_R/\delta+t^4\delta^3]\quad(t\ge0).
$$
取 $4L_R(\psi)-L_R(2\psi)$ 正好消去二次项。其 Lee–Yang 乘积中每项为 $4\log(1+\lambda)-\log(1+4\lambda)$，在 $0\le\lambda\le1/2$ 上至少为 $c\lambda^2$；故
$$
 B_R(\psi)\le C[A_R+D_R/\delta+\delta^3]\le C'[A_R+D_R^{3/4}+R^{-3}]
$$
（此处可单取 $\delta\asymp D_R^{1/4}+R^{-1}$）。结合本单元[单窗的全源特征函数估计](window-defect-propagation.md)和已校准的方差即得 (2)。

若在任何一列 $R\to\infty$ 上可选 $h_R$ 使 $A_R+D_R\to0$，则该列场律及全部混合矩趋于归一化白噪声。它与已证的无接触项非零切线不同，给出严格非唯一性。反之若某格距的 $B_R\ge d$，则任何试图以均匀小场将其局部化的选择都须支付 $A_R+D_R^{3/4}\ge c d-O(R^{-3})$。现有结果尚未认定临界原态出现低代价序列。

## 正场截断二点数据在低磁化代价下能改变多少

这里的 $D_R$ 只含连通协方差 $C_h$，恒定项 $m(h)^2$ 已去掉。另有反向的真实约束。取任一固定 $K>0$，若 $0<A_R(h)\le1/2$，则
$$
 0\le \frac{1}{\chi_R}\sum_{|z|_\infty\le K R}[G(z)-C_h(z)]
 \le C_K A_R(h)\sqrt{\log(e/A_R(h))}.                                 \tag{5}
$$
取固定非负光滑窗 $p$，在 $[-K-2,K+2]^3$ 上等于一，并令 $Y=X_{1/R}(p)$。统一均匀场 $h$ 与零场作单调耦合，写 $Y_h\ge Y_0$，则 $\mathbb E(Y_h-Y_0)=b_R m(h)\sum_x p(x/R)\le C_K A_R$。$Y_0$ 有共同高斯型尾界，$Y_h$ 的负尾由单调耦合支付，正尾用 GHS：对 $t\ge0$，$\partial_t^2\log\mathbb E_h e^{tY}\le V_0(Y)$，因而正向中心尾亦有一致高斯型上界。把 $Y_h+Y_0$ 截在 $L=C_K\sqrt{\log(e/A_R)}$ 的绝对值范围内，则
$$
 |\mathbb E(Y_h^2-Y_0^2)|\le L\mathbb E(Y_h-Y_0)+C_K A_R .
$$
后项用 Cauchy–Schwarz、二者一致四阶矩与尾概率，适当放大 $L$ 的系数即得。均值平方校正为 $O_K(A_R^2)$。原场的 GHS 不等式使 $G(z)-C_h(z)\ge0$ 逐项成立；在 $Y$ 的方差差中，对每个 $|z|_\infty\le K R$，至少 $c R^3$ 个起点使两端窗值同为一。由 $R^3 b_R^2\asymp1/\chi_R$ 即得 (5)。

例如在 $R^3b_R m(h)$ 足够小时，$\sum_z C_h(z)\ge c\chi_R$；此处是实际均匀正场的**微分**磁化率下界。更细地，任一固定物理环带的连通协方差质量变化也受 (5) 控制。因此只有磁化代价趋零时，借均匀正场消去原局部协方差中的固定正比例远距部分才会遇到此下界。已有无接触非零切线给出一列不能同时使 $A_R,D_R\to0$ 的真实尺度；现有压力记录并未为另一列选出同时小的 $A_R,D_R$。
