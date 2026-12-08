# 从热三点响应到键能与自旋场的联合律

在原三维最近邻模型中，用临界盒总键能自身的标准差 $v_k$ 归一化键能场 $W_k$，用 $(k^3u_k)^{1/2}$ 归一化自旋场 $M_k$，记号见[三点响应](energy-scale.md)。设轴向临界二点满足 $G_c(ne_1)\asymp n^{-3/2}(1+\log n)^a$，$a\ge0$。在[临界键能](thermal-energy.md)构造的密度一二幂指数集上，对其全部 $2^n\le k<2^{n+1}$，有如下联合极限：若 $M_k$ 沿子列有有限维极限 $M$，则
$$
                         (W_k,M_k)\ Longrightarrow\ (\mathcal W,M)
                         \quad\text{（有限维分布）},
$$
其中 $\mathcal W$ 为单位强度白噪声，与 $M$ 独立。该结论也涵盖 $v_k/u_k\to0$ 的子列。[FK 簇质量的推广](energy-scale.md)还允许在磁化一侧同时保留有限组簇质量观测。证明只需控制有一枚键能及两枚自旋的响应，因而无须先建立 $W_k$ 的所有高阶混合矩。

## 有限图上的特征函数估计

取任意有限零场 Ising 图，自由边界，铁磁耦合；先设所测各键具有相同的开边参数 $0<p=1-e^{-2J}<1$。记 $B_e=\sigma_i\sigma_j$，$E=\sum_e a_e B_e$、$S=\sum_x b_x\sigma_x$、$S_+=\sum_x |b_x|\sigma_x$，其中系数均为实数。在 Edwards–Sokal 联合律中写
$$
 F(\omega)=e^{-i\sum_e a_e}\prod_e\left(1+\frac{e^{2ia_e}-1}{p}\omega_e\right),\qquad
 H(\omega)=\prod_C\cos\Big(\sum_{x\in C}b_x\Big),\qquad
 K(\omega)=\sum_C\Big(\sum_{x\in C}|b_x|\Big)^2 .
$$
给定自旋，满足键独立以概率 $p$ 打开，故 $\mathbb E[F\mid\sigma]=e^{iE}$；给定开边，每个簇独立取色，故 $\mathbb E[e^{iS}\mid\omega]=H$、$\mathbb E[S_+^2\mid\omega]=K$。两次条件期望给出 $\langle e^{i(E+S)}\rangle=\mathbb E_{\rm FK}[FH]$。因此联合特征函数与边缘特征函数之积的差就是 $\operatorname{Cov}_{\rm FK}(F,H)$，这里复值第一项按线性延拓处理。

打开一条合并簇 $C,D$ 的键，$\Delta K=2|b|(C)|b|(D)$，其中 $|b|(C)=\sum_{x\in C}|b_x|$。余弦加法公式给 $|\Delta H|\le |\sin b(C)\sin b(D)|\le\Delta K/2$；簇内开键两项增量均为零。再令 $l_e=\sup|\Delta_e F|$、$L=\sum_e l_e\omega_e$。由于
$$
 \left|1+\frac{e^{2ia}-1}{p}\right|^2
     =1+\frac{2(1-p)(1-\cos 2a)}{p^2},\qquad
 l_e\le C_p |a_e|\exp\!\left(C_p\sum_j a_j^2\right),
$$
四个实函数 $L\pm\Re F,L\pm\Im F$ 及两个实函数 $K/2\pm H$ 均逐边递增。对任意符号组合使用 FK 正关联，配对相加消去交叉项，得 $|\operatorname{Cov}(\Re F,H)|,|\operatorname{Cov}(\Im F,H)|\le\operatorname{Cov}(L,K)/2$。最后
$$
 \operatorname{Cov}_{\rm FK}(\omega_e,K)
     =\operatorname{Cov}(\omega_e,S_+^2)
     =\tfrac p2\operatorname{Cov}_{\rm Ising}(B_e,S_+^2).
$$
合并得到可直接用原模型测量的估计
$$
 \left|\langle e^{i(E+S)}\rangle-\langle e^{iE}\rangle\langle e^{iS}\rangle\right|
 \le C_p \exp\!\left(C_p\sum_e a_e^2\right)
             \sum_e |a_e|\operatorname{Cov}_{\rm Ising}(B_e,S_+^2).       \tag{1}
$$
键能减去常数只改变左侧复差的相位。固定有限支撑时，通过自由盒耗尽，上式也适用于无限格。

## 尺度极限和二幂指数的密度

对任意有限组实测试，取其带 Fourier 参数的线性组合，将系数分别吸收到 $a_e,b_x$。键能系数大小为 $O(1/v_k)$，因 $v_k^2\ge ck^3$ 有 $\sum_e a_e^2=O(1)$。取固定非负光滑包络分别上盖键、自旋测试的绝对值。GKS 逐项给 $\operatorname{Cov}(B_e,\sigma_x\sigma_y)\ge0$，故 (1) 的右端至多为常数倍的 $\langle W_k(f)M_k(h)^2\rangle$，其中 $f,h$ 是这两个包络。[三点响应定理](energy-scale.md)使此项趋零。由联合特征函数的唯一性，任一同时的有限维极限均分解为两种场的边缘律之积。在正则对数分支的上述密度一尺度上，边缘律由[键能白噪声定理](thermal-energy.md)确定，这给出开头的结论。

只设 $p_*=3/2$ 时，给定任意 $0<\rho<3/4$，仍可选下自然密度至少 $\rho$ 的二幂指数集，使其全部尺度区间上有同一特征函数分解。此时键能边缘律的高斯性仍待证明。[三点响应的尺度判据](energy-scale.md)需要能量协方差在每个固定比例环带的质量相对消失，以及 $\lim_{b\downarrow0}\limsup_k u_{\lceil bk\rceil}/u_k=0$。第一条已在密度一的二幂指数成立。现量化第二条的尺度数。

写 $s_n=\log_2 u_{2^n}=3n/2+o(n)$。由[滑动红外界](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md)，对 $n,J\ge1$ 有 $s_{n+J}-s_n\le 2J+C_0$，其中 $C_0$ 与 $J$ 无关。固定 $0<\alpha<3/2$ 及整数 $J$，把 $s_{Jm}-\alpha Jm$ 达到过去最大值的 $m$ 标出。到 $m$ 为止的最大值为 $(3/2-\alpha)Jm+o(m)$，其每个正增量至多 $(2-\alpha)J+C_0$，且都发生在标记处。于是标记的下密度至少为
$$
                      \frac{3/2-\alpha}{2-\alpha+C_0/J}.
$$
每个标记保留整段 $Jm\le n<J(m+1)$。对这段内的任意 $2^n\le k<2^{n+1}$ 和 $1\le l\le k$，由记录不等式及单调性得 $u_l/u_k\le C_{J,\alpha}(l/k)^\alpha$：把 $l$ 向上取整到最近的 $2^{Jj}$ 即可，若取整超过 $2^{Jm}$ 则直接用 $l/k\ge2^{-J}$。因此每个保留区间满足第二条判据。先取足够小的 $\alpha$，再取足够大的固定 $J$，与第一条的密度一集相交，便得到所需下密度。
