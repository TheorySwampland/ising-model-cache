# 严格二点记录排除绝对库仑增长

令 $u_R=\sum_{|x|_\infty\le R}G(x)$。采用相邻研究稿的四叶补偿及严格平方历史上的四点体积界，则三维最近邻临界无限自由态存在 $\eta>0$，使
$$
 u_R\le C R^{2-\eta},\qquad G(x)\le C(1+|x|)^{-1-\eta}.
 \tag{1}
$$
这里不要求全尺度严格增长，不假设所有切线高斯。证明与有限图反泡图下界无关。其四点输入是仓内研究推导，尚待独立复核。式 (1) 是从格距一出发的绝对上界，单凭它仍允许一般起始半径上的归一库仑窗口。

## 库仑前缀中的真实记录

在边长 $2^j$ 的格立方上取平均自旋，记其方差 $h_j$ 及除以 $h_j^2$ 的负四阶累积量 $d_j$。置
$$
 x_j=\tfrac32j+\log_2 h_j,\qquad y_j=\log_2 d_j.
$$
有 $h_j\asymp2^{-3j}u_{2^j}$，$0<d_j\le2$。八个半尺度立方的平铺、四点正性与四槽 Hölder 给相邻 $d_j$ 的双向常倍比较，故 $\Delta y_j$ 有界。各式对整数格距成立。[原块归一与四槽比较](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md)

有 $\Delta x_j\le1/2+o(1)$，且任何 $\Delta x_j\to1/2$ 的尺度列都以方差归一收敛到无质量高斯自由场。事实上，沿任一场切线取立方平均的极限比 $h_{j+1}/h_j$。立方边界在每个单槽边际都是零测集，允许使用指标。接触协方差的二倍比为 $1/8$。质量 $m\ge0$ 的 Yukawa 项在边长 $s$ 的块平均方差是常数乘
$$
 s^{-1}\int_{[0,1]^3\times[0,1]^3}
 \frac{e^{-ms|v-w|}}{|v-w|}\,dv\,dw .
$$
每项的二倍比至多 $1/2$，且只有 $m=0$ 取等。非负混合取等便只剩纯库仑协方差，已有切线刚性给出高斯全场。这里的高斯辨认亦可用四点消失与修正的正源 Lee–Yang 判据完成。[质量表示与库仑刚性](../input/foundation.md)

若 (1) 的磁化率上界失败，由红外界可取 $N_i\to\infty$ 使 $x_{N_i}/N_i\to1/2$。于是
$$
 \frac{1}{N_i}\sum_{j<N_i}(1/2-\Delta x_j)_+\longrightarrow0.
 \tag{2}
$$
固定 $0<\delta<1/2$，把 $x_j-\delta j$ 达到截至当时前缀最大值的时刻标为记录，含时刻零。在记录 $t$ 后连有 $l$ 个非记录时刻时，$x_{t+l}-x_t<\delta l$。因此从 $t$ 到 $t+l-1$ 的 (2) 被加数之和至少为 $(1/2-\delta)l$。各次连续非记录段所用的步不交，末段可直接截在前缀端。故非记录时刻占 $o(N_i)$。每个真实记录 $j$ 都对直至格距的全部过去付出
$$
 h_{j-k}/h_j\le 2^{(3/2-\delta)k},\qquad 0\le k\le j .
 \tag{3}
$$
由 $h_l\asymp 2^{-3l}u_{2^l}$ 和 MMS 的 $G(z)\le C u_{1+|z|_\infty}/(1+|z|_\infty)^3$，(3) 给归一二点严格小于 $3/2$ 的局部奇性上盖，从微观格距一直到半径 $2^j$，常数对全体记录统一。

## 四点体积与同一前缀的对数增量

沿上述前缀，把 $\Delta x_j,\Delta y_j$ 和二值记录标记的整份平移环境一起平均，在有界序列的紧积空间取平稳概率 $P$。早尺度缺少的负坐标可任意有界补齐，不影响极限。由 (2) 和记录计数，$P$ 几乎处处的原点是记录，且每个固定位移都有 $\Delta x=1/2$。每个这样的支撑点可由趋于无穷的真记录 $j_i$ 对角实现。原点的单步饱和已使该列场律趋于库仑高斯场，因而 $d_{j_i}\to0$。

