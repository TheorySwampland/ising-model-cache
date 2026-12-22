# 一个粗尺度轴向比值选定协方差

设 $G_n=\langle\sigma_0\sigma_{ne_1}\rangle$，$h_n=nG_n$，全部量都在原三维临界零场无限自由态中取。只在 $n,2n,3n$ 三个轴距读取原格二点。固定任意 $0<w<1$，置
$$
                 E_n=\frac{w h_{2n}+(1-w)h_{3n}}{h_n}.
$$
**完整归一化协方差在全实半径上收敛，当且仅当 $E_n$ 有极限。** 若其极限为 $\lambda$，则唯一的 $a\in[0,1/2]$ 由
$$
                       w2^{-a}+(1-w)3^{-a}=\lambda                 \tag{1}
$$
确定，极限核为按入口方差一校准的 $|x-y|^{-1-a}$。这个单标量比值只需原轴二点的相对误差趋零；以相邻轴点估算导数时，半径会放大两个读数间的误差。$a=0$ 时有限谱刚性给出完整场律收敛到无质量高斯自由场。一般 $a$ 时本判据决定二阶量。

## 正谱和两个非公度伸缩

采用已有的原格轴展开 $h_n=H(n)+O(n^{-2})$，其中 $H$ 是正测度的拉普拉斯变换。临界粗下界 $G_n\gtrsim n^{-2}$ 使上述误差相对趋零。正向证明如下。若 $E_n$ 有极限，则 $0\le\lambda\le1$。$\lambda=0$ 会使 $h_{2n}/h_n\to0$，沿某个晚半径反复倍增便与 $h_n\gtrsim n^{-1}$ 冲突。由 $H$ 非增，有 $h_{2n}/h_n\ge c_\lambda>0$ 对全部晚整数成立。在任意固定比例的半径区间内，$H(rn)/H(n)$ 因而一致离开零且一致有界，取整可用单调性及两侧的整倍取点处理。在正距离紧集上，利用 $|H^{(j)}(x)|\le C_j x^{-j}H(x/2)$，这些函数及每阶导数相对紧。每个极限 $F$ 完全单调，$F(1)=1$。在 $\lfloor rn\rfloor$ 处应用原比值，消去 $O(1)$ 个单位的取整误差，得
$$
               \lambda F(r)=wF(2r)+(1-w)F(3r)\qquad(r>0).          \tag{2}
$$

考虑满足 (2) 的所有归一化标量轮廓，即 $F(1)=1$ 的完全单调函数。这是局部一致拓扑下非空的紧凸集。事实上 $\lambda F(r)\le F(2r)\le F(r)$ 逐级给出任一紧区间的统一正下界与上界，导数估计及完全单调性的闭性给紧性。对其任一极端点 $F$，(2) 将 $F$ 写成 $F(2r)/F(2)$、$F(3r)/F(3)$ 的凸组合，两权都严格为正，这两函数又属于同一紧凸集。于是 $F(2r)=F(2)F(r)$，$F(3r)=F(3)F(r)$。$2,3$ 所生成的乘法群在正实轴上稠密。连续性使 $F$ 在整个正实轴上满足乘法关系，故 $F(r)=r^{-a}$。由 (1) 指数唯一。紧凸集是其极端点的闭凸包，故它本身就是这一点。于是 $h_{\lfloor rn\rfloor}/h_n\to r^{-a}$，局部连同连续核导数收敛。反过来，已知协方差唯一时相邻斜率收敛且原轴轮廓正则变化，直接代入即得 (1)。

