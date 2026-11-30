# 在预定空间相似类上以共同固定正率读出真实三阶响应

设原临界磁腿 $q(r)=r^{-p}\ell(r)$，$1<p<3/2$，写 $d=3-2p$。预先给定任意四个互异横点 $x_i$、输出标签和共同正率 $\lambda$。取 $0<\delta<1-d$、$0<\beta<1$。在整数尺度 $r$，先按**同一固定概率律** $w(b)db=b^{\delta-1}e^{-b}db/\Gamma(\delta)$ 抽正数 $b$，将实际四个横点放在 $\lfloor\max(rb,r^\beta)x_i\rfloor$。三个真实输入均按 $e^{\lambda t}$ 从过去开启。以 $q(r)^{-1/2}$ 作外磁规范，记所得零时混合三阶因果导数为 $F_r(b;\lambda)$。存在无界整数尺度使
$$
               -\int_0^\infty F_r(b;\lambda) w(b)\,db
                              \ge (\log r)^{-D}.             \tag{1}
$$
可在每个[格钟屏蔽产生的好尺度](annular-screening-binder.md) $R$ 的 $|\log(r/R)|\le C\log\log R$ 中取得一笔。读出还可使用任意固定非负非零紧光滑窗。对每个固定 $b>0$，四点的实际宏观极限是互不相同的 $b x_i$。[几乎每个固定倍率的格柱实验](separated-fixed-rate-logarithm.md)另给出了绝对值下界。式 (1) 给固定空间混合实验的负号及逆对数幂。它容许给定尺度的主要贡献在随尺度缩小的 $b$ 区间里。

## 真整数时间在全部横点上的统一预算

写 $D_{\mathbf m}(\mathbf n)=-\kappa_4(\sigma_{m_1,n_1},\sigma_{m_2,n_2},\sigma_{m_3,n_3},\sigma_{m_4,0})\ge0$，$S=n_1+n_2+n_3$。定义
$$
 B(\rho,t)=\sum_{\mathbf n}D_{(\lfloor\rho x_i\rfloor)}(\mathbf n)
                            \cos(\lambda S/t).
$$
按最大有序时间间隔作光滑二进求和，$t$ 足够大。对 $t\ge t_0(\lambda)$ 及全部 $\rho\ge0$ 一致有
$$
      |B(\rho,t)|\le C t^3 q(\lfloor t\rfloor)^2.                   \tag{2}
