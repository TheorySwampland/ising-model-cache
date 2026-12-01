# 异号双电极的首阶四点与多层反铁磁的符号翻转

设 $1<p<3/2$，$q(R)=R^{-p}\ell(R)$。在双层首阶展开适用的同一子列上记 $C(x,y)=c|x-y|^{-p}$、$U_0=\lim U_R/u_R$，其中 $U_R=-\kappa_{4,R}/2$、$u_R=U_R(F^4)\to0$，$F$ 是固定正宽磁窗。两个正负相反的同位电极可以把两枚任意分离的正磁窗都送到同一个四点读数，见 (3)。用更多反铁磁副本对任意强杀灭仍有精确的磁读数 (6)，其符号在真实立方格的一条四站自由直链上翻转。[双层在原格的首阶展开与向后尺度预算](bilayer-overlap-fourpoint.md)

## 两枚分离电极同时还原同一磁源

双层同位键取 $V(x/R)/(R^3q(R))$，允许实的有界紧势 $V$ 变号。写 $P_V^\pm=(I\mp VC)^{-1}$。若 $\|\sqrt{|V|}C\sqrt{|V|}\|<1$，则对四枚非负磁源有
$$
 T_V(f_1,f_2,f_3,f_4)
    :=U_0(P_V^+f_1,P_V^+f_2,P_V^-f_3,P_V^-f_4)\ge0 .            \tag{1}
$$
给定 $q_x=\sigma_x\tau_x$，和自旋 $S=(\sigma+\tau)/2$ 位于 $q=+$，差自旋 $D=(\sigma-\tau)/2$ 位于 $q=-$，两者条件独立。重叠边际的 FKG 格条件在任意实逐站外场保持，故两条条件磁腿的协方差非正。在首阶展开的每张图中把同位插入取绝对值，由 $|V|$ 的同一严格谱隙、短回接预算和几何尾支付全部余项。于是 $-4\kappa_{4,V}(S_1,S_2,D_3,D_4)/u_R\to T_V(f_1,f_2,f_3,f_4)$，给 (1) 及相应正四变量测度。在两个电极之外取正磁源时，$P_V^+f=f+V(C^{-1}-V)^{-1}f$ 在负电极严格负，$P_V^-g=g-V(C^{-1}+V)^{-1}g$ 在正电极严格负。两个 Green 核由从属过程的 Feynman–Kac 公式严格正，亦可将一侧正杀灭先吸收、再以非负预解展开另一侧的扰动。因此四个实际外腿可以同时变号，两对的负区分别预定。[原重叠的格条件](continuous-overlap-channel.md) · [原两点的从属 Green 核](positive-shell-jump.md)

取任意两枚非零非负光滑紧磁源 $v,w$，写 $z=v+w$，置
$$
             V=\frac{v-w}{Cz},\qquad W=\frac z{Cz} .               \tag{2}
$$
势在 $z$ 的支撑外为零。$K=\sqrt W C\sqrt W$ 在其有效支撑上具有严格正核，Perron 本征函数为 $\sqrt W Cz$，本征值一且简单。因 $|V|\le W$，(1) 对 $\theta V$ 的所有 $0<\theta<1$ 成立。两个带号预解在 $\theta=1$ 都有界。确实，令 $g=(v-w)/z$ 于 $z>0$，带号稳定算子与 $K^{1/2}gK^{1/2}$ 有相同非零谱。若取得 $+1$ 或 $-1$，由 $-K\le K^{1/2}gK^{1/2}\le K$ 及一的简单性，必须在上述正本征函数的支撑处处有 $g=+1$ 或 $g=-1$，分别要求 $w$ 或 $v$ 为零。紧性给严格谱隙。$C$ 的局部平方行界将预解的 $L^2$ 收敛传给有界磁源的一致收敛，所以 (1) 的正性也传给 $\theta\uparrow1$ 的 $T_V$。

在同一双层中，$(I-VC)z=2w$、$(I+VC)z=2v$。于是
$$
       P_V^+ w=P_V^-v=\tfrac12z,\qquad
       \boxed{\ T_V(w,w,v,v)=\tfrac1{16}U_0(z,z,z,z)\ }.         \tag{3}
