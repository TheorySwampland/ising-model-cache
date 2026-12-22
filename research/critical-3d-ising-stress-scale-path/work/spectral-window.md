# 用三个球壳的原格两点量检验局部应力分支

令 $Q=[-1,1]^3$，$M(s)=K(sQ)$，$M(1)=1$。实际磁矩子列的位移协方差有[径向质量表示][mass]
$$
 K=\gamma\delta_0+k(|x|)\,dx,\qquad
 k(r)=\int Y_m(r)\rho(dm),\qquad Y_m(r)=e^{-mr}/(4\pi r),\quad
 \int (1+m^2)^{-1}\rho(dm)<\infty .
$$
以下测试只用原格两点函数。其退化情形决定同一子列上的全部磁矩，并选出一个由原自旋实现的局部应力。

## 固定球壳与有限格输入

固定 $0<a<b$，取非零非负 $\psi\in C_c^\infty((a,b))$、$h>b-a$。三个球壳彼此分离且远离零。取 $w_j(x)=\psi(|x|-jh)/|x|$（原点附近延拓为零），定义
$$
 C_{j,R}=\frac1{\chi_R}\sum_{v\in\mathbb Z^3}
                w_j(v/R)\langle\sigma_0\sigma_v\rangle,\quad
 D_R=C_{0,R}C_{2,R}-C_{1,R}^2.
$$
按位移测度弱收敛，再作三维径向积分，
$$
 C_j=\lim C_{j,R}=\int W(m)e^{-jhm}\rho(dm),\qquad
 W(m)=\int_a^b\psi(t)e^{-mt}\,dt>0.
$$
因 $a>0$，即使 $\rho$ 总量无穷，各积分仍有限。三个同心球壳测得
$$
 D=\lim D_R=\tfrac12\iint W(m)W(n)
       (e^{-hm}-e^{-hn})^2\rho(dm)\rho(dn).                       \tag{1}
$$
有限格不使用 $D_R$ 的符号。$C_0=0$ 时正则部分为零，归一化及[原接触分解][white]给单位 Gaussian 白噪声。$C_0>0$ 时，$D/C_0^2$ 正好是概率 $W\rho/C_0$ 下 $e^{-hm}$ 的方差。因此 $D=0$ 等价于恰有一个有限质量，允许零质量及任意接触项。参数由
$$
 m=-h^{-1}\log(C_1/C_0),\qquad c=C_0/W(m),\qquad
 \gamma=1-c\int_QY_m(x)\,dx                                      \tag{2}
$$
恢复。[单质量四点定理](single-mass.md)由这些二点条件推出实际磁矩的完整 Gaussian 配对。

这也是对近似退化的定性控制。在[紧致的实际磁场切线族][flow]上 $D$ 及任一固定光滑四源的 $\kappa_4$ 均连续。若 $|\kappa_4|\ge\delta>0$ 的子集非空，则该子集上 $D$ 有严格正的最小值，因为 $D$ 的整个零集都已证明是 Gaussian。常数依赖磁窗与 $\delta$；没有使用有限格误差率。沿任一格距序列若 $D_R\to0$，每个磁场聚点都为 Gaussian。若三个 $C_{j,R}$ 同时收敛，则由 (2) 或纯接触情形，所有聚点的协方差和全磁场律唯一；紧性与磁矩的均匀可积性给该序列的全矩收敛。仅知道 $D_R\to0$ 时允许不同的谱参数。

## 一次应力的原自旋公式

在 (2) 的分支，可省去一般谱构造所需的质量选择多项式。使用[两槽条件积分与格点应力][stress]的归一化
$$
 E_R(g)=\frac{A_R}{R^3}\sum_y g(y/R)
     \frac{\sigma_y-m_y}{1-m_y^2},\quad
 m_y=\tanh(\beta_c\sum_{w\sim y}\sigma_w),\quad A_R^2=R^3\chi_R.
$$
在 $x\pm4\epsilon e_1$ 用半径 $\epsilon$ 的光滑偶单位积分核取两个读数，记为 $X^\pm,E^\pm$。置 $Y^\pm=(X^\pm-\gamma E^\pm)/\sqrt c$。中心化均减去原格的实际均值，交换正负槽取平均，$\partial_i$ 表示平移读数中心求导。用同一个张量
$$
 :\partial_iY^+\partial_\nu Y^-:_{\rm sym}
 -\frac{\delta_{i\nu}}2
 \left[\sum_j:\partial_jY^+\partial_jY^-:_{\rm sym}
       +m^2:Y^+Y^-:_{\rm sym}+\gamma:E^+E^-:_{\rm sym}\right].      \tag{3}
$$
纯接触时只取最后的 $-\delta_{i\nu}\gamma:E^+E^-:/2$。每项读原自旋，两槽含其单点邻域仍不交。原条件积分把每个 $E$ 槽与一个外磁腿配成单位核，中心化去掉槽间收缩；其它相遇的格点误差在固定 $\epsilon$ 先取极限时消失。纯磁槽对用已证明的 Wick 配对。因此对一对外源 $f,g$，极限张量是
$$
 c\left[\partial_i u_f\partial_\nu u_g+\partial_i u_g\partial_\nu u_f
 -\delta_{i\nu}(\nabla u_f\cdot\nabla u_g+m^2 u_fu_g)\right]
 -\gamma\delta_{i\nu}fg,\qquad u_f=Y_m*f .
$$
散度为 $-f\partial_\nu(K*g)-g\partial_\nu(K*f)$。所有固定磁阶对两个不同外源标号的无序对求和，再乘剩余磁矩，即得题面的完整接触分布。固定阶段对紧支光滑测试球的一致性、全部磁阶共用的缓慢 $\epsilon\downarrow0$ 及一般张量测试的延拓见[原格两槽证明][stress]。物理支撑为 $O(\epsilon+R^{-1})$，标量反项和归一化已给定，附加守恒改进取零。这里构造一次混合插入。

## 多个质量的有限测量

同一组等距球壳可移至 $j=0,\ldots,2n$。Hankel 矩阵 $H_n=(C_{j+\ell})_{0\le j,\ell\le n}$ 是正测度 $W\rho$ 下 $1,t,\ldots,t^n$ 的 Gram 矩阵，$t=e^{-hm}$。首次退化 $\det H_n=0$ 且 $H_{n-1}>0$ 等价于恰有 $n$ 个不同有限质量。核中首一多项式的零点就是 $t_i$，再解前 $n$ 个线性矩方程得各正权，除以 $W(m_i)$ 即得谱权。归一化给剩余的 $\gamma$。若全部 $t_i<1$ 则有严格正质量隙，[重建及 Baumann 判据](spectral-rigidity.md)给同一磁场子列的全部 Wick 矩和原自旋一次局部 Ward。若同时含零质量及其它质量，[有限阶场方程与碰撞源消去](finite-spectrum.md)也给出 Gaussian 律和同一原格局部应力。满秩只排除至多 $n$ 个质量；它本身不判定四点是否非零。

[mass]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/radial-mass-representation.md
[flow]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md
[white]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gibbs-contact-splitting.md
[stress]: https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/spectral-contact.md
