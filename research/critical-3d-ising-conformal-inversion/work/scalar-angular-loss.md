# 实际零角频的正项恒等式

采用[点对角谱](axial-spectrum.md)的假设与记号。$C_\theta(T)$ 是两条长一、横向同中心的等时点对的中心化四点，面间距为 $T>0$，相对角度为 $\theta$。写
$$
 C_\theta(T)=D_0(T)+\sum_{n=2,4,\ldots}D_n(T)\cos(n\theta).
$$
由 OS 正性，每个 $D_n\ge0$ 且为正时间谱测度的 Laplace 变换。$b=2(1-\lambda)A^2$ 为已得双融合振幅。

## 零角频的变化由两种正量给定

记 $p=A^2$，$q=A^2(T^2+\sin^2(\theta/2))^{-2\Delta}$，$r=A^2(T^2+\cos^2(\theta/2))^{-2\Delta}$，用对边等长的点组定义 $S_4=F(p,q,r)$。写 $\langle\,\cdot\,\rangle$ 为圆周归一平均。则对所有 $T>0$，
$$
-\frac{d}{dT}\left[(T^2+1/2)^{2\Delta}D_0(T)\right]
=2T(T^2+1/2)^{2\Delta-1}
 \left[2\Delta p\langle 1-F_p\rangle+
 \sum_{n=2,4,\ldots}nD_n(T)\right]. \tag{1}
$$
右端两项均非负。第一项是缩短一对对边时实际四点斜率低于镜面上界的平均量，第二项是实际非零角频的加权和。特别地
$$
 (T^2+1/2)^{2\Delta}D_0(T)-b
 =\int_T^\infty 2t(t^2+1/2)^{2\Delta-1}
  \left[2\Delta p\langle1-F_p\rangle+\sum_{n\ge2}nD_n(t)\right]dt . \tag{2}
$$

证明时置 $Z_-=qF_q/(T^2+\sin^2(\theta/2))$、$Z_+=rF_r/(T^2+\cos^2(\theta/2))$。链式法则给 $-\partial_T C_\theta=4\Delta T(Z_-+Z_+)$、$\partial_\theta C_\theta=\Delta\sin\theta(Z_+-Z_-)$。一次齐次性给 $C_\theta+p(1-F_p)=qF_q+rF_r$。代入并平均，
$$
 -(T^2+1/2)D_0'=4\Delta T[D_0+p\langle1-F_p\rangle]
                 -2T\langle\cot\theta\,\partial_\theta C_\theta\rangle.
$$
每个正偶数 $n$ 都有 $\langle\cot\theta\sin(n\theta)\rangle=1$，可将 $\sin(n\theta)/\sin\theta$ 展为有限三角和验证。由角谱二阶界 $\sum n^2D_n<\infty$，相乘后的级数也可逐项平均。镜面比较给 $F_p\le1$。由双融合方向一致收敛或支配收敛，左端原函数在 $T\to\infty$ 时趋于 $b$，得到 (2)。

## 每个偶角频都对有限间距有严格贡献

在目标范围 $\Delta>1/4$（特别 $1/2<\Delta<1$），不存在缺席的正偶角频。这里足够用原电流的同侧配对上界
$$
C_\theta(T)=q+r-U_\theta(T),\qquad 0\le U_\theta(T)\le2A^2 .
$$
因此与 $q+r$ 的 Fourier 系数之差一致有界。设 $\widehat C_n=(2\pi)^{-1}\int C_\theta e^{-in\theta}d\theta$，即 $\widehat C_0=D_0$，$2\widehat C_n=D_n$ 对正偶数成立。若 $T\downarrow0$，$n$ 为偶数且 $nT\to z\ge0$，则
$$
 T^{4\Delta-1}\widehat C_n(T)\ \longrightarrow\
 \frac{A^2}{\pi}\int_{\mathbb R}(1+x^2/4)^{-2\Delta}\cos(zx)\,dx>0. \tag{3}
$$
两条交叉配对的 Fourier 系数相差相位 $(-1)^n$。对 $q$ 在 $[-\pi,\pi]$ 作 $\theta=Tx$ 换元，$\sin(|\theta|/2)\ge|\theta|/\pi$ 给可积上盖，余项至多 $2A^2T^{4\Delta-1}$。右端严格为正可由 $(1+x^2/4)^{-2\Delta}$ 的正高斯混合表示及高斯 Fourier 变换得出。特别对每个固定正偶数 $n$，小 $T$ 有正读数，OS 正 Laplace 测度使 $D_n(T)$ 在每个有限 $T>0$ 严格正。因此式 (2) 给实际严格不等式 $(T^2+1/2)^{2\Delta}D_0(T)>b$，即使镜面斜率的亏量完全消失，这个角频代价仍在。

这还给可比尺度上的定量下界。存在仅依赖 $\Delta$ 的 $c,C>0$，对正偶数 $n$ 与 $nT\ge1$ 有
$$
 D_n(T)\ge c A^2 n^{4\Delta-1}e^{-C nT}.
$$
取固定足够小的 $\gamma\in(0,1/2)$，在 $T_*=\gamma/n,\,2T_*$ 用上述显式 Wick 系数及误差上界。式 (3) 在紧的 $nT$ 区间一致（对换元后的上盖用支配收敛或取子列），积分在 $[0,1]$ 上有正下界；先减小 $\gamma$ 即可使两处的归一误差对所有 $n\ge2$ 一致小。故 $D_n(T_*)$ 与 $D_n(2T_*)$ 都在 $c_\Delta A^2n^{4\Delta-1}$ 与 $C_\Delta A^2n^{4\Delta-1}$ 之间。$\log D_n(T)$ 凸，将这两个时间的割线向右延拓，得到所述下界。具体地，对 $T\ge2T_*$，$\log D_n(T)\ge\log D_n(T_*)+\frac{T-T_*}{T_*}\log[D_n(2T_*)/D_n(T_*)]$。代入两处统一的上下界得到结论。

式 (1) 在固定正时间控制实际零角频随间距的变化，并指出对边响应及角模式怎样共同支付这一变化。它尚未给出两点对沿相对膨胀的非对角矩阵元，其反演等式仍需同球弦估计。
