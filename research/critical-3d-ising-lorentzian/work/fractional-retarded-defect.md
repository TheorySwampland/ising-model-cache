# 分数逆协方差下的原四点响应

取三维最近邻、零场、精确临界 Ising 的无限自由态。设轴向二点 $q(R)=R^{-p}\ell(R)$，$\ell$ 正且慢变，$1<p\le3/2$。记 $\Phi_R=b_R M_R$ 为题面方差归一的磁化场。其二点极限为 $C(x)=c_p|x|^{-p}$。确实，轴线的正则变化、穿孔紧集上的二点紧性及每个协方差切向的径向性确定了分离核，Potter 界与三维壳求和排除了接触质量。令 $L=C^{-1}=a_p(-\Delta)^{\alpha/2}$，$\alpha=3-p$，常数 $a_p>0$ 取使 $C Lf=f$。[原协方差的径向性及质量表示](positive-shell-jump.md) · [原场与方差规范](../input/problem.md)

当 $1<p<3/2$ 时，有两枚非零、非负、光滑紧支撑的势 $f,g$，其支撑有正距离，另有一枚非负光滑紧支撑磁源 $h$，使得在无穷多个二进尺度上

$$
 \left|\kappa_4\big(\Phi_R(Lf),\Phi_R(Lg),\Phi_R(h),\Phi_R(h)\big)\right|
      \ \ge\ c\,[-\kappa_4(\Phi_R(F)^4)] .                         \tag{1}
$$

这里 $F$ 是预先固定、在某个立方体上大于一的非负光滑紧包络，立方体容纳四个分离体源。幂表示重复使用同一槽。右侧在全部大尺度至少为 $c R q(R)$。左侧两枚磁源可以再乘任意充分大的固定紧截断，保留正比例。$Lf$ 在 $f$ 的支撑以外有尾，相应势 $CLf$ 在那里精确为零。下面给出 (1) 的非零尺度极限、真实局部自旋条件式及 $p=3/2$ 的唯一局部例外。未假定磁化极限高斯或共形。

## 从原四端建立齐次一阶极限

为使尺度移位准确，在本节取 $R=2^j$、$Y_j(u)=R^{p/2-3}M_R(u)$，写 $T_j=-\kappa_4(Y_j^{\otimes4})$、$\beta_j=T_j(F^4)$。铁磁四端换源给正测度。零场二点在任意实外场方向达到极大，故 $T_j(v,v,u,w)\ge0$，其中 $u,w\ge0$。对四槽两次用 Cauchy–Schwarz 所得的 Hölder 界给

$$
 |T_j(u_1,u_2,u_3,u_4)|\le\prod_i T_j(|u_i|^4)^{1/4},\qquad
 T_j(|u|^4)^{1/4}\le C\beta_j^{1/4}\sum_{n\in\mathbb Z^3}\sup_{n+[0,1]^3}|u| . \tag{2}
$$

