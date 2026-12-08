# 超过端点振幅的尺度占比

记 $q(n)=G(ne_1)$。采用邻单元的两项原模型研究输入后，任意固定 $K>0$ 都有
$$
 \liminf_{N\to\infty}\frac1{\log N}
       \sum_{\substack{2\le n\le N\\ n^{3/2}q(n)>K}}\frac1n
       \ \ge\ \frac12 .                                               \tag{1}
$$
这将原先发散的平均值加强为对尺度占比的下界。若 $p_*=3/2$，对任意固定 $0<\alpha<1$，将平均换成 $N^\alpha\le n\le N$、分母换成 $(1-\alpha)\log N$，同一结论仍成立。以下也给出有限柱中真正低能磁权的对应界。

## 两项输入和一个对数导数

第一项是折叠壳估计。写 $J(r)=\sum_{k\le r}(1+k)q(k)$。对任一固定 $H$，$J(n)/\sqrt n\le H$ 的整数在对数平均下密度为零。原稿的式 (6) 还控制任意充分晚且长度趋于无穷的对数窗口。并且 Duminil-Copin–Panis 的临界点态下界给 $J(n)\gtrsim\sqrt n$，推导见[柱上响应](cylinder-resolvent.md)。[折叠壳原稿，式 (1)、(6)](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)

第二项是方向一致的原格展开在轴上的特例
$$
 n q(n)= L(n)/(4\pi)+O(1/n),\qquad
 L(r)=\int e^{-rm}\rho(dm),
$$
其中 $\rho$ 有限、正，质量变量取平方根后的约定。这一步保留原稿的解析与转移谱支撑前提。[点态 Yukawa 展开，式 (1)](../../critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)

定义
$$
 U(r)=\int_0^r L(s)\,ds,\quad P(r)=U(r)/\sqrt r,\quad
 a(r)=\sqrt r\,L(r),\quad v(r)=rL(r)/U(r).
$$
$L$ 递减给 $0\le v\le1$。积分与单调函数的和只差 $O(1)$，再将展开按整数相加，用 $\sum_{k\le n}q(k)=O(\log(2+n))$，得 $U(n)=4\pi J(n)+O(\log(2+n))$。而 $|L'(r)|\le C/r$ 由有限正谱直接得到。因此在 $n\le r<n+1$，
$$
 P(r)=4\pi J(n)/\sqrt n+O(\log(2+n)/\sqrt n),\qquad
 a(r)=4\pi n^{3/2}q(n)+O(1/\sqrt n).
$$
特别 $P\ge c>0$ 于大尺度，$P\le H$ 的对数时间比例对每个 $H$ 趋于零。

现有两个精确关系
$$
 \frac{d\log P(r)}{d\log r}=v(r)-\tfrac12,\qquad a(r)=P(r)v(r).
                                                                    \tag{2}
$$
从固定起点到 $N$ 积分，$P\ge c$ 给 $v$ 的下平均至少 $1/2$。在 $P>H$ 且 $a\le K'$ 的集合上，$v\le K'/H$。其余时间 $v\le1$，故 $a>K'$ 的下对数密度至少 $1/2-K'/H$。先令 $H\to\infty$，再用 $K'>4\pi K$ 返回整数；$\log(1+1/n)=1/n+O(n^{-2})$ 给 (1)。

若 $p_*=3/2$，对任一 $\epsilon>0$，最终 $q(n)\le n^{-3/2+\epsilon}$。从而 $c\le P(r)\le C_\epsilon r^\epsilon$，$\log P(r)=o(\log r)$。将 (2) 在 $[N^\alpha,N]$ 上积分，平均 $v$ 趋于 $1/2$。再用折叠壳的窗口版估计重复以上证明。若只采用折叠壳而不用 Yukawa 输入，可令 $U_0(r)=\int_0^r s q(\lfloor s\rfloor)ds$。单调性给 $rU_0'(r)/U_0(r)\le2$，$U_0(n)\asymp J(n)$。同一证明给 (1) 右侧 $1/4$；改进到 $1/2$ 用到了实际 $L$ 的单调性。

## 固定纵横比柱的低能量

令 $W=\lceil Mn\rceil$，取精确临界的横向自由柱，$\mu_W$ 为截面中心磁向量 $v_0$ 对 $-\log T$ 的概率谱测度。这是有限个实际能级的权重和。对任意 $0<d<1/2$，可以选定有限的 $M,H$，使任意固定 $K>0$ 都有
$$
 \liminf_{N\to\infty}\frac1{\log N}
  \sum_{\substack{2\le n\le N\\
      n^{3/2}\mu_{\lceil Mn\rceil}([0,H/n])>K}}\frac1n
       \ \ge d.                                                      \tag{3}