为处理归一化中的接触项，可用[原轴矩估计与方差归一化](axial-mass-determinant.md)。具体地，$h_{2n}/h_n\to 2^{-a}$ 与正距离局部收敛给 $h_n=n^{-a+o(1)}$。Duminil-Copin–Panis 的三维反射电流下界给 $a\le1/2$。逐二幂迭代还给 $h_j/h_n\le C_\xi(n/j)^{a+\xi}$，$1\le j\le n$。半径小于 $un$ 的归一化协方差质量因此至多 $C_\xi u^{2-a-\xi}+o(1)$：壳层径向误差的总和 $O(\log n)$ 被 $\chi_n\gtrsim n$ 吸收。各切线均无接触项，非接触幅度由参考方差确定。整数判据传到实格距由正距离核及固定测试的连续比例比较得到。[三维反射电流下界，定理 1.3、1.5](https://arxiv.org/abs/2404.05700)

## 原格比值误差可和时恢复固定纯幂

在 (1) 的分支上写 $f(n)=n^a h_n$，$\pi_2=w2^{-a}/\lambda$、$\pi_3=(1-w)3^{-a}/\lambda$。以概率 $\pi_2,\pi_3$ 将当前整数 $k$ 分别乘以 $2,3$，得到链 $K_j$。由定义，
$$
 \mathbb E[f(K_{j+1})\mid K_j=k]=(E_k/\lambda)f(k).
$$
若 $d_j=\sup_{2^j\le k<2^{j+1}}|\log(E_k/\lambda)|$ 满足 $\sum_jd_j<\infty$，则存在 $C_*>0$ 且
$$
 |\log(n^a h_n/C_*)|\le \sum_{j\ge\lfloor\log_2 n\rfloor}d_j.      \tag{3}
$$
确实，由 $K_0=n$ 起步，到 $\tau=\min\{j:K_j\ge T\}$ 停止。停止时刻有界，$f(K_j)\prod_{i<j}(\lambda/E_{K_i})$ 为鞅；每个二幂环在停止前至多访问一次。又 $T\le K_\tau<3T$，已证正则变化使 $f(K_\tau)/f(\lfloor T\rfloor)\to1$ 对所有落点一致。于是 $\log f(n)$ 到 $\log f(\lfloor T\rfloor)$ 的距离至多 (3) 右端加 $o_T(1)$。令 $n,T\to\infty$ 先得有限实极限，再给出 (3)。例如 $E_n=\lambda+O(n^{-\omega})$ 即给 $G_n=C_* n^{-1-a}(1+O(n^{-\omega}))$，可和界没有丢失幂次。此时 $n^{-(5-a)/2}\sum \sigma_x f(x/n)$ 的方差按同一固定常数趋于非零极限，与真实方差归一化只差一个趋于常数的因子；每条实现列的全混合矩极限可按这个固定纯幂读出。

还有更弱的充分条件 $\sum_{n\ge1}|E_n-\lambda|/n<\infty$，仍保证 $n^a h_n\to C_*\in(0,\infty)$。证明中以 $\tilde f(t)=e^{at}H(e^t)$ 作连续延拓，设 $d_i=\log i$（$i=2,3$），并令
$$
 \Phi(t)=\sum_{i=2,3}\pi_i\int_0^{d_i}\tilde f(t+s)\,ds,\qquad
 \eta(t)=\frac{w H(2e^t)+(1-w)H(3e^t)}{\lambda H(e^t)}-1.
$$
则 $\Phi'(t)=\tilde f(t)\eta(t)$，且 $\Phi(t)/\tilde f(t)\to\sum\pi_i d_i>0$。因 $\lambda>0$，倍径比较及导数界使 $\eta$ 在晚对数轴上一致 Lipschitz，原轴 $O(n^{-2})$ 误差给 $\eta(\log n)=E_n/\lambda-1+O(n^{-1})$。假设遂蕴含 $\int^\infty|\eta(t)|dt<\infty$，保证 $\log\Phi(t)$ 有有限极限。这给出相同的固定幅度，不假设误差单调。

## 原模型在边际指数处必有正偏差

还可用实际振幅约束这些比值，而无需先假设比值收敛。记 $\lambda_m=w2^{-1/2}+(1-w)3^{-1/2}$。采用同一原模型的[全尺度边际振幅下界](https://github.com/TheorySwampland/ising-model-cache/blob/2467757261e98671404edc2fefc2df05cc296e83/research/critical-3d-ising-uniqueness-source-flow/work/all-scale-marginal-amplitude.md)及[平面删键壳比较](https://github.com/TheorySwampland/ising-model-cache/blob/2467757261e98671404edc2fefc2df05cc296e83/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)，有常数 $c>0$ 使全部充分大的 $N$ 满足
$$
 \sum_{2\le n\le N}\frac{(E_n/\lambda_m-1)_+}{n}
 \ \ge\ c\log(N^{3/2}G_N)-O(1)
 \ \ge\ c'\log\log\log N-O(1).                              \tag{3a}
$$
确实，取上节 $\tilde f,\Phi,\eta$ 的定义而固定 $a=1/2,\lambda=\lambda_m$。导数恒等式仍精确成立。壳比较及磁化率定倍比较给 $H(sr)/H(r)\asymp1$ 对 $1\le s\le3$ 一致，因此 $\Phi/\tilde f$ 有共同正上下界，$\eta$ 在对数轴上有界且一致 Lipschitz。于是 $\log\Phi(\log N)-O(1)\le C\int^{\log N}\eta(t)_+dt$，离散化误差由 $\sum n^{-2}$ 控制。又 $\Phi(\log N)\asymp N^{3/2}G_N$。最后一个下界用 $\chi_N\gtrsim N^{3/2}(\log\log N)^\sigma$（某个 $\sigma>0$）及 $N^3G_N\asymp\chi_N$。只接入 $N^{3/2}G_N\to\infty$ 也保证左端发散。

因此即使这个加权比的极限恰为 $\lambda_m$，从上方靠近的误差也不能对数可和。更一般地，无须存在极限即有 $\limsup_n (\log n)(\log\log n)(E_n/\lambda_m-1)>0$：否则正部的加权和至多是 $o(\log\log\log N)$。若实际 $p_*<3/2$，则沿逼近下指数的半径，(3a) 还使正偏差的对数平均有严格正上极限。

## 只有一个二倍读数时还可剩多少振荡

现在只假设 $h_{2n}/h_n\to 2^{-a}$。若此比有极限，同样的粗下界排除零极限；倍径迭代、拉普拉斯单调性给 $h_n=n^{-a+o(1)}$，故 $0\le a\le1/2$。每个正距离核均形如 $F(r)/(4\pi r)$ 乘常数，其中 $F(2r)=2^{-a}F(r)$。上节的二幂壳求和仍排除接触。$a=0$ 时 $F$ 非增而二倍周期，故为常数。对 $a>0$，所有切线的协方差都有下列同一个误差界，涵盖符号变化的测试。令 $V_a(f)$ 为核 $|x|^{-1-a}$ 按 $\psi$ 校准后的方差。则
$$
 \frac{1-\delta}{1+\delta}V_a(f)\le
     \operatorname{Var}_\mu X(f)\le
 \frac{1+\delta}{1-\delta}V_a(f),\qquad
 \delta=2\sum_{\ell\ge1}\frac1{\sqrt{\cosh(2\pi^2\ell/\log2)}}<1.9\,10^{-6}.
 \tag{4}
$$
$\delta$ 控制先按周期均值归一的起伏，(4) 的参考方差校准再给至多 $3.81\,10^{-6}$ 的相对误差。这是允许微小对数周期成分时的界；上节的 $2,3$ 加权比值去除了全部这种成分。

证明。写 $F(r)=\int e^{-rm}\rho(dm)$，$\rho(2B)=2^a\rho(B)$，零质量点无原子。令 $y=\log m$，$d\nu(y)=e^{-ay}d[(\log)_*\rho](y)$，则 $\nu$ 是周期 $\log2$ 的正测度。$P(t)=e^{at}F(e^t)$ 是 $\nu$ 与 $e^{au-e^u}$ 的周期卷积（可含坐标反射）。令 $\omega=2\pi/\log2$，$\ell$ 次 Fourier 系数与零次系数之比的绝对值至多
$$
 \frac{|\Gamma(a+i\ell\omega)|}{\Gamma(a)}
 =\prod_{j\ge0}\left(1+\frac{\ell^2\omega^2}{(a+j)^2}\right)^{-1/2}
 \le \frac1{\sqrt{\cosh(\pi\ell\omega)}} .
$$
最后一步用 $a\le1/2$，在 $a=1/2$ 用 Gamma 反射公式。于是位置核的周期乘子除以均值后也在 $[1-\delta,1+\delta]$ 中。

对任意有符号 $f$ 需要控制 Fourier 乘子。非接触谱 $S(k)=\int(|k|^2+m^2)^{-1}\rho(dm)$ 满足 $Q(t)=e^{(2-a)t}S(e^t e_1)$ 为同一周期的函数。其卷积核换成 $e^{au}/(1+e^{2u})$，故相应系数比至多
$$
 \frac{\sin(\pi a/2)}
 {\sqrt{\sin^2(\pi a/2)+\sinh^2(\pi\ell\omega/2)}}
 \le\frac1{\sqrt{\cosh(\pi\ell\omega)}} .
$$
两边的 Fourier 级数都绝对收敛。将 $Q$ 的上下界乘 $|\widehat f|^2 |k|^{a-2}$ 积分，再用 $\operatorname{Var} X(\psi)=1$ 即得 (4)。数值界也可直接用 $\cosh v\ge e^v/2$ 对几何级数求和。对一般倍率 $b>1$，只需在 $\delta$ 的公式中把 $\log2$ 换为 $\log b$。

单倍率的余项确有正谱实例。取 $\rho$ 在 $m=2^j$ 上的权为 $2^{aj}$，$j\in\mathbb Z$，$0<a\le1/2$。它给出无接触的广义自由场协方差，$F(2r)=2^{-a}F(r)$ 严格成立，所有非零 Fourier 模的系数比绝对值都达到上述对应 $a$ 的 Gamma 值。这个谱例说明单倍径与完全单调性本身容许非恒定的周期乘子；它在原最近邻模型中是否实际出现仍未知。

## 一个有误差的三倍读数

在二倍比值确有极限 $2^{-a}$ 的条件下，若另有
$$
 \limsup_{n\to\infty}\left|\frac{h_{3n}}{3^{-a}h_n}-1\right|\le\epsilon,
$$
则 (4) 中的 $\delta$ 可换成 $\min(\delta,C\epsilon^{9/10})$，模型无关常数 $C$ 只涉及倍率。更一般可将 $9/10$ 换成任意严格小于 $\pi^2/(\pi^2+\log2\log3)$ 的正指数，常数可依所取指数。这个估计不要求两个倍率比值以某个已知速度收敛；三倍比值也可始终在一个误差区间内波动。

确实，对每个极限轮廓都有 $|P(t+\log3)-P(t)|\le\epsilon P(t)$。取 Fourier 系数，得
$$
 \frac{|\widehat P_\ell|}{\widehat P_0}
       \le\frac{\epsilon}{|e^{i\ell\omega\log3}-1|}
       \le C\,3^{|\ell|}\epsilon,\qquad \ell\ne0 .
$$
最后一步只用整数间距：取 $j$ 最接近 $\ell\log_2 3$，则 $3^\ell$ 与 $2^j$ 不同而可比，故 $|\ell\log3-j\log2|\ge c3^{-\ell}$（$\ell>0$）。$a=0$ 已精确选定。对 $0<a\le1/2$，$\widehat Q_\ell/\widehat Q_0$ 与 $\widehat P_\ell/\widehat P_0$ 来自同一正周期测度，其绝对值的两个核因子之比为
$$
 \frac{\Gamma(a)\sin(\pi a/2)}
 {|\Gamma(a+i\ell\omega)\sin(\pi(a+i\ell\omega)/2)|}
 \le C(1+|\ell|)^{1/2}.
$$
这由竖线上的 Stirling 公式得到，实部在紧区间内，分子在 $a=0$ 的奇点可去。故两种归一系数均由 $C\min(e^{-c|\ell|},\sqrt{1+|\ell|}\,3^{|\ell|}\epsilon)$ 控制，$c=\pi^2/\log2$。将最小值上盖为两项以 $1-\theta,\theta$ 为权的几何平均，$\theta<c/(c+\log3)$ 时级数可和。得到周期乘子除以均值的上下界，归一夹逼与 (4) 相同。