$$
这条上盖对只截到有限个最大间隔壳的部分和也成立。先用任意一段相邻时间间隔 $<2t$ 时的[全时间绝对和估计 (3)](fixed-rate-column-deficit.md#投到三个真实时间之和)，费用已是右侧。以一个在 $[0,t]$ 为一、在 $[2t,\infty)$ 为零的平滑函数逐个删去这些短间隔。在其余壳中所有内部间隔均 $\ge t$。跨度 $T\ge4t$ 时，只对活动的最大间隔求 $m$ 阶差分。以其两侧的反射向量取得无导数预算 $Cq(\lfloor t\rfloor)^2$。确实，每侧至多三枚自旋，反射得到的每一组配对腿均有 $ct$ 的真时间间距，包括跨过反射面的复本；六点、四点的原 Wick 上盖及 Cauchy–Schwarz 即给该预算。活动间隔的导数另付 $C_m T^{-m}$。把整数活动段截出两份长度 $\asymp T$ 的实反射缓冲后，正谱圆盘估计同时给邻近格间的连续活动导数；其它真实间隔仍是原整数。活动段的短时截止在远壳恒为一。每壳至多 $C_m T^3 q(\lfloor t\rfloor)^2(t/T)^m$，选 $m>3$ 即证。$T=O(t)$ 的部分可直接用短间隔估计放宽 $g$ 至 $Ct$。整套证法与横点间距无关。[单一非零前缀频率的真实分部](pure-point-switch.md#在最大的欧氏时间间隔积分分部)

下面使用的一份尺度积分延至 $t=0$。在那里格频别名 $\lambda/t\in2\pi\mathbb Z$ 会出现，因此只在截断有限壳时保留这一小端，在 $t\ge t_0$ 才使用 (2)。固定 $\rho$ 的正投影满足
$$
 \sum_{|S|\le L}D_{(\lfloor\rho x_i\rfloor)}(\mathbf n)
                       \le C L^3q(\lfloor L\rfloor)^2\quad(L\ge1).  \tag{3}
$$
这是[两根长磁腿的共振平面估计 (2)](fixed-rate-column-deficit.md#投到三个真实时间之和)，亦对全部 $\rho$ 一致。

## 将空间倍率与真实时间尺度一起积分

固定 $0<\epsilon<1-d-\delta$，记 $a=d+\delta+\epsilon\in(0,1)$。以非负权 $(R/t)^\epsilon e^{-R/t}dt/t$ 平均 $t^{-d}\int B(tb,t)w(b)db$。换变量 $\rho=tb$，对每一组实际位置及时间，剩下的余弦核等于
$$
 \frac{\Gamma(a)}{\Gamma(\delta)}
       R^\epsilon\rho^{\delta-1}\Re(R+\rho-i\lambda S)^{-a}.
                                                                    \tag{4}
$$
它处处为正，且在 $R\le\rho\le2R$、$|S|\le C_0R$ 至少为 $c R^{-d-1}$。在此区域把三枚整数时间各限于一枚固定小窗乘 $R$，连同零层构成两两分离的有界构形。用[四端换源的紧集一致性 (3)](prescribed-magnetic-worldline.md#将真实四源的接通从任意固定点传给四个面片)与[多壳屏蔽的真实磁缺口](annular-screening-binder.md)，每项至少为 $c q(R)^2(\log R)^{-D_0}$。对 $\rho$ 及三枚时间求和积分，(4) 给汇总下界 $c\ell(R)^2(\log R)^{-D_0}$。

核的绝对收敛也可在格图中控制。由 (3) 与 Potter，取 $0<\eta<\epsilon$，在 $R\ge R_0$、$\rho\ge0$ 先按 $|S|/(R+\rho)$ 分壳，
$$
 \sum_{\mathbf n}D_{(\lfloor\rho x_i\rfloor)}(\mathbf n)
 (R+\rho+|S|)^{-a}
 \le C\ell(R)^2(R+\rho)^{-\delta-\epsilon}
                         [(R+\rho)/R]^\eta .
$$
配 $R^\epsilon\rho^{\delta-1}d\rho$ 可积。先将原最大间隔截到有限，再以此式对 (4) 送截断到无穷。要将所得值与 $t\ge t_0$ 的真实 $B$ 相认，可固定一枚 $\chi(t)$，在 $t\le t_0$ 为零、在 $t\ge2t_0$ 为一。有限壳里 $1-\chi$ 的尺度核，写 $v=1/t$ 后只在 $v\ge1/(2t_0)$：
$$
 \left|\int_0^\infty (1-\chi(1/v)) v^{a-1}e^{-(R+\rho)v}
                         \cos(\lambda S v)\,dv\right|
 \le C_N e^{-c(R+\rho)}(1+|S|)^{-N}.
$$
反复分部时的 $(R+\rho)^N$ 由减小 $c$ 吸收。故 (3) 支付小端，全部 $O(e^{-c'R})$。在其余尺度用 (2) 对有限壳部分和作支配收敛。两侧 Potter 界再将尺度平均截到 $|\log(t/R)|\le A\log\log R$，失去的质量至多 $C\ell(R)^2e^{-cA\log\log R}+O(e^{-c'R})$。取足够大的 $A$，得到窗内的一个 $t$ 有
$$
    [t^3 q(\lfloor t\rfloor)^2]^{-1}\int B(tb,t) w(b)\,db
                                     \ge (\log R)^{-D'} .      \tag{5}
$$

## 固定微观分辨率及三阶读数

将 $t$ 舍入为最近整数 $r$。共同率相位的变化如[单柱尺度的舍入](fixed-rate-column-deficit.md#从整数同柱到四个点的真实幺正施场)所证，未归一场的估计对一切横点一致。空间倍率在物理变量 $\rho$ 上的密度为 $t^{-1}w(\rho/t)$，舍入使其 $L^1$ 改变 $O(1/r)$，因为 $(bw(b))'$ 可积；用 (2) 支付。随后把 $rb<r^\beta$ 的几何统一截到 $r^\beta$，所占概率 $O(r^{-\delta(1-\beta)})$，仍由 (2) 支付。可以再删去并在识别后补回 $b>r$ 的尾，密度超幂下降。对于 $\max(rb,r^\beta)\ge r^\beta$ 的全部横点，[分离格柱的空间转移与时间插值](separated-point-time-interpolation.md)给从整数 Matsubara 和到真实连续纯率的任意负幂绝对误差。具体在横向尺度 $\rho'=\max(rb,r^\beta)$ 先工作，四点的相对几何正是固定 $x_i+O(1/\rho')$。在 $b\le r$ 有 $r^\beta\le\rho'\le r^2$，逆率窗口宽度、外部规范及还原导数只付 $r$ 的固定幂。先对每份实际正率作 $r^{-M}$ 宽的独立平滑，取 $M$ 大后用分离插值的任意精度并撤平滑；原整数端在跨度 $\le r^{1+\alpha}$ 逐点比较，余壳对活动间隔分部。$b>r$ 的真实响应可用四个原点自旋的有界算符范数与固定正率支付，除去 $q(r)^2$ 也仅付 $r$ 的固定幂。方差规范和 $q(r)$ 在正则支相差有界正因子。[原非共振三阶因果谱等式](causal-cubic-susceptibility.md)

若原磁化在该列趋高斯，(1) 左侧也趋零。先限 $0<b_0\le b\le b_1<\infty$，每个固定 $b$ 使用[全部尺度的真实点高斯识别](all-scale-worldline-transfer.md#标准因果历史的-gaussian-识别)。余下用 (2)、上述真实插值和概率尾取 $b_0\downarrow0,b_1\uparrow\infty$。式 (1) 的空间倍率选择在实验开始前已经固定，但怎样在一个事先确定的 $b>0$（特别是 $b=1$）取得同量级仍待证明。直接将 (4) 的 $\rho/t$ 截到紧环会使其余弦变换变号：原偶频核将非负实变量的一个零邻域全删去，若其 Fourier 变换处处非负，正定性反会迫使它处处为零。