现在只在这列调用四叶体积界。若 $H_m=\lim_i h_{j_i+m}/h_{j_i}$、$s_m=\lim_i d_{j_i+m}/d_{j_i}$，则
$$
 \sup_{m\ge0}\frac{2^{3m}H_m^2}{s_m}<\infty .                     \tag{4}
$$
所需输入是选中列的高斯极限以及 (3) 的全过去二点上盖。上次局部化已说明，四根同胞的补偿、接触项的有号检验及一阶体积比较不需要其它切线高斯，也不需要过去四点缺口比的上盖。本文只把该局部蕴涵施于 $P$ 的典型真记录，没有引入新的截肢定理。[局部输入与证明状态](uniform-fourth-deficit.md#局部体积界所需的量词) · [四叶补偿](../../critical-3d-ising-lorentzian/work/four-leaf-trace-compensation.md) · [严格记录体积界](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md)

在这些环境上 $H_m=2^{-m}$，故 (4) 给
$$
 \sum_{k=0}^{m-1}\Delta y_k=\log_2 s_m\ge m-C_\omega .
$$
常数依环境，毋须一致可积。用平稳性和有界 $\Delta y$ 的 Fatou 引理，先除以 $m$ 再送极限即得 $\int\Delta y\,dP\ge1$。另一方面原前缀的同一平均是 $(y_{N_i}-y_0)/N_i\le(1-y_0)/N_i$，故 $\int\Delta y\,dP\le0$。矛盾给 $\limsup_j \log_2u_{2^j}/j<2$。单调性补上实半径，MMS 内盒下盖和轴向上盖给 (1) 的点态结论。

## 原轴谱方差的时间窗口

用真实轴 Stieltjes 响应 $B(t)=S(e^{-2t})\asymp u_{\lfloor e^t\rfloor}$、斜率 $\alpha=(\log B)'\in[0,2]$ 和谱方差 $V(t)$。这里 $B(t)$ 仅表示轴响应。既有恒等式为
$$
 \alpha'=8V-\alpha(2-\alpha),\qquad
 D(t)=2t-\log B(t)+\log B(0)=\int_0^t(2-\alpha).
$$
由 (1) 有 $D(t)\ge\eta t-C$，又总有 $D(t)\le2t$。原格下盖 $u_R\ge cR^{4/3}$ 给 $\log B(t)\ge4t/3-O(1)$。取固定 $A>8$ 足够大，使 $U=AT$ 满足 $D(U/8)\ge3T$ 于一切充分大 $T$。则
$$
 \int_T^{AT} V(t)\,dt\ge 1/96,\qquad
 \int_1^T V(t)\,dt\ge c\log T-O(1).                              \tag{5}
$$
确实，$[U/8,U]$ 有一点 $w$ 使 $\alpha(w)\ge7/6$，否则从零起的积分均值至多 $2/8+(7/6)(7/8)=61/48<4/3$。若 (5) 首式失败，由 $\alpha'\le8V$，全段 $[T,w]$ 上 $\alpha>1$。于是
$$
 D(U/8)-D(T)\le\int_T^{U/8}\alpha(2-\alpha)
 \le8\int_T^U V+2<3 ,
$$
而左端至少 $T$。在互不重叠的几何区间上累加即得第二式。若有固定倍率使晚尺度的磁化率一致增加正比例，原轴谱比较给 $\alpha\ge a_0>0$。对同一 $A$ 有
$$
 8\int_T^{AT}V\ge a_0[D(AT)-D(T)]-2\ge cT .
 \tag{6}
$$
这个附加条件在无白噪声切线时成立：否则 $u_{2R}/u_R\to1$ 的某列给零外壳质量，正 Yukawa 表示只许纯接触。式 (5)–(6) 以 (1) 替换此前的伸缩对数上盖，缩短了必须看见谱宽的区间；$T$ 始终是对数半径。[原轴谱方差恒等式与倍率比较](spectral-variance-window.md) · [原格全尺度下盖](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md)
