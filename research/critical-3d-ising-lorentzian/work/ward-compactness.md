# 下行磁谱的两端振子强度与迹紧性

在正 Coulomb 振幅分支，把单个磁化源限制在固定横向盘、宏观 $L^2$ 范数至多为一。无论源如何随尺度选取，它经 $RH\ge K$ 的真正奇态返回固定低偶波包的振幅都至多为 $C/K$。估计对输入与读出两端插入不同磁源同样成立。因而常数级 Ward 返回至少需要 $cK$ 个这样的正交方向才能承载。在一般 SQ 上也有趋零的单模式上界。如果在原格上另能为返回算子的负特征值证明一致的可加尾，固定四磁源便有常数缺口。

中间能区还有一个只测单站的正谱检验。将 $Z_0$ 作用在一枚固定形状的低偶波包上，投影到真实磁化的能量动量循环空间，取其方差归一化的正振子测度 $\eta_{\chi,R}$。在正 Coulomb 分支，任何非降 $w\ge1$ 若满足 $\int_2^\infty dE/[Ew(E)]<\infty$，则中间能区内的 $\int w\,d\eta_{\chi,R}$ 必须发散。该积分门槛由两端正性和原单自旋的谱增长决定。固定光滑磁化柱函数的中能振子质量趋零，(7) 确认了连接这一观察与 Ward 读数还需要控制的局域谱。[固定柱函数的微观振子谱，式 (5)](microscopic-oscillator-measure.md) · [原格下行和规则](compact-energy-ward.md)

## 两端的原转移二次型

沿用 $D=RH$，$T=e^{-H}$，$h_R$ 为 SQ 高度，$s_R=R^2h_R$。令

$$
X_g=\frac1{R^2\sqrt{h_R}}\sum_x g(x/R) Z_x,\qquad
\|g\|_{2,R}^2=R^{-2}\sum_x|g(x/R)|^2,\qquad
Q_R(E)=s_R\,2\sinh(E/R).
$$

取和规则中的固定偶末态 $\chi_R=f(D)\zeta(\mathsf P)B\Omega$，$B=X_bX_d-\omega(X_bX_d)$，其中 $f$ 光滑且支撑紧含正半轴，$\zeta$ 是固定光滑紧动量截止。对支撑在固定盘的任意格函数 $g$，有

$$
\begin{split}
\|Q_R(D)^{1/2}X_g\Omega\|^2 &=\gamma\|g\|_{2,R}^2,\\
\|Q_R(D)^{1/2}X_g\chi_R\|^2&\le C\|g\|_{2,R}^2,\qquad
\|X_g\chi_R\|\le C\|g\|_{2,R}. \tag{1}
\end{split}
$$

第一式是逐站精确的振子和。第二式在真实的紧能偶态上，需处理两次自旋插入之间的逆转移。先令 $g$ 为实，$X=X_g$。原单步恒等式给 $[Z_x,T^{-1} Z_y T]=0$ 于 $x\ne y$，同站交换子的范数由只依 $\beta_c$ 的常数控制，因其是局部翻转与有界近邻权之积。故

$$
 \|[X,T^{-1}XT]\|_{\rm op}\le C\|g\|_{2,R}^2/s_R .
$$

对该交换子，左端取 $\chi_R$，右端取 $T^{-1}\chi_R$，精确得到

$$
\langle X\chi_R,T^{-1}X\chi_R\rangle
 =\langle\chi_R,[X,T^{-1}XT]T^{-1}\chi_R\rangle
   +\langle XT^{-1}\chi_R,T XT^{-1}\chi_R\rangle . \tag{2}
$$

在右端减去 $\langle X\chi_R,TX\chi_R\rangle$。$\|T^{-1}\chi_R\|$ 一致有界。第二项的改变量至多为 $C\|g\|_{2,R}^2/R$，因为

$$
\|X\chi_R\|+\|XT^{-1}\chi_R\|\le C\|g\|_{2,R},
\qquad \|X(T^{-1}-1)\chi_R\|\le C\|g\|_{2,R}/R .
$$

具体地，$\zeta(\mathsf P)B\Omega$ 作为原层的随机变量有一致 $L^4$ 界，动量截止有绝对可和的空间卷积核。将 $f(E),e^{E/R}f(E),R(e^{E/R}-1)f(E)$ 分别当作 $e^{-E}$ 的函数展开为 Chebyshev 级数。三者在同一紧能窗上的所有固定阶导数一致有界。第 $j$ 个多项式作用于该初始层变量的 $L^2,L^4$ 范数分别至多 $C,C7^j$。单位 $L^2$ 格形状的 $X_g$ 由平面 SQ 行和、GKS 及 GHS 有共同次高斯尾。在 $|X_g|\le C_1\sqrt{1+j}$ 与补集分别估计，乘一枚 $X_g$ 后的 $L^2$ 范数至多 $C'\sqrt{1+j}$，足以支付三个级数。最后 $s_R/R=Rh_R\le C$ 由红外界给出。复形状按实、虚部扩展上界。可先在有限圆柱证明 (2)，随后固定 $R$ 耗尽；逆转移在有限支撑自旋上的共轭与低能乘子都有上述统一界。[单步 Pauli 交换子](rotation-spectral-reserve.md) · [中间层 Markov 截尾](sharp-time-trace.md) · [单位空间 $L^2$ 球的切片矩](crossed-light-cone.md)

