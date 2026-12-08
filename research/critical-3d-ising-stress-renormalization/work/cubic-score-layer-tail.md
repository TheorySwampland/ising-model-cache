# 最近邻三次条件得分的层间余项与磁衰减指数

取零场临界最近邻自由态。记 $g(k)$ 为原自旋的结构因子，$\Pi$ 为普通概率 $L^2$ 中到**全格所有单自旋**闭线性张成的投影。选取[六邻星的三次条件多项式](cubic-score.md) $P_x$，以其平均摘腿权 $\bar w$ 归一化，置 $U_x=P_x/\bar w$，$H_x=(1-\Pi)U_x$。$H_x$ 可以只取 $U_x$ 中的三次部分再扣除其最佳线性预测，因一次部分已被投掉。全格回归可由逐渐增大的有限磁回归取强极限；$H_x$ 本身一般不是局部变量。下面把同一只三次 Ward 得分的非线性部分在红外承担的量写成可测的层协方差。物理问题的背景见[短程性的跨尺度传递](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/short-range-transport.zh.md)。

## 层与层之间的正测度

局部条件律给 $E[U_x\sigma_y]=\delta_{xy}$ 及 $E[U_xU_y]=0$（$|x-y|_1>1$）。第二个等式用到远端得分不读 $\sigma_x$。由平移、立方对称，$U$ 的结构因子 $D(k)$ 是常数加 $\sum_j2(1-\cos k_j)$ 的常数倍。自旋的 Fourier Hilbert 空间是 $L^2(g(k)d^3k/(2\pi)^3)$，投影 $\Pi U_0$ 的代表是 $1/g(k)$，因为它与每个 Fourier 单项式的磁内积是上述 Kronecker 符号。严格地，联合谱矩阵的非负性首先给 $g^{-1}\le D$ 几乎处处，故该代表在所需空间中。于是
$$
           \widehat{E[H_0H_x]}(k)=D(k)-1/g(k).                     \tag{1}
$$

令 $H_{n,L}=L^{-1}\sum_{z\in\{1,\ldots,L\}^2}H_{(n,z)}$，以平方根面积归一。对 $n\ge2$，极限 $d_n=\lim_{L\to\infty}E[H_{0,L}H_{n,L}]$ 存在，且 $(d_n)_{n\ge2}$ 是正测度在 $(0,1)$ 上的幂矩，允许测度为零。

为避免给零横动量的谱密度任择点值，固定法向角 $\theta\ne0$，$u=2(1-\cos\theta)$，以 $S(u)$ 表示 $g(\theta,k_2,k_3)$ 从开正卦限令 $k_2,k_3\downarrow0$ 的迹。逐坐标单调性给该极限，两个横向角可独立趋零；反射正性给 $S$ 为正 Stieltjes 函数。具体地，固定正横动量时原格轴向转移表示是常数及 $1/(u+t)$ 的正混合，再作横动量极限，由在一个正参考值加权的测度紧性保留 Stieltjes 表示。红外上界给每一固定 $u>0$（原格区间内）的有限性。该表示在 $u>4$ 按相同正测度延拓；在 $0<u<4$ 的值已唯一确定延拓。[原格动量比较与轴谱](../../critical-3d-ising-uniqueness-source-flow/work/relative-momentum-profile.md)

横向平方窗在动量给二维乘积 Fejér 核；$1/g\le \|D\|_\infty$ 允许先取其沿轴的均值极限，再积法向角。所以 $d_n$ 是 $D(\theta,0,0)-1/S(u)$ 的第 $n$ 个 Fourier 系数。环带上一致的相对角向比较传到横向迹，给 $S(2-2\cos\theta)/g(\theta,0,0)\to1$（$\theta\to0$）；所以 $S(0+)=\infty$。Stieltjes 函数的倒数表征给
$$
    q(u)=1/S(u)=b u+\int_{(0,\infty)}\frac{u}{u+t}\,\nu(dt),\qquad
    b\ge0,\quad \int\frac{\nu(dt)}{1+t}<\infty .                    \tag{2}
$$
对 $t>0$，格 Green 核 $(t+2-2\cos\theta)^{-1}$ 的第 $n$ 个系数为 $\lambda(t)^{|n|}/\sqrt{t(t+4)}$，$\lambda(t)=(2+t-\sqrt{t(t+4)})/2\in(0,1)$，由二阶差分方程即得。因 $D$ 和 $bu$ 只在 $0,\pm1$ 层有系数，
$$
                d_n=\int \sqrt{\frac{t}{t+4}}\,\lambda(t)^n\nu(dt)
                                  \quad(n\ge2).                       \tag{3}