第二式将 $|u|$ 用 $F$ 的平移上盖，再展开并用第一式。每枚单位盒只需有界多个平移，可取格距 $1/R$ 的整数倍，故平移后的 $F$ 四阶量与原量完全相同。原方差归一的 $-\kappa_4$ 也满足其自身 $\beta$ 的同一式。下文所有长尾源都可由 (2) 在原格逐尺度逼近。[Ding–Song–Sun，推论 1.3](https://arxiv.org/html/2107.09243v3#S1) · [四槽 Hölder 界的推导](linearized-fourpoint-spectrum.md)

有 $\beta_j\le C\ell(R)^2$，且 $\beta_j\ge c\ell(R)^2R q(R)$。上界由二点逐壳求和及四矩 Wick 上盖。为证下界，选红 $A,B$、蓝 $C,D$ 四枚分离的固定平滑正体源，四枚都被 $F$ 支配。从小红窗外的一枚固定厚壳选取 $N\asymp R$ 枚格层，红路径在每一层选一枚 $z_i$，$|z_i-z_k|_\infty\ge|i-k|$。蓝的两端与整壳保持正宏观距离。冻结红路径，独立用真实蓝源电流加真空的源簇 $K$ 查询。按原二点偏置端点，一访在整壳至少为 $cq(R)$，两访至多 $Cq(R)G(z_i,z_k)$。这些界只用整壳、远端的真实两点与 $q(R)$ 可比。因 $p>1$ 有 $\sum_{n\ge0}q(n)<\infty$。故 $X=\sum_i{\bf1}_{z_i\in K}$ 满足 $EX\ge c R q(R)$、$EX^2\le C R q(R)$。原单侧查询比较将命中率的一半交给有四枚原端点的实际接通率。两条 $Y_j$ 规范的磁腿各与 $\ell(R)$ 可比，换源与正性即给下界。这里可以直接在全格查询，壳点均在有界宏观区，固定尺度先自由耗尽。由 $\operatorname{Var}Y_j(\varphi)\asymp\ell(R)$，方差规范的下界即 $cR q(R)$。[原磁腿的一访、两访与按层取点](tetrahedron-contact.md) · [单侧查询与实际两源接通](first-backbone-meeting.md)

定义

$$
 \theta=-\limsup_{j\to\infty}\frac{\log_2\beta_j}{j},\qquad 0\le\theta\le p-1,
 \qquad d=2p+\theta .                                               \tag{3}
$$

总有一枚正四点 Radon 测度 $U$，满足 $U(F^4)=1$，$U(2A)=2^{12-d}U(A)$，且继承共同平移、槽置换及 (2) 的二次型正性。构造允许 $\sum\beta_j$ 收敛。令 $b_j=2^{\theta j}\beta_j$，取 $\epsilon_n\downarrow0$，再选 $k_n\to\infty$ 使 $b_{k_n}\ge e^{-\epsilon_n k_n/2}$、$\epsilon_n k_n\to\infty$。取

$$
 w_{n,j}=2^{\theta j}e^{-\epsilon_n|j-k_n|},\quad
 Z_n=\sum_{j\ge0}w_{n,j}\beta_j,\qquad U_n=Z_n^{-1}\sum_{j\ge0}w_{n,j}T_j .    \tag{4}
$$

$\limsup b_j^{1/j}=1$ 保证各和有限，$Z_n\ge b_{k_n}$ 使任何固定前缀的归一权趋零。(2) 给 $U_n$ 一致局部质量界，故可取 vague 极限。对 $T_j$ 用 $T_j(2A)=2^{12-2p}T_{j+1}(A)$。移位前后的指数窗权比在 $e^{\pm\epsilon_n}$ 之间，低端边界质量趋零，得所称齐次式。平移可先取最近格平移，连续测试的误差由 (2) 及低尺度权消失支付。极限亦满足单位盒和范数的 (2)。

## 紧势的分数截肢

对 $\phi\in C_c^\infty$，$|L\phi(x)|\le C_\phi(1+|x|)^{-3-\alpha}$，因为在支撑外它等于 $-c\int \phi(y)|x-y|^{-3-\alpha}dy$。故按 (2)，截在距原点 $M$ 以外的单槽误差至多 $C M^{-\alpha}$，对 $T_j/\beta_j$ 和 $U$ 一致。更一般地，$L$ 将 Schwartz 测试连续送到具有此衰减的空间。可由分数 Laplacian 的积分公式将 $|y-x|<1$ 的差作二阶 Taylor，其余分成 $|y|<|x|/2$ 与补集得到。逐槽张量作用因此在温和分布意义定义

$$
 V=L_1L_2L_3L_4U,
 \qquad V(\phi_1,\phi_2,\phi_3,\phi_4)=U(L\phi_1,L\phi_2,L\phi_3,L\phi_4). \tag{5}
$$

如果对所有分离的 $f,g\ge0$ 与所有 $h\ge0$ 都有 $U(Lf,Lg,h,h)=0$，则 $V$ 支撑于全对角。确实，先在后两槽极化，再以各自支撑内的非负光滑包络分解有符号测试，就有 $U(Lf,Lg,u,v)=0$，其中后两槽任意。由 (2) 及长尾逼近，后两槽还可取 $L\phi_3,L\phi_4$。于是只要四个势中任意两枚支撑分离，(5) 就为零。全对角补中的小乘积邻域均有这样的一对，张量测试稠密给支撑结论。这个步骤保留了分数算子的完整空间尾。

平移不变的全对角分布是共同坐标的 Lebesgue 测度乘九个相对坐标中 Dirac 分布导数的有限线性组合。$V$ 的二进次数为 $-d-4\alpha$，所以若非零，导数阶数必为

$$
                    d+4\alpha-9=3-2p+\theta .                       \tag{6}
$$

对 $1<p<3/2$，右侧在 $(0,2-p]$，严格小于一。于是在此段全对角性会给 $V=0$。若 $p=3/2$，只有 $\theta=0$ 可留下 $V=\lambda\delta_{\rm diag}$。一切情况下，$V=0$ 均迫使 $U=0$。其 Fourier 支撑先落在 $\bigcup_i\{k_i=0\}$，因为在所有 $k_i\ne0$ 的开集，乘子 $\prod_i a_p|k_i|^\alpha$ 光滑可逆。取低通 $P_D$，其乘子在 $|k|<1/D$ 等于一，卷积核是积分为一的实偶 Schwartz 核的尺度 $D=2^m$ 放大。对紧测试 $u$ 有 $|P_Du(x)|\le C_ND^{-3}(1+|x|/D)^{-N}$。由齐次性与 (2)，$U(|P_Du|^4)^{1/4}\le C_uD^{-d/4}$。四枚 $(1-P_D)u_i$ 的 Fourier 乘积在上述支撑的邻域恒零。其余展开项都有低通槽，趋于零。此论证对两枚具有 (2) 的同次正测度之差亦成立，只需逐项上盖。

因此严格幂段中归一的 $U$ 必在某组 $Lf,Lg,h,h$ 上非零，$p=3/2,\theta>0$ 也相同。将该配对代入 (4)，固定前缀的权趋零，至少无穷多个 $j$ 有 (1)，更换两种磁归一不改比值。两枚分数源以固定 $M$ 截断由 (2) 解决。甚至可在 $p$ 固定、$1<p<3/2$ 时预先选择有限组这样的势及 $h$，常数只依 $p,F$ 及 $L$ 的规范。所有满足 (2)、$U(F^4)=1$、$\theta\in[0,p-1]$ 的平移不变正齐次核连同 $\theta$ 构成紧族。每个候选有一枚连续非零见证，取有限子覆盖再取最小正余量即可。

## 真实单点条件分数的非线性部分

令 $m_x=\tanh(\beta_c\sum_{y\sim x}\sigma_y)$，定义有界局部奇变量

$$
 s_x=\frac{\sigma_x-m_x}{1-m_x^2},\qquad
 B_R(f)=\frac{1}{b_R R^3}\sum_x f(x/R)s_x .                        \tag{7}
$$

对任意柱函数 $H$，在给出 $x$ 外自旋后直接平均该自旋，得到 $E[s_xH]=E[\partial_xH]$，其中 $\partial_xH=(H|_{\sigma_x=1}-H|_{\sigma_x=-1})/2$。特别地，$E[s_x\sigma_y]=\delta_{xy}$。若 $x,y$ 不同且不相邻，$s_y$ 不依赖 $\sigma_x$，故 $E[s_xs_yH]=E[\partial_y\partial_xH]$。若 $Y_a=\sum_z a_z\sigma_z$，则 $\partial_y\partial_x(Y_aY_b)=a_xb_y+a_yb_x$，准确得到

$$
             E[s_xs_y]=0,\qquad \kappa_4(s_x,s_y,Y_a,Y_b)=0 .        \tag{8}
$$

这一原式在 $a,b$ 穿过 $x,y$ 时照样成立。它将最近邻条件律与四点联系起来。单点的未归一 Schwinger–Dyson 公式也可在同一真实图直接取得。[单点条件求和](thermal-operator-weight.md#单点-schwingerdyson-源)

实际上，对任意有限支撑实磁场 $a$，以 $E_a$ 表示其倾斜期望，仍令 $s_x$ 使用零场的 (7)。对 $H=e^{\sum a_z\sigma_z}$ 作同样的有限差，得 $E_a s_x=\sinh(a_x)E_a e^{-a_x\sigma_x}$，且当 $x,y$ 不相邻并互异时

$$
 \operatorname{Cov}_a(s_x,s_y)=\sinh^2(a_x)\sinh^2(a_y)
                          \operatorname{Cov}_a(\sigma_x,\sigma_y).     \tag{8a}
$$

此式来自 $E_a[s_xs_y]=\sinh(a_x)\sinh(a_y)E_a e^{-a_x\sigma_x-a_y\sigma_y}$ 和 $e^{-a_x\sigma_x}=\cosh(a_x)-\sigma_x\sinh(a_x)$。在固定宏观场 $a_x=t b_R h(x/R)$ 下，对支撑分离的 $f,g$ 有 $|\operatorname{Cov}_a(B_R(f),B_R(g))|\le C_{t,f,g,h}R^{-6}$。确实，DSS 使倾斜自旋协方差至多为零场二点，FKG 给其非负性，跨窗二点统一为 $O(q(R))$。两枚得分和及四个小场因子给 $O(b_R^2q(R))=O(R^{-6})$。此上界亦允许 $h$ 与这两枚得分支撑重叠。

设 $\mathcal P_R$ 是在原欧氏 $L^2(\mu_c)$ 中向所有线性自旋的闭张成作的正交投影，$N_R(f)=(1-\mathcal P_R)B_R(f)$。对两枚支撑分离的非负非零势，存在原格上无需一阶归一的极限

$$
 \lim_{R\to\infty}E[N_R(f)N_R(g)]=-\langle f,Lg\rangle
       =c_{\alpha,p}\iint \frac{f(x)g(y)}{|x-y|^{3+\alpha}}\,dxdy>0. \tag{9}
$$

证明时写 $F_R(k)=R^{-3}\sum_x f(x/R)e^{-ik\cdot x/R}$，$G_R(k)$ 同理，用 $\rho_R(k)=b_R^2R^3\widehat G(k/R)$ 表示放缩 Brillouin 区 $\mathcal B_R$ 上的协方差谱。由 $E[B_R(f)\Phi_R(v)]=R^{-3}\sum f(x/R)v(x/R)$，线性投影的 Fourier 系数恰为 $F_R/\rho_R$。真实轴转移给 $1/\rho_R(k)\le C\prod_{i=1}^3(1+k_i^2)$，且 $\rho_R$ 在避开坐标面的紧区趋于 $\widehat C$。$F_R$ 在 $\mathcal B_R$ 内有任意固定的多项式衰减，因它是 $\widehat f$ 的周期求和。因此

$$
 E[(\mathcal P_R B_R(f))(\mathcal P_R B_R(g))]
 =\int_{\mathcal B_R}\frac{\overline{F_R(k)}G_R(k)}{\rho_R(k)}\frac{dk}{(2\pi)^3}
 \longrightarrow \langle f,Lg\rangle .
$$

(8) 使分离支撑间 $E[B_R(f)B_R(g)]=0$，减去线性投影即得 (9)。每个 $R$ 可先在无限自由态作闭投影，上式由有限支撑线性系数的稠密性确定。[原格逆谱的共同上界与局部收敛](microscopic-shell-prediction.md#放缩后格点逆谱的一致上界) · [分数算子的扩展及核表示](https://arxiv.org/abs/math/0608640)

四点式可在固定紧原测试上直接得到。取 $\chi_M(x)=\chi(x/M)$，其中 $0\le\chi\le1$ 光滑紧支撑且在单位球等于一，写

$$
 A_R^M(f)=\Phi_R(\chi_M Lf),\qquad N_R^M(f)=B_R(f)-A_R^M(f).
$$

这份 $N_R^M$ 与准确的投影残差满足 $\lim_{M\to\infty}\limsup_R\|N_R^M(f)-N_R(f)\|_2=0$。展开平方后，投影自项用 (9) 的 Fourier 公式，交叉项用 (7) 的配对，固定 $M$ 的磁化自项用原二点收敛。再让 $M\to\infty$，$\chi_M Lf\to Lf$ 于 $C$ 的协方差范数，由可积的长尾、局部可积的 Riesz 核及 $C Lf=f$ 得到。

若一次只插入一枚 $s_x$，直接求三次磁积的有限差有

$$
 \kappa_4(s_x,Y_a,Y_b,Y_c)
 =-2\{a_xb_x E[\sigma_xY_c]+a_xc_x E[\sigma_xY_b]+b_xc_x E[\sigma_xY_a]\}
       +4a_xb_xc_x .                                                 \tag{10}
$$

可将各 $Y_a$ 写成不含 $x$ 的线性项加 $a_x\sigma_x$，利用 $\sigma_x^2=1$ 展开并减去同一协方差的三种 Wick 配对。对于固定紧测试 $f,v_1,v_2,v_3$，遂有 $|\kappa_4(B_R(f),\Phi_R(v_1),\Phi_R(v_2),\Phi_R(v_3))|\le C R^{-3}$。三枚磁源带出 $b_R^3$，(7) 带出 $1/(b_R R^3)$，而 $\sup_x\sum_{z\in Q_{CR}}G(x,z)\le C\chi_R$、$b_R^2\chi_R\asymp R^{-3}$。结合 (8)，在任何分离紧势 $f,g$ 上有

$$
 \kappa_4\big(N_R^M(f),N_R^M(g),\Phi_R(h),\Phi_R(h)\big)
 =\kappa_4\big(A_R^M(f),A_R^M(g),\Phi_R(h),\Phi_R(h)\big)+O_{f,g,h,M}(R^{-3}). \tag{11}
$$

因 $R q(R)=R^{1-p+o(1)}$，(11) 的加性误差相对于 (1) 右端趋于零。所以分离势的一阶响应也由这两个原局部条件分数去除其固定磁投影近似后的四点读到。这里按 (10) 控制实际四点误差，单独的均方投影逼近只用于 (9) 及 $N_R^M$ 的识别。公式 (9) 的正常数属于含局部非线性自旋函数的混合读数。

## 一次固定正磁场的读数

置 $D_R=-\kappa_4(\Phi_R(F)^4)$，令 $A=\Phi_R(u),B=\Phi_R(v),H=\Phi_R(h)$，其中 $u,v$ 是任意固定实紧测试，$h\ge0$ 固定。实际倾斜 $e^{tH}$ 下的截断二点满足

$$
 \operatorname{Cov}_{tH}(A,B)-\operatorname{Cov}_0(A,B)
     =\tfrac{t^2}{2}\kappa_4(A,B,H,H)+O(t^4D_R^{3/2}),
                    \qquad t^2\sqrt{D_R}\le c_{u,v,h}.              \tag{11a}
$$

格上将 $u,v$ 拆成正负系数，先对每一对非负部分作证。对 $x,y\in[0,1]$ 用正磁源 $J=H+xA+yB$，(2) 给 $-\kappa_4(J^4)\le C D_R$。其 Lee–Yang 零点对 $\pm i z_l$ 满足 $\sum z_l^{-4}=-\kappa_4(J^4)/12$，而 $|\kappa_{2n}(J^{2n})|/(2n)!=\sum z_l^{-2n}/n\le(C\sqrt{D_R})^n$ 对 $n\ge2$ 成立。对 $x,y$ 的这个次数至多 $2n$ 的累积量多项式，区间上的 Markov 导数不等式在两变量各用一次，使其 $\partial_x\partial_y$ 的绝对值至多为 $C n^4$ 倍一致上界。因此 $|\kappa_{2n}(A,B,H^{2n-2})|/(2n-2)!\le C n^4(C\sqrt{D_R})^n$。在零点以前展开倾斜协方差，对 $n\ge3$ 的余项求和即得 (11a)。单正源的首个零点至少为 $cD_R^{-1/4}$，这个展开区间对所有充分大自由盒共同可取。有限盒的估计可用包含所有测试的有限个 $F$ 平移及全格四点耦合单调上盖，然后在固定 $R$ 耗尽。[原正磁源 Lee–Yang 乘积与多点极化](linearized-magnetic-equation.md#六矩的误差只花一次四点亏额)

取 $u=\chi_M Lf,v=\chi_M Lg$。因 $D_R$ 一致有界，(1) 给出一个固定充分小的 $t>0$，使 (11a) 左侧绝对值在同一子列上至少为 $ct^2D_R$。若该列 $D_R\to0$，每个预先固定的 $t\ne0$ 都有同一阶的结论。只需一次正磁场和零场的实际截断二点比较，源与场强都不随 $R$ 改变。

同一个变化量还可从 (11) 的两枚得分残差读取。由 (8a) 的单分数公式对 $a_y$ 微分，

$$
 \operatorname{Cov}_a(s_x,\sigma_y)
 =\delta_{xy}[\cosh(2a_x)-\sinh(2a_x)E_a\sigma_x]
                    -\sinh^2(a_x)\operatorname{Cov}_a(\sigma_x,\sigma_y).
$$

沿 $a_x=t b_Rh(x/R)$，DSS 给 $|E_a\sigma_x|\le C b_R\chi_R$。对固定紧测试 $f,v$，上式遂给 $\operatorname{Cov}_a(B_R(f),\Phi_R(v))=R^{-3}\sum_x f(x/R)v(x/R)+O(R^{-3})$，两个误差均由 $b_R^2\chi_R=O(R^{-3})$ 支付。结合 (8a)，$\operatorname{Cov}_a(N_R^M(f),N_R^M(g))$ 的零场至 $tH$ 的变化与 (11a) 两枚截断分数磁源的变化只差 $O_M(R^{-3})$。

## 临界次数上的星形核

在 $p=3/2,\theta=0$，若所有分离势的交叉响应都消失，前述分类精确给

$$
 U(x_1,x_2,x_3,x_4)=\lambda S(x_1,x_2,x_3,x_4),\qquad
 S=\int_{\mathbb R^3}\prod_{i=1}^4 C(x_i-z)\,dz,\qquad
 \lambda=1/S(F^4)>0 .                                               \tag{12}
$$

$S$ 为正局部有限测度，借助平滑势 $C u$ 积分即可处理所有重合槽，远尾 $|z|^{-4p}$ 可积。其四槽 Hessian 正性来自 $\int(Cu)^2(Cv)(Cw)\ge0$ 对 $v,w\ge0$，并且 $L_1L_2L_3L_4S=\delta_{\rm diag}$。从 $U$ 减去 (6) 的对角项所决定的 $\lambda S$ 后，低通论证清除余量。反过来，(12) 对支撑分离的 $f,g$ 恰给 $\lambda\int fg(Ch)^2=0$。

这给端点一项独立的原近融合检验。对任意光滑非负概率 bump $a$，置 $a_{r,x}(y)=r^{-3}a((y-x)/r)$，任取固定非负紧测试 $h,k$。若在该首阶极限为 (12)，则

$$
 U(a_{r,x},a_{r,x},h,k)
   =4\pi\lambda c_p^2(Ch)(x)(Ck)(x)\log(1/r)+O(1)
                 \qquad (r\downarrow0).                            \tag{13}
$$

在 $Cr<|z-x|<1$ 有 $Ca_{r,x}(z)=c_p|z-x|^{-3/2}(1+O(r/|z-x|))$，另外两势的乘积是光滑的。主项的径向积分为 $4\pi\int_{Cr}^1dt/t$，各误差可积。内球以 $O(r^{-3/2})$ 支付每枚近腿，远区一致可积。每个 $r$ 先固定再取一阶格极限。原来两点严格取在同一站点的恒等式并不自动控制此顺序。

## 二进周期两点轮廓

上述原格推论也覆盖 $q(R)=R^{-p}\ell(R)b(\log_2 R)(1+o(1))$，其中 $b$ 连续、严格正且周期为一。此时在二进尺度取极限，$C_0(x)=c|x|^{-p}b(\log_2|x|)$，常数由题面方差定。径向二点紧性、轴线极限和可积的 Potter 包络给出该识别。将 (1) 至 (13) 中用到的 $C,L$ 相应更换为 $C_0,L_0=C_0^{-1}$。从原 Stieltjes 二点表示知 $L_0=P(-\Delta)$，$P$ 是完全 Bernstein 函数且 $P(4s)=2^\alpha P(s)$。因 $0<\alpha<2$，常杀灭项及普通 Laplace 的漂移项都为零，剩下的跳跃密度 $J(z)$ 在 $z\ne0$ 严格正且光滑。该密度可由正 Yukawa 混合得到。齐次性给 $J(2z)=2^{-3-\alpha}J(z)$，故全空间有 $J(z)\asymp|z|^{-3-\alpha}$。[原逆谱的跳跃密度](positive-shell-jump.md)

于是所有紧势的长尾均有前述单位盒和控制，Fourier 乘子只在零点消失，(6) 保持原次数。原穿层证明仅需 $q(R)=R^{-p+o(1)}$、$\sum q<\infty$ 和固定宏观环带的两点比较，在这里均成立。故 (1)、(8a)、(11a) 仍在二进子列成立。(9) 的右侧换成 $\iint f(x)g(y)J(x-y)dxdy$。在 $p=3/2,\theta=0$ 的局部候选中，(12) 使用 $C_0$，(13) 的 $c_p^2$ 换成 $c^2\int_0^1 b(s)^2ds$。这是径向 $dt/t$ 对有界周期平方的平均，其有界余项由分开完整周期与末端区间给出。估计近磁腿时所需的一阶径向导数，由原正质量表示及固定穿孔环带的光滑性给出。

## 共同质量的正不连续度

对 (3) 的任一 $p,\theta$，置 $a=2p+\theta-2$，$G_m(x)=e^{-m|x|}/(4\pi|x|)$。有一个相同次数、带真实反射正近似的非局域一阶核

$$
 S_{p,\theta}(x_1,x_2,x_3,x_4)
    =\int_0^\infty m^a dm\int_{\mathbb R^3}\prod_i G_m(x_i-z)\,dz
    =\frac{\Gamma(a+1)}{(4\pi)^4}\int_{\mathbb R^3}
      \frac{dz}{\prod_i |x_i-z|\,[\sum_i|x_i-z|]^{a+1}} .           \tag{14}
$$

它正、置换对称、平移旋转不变，并具有连续齐次次数 $-2p-\theta$。对 $v,w\ge0$，$S_{p,\theta}(u,u,v,w)\ge0$ 由 $\int (G_mu)^2(G_mv)(G_mw)$ 给出。作为测度，抹平后的小质量积分由 $G_0$ 的星形积分支付，四条光滑磁腿在空间无穷远各有 $O(|z|^{-1})$ 尾。大质量时一枚磁腿用 $L^1$ 范数，其余用 $L^\infty$ 范数，每腿各至多付 $Cm^{-2}$，因此也收敛。方差可同时选为 $C=c\int_0^\infty m^{p-2}G_m\,dm$，这正是 $c_p|x|^{-p}$。

为说明 (14) 对反射正性所达到的层次，先把质量截于一紧区间，再作正 Riemann 和。取独立的格点 massive 自由实标量 $\phi_i$，协方差为 $G_{m_i}$ 的近邻格点离散式，取 $X=\sum_i\sqrt{w_i}\phi_i$，$w_i>0$ 逼近协方差质量权。设 $v_i>0$ 为 $m^a dm$ 的积分权，在有限反射对称体积的作用中加入

$$
 t\sum_i\frac{v_i}{4!w_i^2}\sum_z :\!\phi_i(z)^4\!:\,\operatorname{vol}_{\rm cell},\qquad t\ge0 .
$$

Wick 序采用各自未扰动协方差。有限格上的四次多项式有下界，正局域势可在反射两侧因子化，保留真实测度的反射正性。对 $t=0$ 求右导数，每个顶点的四条腿均须向外收缩。四点负累积量的导数正好为 (14) 的格点和，二点的一阶改变量为零。先在固定正质量窗恢复连续图。对平滑外源，格点预解乘子 $(m_i^2+4a_0^{-2}\sum_\mu\sin^2(a_0k_\mu/2))^{-1}$ 随格距 $a_0\downarrow0$ 收敛于连续乘子，其 $L^2$ 输出由 $m_i^{-2}$ 支付，平滑格输入的 Fourier 尾给 $L^\infty$ 收敛。先取空间耗尽或固定质量的周期盒再放大均得空间顶点积分。随后依上述小、大质量界撤去质量截止。这给出有限格正测度的零耦合导数的极限，亦可逐个截止后取足够小的 $t\downarrow0$ 在可数个抹平四点上取对角列。所扣 Wick 全程为对应测度自身二点所形成的 Wick。这里的自由分量族只提供相容性检验。

去掉总动量守恒因子后，(14) 的 Fourier 变换有独立外腿变量 $s_i=k_i^2$ 的解析表示

$$
 \mathcal S(s_1,s_2,s_3,s_4)
 =\frac12\int_0^\infty\frac{t^{(a-1)/2}dt}{\prod_i(s_i+t)} .        \tag{15}
$$

将两变量各作一次归一 Stieltjes 不连续度 $-(2\pi i)^{-1}\operatorname{Disc}_{s_i=-t_i}$，在 $s_3,s_4>0$ 得到

$$
  \frac{t_1^{(a-1)/2}\,dt_1\,\delta_{t_1}(dt_2)}{2(s_3+t_1)(s_4+t_1)} .  \tag{16}
$$

四变量全部取不连续度亦给支撑于四个质量相等处的正测度。这是外腿质量平方的吸收数据。计算无需共形交比或 Regge 反演。对任意四个不同标签，$(\Delta_i-\Delta_j)(\Delta_k-\Delta_l)S_{p,\theta}=0$ 于四点全异域。固定 $m$ 时每个差化去共同 $m^2$，余下两枚不同腿的点源只在两端相同处接触，对 $m$ 积分保持该支撑。(15) 乘 $\prod_i a_p |k_i|^\alpha$ 是实际分数四腿截肢。在严格幂段 (6) 已排除该非零核具有全对角截肢，故正质量不连续度和交叉的局部微分恒等式允许真实的非局域响应。

连续质量也能解释分数源的长尾。对严格正欧氏时间内的紧磁源 $u$，其 Gaussian 磁一粒子反射范数为正常数乘

$$
 \int_{\mathbb R^2}dk\int_{|k|}^\infty
 (E^2-|k|^2)^{(p-3)/2}\left|\int_0^\infty e^{-Et}\widehat u(t,k)dt\right|^2 dE . \tag{17}
$$

这是把 $m^{p-2}dm/(2\sqrt{|k|^2+m^2})$ 换元至 $E$ 所得。若它为零，几乎每个 $k$ 的整个时间 Laplace 变换在一个实区间为零，唯一性给 $u=0$。更一般地，紧磁源 $u$ 与势 $Cu$ 若在同一非空开集为零，则 $u=0$。对 $v=\partial_i Cu$ 有 $v=Lv=0$ 于该开集，而且 $v\in H^1$，因为其 Fourier 变换在零处至多为 $O(|k|^{1-\alpha})$、远处快降。分数 Laplacian 的唯一延拓使各 $v$ 恒零，$Cu$ 衰减再给结论。因此 (1) 的分离可以准确加在势上，磁源的紧截断另有 (2) 的可控费用。[Ghosh–Salo–Uhlmann，定理 1.2](https://arxiv.org/abs/1609.09248)

(1)、(9)、(11) 是在指定正则变化分支由原模型取得的读数。(9) 给出了非线性局部条件分数经磁投影后的跨区正常数。(1) 与 (11) 给出原四点缺口的一阶份额。要据此推出方差归一磁化的非高斯子列，还需将这份四点份额的绝对大小保持到固定宏观尺度，或以独立的原格机制排除这里必有的非局域响应。$p=3/2,\theta=0$ 时还保留了 (12) 的局部一阶可能，其可检验近融合系数由 (13) 唯一确定。