## 任意单模式的上界与所需的谱理想

取固定实盘形 $a$，在盘内的离散宏观空间 $\mathcal K_R=L^2(U,d\mu_{2,R})$ 上定义 $S_0g=X_{ag}\Omega,\ S_1 g=X_{ag}\chi_R$。若 $W=W(D,\mathsf P)$ 是 $0\le W\le1$ 的联合谱乘子，定义空间矩阵 $K_R=S_1^*WS_0$，则

$$
\operatorname{Tr}K_R=\frac1{R^2h_R}\sum_x a(x/R)^2
       \langle Z_x\chi_R,WZ_x\Omega\rangle . \tag{3}
$$

这是在格点正交基 $R{\bf1}_{\{x\}}$ 中取迹得到的原四磁端。$W$ 可额外限在 $Z_0\Omega$ 对 $(D,\mathsf P)$ 的循环子空间 $\mathcal M_R$ 上，因 $S_0$ 已在其中。设保留的磁循环谱满足 $D\ge K\ge1$。在 (1) 的两个有界算子之间插入 $W Q_R(D)^{-1}$ 得

$$
\|K_R\|_{\rm op}\le \frac{C}{s_R\,2\sinh(K/R)}
                  \le\frac{C}{Rh_R K}. \tag{4}
$$

特别地 $Rq(R)\to A_c>0$、$h_R=q(R)$ 时得到 $C/K$。另有对所有 SQ 都有效的 $C(K^{-1/2}+R^{-1/2})^{1/2}$ 上界。用 $\|S_1\|\le C$ 和 $S_0$ 的锐层高能尾即可。该尾的一致性来自原切片时间平移证明：对协方差差矩阵先取绝对行和，在距离 $r\le n$ 处用 $3/2$ 次 SQ 包络，在 $r>n$ 用一次梯度多付 $n/r$。Schur 界给 $E|X_g(n)-X_g(0)|^2\le C(n/R)^{1/2}\|g\|_{2,R}^2$，再取 $n=\lceil R/K\rceil$，$K>R$ 时取一。[锐层时间差及高能尾，式 (1)–(2)](sharp-time-trace.md)

令 $D_R^-=[-\operatorname{Re}_{\rm op}K_R]_+$，$\operatorname{Re}_{\rm op}K_R=(K_R+K_R^*)/2$。若 (3) 的实部至多为 $-c$，则 $\operatorname{Tr}D_R^-\ge c$。记 $b_R'=\|K_R\|_{\rm op}$。承载负谱迹 $\eta$ 的投影，其秩至少为 $\eta/b_R'$。此外

