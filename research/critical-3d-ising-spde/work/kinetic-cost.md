# 原磁化的惯性积分时间必付的额外代价

2026-11-30，作者推导。在同一原格点连续势上比较 Kramers 和过阻尼 Langevin 扩散。即使扣除摩擦乘过阻尼积分时间，真实磁化的惯性积分自协方差仍至少多出 \(\zeta(1+\zeta^2)^{-1}c_{\beta,s}\sum_i (Ga)_i^2\)。这项差是正的，在严格记录和固定摩擦上至少为 \(c\chi_R\)。对三枚彼此分离的磁源，同一种差还能支付一批原四点量的平方。[原格点动力学](kinetic-force.md) · [两种动力学的频率比较](kinetic-spectrum.md)

## 动量导数与原位置输运

先取有限自由盒、任意固定站点强度 \(s>0\)、正摩擦 \(\zeta\)。写 \(L\) 为惯性 Markov 生成元，\(H=-\Delta+\nabla U\cdot\nabla\) 为过阻尼的非负生成元。对中心化的位置观测 \(f(q)\) 定义
\[
  I_{\rm k}(f)=\int_0^\infty\langle f,P_t^{\rm k}f\rangle dt,\qquad
  I_{\rm o}(f)=\int_0^\infty\langle f,e^{-tH}f\rangle dt .
\]
所有恒等式先对有限盒中的光滑多项式增长观测使用；盒固定时该势的有限 Poincaré 常数和有界 Hessian 给所需的 \(L^2\) 混合与 Poisson 解。[有限维惯性混合的一手结果](https://arxiv.org/abs/1908.04746)

令 \(u=(-L)^{-1}f\)、\(g_0=\nabla H^{-1}f\)，以 \(\Pi_p\) 对给定位置的独立标准高斯动量取条件期望。对任意位置测试 \(h(q)\)，分部积分给
\[
  \langle f,h\rangle
   =\langle u,p\cdot\nabla h\rangle
   =\langle\Pi_p\nabla_p u,\nabla h\rangle
   =\langle g_0,\nabla h\rangle .
\]
尤其 \(\Pi_p\nabla_pu-g_0\) 与所有位置梯度正交。由惯性生成元的反对称 Hamilton 部分和对称动量 OU 部分，\(I_{\rm k}=\zeta\|\nabla_pu\|^2\)，而 \(I_{\rm o}=\|g_0\|^2\)。因此有精确余项
\[
       \mathcal D(f):= I_{\rm k}(f)/\zeta-I_{\rm o}(f)
                =\|\nabla_p u-g_0\|^2 .                               \tag{1}
\]
右边既含位置给定时的动量导数波动，也含其位置条件均值与最小能量输运的距离。在 \(\zeta\ge2\) 时，对递增磁源还可把 \(\Pi_p\nabla_pu\) 从真实正脉冲的时间积分中读取。[原动量脉冲的符号](kinetic-impulse.md)

## 一枚站点动量的二次测试

对每枚站点行写
\[
 B_i(q_i)=q_i^3/3-(1+s^2)q_i,\quad m_i=\tanh(\ell_i\cdot q),\qquad
 \psi_i(q)=-(q_i+s m_i).
\]
有 \(\partial_iU=q_i-sm_i\)、\(\partial_i\psi_i-\psi_i\partial_iU
 =q_i^2-(1+s^2)=B_i'\)。下面的界统一于自由盒、所有有限支撑系数与摩擦：
\[
   \mathcal D(f)\ \ge\ \frac{c_{\beta,s}}{1+\zeta^2}
                   \sum_{i\ {\rm site}}|\langle f,B_i\rangle|^2 .     \tag{2}
\]
取任意实系数 \(h_i\) 并设 \(\Phi=\sum_i h_i(p_i^2-1)\psi_i(q)\)。写 \(\mathcal A=p\cdot\nabla_q-\nabla U\cdot\nabla_p\)，则 \(-L^*\Phi=(\mathcal A+2\zeta)\Phi\)，给定 \(q\) 时其动量均值为零。计算线性动量部分得到
\[
 \langle p\cdot g_0,-L^*\Phi\rangle
   =2\sum_i h_i\langle(g_0)_i,\partial_i\psi_i-\psi_i\partial_i U\rangle
   =2\sum_i h_i\langle f,B_i\rangle .
\]
第一项只用到
\(\mathbb E[p_jp_k(p_i^2-1)]=2{\bf1}_{i=j=k}\) 和 \(\mathbb E p_i p_j=\delta_{ij}\)；第二项是位置 Poisson 解的分部公式。另一方面，\(\langle u,-L^*\Phi\rangle=\langle f,\Phi\rangle=0\)。条件高斯 Poincaré 给
\(\|u-\Pi_pu-p\cdot g_0\|^2\le\mathcal D(f)\)。再对 \(-L^*\Phi\) 用 Cauchy–Schwarz。它的范数平方至多 \(C_{\beta,s}(1+\zeta^2)\sum_i h_i^2\)：单项只含该点动量及至多六枚邻接边的动量，给定位置后各项中心化，支撑不交的两项正交。每项的二阶矩一致有界，因为 \(\nabla\psi_i\) 有界，而给定物理自旋的 \(q_i\) 是均值 \(\pm s\) 的单位高斯。对 \(h\) 优化即得 (2)。无界的单项式也可先用截断和高斯尾逼近。

## 磁化与远区四点读数

取 \(f=C_a=\sum_i a_iq_i/s\)。直接在给定自旋的独立高斯中求矩，
\[
       \mathbb E[B_i\mid\sigma]=-\tfrac23s^3\sigma_i,\qquad
       \mathbb E[B_i'(q_i)\mid\sigma]=0,\qquad
       \langle C_a,B_i\rangle=-\tfrac23s^3(Ga)_i .
\]
最后一个等式也计及 \(C_a\) 中与该行共用的高斯噪声；此项正因中间的零导数而消失。故 (2) 给
\[
       I_{\rm k}(C_a)-\zeta I_{\rm o}(C_a)
       \ \ge\ c_{\beta,s}\frac{\zeta}{1+\zeta^2}
                                \sum_i (Ga)_i^2 .                       \tag{3}
\]
在严格记录的正平台上，\(cR^3\) 枚格点都有 \((Ga)_i\ge c\sqrt{\chi_R/R^3}\)，从而右边至少为 \(c_{\beta,s}\zeta\chi_R/(1+\zeta^2)\)。以上比较在同一个有限自由盒中作差，毋须对两个可能发散的无限体积积分时间作减法。

再取四枚支撑两两分离的非负探针 \(a,b,c,d\)，令 \(f=W(C_b,C_c,C_d)\) 为后三枚站点行提升的协方差扣除三次读数。对 \(i\in{\rm supp}(a)\)，该行的高斯噪声与三枚源均不交叠，故
\[
 \langle f,B_i\rangle=-\tfrac23s^3
               \kappa_\mu(\sigma_i,Y_b,Y_c,Y_d).
\]
只在这些 \(i\) 上保留 (2)，再沿 \(a\) 用 Cauchy–Schwarz，得到
\[
 I_{\rm k}(f)-\zeta I_{\rm o}(f)
    \ \ge\ c_{\beta,s}\frac{\zeta}{1+\zeta^2}\,
       \frac{|\kappa_\mu(Y_a,Y_b,Y_c,Y_d)|^2}{\sum_i a_i^2}.          \tag{4}
\]
对题面的宏观归一化，分母为 \(O(1/\chi_R)\)。因此若四个分离磁源有固定四阶缺口，三次读数的额外惯性积分时间至少按 \(\chi_R\) 的量级增长。反过来，要由时间积分证明非高斯，还需把额外时间中由这四条指定物理磁腿承担的份额从其余动量模中分辨出来。式 (3) 已表明，单个磁化自身也能产生发散的额外时间。
