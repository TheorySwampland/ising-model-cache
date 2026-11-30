# 用两条原磁腿的能差下盖时间键和交换子的软吸收谱

取精确临界、零场三维最近邻无限自由态，以 $T=e^{-H}$ 为原时间转移，$Z=Z_0$、$\psi=Z\Omega$。记 $\rho$ 为 $\psi$ 的格点能量谱，$q(n)=\int e^{-nE}d\rho(E)$。实际中心化时间键向量 $W=ZTZ\Omega-q(1)\Omega$ 的谱记为 $\nu$。原临界态的聚类使它在零能没有原子。有以下两个下界。
$$
 \begin{aligned}
   &\liminf_{s\downarrow0}
     \frac{\log \nu((0,s])}{\log s}\le5,\qquad
       \nu((0,s])\ge c_\epsilon s^{10+\epsilon}
                         \quad \text{于全部充分小 }s;\\
   &q(n)=n^{-p}\ell(n),\quad 1\le p\le3/2
       \quad\Longrightarrow\quad
     \limsup_{s\downarrow0}\frac{\nu((0,s])}{s^2q(\lfloor1/s\rfloor)^2}>0 .
 \end{aligned}                                                       \tag{1}
$$
$\ell$ 为正慢变函数。这是固定**一条纵向近邻键**的正谱，无须将原横截面方差或零动量纤维换成点源。以前的局部图完成已给全临界软谱和指数小的下界。[原纵向键及其聚类](../../critical-3d-ising-non-gaussian-tangent/work/bond-spectral-gap.md)

## 物理键协方差的磁腿行列式

取一个格柱上的四个时间 $-1,0,n,n+1$，$n\ge1$。两枚键的协方差恰为 $B(n)=\langle W,T^n W\rangle$。原四端换源把每一种配对中的同一负累积量上盖于两倍该配对的两条磁腿。于是从跨腿的两个配对可得
$$
 \begin{split}
   B(n)&\ge q(n)q(n+2)-q(n+1)^2\\
     &=\tfrac12\iint e^{-n(E+F)}
              (e^{-E}-e^{-F})^2\,d\rho(E)d\rho(F).
 \end{split}                                                         \tag{2}
