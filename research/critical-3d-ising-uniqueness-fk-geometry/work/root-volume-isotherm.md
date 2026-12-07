# 原点簇体积尾与颜色压强振幅的双向换算

令 $S=|C(0)|$，$P_*(z)=\mathbb E[\log\cosh(zS)/S]$。下列振幅公式允许把[原簇空间谱](mesoscopic-volume-spectrum.md)与[给定几何的磁化大偏差](magnetic-profile-deviation.md)中的正则变化假设直接写成原零场完整簇尾的条件。对 $1<p<2$，下列两件事等价：

* $P_*$ 在零处以 $p$ 为指数正则变化。
* $q(n)=\mathbb P(S>n)$ 在无穷远以 $1-p$ 为指数正则变化。

在任一条件下有
\[
 \lim_{n\to\infty}\frac{\mathbb P(S>an)}{nP_*(1/n)}
 =\frac{p}{(p-1)C_p}a^{1-p},\qquad
 C_p=\int_0^\infty r^{-p}\tanh r\,dr,\quad a>0.                            \tag{1}
\]
例如 $n\to\infty,\ n=o(R)$ 时，原格点小簇空间谱可直接用 $R^3 q(n)/n$ 作为速度。用这一速度写归一经验测度，其径向强度为 $(p-1)r^{-1-p}dr$，空间强度为 $h(x)^pdx$。给定几何的对数矩母函数若也用这一速度，其相应系数是 $(p-1)C_p/p$。这里的 $P_*$ 是先对颜色取对数、再对零场 FK 几何取期望的压强。

为证逆向识别，在 $r>0$ 上取确定测度
\[
 \xi_n(dr)=\frac{\mathbb E[S^{-1}\mathbf1_{\{S/n\in dr\}}]}{P_*(1/n)}.
\]
其 $\log\cosh(\lambda r)$ 积分在每个固定 $\lambda>0$ 趋于 $\lambda^p$。用 $\lambda=1$ 给远离零的局部质量界。$r\le\epsilon$ 时以 $C\epsilon^2\log\cosh(r/\epsilon)$ 上盖 $r^2$；$r>M$ 时以 $CM\log\cosh(r/M)$ 上盖 $r$。这使两端积分的上极限至多 $C\epsilon^{2-p}$、$CM^{1-p}$。故任一模糊聚点的相同变换都准确等于 $\lambda^p$。由[标量 Mellin 反演](small-cluster-spectrum.md)最后一节的卷积唯一性，它就是 $(p/C_p)r^{-p-1}dr$。其尾的线性可积性已经一致建立，故在 $r>a$ 上积分 $r$ 可传极限，给 (1)。

反过来，原精确导数为 $P_*'(z)=\mathbb E\tanh(zS)=\int_0^\infty q(v/z)\operatorname{sech}^2 v\,dv$。在尾正则变化假设下，除以 $q(1/z)$ 可用 Potter 界控制，在零端取 $1-p-\epsilon>-1$；$v/z$ 在固定有界区间的贡献不超过 $O(z/q(1/z))\to0$。在无穷远有指数衰减。极限是 $\int_0^\infty v^{1-p}\operatorname{sech}^2 v\,dv=(p-1)C_p$，等式由分部积分。再从零积分，得到 $P_*(z)\sim(p-1)C_p\,z q(1/z)/p$，证明所称等价。

对实际三维临界态，[原点簇端点约束](root-volume-growth.md)再给 $p\le4/3$。若 $p=4/3$，写 $q(n)=n^{-1/3}\ell(n)$。则 $\limsup\ell(n)=\infty$；若 $\ell(n)$ 沿一列门槛有界，由求和得 $\mathbb E(S\wedge n)\sim(3/2)n^{2/3}\ell(n)$，从而在原方差归一化下必有两个协方差不同的磁场聚点。因此二点唯一在这一边缘指数上强制 $\ell(n)\to\infty$。这里没有假设空间磁化率自身已正则变化。