$$
任一端的两枚原磁窗还可以换为两枚独立非负测试。特别 $\nu(f,g)=U_0(z,z,P_V^+f,P_V^-g)$ 是正二变量测度且 $\nu(w,v)=U_0(z^4)/4$。两枚窗允许完全分离。在绝对谱范数等于一时，(3) 取先 $R\to\infty$、后 $\theta\uparrow1$ 的原格读数。

若 $v,w$ 是两枚固定形状、彼此相距 $L\to\infty$ 的窗，两个带号稳定隙 $1-\lambda_{\max}(\pm K^{1/2}gK^{1/2})$ 均为 $\Theta(L^{-p})$。在 $v$ 的支撑上 $Cw/Cv\asymp L^{-p}$，故 $V_+=(v/Cv)/(1+Cw/Cv)$ 的正谱根至多 $1-cL^{-p}$，负电极一侧相同。反向以 $C^{1/2}v$ 测试 $C^{1/2}VC^{1/2}$ 的 Rayleigh 商，正叶至少给 $1-CL^{-p}$，负叶只有 $O(L^{-2p})$，再互换 $v,w$。这些算子的非零谱等价于上述紧窗谱。取 $\theta_L=1-\epsilon L^{-p}$，其中 $\epsilon>0$ 是充分小的固定数。两盒总容积、$C$ 的局部平方行界及 $\|V\|_\infty$ 均有一致上界，$Cz$ 在盒内支撑上有一致正下界。从带号谱隙及 $P_{\theta V}^\pm z=z\pm\theta V C P_{\theta V}^\pm z$ 得 $|P_{\theta V}^\pm z|\le C L^p z$。由 $(I-\theta VC)z=(1-\theta)z+2\theta w$ 及相反号的对应式，遂有
$$
 |2P_{\theta_LV}^+w-z|+|2P_{\theta_LV}^-v-z|\le C\epsilon z,
 \qquad T_{\theta_L V}(w,w,v,v)\ge 4^{-4}U_0(v^4).               \tag{4}
$$
末步用原 $U_0$ 的逐点非负性。只要 $U_0(v^4)>0$，这批真实倾斜双层在远端距上有共同首阶下界。每个 $L$ 先固定，再取 $R\to\infty$。式 (4) 的归一仍含 $u_R$。

## 任意强杀灭的实际反铁磁读数

先固定有限个物理格点，以 $X$ 表示该处的一份零场 Ising 自旋向量，$C=E[XX^{\mathsf T}]$。取 $m$ 份独立真副本，$M=m^{-1/2}\sum_i X_i$、$D=(X_1-X_2)/\sqrt2$，其联合律乘 $\exp[-s|M|^2/2]$ 后归一。因格点自旋平方恒为一，这正是每对副本间强度 $-s/m$ 的同位键。对任何固定 $s\ge0$、$P_s=(I+sC)^{-1}$，有
$$
 \lim_{m\to\infty} m\,\kappa_{4,m,s}(M(f),M(g),D(h),D(k))
          =\kappa_{4,X}(P_s f,P_s g,h,k).                          \tag{5}
$$
为证，令 $\phi=E e^{\langle\cdot,X\rangle}$、$\ell=\log\phi$。给 $M$ 加源 $J$，把二次倾斜写成 $\xi\sim N(0,sI)$ 的 Fourier 平均。在 $D$ 方向取两导，层交换消去一阶，条件于 Fourier 变量的比值为 $\ell''((J+i\xi)/\sqrt m)(h,k)$，权为 $\phi((J+i\xi)/\sqrt m)^m$。它的常数项是 $C(h,k)$，乘 $m$ 后的下一项为 $\kappa_{4,X}(J+i\xi,J+i\xi,h,k)/2$。极限权正比于 $\exp[C(J+i\xi,J+i\xi)/2]$，完成平方使 $J+i\xi$ 的均值为 $P_sJ$，协方差为与 $J$ 无关的 $-sP_s$。再作两次 $J$ 导数即得 (5)。在 $|\xi|\le m^{1/8}$ 可用 $\ell$ 的局部 Taylor 式和 Gaussian 多项式矩控制余项。其余部分直接展开 $\phi$ 的导数，$|\phi((J+i\xi)/\sqrt m)|^m\le \phi(\operatorname{Re}J/\sqrt m)^m\le C$，Gaussian 尾吸收所有 $m$ 次幂。此论证在零附近复 $J$ 紧集一致。

