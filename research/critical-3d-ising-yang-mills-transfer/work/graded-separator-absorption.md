# 两枚零壳势的磁钟与确定自由盒出口

取三维精确临界原态，假设所有大格距有 $q(r)\asymp r^{-3/2}\ell(r)$，$\ell>0$ 慢变。写 $n=R^3$、$u=\chi_R$。在一个固定放大立方上取至少为一的非负光滑体窗，其原方差归一负四阶为 $d_R$。对每个充分大的整数 $R$，
$$
  m_R=\beta_c\sum_{i\in Q_R,\ z\notin Q_R,\ i\sim z}G_{Q_R}^{\rm f}(0,i)
                     \ \ge\ c\,d_R^{-1/8}.                            \tag{1}
$$
检验仍在原格的一批固定站点开均匀钟。两枚有号源在同格从属参照中都在壳上产生零磁势，故真实平方跳的终端预算从 $T^3\sqrt{d_R}$ 降为 $T^2\sqrt{d_R}$。投回单中心立方出口时用的是这些源的内外部分，而清除试验始终在同一个图上进行。[原钟的平移平方预算 (2)](separator-dose-rate.md#终端系数只付空间平方平均) · [自由盒的逐端出口 (10)](separator-root-occupation.md#厚壳中只测盒心的出口总量)

## 让精度源在固定立方内实现

在格胞内积 $\langle v,w\rangle_n=n^{-1}\sum_x v_x w_x$ 中，原协方差算子是 $A=G_c/u$，对应的磁读数为 $(nu)^{-1/2}\sum_xw_x\sigma_x$。同格 Markov 参照为 $B=F(\mathcal L)/u$，精度为 $Q=u\,p(\mathcal L)$、$p=1/F$，$\mathcal L$ 为最近邻格 Laplacian。对任何固定倍数盒的行列限制有 $\|A-B\|_{2\to2}\le C R^{-\zeta}$，某个固定 $\zeta>0$。$Q$ 在相距固定比例 $R$ 的两站间有负的非对角项，其绝对值至少 $c/n$。这两条分别来自原格位置谱比较和 $p$ 在 $[c/R^2,C/R^2]$ 非零的缩放跳谱；双侧慢变包络已足够。另有 $p(R^{-2})\asymp1/u$。[同格有限精度和实跳的证明](separator-dose-rate.md#同一格上保住可变小球的跳跃)

分 $I=Q_{\lfloor R/4\rfloor}$、$P=Q_{2R}\setminus I$、$O=\mathbb Z^3\setminus Q_{2R}$。固定非负、非零、光滑的采样势 $\phi,\psi$，支撑分别紧含在 $I$、$O\cap Q_{4R}$ 的宏观小球内；两源高度均为一阶。在全格取 $w=Q\phi,v=Q\psi$。于是 $Bw=\phi,Bv=\psi$，可由 Fourier 乘子相消或暂加质量后送到零得到。这两枚有号精度源原本有长尾。对 $\phi$ 或 $\psi$ 所得的 $w$ 均有
$$
       \|w\|_\infty\le C,\qquad
       \sum_x\sup_{a\in Q_R}|w(x+a)|\le Cn .                          \tag{2}
$$
事实上 Bernstein 表示写 $p(\lambda)=p(0)+b\lambda+\int(1-e^{-t\lambda})\,\nu(dt)$。光滑性给 $\|(1-e^{-t\mathcal L})\phi\|_\infty\le C\min(1,t/R^2)$，由 $u p(R^{-2})\le C$ 即得第一式。在距势支撑至少 $cR$ 处，$w$ 是负跳核对该非负势的卷积。该核在 $|y|\ge cR$ 的行和至多 $C p(R^{-2})$：格简单游走的二阶矩给 $\Pr(|X_t|\ge cR)\le C\min(1,t/R^2)$，再按 $\nu$ 积分。为计远部的平移上确界，在卷积中改用 $\sup_{a\in Q_R}\phi(z+a)$，它有 $O(n)$ 总量；其余固定倍数盒用第一式。证得 (2)。

选 $K=Q_{8R}$ 并令 $a$ 在 $Q_R$ 均匀。对 $K+a$ 外的实际精度源，用参照过程的首次入盒次概率核 $H_{K+a}(x,y)$ 扫回该盒，若过程永不入盒则不加任何质量。平均这些**源**后得实际要使用的确定格权
$$
  w^\#(y)=E_a\!\left[\mathbf1_{y\in K+a}
       \left(w(y)+\sum_{x\notin K+a}w(x)H_{K+a}(x,y)\right)\right]
$$
以及同样的 $v^\#$。强 Markov 性给在共同核 $Q_{7R}$ 上逐点 $Bw^\#=\phi$、$Bv^\#=\psi$。确实从盒外访问任一盒内站的 Green 核，可先在首次入盒位置分解。两份新源都支撑在 $Q_{9R}$，且 $\|w^\#\|_\infty+\|v^\#\|_\infty\le C$：把出发点写成 $x+a$，对每个固定 $x$ 有 $\sum_{a\in Q_R}H_K(x,y-a)\le1$，再用 (2) 并除以 $|Q_R|$。移盒平均在此把可能集中的首次入点摊开，之后的物理钟不随机移动。

由于 $v$ 的盒外尾非正，在 $I$ 上有 $v^\#\le v=Q\psi$。因此保有固定的精度交叉项
$$
             -\langle\phi,v^\#_I\rangle_n\ge
                -\langle\phi,Q\psi\rangle_n\ge c_0>0 .               \tag{3}
$$
右端可只计两势正平台间的格跳。即使扫回的源落在内核，它也与所需的符号相同。这一步不要求原 Ising 的格精度本身有 Markov 符号。

## 删域噪声及两源抵消

壳上每站用速率 $1/u$ 运行到 $T\ge1$。以 $\mathcal A_T=E G_{H_T}/u$ 表原双真空清除后的归一磁核，$A_T=A-TA_{\cdot P}(I+TA_{PP})^{-1}A_{P\cdot}$ 为同格原高斯 ridge。写 $E_T=A_T-\mathcal A_T$。真实冻结终端的平方漂移给 $0\preceq E_T\preceq A$。因 $w^\#,v^\#$ 参考势在 $P$ 恰为零、源的格胞 $L^2$ 范数有界，同格比较给 $\|(A w^\#)_P\|_{2,n}+\|(A v^\#)_P\|_{2,n}\le C R^{-\zeta}$。因此原终端向量 $(I+TA_{PP})^{-1}(Aw^\#)_P$ 的格胞 $L^2$ 范数至多 $C R^{-\zeta}$。在 $Q_{7R}$ 的有界测试上还有 $\|A_T w^\#-\phi\|_{2,n}+\|A_T v^\#-\psi\|_{2,n}\le C(1+T)R^{-\zeta}$，此处左边仅取该盒。

对 $w^\#$ 在[真实终端噪声 (1)–(2)](../../critical-3d-ising-free-tangent/work/bulk-mask-increment.md#冻结终端线性系数的正误差)中保留终端向量本身的范数。第一项平方跳至多 $CT\sqrt{d_R}$；第二项由[平移平方平均](separator-dose-rate.md#终端系数只付空间平方平均)至多 $CT\sqrt{d_R}R^{-2\zeta}$。故 $T=R^{o(1)}$ 时
$$
       E_T(w^\#,w^\#)+E_T(v^\#,v^\#)\le C T^2\sqrt{d_R}.             \tag{4}
$$
各双线性型使用格胞内积。截断源 $v_I^\#,w_I^\#$ 虽未必有小的壳势，其 $E_T$ 二次型只需用原方差 $A$ 的统一常数上盖。正定 Cauchy 因此给混合替换费用 $CT d_R^{1/4}$。以下对 (3) 的非零内积及 $\langle w_I^\#,\psi\rangle_n=0$ 分别把两枚势换为 $\mathcal A_T w^\#,\mathcal A_T v^\#$，得到
$$
 c_0\le
 \left|\langle v_I^\#,\mathcal A_T w^\#\rangle_n-
              \langle w_I^\#,\mathcal A_T v^\#\rangle_n\right|
      +C T d_R^{1/4}+C(1+T)R^{-\zeta}.                              \tag{5}
$$
两项中内核至内核的部分由对称性准确相消。对内核至 $P$，壳子块耗散界 $\mathcal A_{T,PP}\preceq I/T$ 及原内核方差上盖给 $C/\sqrt T$。对内核至 $O$，先取源的绝对值（余图二点逐项非负），再在每个内端 $x$ 的 $x+Q_R$ 作 Simon–Lieb。所有出口均在同一片 $P$，所有外端皆在该移动盒外。壳源是内端权与总质量 $m_R$ 的单中心出口核卷积，其格胞 $L^2$ 范数至多 $C m_R$。用同一壳耗散界以及外源的有界原方差，得 $C m_R/\sqrt T$。这两个步骤对已扫回的有号源使用原余图，未把参照游走的首次入点换成 Ising 的真实格点出口。

在 (5) 取 $T=c_1 d_R^{-1/4}$，固定 $c_1>0$ 足够小。反泡图及正则边际给 $d_R^{-1}=R^{o(1)}$，故有限尺度的 $R^{-\zeta}$ 误差趋零。若 $T\ge1$，(5) 迫使 $1+m_R\ge c\sqrt T$；若 $T<1$，临界锐长度本身给 $m_R\ge1$。合并并调整常数即证 (1)。所有真实清除比较均可在每个固定 $R,T$ 先自由耗尽；参照只用于预选两枚有限源及界定初始格磁势。