$$
右边在每个 $n$ 都是正谱的 Laplace 变换。它用原奇谱的两份独立拷贝给真实纵向偶键作证。式 (2) 比较各热时刻的读数；下文不会将其直接当成逐 Borel 集的测度支配。[四端行列式不等式](pair-threshold-temperature.md#两条奇腿的行列式下界) · [原近邻键向量](one-step-bond.md#时间边给一个反对易恒等式)

记 $p_*=\liminf[-\log q(n)]/\log n\in[1,3/2]$。可先固定 $p_l<p_*$、$p_h>3-p_*$，任意靠近两端。全原格有 $c(1+n)^{-p_h}\le q(n)\le C(1+n)^{-p_l}$。下界来自三维点态临界不等式 $q(n)\ge c/[n\sum_{j\le Cn}(1+j)q(j)]$ 的常数比较及上述上界；若只求 (1) 的全尺度 $10+\epsilon$，也可直接取通常的两界 $c n^{-2}\le q(n)\le C n^{-1}$。[原临界点态下界](https://arxiv.org/html/2404.05700v2#S1.SS1) · [三维壳预算的格上形式 (2)](marginal-shell-scale.md)

于是 $s\downarrow0$ 有
$$
 c\,[s/\log(2/s)]^{p_h}\le \rho([0,s])\le C s^{p_l}.               \tag{3}
$$
上盖取 $\lfloor1/s\rfloor$ 的热矩。下盖取 $N=\lceil M\log(2/s)/s\rceil$，高于 $s$ 的热尾至多 $e^{-Ns}$；固定 $M>p_h+1$。置 $r_n=c_0 q(n)^{1/p_l}$，$c_0$ 小到 $\rho([0,2r_n])\le q(n)/2$，同时 $nr_n\le C$。在 (2) 中限制 $E>2r_n,\,F\le r_n$。第一项的热质量至少为 $q(n)/2$，第二项由 (3) 下盖，且 $|e^{-E}-e^{-F}|\ge c r_n$。从而
$$
 B(n)\ge \frac{c}{[\log(2+n)]^{p_h}}\,
                    q(n)^{1+(p_h+2)/p_l}.                            \tag{4}
$$
对全部小 $s$ 再取 $n=\lceil M\log(2/s)/s\rceil$，使 $\|W\|^2 e^{-ns}$ 可由 (4) 的一半支付。这给每个 $\epsilon>0$ 的全尺度下盖 $c_\epsilon s^{5(3-p_*)/p_*+\epsilon}$，特别得到 (1) 的第二个不等式。另在实现 $p_*$ 的 $n$ 上用 (4)，可令 $p_l,p_h$ 逐次趋于 $p_*,3-p_*$，得 $B(n)\ge n^{-5-o(1)}$ 的子列。若对某 $\epsilon>0$ 有 $\nu((0,s])=O(s^{5+\epsilon})$ 于全部小 $s$，Laplace 分部积分将给 $B(n)=O(n^{-5-\epsilon})$，矛盾。这给 (1) 首式。

在正则支，按 $e^{-nE}d\rho(E)/q(n)$ 抽 $E$。$nE$ 的 Laplace 变换趋于 $(1+t)^{-p}$，而 $t=-1/2$ 时也有一致界，均来自正则变化，非整数热长用相邻整数夹逼。因此 $nE$ 依律趋于单位率 Gamma$(p)$ 且各固定阶矩收敛。$n(1-e^{-E})-nE\to0$ 于 $L^2$，故 (2) 右侧渐近于 $p\,q(n)^2/n^2$。若 $\nu((0,s])=o(s^2q(\lfloor1/s\rfloor)^2)$，对 $B(n)=\int_0^\infty e^{-t}\nu([0,t/n])dt$ 用 Potter 界和支配收敛即得 $B(n)=o(q(n)^2/n^2)$，矛盾。直接以 $n=\lceil M s^{-1}\log(2/s)\rceil$ 截尾另给全尺度 $\nu((0,s])\ge c_\epsilon s^{2p+2+\epsilon}$。

## 在真正的四点双交换子中读低偶能

设 $K_X(t)=i[Z_X(t),Z_X]$、$\widetilde K_X(t)=K_X(t)-\omega(K_X(t))$，其中 $t$ 为**原格**实时间。给定 $\epsilon>0$，存在预先固定的 $t_*>0$ 和趋零能窗 $s_j$，使
$$
  \|{\bf1}_{(0,s_j]}(H)\widetilde K_0(t_*)\Omega\|^2
    \ge s_j^{\,b+\epsilon},\qquad
 b=\begin{cases}
    5,&\text{一般临界二点},\\
    2p+2,&q(n)=n^{-p}\ell(n).
   \end{cases}                                                       \tag{5}
$$
也可在一个固定有界正时间区间（可依 $\epsilon$）对 $t$ 取上确界，使正则支的同一幂对全部小 $s$ 成立；一般支全尺度可取 $b=5(3-p_*)/p_*$。一个真实微观固定时差已经能够对一列趋零的偶能窗产生此正吸收权。

具体令 $P_s={\bf1}_{(0,s]}(H)$，使用
$$
        F_s(z)=e^{izH}P_s Z e^{-izH}\psi-P_s Z e^{izH}\psi .
$$
在每条先固定的上半条带 $0\le\Im z\le H_0$，有与 $s<1$ 无关的范数上盖 $M_{H_0}\ge1$。$\|e^{H_0H}\psi\|$ 由整数逆步的局部共轭给出，全格耗尽在先。实边界范数平方是所测的正谱，$F_s(i)=-2P_s W$ 为原近邻转移的精确反对易恒等式。取标量投影到 $F_s(i)$ 的方向。对任意小的 $\xi>0$，先取大 $H_0$、再取小 $\delta>0$ 和大 $T_0<\infty$，使 $I=[-T_0,-\delta]\cup[\delta,T_0]$ 在 $z=i$ 的条带调和测度 $\alpha>1-\xi$。上边界的总调和质量是 $1/H_0$；下边界有连续可积的密度。次调和性给
$$
 \int_I\log\frac{M_{H_0}^2}{\|F_s(t)\|^2}\,d\omega_i(t)
                                  \le\log\frac{M_{H_0}^2}{4\nu((0,s])}.
                                                                    \tag{6}
$$
取 $\nu((0,s_j])\ge s_j^{b+\xi}$ 的子列；将 (6) 除以 $\log(1/s_j)$ 并在左侧用 Fatou。取 $\xi$ 小到 $\alpha (b+\epsilon)>b+\xi$，便有一个固定 $t$ 的下极限严格小于 $b+\epsilon$。$K(-t)$ 是 $-K(t)$ 的真幺正平移，谱范数相同，因而可取 $t_*>0$。全尺度上确界版本直接对 (6) 取平均。[原一步键到实时间的解析向量](one-step-bond.md#进入任意低能偶扇区的实时间信号)

对任意先固定的非零宏观横向位移 $d_0\in\mathbb R^2$，取充分小 $c=c(d_0)>0$、$R_j=\lfloor c/s_j\rfloor$、$Y_j=\lfloor R_jd_0\rfloor$。原全谱硬锥保证 $H\le2s_j$ 时 $|k\cdot Y_j|<\pi/3$。于是同两份真实交换子也给
$$
 \Re\langle\widetilde K_0(t_*)\Omega,\,
          P_{s_j}\widetilde K_{Y_j}(t_*)\Omega\rangle
    \ge\tfrac12\,\|P_{s_j}\widetilde K_0(t_*)\Omega\|^2 .           \tag{7}
$$
这保留两组宏观分离的空间位置，一组内部两枚磁自旋共用一个横点。可将 $P_{s_j}$ 换为在 $[0,s_j]$ 为一、$[2s_j,\infty)$ 为零的非负光滑谱权，低能相位仍给相同下盖；真空均值已经减去。这种软谱读取可用对整个交换子作共同的实时间平移来实施。各格点用磁化长腿 $h_R^{-1/2}$ 定标时，在正则支 (5)–(7) 的四点读数是 $R^{-2-o(1)}$ 或更大。每组内的时间差仍是固定微观量，主目标所需的固定宏观四磁下界尚缺。[原转移的全谱硬锥](local-transfer-cone.md)