$$
在 $p_*=3/2$ 分支同样适用于上面的 $[N^\alpha,N]$。这里 $M,H$ 仅取决于 $d$，在检验中固定。

分割柱谱并用 $q_W\le q$ 给
$$
 \mu_W([0,H/n])\ge q_W(n)-e^{-H/2}q(\lfloor n/2\rfloor).
$$
[四面镜像比较 (4)](cylinder-resolvent.md)给 $q_W(n)\ge q(n)-4q(2W)$。滑动红外及 $\chi_n\le CnJ(n)$ 给 $n^{3/2}q(2W)\le C P(n)/M$，而 $J(n)\ge c n^2 q(\lfloor n/2\rfloor)$ 来自 $n/4\le k\le n/2$。所以
$$
 n^{3/2}\mu_W([0,H/n])
 \ge P(n)\left[\frac{v(n)}{4\pi}-C(M^{-1}+e^{-H/2})\right]
       -O(n^{-1/2}).
$$
$0<\tau<1/2$ 时，$v>\tau$ 的下对数密度至少为 $(1/2-\tau)/(1-\tau)$，由平均下界与 $v\le1$ 得到。连续到整数可用 $|v'(r)|\le C[1/r+1/U(r)]\to0$，阈值略作移动。选 $\tau$ 使该比例严格大于 $d$，再取 $M,H$ 使括号在 $v>\tau$ 时至少为 $\tau/(8\pi)$。扣掉 $P$ 有界的零密度集，即得 (3)。这一步把尺度占比传入柱内低能谱，保留了磁点在每个能级上的重叠。

同一结论适用于**实际减弱耦合**的柱。固定上述 $d$，存在 $M,H,\kappa>0$，把 (3) 的谱全部换成 $b_n=\beta_c-\kappa n^{-2}$ 的中心磁谱仍成立。事实上 (6)–(7) 的逐点改键费用给 $q_{W,b_n}(n)\ge q_W(n)-C\kappa n^{-2}M S(n)$。按 $k=n$ 分割 (1) 的和，尾部由单调性至多 $C n^2q(n)\le C J(n)$，故 $S(n)\asymp J(n)\asymp\sqrt n P(n)$。在上式的方括号中只需再付 $C\kappa M$，而 $q_{W,b_n}(\lfloor n/2\rfloor)\le q(\lfloor n/2\rfloor)$ 仍成立。选择 $M,H$ 后再取足够小的固定 $\kappa$，所需正余量保留。这证明低能权确实存在于这条亚临界有限矩阵轨迹。

## 正谱可达到半密度

以下正谱检验说明仅靠上述两点标量约束，尚无法取得严格幂次增益。取 $r_j=e^{j^2}$，$w_j=j(r_jr_{j+1})^{-1/4}$，置
$$
 L_0(r)=\sum_{j\ge1} w_j e^{-r/r_{j+1}},\qquad
 q_0(n)=L_0(n)/(4\pi n)\quad(n\ge1).
$$
这是一份有限正 Yukawa 混合，只检验上述标量推理。在 $r_j\le r\le r_{j+1}$ 且 $j\ge2$ 时，$U_0^L(r)=\int_0^r L_0(s)ds\ge c(w_{j-1}r_j+w_j r)$。因 $w_{j-1}w_j r_j\asymp j^2$，有 $U_0^L(r)/\sqrt r\ge cj$，且 $L_0(r)U_0^L(r)\ge cj^2$。故这一例满足低 $P$ 集稀少以及 Duminil-Copin–Panis 的标量下界 $nq(n)J(n)\gtrsim1$。

该段全程 $c w_j\le L_0(r)\le Cw_{j-1}$，因为比 $j-1$ 更早的质量总贡献为 $O(\exp[-r_j/r_{j-1}])$。因此 $q_0(n)=n^{-3/2+o(1)}$。在每段去掉开头 $3\log j$ 的对数长度后，全部旧质量的贡献是 $O(e^{-j^3})$，余段 $L_0(r)\asymp w_j$。对任意固定 $K>0$，$\sqrt r L_0(r)>4\pi K$ 的分界因此在对数中点减 $2\log j+O_K(1)$ 的位置，两侧各自的判定只差一个有界宽度。第 $j$ 段长 $2j+1$，累计误差为 $O(j\log j)$，最后一个未完段长 $O(j)$，相对总长 $j^2$ 均消失。故该例在 (1) 的实际密度恰等于 $1/2$，同时 $p_*=3/2$。要把 (1) 或 (3) 中的任意固定 $K$ 提升成 $n^\epsilon$，需额外使用 Ising 相互作用的信息。