$$
 \operatorname{Tr}\,(D_R^-)^p\ge c(b_R')^{p-1}
 \quad (0<p<1),\qquad
 \operatorname{Tr}\big[D_R^-\log(1/D_R^-)\big]\ge c\log(1/b_R')
 \quad (b_R'<1). \tag{5}
$$

零特征值对末式贡献为零。于是正 Coulomb 中，给该窗口证明一致 $S_p$ 准范数界（任一 $p<1$）就会与原模型回返冲突。对一般 SQ，若在无界记录上对和规则中的窗口、所有充分大固定 $K$ 一致证明该界，则先由 (4) 旁的全 SQ 上界选择大 $K$，再由 $\operatorname{Tr}D_R^-\le(b_R')^{1-p}\operatorname{Tr}(D_R^-)^p$ 排除返回，和规则的另一项就给一枚固定原磁源常数缺口。

精确的一侧条件只须控制趋零特征值承载的质量。若其上极限小于和规则保证的 $c$，就无法出现该返回。一个与 $c$ 无关的充分条件是 $\lim_{N\to\infty}\sup\sum_{j>N}\lambda_j(D_R^-)=0$，其中特征值按降序排列，上确界取所需尺度和窗口。每一项由 (4) 控制，尾由该条件控制。单有 $\sup\|D_R^-\|_{S_1}<\infty$ 已允许 $N^{-1}$ 乘秩 $N$ 投影，其迹为一而算子范数趋零。故在纯 Schatten 幂次中，$p=1$ 是确切边界。

## 将同一 Ward 读数放进微观振子空窗

现在假设 $Rq(R)\to A_c>0$。取 $n_R=u_R=\lceil\exp(\sqrt{\log R})\rceil$、$L_R=R/u_R$，并置 $\epsilon_R=2\log(1/q(R))/n_R\to0$。可选 $K_R\to\infty$ 足够慢、$K_R=o(L_R)$，使 (3) 对下面的单一正乘子满足 $\operatorname{Re}\operatorname{Tr}K_R\le-c$：

$$
W_R=(m(\mathsf P/L_R)-m(\mathsf P/K_R))\,T^{n_R}
        {\bf1}_{\{H\le\epsilon_R\}} . \tag{6}
$$

这里 $m$ 是在单位盘上等于一、在半径二外等于零的光滑径向不增函数。原磁循环的硬锥使其支撑落在 $\Gamma_R=\{D\ge c_1K_R,\ H\le\epsilon_R\}$。[原磁谱锥](lattice-magnetic-cone.md)

说明 (6) 中的三项可同时使用。对上端 $m(\mathsf P/L_R)$ 作位移展开，在两个自旋间另插 $n_R$ 个整数热步。对最终真空正交向量再加固定正热时间时，方差是两组近对的连通四点。跨组的所有腿均有正宏观热距，而每组内在 $|v|\le M u_R$ 时的格距至多 $(M+1)n_R=R^{o(1)}$。Coulomb 分支的真实近根避让率在此一致趋零。对剩余位移只用跨组 Wick 上盖和卷积绝对尾，所以该上端在固定偶窗中趋零。低端先固定 $K$，其空间双核由固定平滑乘积逼近。两个时间层现相隔 $n_R/R\to0$。逼近的向量范数误差仍由双核的快降上界支付，因为四点的两个 Wick 腿均可用原横距的可积包络上盖，对任何整数热步一致。对于留下的一项 $X_g T^{n_R}X_h\Omega$，用 (1) 的 $\|X_g\chi_R\|\le C_g$ 及锐层时间平移界撤去这 $n_R$ 步。正 Coulomb 下固定磁化极限为 GFF，故低端保有固定参照的正份额。最后去掉 $H>\epsilon_R$ 的向量误差至多 $C q(R)^{-1}\exp(-n_R\epsilon_R)=O(q(R))$，用 $Z_x^2=1$ 和所有乘子对易、收缩。先逐固定 $K$ 取极限，再慢选 $K_R$ 即得 (6)。[正 Coulomb 的近根速率](native-ray-recurrence.md) · [插入短热步及硬能量上端](intermediate-odd-return.md) · [紧偶窗的动量和规则，式 (4)–(8)](compact-energy-ward.md)

## 循环子空间中的两份正测度

记 $P(dE,dk)$ 是原 $D,\mathsf P$ 的联合谱，$\rho_R(dE,dk)=\langle Z_0\Omega,P(dE,dk)Z_0\Omega\rangle$。先将 (3) 的空间平均移到末端。令 $\widetilde\chi_R=R^{-2}\sum_xa(x/R)^2U_{-x}\chi_R$，则由平移不变性精确得到 $\operatorname{Tr}(S_1^*WS_0)=h_R^{-1}\langle Z_0\widetilde\chi_R,W Z_0\Omega\rangle$。$\widetilde\chi_R$ 仍在同一紧能量与动量窗内。其空间乘子在该动量窗上与固定函数 $\widehat{a^2}(-k)$ 相差 $O_N(R^{-N})$，由 Poisson 求和及 $a$ 的光滑性得到，此处 $\widehat g(k)=\int e^{-ikx}g(x)\,d^2x$。因此在 (6) 的配对中可以用真正固定乘子 $\widehat{a^2}(-\mathsf P)\zeta(\mathsf P)f(D)B\Omega$ 代替格平均，误差至多 $C_NR^{-N}/h_R=o(1)$。以下两种末端任选其一；取固定乘子时直接用这个单站配对定义 $\mu_{10,R}$。

谱定理将 $\mathcal M_R$ 等距识别为 $L^2(\rho_R)$，$Z_0\Omega$ 对应常数一。令 $\Pi_R$ 为向该空间的投影，$G_R(E,k)$ 为向量 $\Pi_R Z_0\widetilde\chi_R$ 的纤维函数。置

$$
d\eta_{\chi,R}(E,k)
=\frac{Q_R(E)}{h_R}\,
\langle\Pi_R Z_0\widetilde\chi_R,P(dE,dk)\Pi_R Z_0\widetilde\chi_R\rangle
=Q_R(E)h_R^{-1}|G_R(E,k)|^2\,d\rho_R(E,k).
\tag{7}
$$

对格平均末端，另一个等价读法是先把真实磁化 $X_{a^2e^{i\kappa\cdot x}}$ 施于 $\chi_R$，再在 $(E,k)$ 的纤维取 $\kappa=k$。因 $Z_x=U_xZ_0U_{-x}$，调制相位恰与左边 $U_x$ 的纤维相位抵消，所得分量为 $G_R/\sqrt{h_R}$。单站形式将这套随频率选源的全部数据收成一枚固定低偶端的正谱。

对 $\mu_{10,R}(C)=h_R^{-1}\langle Z_0\widetilde\chi_R,P(C)Z_0\Omega\rangle$，在格平均末端正好是 $\operatorname{Tr}(S_1^*P(C)S_0)$。对任意 Borel 集有

$$
 d\mu_{10,R}=h_R^{-1}\overline{G_R}\,d\rho_R,\qquad
 d|\mu_{10,R}|= Q_R(E)^{-1/2}
       \sqrt{d(\rho_R/h_R)\,d\eta_{\chi,R}}\quad(E>0). \tag{8}
$$

两个测度的几何平均在任意共同支配测度下取密度再开方。此处是等号，因为已投影到单磁化的循环空间，每个联合谱纤维只有一个分量。若只掌握未经 $\Pi_R$ 的较大正谱，在每个纤维使用 Cauchy–Schwarz 仍给同样形式的上界。由 (8)，若要求对支撑在 $\Gamma_R$ 的所有绝对值至多一的谱乘子同时控制空间迹，其最小上界恰为 $\int_{\Gamma_R}d|\mu_{10,R}|$；取有符号密度的共轭相位即达此上界。原乘子 (6) 只需其中一个符号。

正 Coulomb 下，$1\le u\le R$ 时

$$
  (\rho_R/h_R)\{D\le u\}\le C u,\qquad Q_R(E)\ge cE. \tag{9}
$$

第一式取时间 $n=\lceil R/u\rceil$，在该能区 $e^{-nH}\ge e^{-2}$，完整热迹为 $G(ne_3)\le C/(1+n)$，且 $h_R\asymp R^{-1}$。对非降 $w(E)\ge1$ 在 (8) 加权使用一次 Cauchy–Schwarz。令 $j_R=\lfloor\log_2(c_1K_R)\rfloor$。利用 (9) 在每个二进能区求和，并使用 (6) 的正常数，有

$$
c^2\le
\left(\int_{\Gamma_R}\frac{d(\rho_R/h_R)}{Q_R(E)w(E)}\right)
\left(\int_{\Gamma_R} w(E)d\eta_{\chi,R}\right)
\le C\left(\sum_{j\ge j_R}\frac1{w(2^j)}\right)
\int_{\Gamma_R}w(E)d\eta_{\chi,R}. \tag{10}
$$

若 $\int_2^\infty dE/(Ew(E))<\infty$，则末式中的级数尾趋零。这就给出题首的发散，例如对 $w(E)=[1+\log(1+E)]^{1+\delta}$，右端的加权正谱至少为 $c_\delta(\log K_R)^\delta$。也可取 $w(E)=[1+\log(1+E)]\,[1+\log\log(3+E)]^{1+\delta}$。

这一积分条件在只用正谱与线性增长的推导中不能放宽。取比较数据 $d(\rho/h)=dE$、$Q(E)=E$。若 $\int^\infty dE/(Ew(E))=\infty$，可以在任意增大的 $K$ 后选择 $U$，使 $I=\int_K^U dE/(Ew(E))\ge1$。在 $[K,U]$ 取 $G(E)=-1/[I E w(E)]$（此比较规范 $h=1$）。则有符号返回积分恰为 $-1$，而 $\int w\,d\eta=\int_K^U w E|G|^2dE=1/I\le1$。这份单纤维数据实现 (8) 的正测度关系；它只确定所用谱估计的门槛。实际返回的 $\eta_{\chi,R}$ 还含另一磁化插入和 $\chi_R$ 的紧能投影。

固定柱函数的中能振子消失可对有限个源任意极化。即使已知稠密的 Fourier 多项式全部满足该结论，并且相应算子在单位球上一致有界，也只会得到对固定向量的强收敛。在 $\ell^2$ 中取移向无穷的秩 $N$ 块，块上的算子 $N^{-1}I$ 具有同样的逐向量消失，其迹仍为一。原格中 (4) 已排除单个有界 $L^2$ 模式承担这份 Ward 常数。要排除正 Coulomb 分支，可以为单个真实自旋 $Z_0$ 在上述固定低偶端的投影正谱证明 (10) 所不允许的加权界；若能使用实际相位，(8) 还给整个有符号测度的精确总变差。三维原题仍待证明。