四个外腿还可分别施加任意非负有限势 $W_1,\ldots,W_4$。取 $m=8n$，各副本均匀贴上三枚符号组成的标签 $e$，令 $\chi_1=e_1,\chi_2=e_2,\chi_3=e_3,\chi_4=e_1e_2e_3$，$Y_j=m^{-1/2}\sum_i\chi_j(e_i)X_i$。以 $\exp[-\sum_j\langle Y_j,W_jY_j\rangle/2]$ 倾斜，$W_j$ 在格点对角。每条新增同位键为 $-m^{-1}\sum_j W_j(x)\chi_j(e_i)\chi_j(e_{i'})$。层标签平移给四个不同模式间的全部二点精确为零，故测量不用减 Wick 项。若 $P_j=(I+W_j C)^{-1}$，有
$$
 \lim_{m\to\infty}m\,E\prod_{j=1}^4Y_j(f_j)
                   =\kappa_{4,X}(P_1f_1,P_2f_2,P_3f_3,P_4f_4).     \tag{6}
$$
取独立 $\xi_j\sim N(0,W_j)$，在 (5) 的母函数证明中改以 $H_j=J_j+i\xi_j$。层对数配分和的二次项为 $\sum_j C(H_j,H_j)/2$，四次项为 $E_e\kappa_{4,X}((\sum_j\chi_j(e)H_j)^4)/(24m)$。对四个不同 $J_j$ 各取一导，四枚角色之积恒等于一，四个 Fourier 均值分别为 $P_jJ_j$。常数及二次外源项全部消去，余项由同一有限维 Taylor 界支付。这证明 (6)。对原问题在每个 $R$ 先取有限支撑上的无限体积极限态，以 $X=\sigma/\sqrt{q(R)}$ 及格胞积分取同一算子规范，再取 $m\to\infty$。式 (5)、(6) 无需假设该尺度接近 Gaussian。之后可在目标首阶子列除以 $u_R$，将连续转移形状的配对传给同一 $U_0$。

## 四个互异格点上的符号翻转

在三维立方格取四站自由直链 $0,1,2,3$，每条保留键取原 $\beta_c$，写 $r=\tanh\beta_c\in(0,1)$。$C_{ij}=r^{|i-j|}$。对任意 $x,y\in\{0,1,2,3\}$，四点关系为
$$
 U(\delta_x,\delta_y,\delta_0,\delta_3)=r^3 C_{xy},\qquad
 U(P_s\delta_1,P_s\delta_2,\delta_0,\delta_3)
                       =r^3 [C(I+sC)^{-2}]_{12}.                    \tag{7}
$$
前式由排序后的四自旋矩为两对相邻磁腿的乘积，另两项 Wick 配对都等于 $r^3 C_{xy}$。当 $s\to\infty$，后式乘 $s^2$ 趋于 $r^3(C^{-1})_{12}=-r^4/(1-r^2)<0$。取一个使 (7) 严格负的固定 $s$，(5) 便给所有充分大有限 $m$ 的真实四点满足 $\kappa_{4,m,s}(M_1,M_2,D_0,D_3)>0$。每条反铁磁键 $s/m$ 可任意小。Gaussian 在均匀模的相互作用特征值为 $-(m-1)s/m$、其余为 $s/m$，故在这些 $m$ 保持稳定。

连总杀灭 $s$ 也可任意小。将直链延长为 $0,\ldots,n$，取 $0<x<y<n$。式 (7) 的第一行变为 $U(\delta_x,\delta_y,\delta_0,\delta_n)=r^n C_{xy}$。写 $G_s=(C^{-1}+sI)^{-1}$，则 $C(I+sC)^{-2}=G_s-sG_s^2$。正定三对角精度矩阵 $C^{-1}+sI$ 的相邻非对角元为负，Green 核严格正。在 $x\le j\le y$ 以 $j$ 分开链的两边，Schur 补给 $G_s(x,j)G_s(j,y)=G_s(x,y)G_s(j,j)$。又 $G_s(j,j)\ge [s+(1+r^2)/(1-r^2)]^{-1}$，故
$$
 \frac{[C(I+sC)^{-2}]_{xy}}{G_s(x,y)}
 \le 1-\frac{s(y-x+1)}{s+(1+r^2)/(1-r^2)} .                     \tag{8}
$$
任取 $s>0$，选足够长的固定链便使右端为负，而 $\|C\|\le(1+r)/(1-r)$ 与链长无关。因此即使要求层耦合的**绝对**谱预算低于任意预定的正常数，有限原格仍能违反候选四点定号。

## 三个副本就在任意固定宽度的原圆柱上翻号

现在固定任一有限连通自由横截面 $\Gamma$ 与副本数 $m\ge3$。在 $\Gamma\times\mathbb Z$ 取原临界最近邻耦合，单层归一转移为 $T$，最低奇态为 $o$，本征值 $r=e^{-m_1}$，真空为 $\Omega$。用任意非零 $W\ge0$ 在每一时间层加入同位相互作用 $-t\mathcal V$，其中 $\mathcal V=\sum_z W(z)\sum_{i<j} Z_{i,z}Z_{j,z}$、$t>0$。令 $\gamma=\sum_z W(z)|\langle o,Z_z\Omega\rangle|^2>0$。各层读同一固定非零非负切片磁窗，以 $M,D$ 表它的均匀模和前两副本的差模，归一如 (5)。固定整数 $a\ge1$，在四个不同时刻读 $D,M,M,D$。对 $L$ 为整数、$t\downarrow0$、$tL\to x>0$，有
$$
 \frac{E_t[D_0M_aM_{a+L}D_{2a+L}]}
 {E_t[D_0D_{2a+L}]E_t[M_aM_{a+L}]}
                \longrightarrow (1-2/m)e^{2\gamma x}.             \tag{9}
$$
当 $x>(2\gamma)^{-1}\log[m/(m-2)]$，原混合四阶累积量严格为正。较远端的自由时间盒耗尽可保留每个严格反例。

证明用归一化前的正定转移 $e^{-t\mathcal V/2}T^{\otimes m}e^{-t\mathcal V/2}$。真空本征值的一阶改变量为零。$t=0$ 的奇顶层由一份副本处于 $o$ 的 $m$ 个向量张成，$\mathcal V$ 压缩其上是 $\gamma$ 乘完全图 $K_m$ 的邻接矩阵。层置换群的不变及标准表示于是分别有归一本征值 $\lambda_M=r[1-(m-1)\gamma t+O(t^2)]$、$\lambda_D=r[1+\gamma t+O(t^2)]$。在全偶、层标准表示中，顶层是两份不同副本各处于 $o$ 的标准分量，因一份原图的最低非真空偶能量严格高于 $2m_1$。一站截面的偶空间只有真空，结论也成立。各有限截面的一粒子隙、偶谱不等式与正磁权保证这里的谱投影孤立。[原圆柱的全部偶谱隙](parity-gap-order.md) · [最低奇态的磁矩阵元](cylinder-pair-threshold.md)

在以无序副本对为基的两激发空间，$\mathcal V$ 压缩为 $\gamma$ 乘 Johnson 图 $J(m,2)$ 的邻接矩阵。标准分量的向量为 $c_i+c_j$、$\sum c_i=0$，邻接矩阵作用给 $(m-4)(c_i+c_j)$。故其顶本征值为 $\lambda_E=r^2[1-(m-4)\gamma t+O(t^2)]$。这些标准分量各只重数一，有限维谱扰动适用。真实四点为 $\langle v_{a,t},T_t^Lv_{a,t}\rangle$，其中 $T_t$ 已除真空本征值，$v_{a,t}=M T_t^aD\Omega_t$ 位于偶标准表示。两枚 $D,M$ 的混合二点因交换前两副本精确为零。若 $g$ 是该正磁窗与 $o$ 的原单层矩阵元，$t=0$ 时 $v_{a,0}$ 在上述两激发顶分量的范数平方为 $r^{2a}|g|^4(1-2/m)$。确实其坐标为 $r^ag^2(c_i+c_j)/\sqrt m$，其中 $c=(1,-1,0,\ldots)/\sqrt2$。相应的两条 Wick 腿首项系数共为 $r^{2a}|g|^4$。投影连续，其余特征值在固定截面留下严格比例间隔。结合 $\lambda_E/(\lambda_M\lambda_D)=1+2\gamma t+O(t^2)$ 便得 (9)。这里先固定横截面及 $m$，宽度增长时所需的谱隙和 $g,\gamma$ 没有一致下界。