$$
故只要混合部分非零，每层 $d_n$ 严格正且完全单调。式 (2) 参见 [Schilling–Song–Vondraček, *Bernstein Functions*, 定理 6.2、7.3](https://doi.org/10.1515/9783110269338)。这是原格层平均之后的正性，未要求每个格位移的协方差都同号。

## 用截断二阶矩读实际下衰减指数

记 $d_1^\circ$ 为 (3) 取 $n=1$ 的积分，这个辅助数不含原相邻层的 $D$ 项。Fourier 求和给
$$
 q(2-2\cos\theta)=2(b+d_1^\circ)(1-\cos\theta)
                         +2\sum_{n\ge2}d_n(1-\cos n\theta).
$$
可先对单个 $t$ 展开再用正项积分；所有跳跃系数可求和，因 $\sum_{n\ge1}2\sqrt{t/(t+4)}\,\lambda(t)^n=1-\sqrt{t/(t+4)}\lesssim (1+t)^{-1}$。归一固定后有 $b+d_1^\circ>0$，否则 $q$ 恒零。令
$$
       L(R)=b+d_1^\circ+\sum_{n\ge2}\min(n^2,R^2)d_n .
$$
在 $[1/R,2/R]$ 平均上式，$1-\cos n\theta$ 的平均与 $\min((n/R)^2,1)$ 有共同上下常数（分别用 Taylor、紧区间正性及大频振荡积分）。$q$ 递增且 $q(u)/u$ 非增，同一频带上的值可比。这证明 $q(2-2\cos(1/R))\asymp R^{-2}L(R)$。再用[原动量盒比较](../../critical-3d-ising-uniqueness-source-flow/work/relative-momentum-profile.md)及[平面删键得到的 $G(Re_1)\asymp\chi_R/R^3$](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)，得到
$$
 G(Re_1)\asymp\frac1{R L(R)},\qquad
 p_*=1+\liminf_{R\to\infty}\frac{\log L(R)}{\log R}.               \tag{4}
$$
这里 $R$ 可取整数，$\chi_R=\sum_{|x|_\infty\le R}G(x)$，常数合并了相邻单元上述仓内定理的输入。没有把 $p_*$ 换成正则变化指数。举例，若对某个 $3/2<s\le2$ 有 $\sum_{n\ge2} n^s d_n<\infty$，则 $L(R)\le C R^{2-s}$，故 $p_*\le3-s<3/2$。甚至只须在一列尺度上证明 $L(R)\le C R^{1/2-\eta}$，$\eta>0$。对真实三次余项的这个严格增益尚未证明。

## 从一个体磁子列恢复每一层的红外剖面

设磁窗 $X_R(f)=A_R^{-1}\sum f(x/R)\sigma_x$，$w_R=A_R^2/R^3\asymp\chi_R$。取其二点收敛的任一列，极限的动量乘子为 $C(|k|^2)$。按[同一子列的动量环带收敛](../../critical-3d-ising-uniqueness-source-flow/work/relative-momentum-profile.md)，$S(2-2\cos(k/R))/w_R\to C(k^2)$，在离零紧环上局部一致。令
$$
 C(v)^{-1}=a_*+b_*v+\int\frac{v}{v+t}\,\nu_*(dt),\qquad
 J_\parallel(z)=\frac12\int\sqrt t\,e^{-\sqrt t|z|}\nu_*(dt)\quad(z\ne0).
$$
则同一列上，在 $z>0$ 的紧集上一致有
$$
                 R w_R\,d_{\lfloor Rz\rfloor}\ \longrightarrow\ J_\parallel(z).       \tag{5}
$$
确实，$w_R q(2-2\cos(k/R))$ 在整个格动量元胞上至多 $C_0(1+k^2)$，由 (2) 在 $2-2\cos(1/R)$ 比较得出。取任意紧支光滑的一维窗，离开原点，在元胞内以其格上采样的 Fourier 变换测试。Poisson 求和给一致的任意幂衰减。支配收敛和 Fourier 反演遂将 (1) 的投影余项送到 $-C(k^2)^{-1}$ 的离原点反变换，即 $J_\parallel$（$D$ 的三层全部终将不命中）。这给 $w_R\sum_{n\ge2} d_n\delta_{n/R}$ 在正半轴的模糊收敛。以小区间平均从两侧夹住 $Rw_R d_{\lfloor Rz\rfloor}$，用 (3) 的单调性及 $J_\parallel$ 的连续性得到 (5)，紧集一致性亦由单调性得出。

若磁切线恰有 $C(|k|^2)=c_\alpha |k|^{-\alpha}$，$0<\alpha<2$，则 (5) 右端为 $\Gamma(1+\alpha)\sin(\pi\alpha/2)/(\pi c_\alpha |z|^{1+\alpha})$，由 (2) 的幂积分即得。在空间二点 $|x|^{-3/2}$ 的齐次分支，层剖面因而正比于 $|z|^{-5/2}$。这些等式只用真实磁二点与三次得分的精确短程条件律，不假设磁场为高斯。另一方面，$p_*=3/2$ 单独只给 (4) 的下极限；它本身不蕴含齐次剖面。

若接入[平面删键结论](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)，每条实际切线均无体白接触且传播谱触及质量零。于是 (5) 的整个离面尾消失当且仅当 $C^{-1}$ 为仿射函数，进而只能是单一 Coulomb 核；其它切线在每个 $z>0$ 都有正尾。最近邻星的原始得分在这些分离层原本精确正交，正尾逐层抵消了其线性预测部分的负尾。任意有限程重整化得分若仍与各单自旋配成同一单位接触，其自协方差在读取范围之外为零时也必须支付同一尾。长程相互作用中得分的自协方差自身可在远层存活，式 (3) 对剩余非线性部分的结论就不再由单位接触推出。这里识别的是平移力所用奇得分的一条腿，原偶应力还须同时控制磁导数腿和四磁响应。
