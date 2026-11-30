# 分辨质量的原格奇观测与两次序振子和

取三维各向同性最近邻临界 Ising 无限自由态的一条协方差收敛的 SQ 子列，采用 $X_g=(R^2\sqrt{h_R})^{-1}\sum_x g(x/R) Z_x$ 的锐层规范。设极限的 Källén–Lehmann 质量平方测度 $\nu$ 在一个有限窗中有 $N$ 个不同支撑点。在原格的同一横向动量盘、同一有界能窗中，能用 $N$ 个固定有限支撑的奇算符及其各自的次阶规范实现 $N$ 个独立振子方向。只用一枚原切片自旋的任意平移线性组合拟合第一个质量导数时，最优平方误差恰趋于质量窗的加权方差。这个结论只用原二点。

若原磁化场还趋于高斯，一个更强的四点检验使用两个不同质量且横动量相同的波包。取固定非真空低偶窗，原单站磁化在高奇能区向该窗的两种**非负**谱权读数具有相反符号。第一种读数有负的常数上界。设高区在宏观能量 $K$ 以上，第二种读数有 $cK^2$ 的正下界，而匹配原二点的格高斯场在高区对这两种权逐尺度均为零。第二种权含有真正的单步逆转移。下文不限制其在高能端的大小。

## 同一局域自旋的质量导数

令 $T=e^{-H}$，$D=RH$，$\mathsf p$ 是微观横动量，$\mathsf P=R\mathsf p$。取 $\lambda_\perp(k)=2\sum_{i=1}^2(1-\cos k_i)$，定义

$$
L=2(\cosh H-1)-\lambda_\perp(\mathsf p),\qquad \Lambda_R=R^2L .
$$

对时间零局域算符 $A_x$ 用下列差分，再迭代有限次：

$$
\mathcal L A_x=T^{-1}A_x T+TA_xT^{-1}
                 +\sum_{e=\pm e_1,\pm e_2}A_{x+e}-6A_x,\qquad
J_{j,x}=\mathcal L^j Z_x .
$$

固定 $j$ 时，共轭只需保留转移分解中碰到现有支撑的键及单站翻转因子，故 $J_{j,x}$ 的支撑与算符范数均有与横截面无关的上界。正逆两项互为伴随，整式保持 Hermitian 和奇宇称。作用在真空上，逐次有精确等式

$$
                       J_{j,x}\Omega=L^j Z_x\Omega .                 \tag{1}
$$

在欧氏格上把同一算符插入前后留够 $j$ 个热步，所用的正、逆平移就是三根坐标轴六个相邻格点的对称差分。这解释了有限格距下时间与空间的相对系数，选任一坐标为转移时间得到相同构造。以 $F_x$ 记翻转本站的 Pauli 算符，第一阶具体为

$$
J_{1,x}=2(\coth(2\beta_c)-1)Z_x+
 \sum_{e=\pm e_1,\pm e_2}(Z_{x+e}-Z_x)
 -\frac{2}{\sinh(2\beta_c)}
       \sinh\!\left(\beta_c\sum_{y\sim_\perp x}Z_y\right) F_x .
$$

在原层的真空 Doob 表示中，$F_x\Omega$ 对应函数 $\Omega(s^x)/\Omega(s)$，即给定层中其余自旋后的单站翻转赔率的平方根。它有统一的有限能上界。这样也能用真实切片构型的条件磁化读取第一阶向量；其中的条件赔率可以依赖整层。固定支撑的算符式和此条件函数的局域性是两项不同要求。[原转移的局部共轭与无限体积极限](one-step-bond.md) · [局部加速度](rotation-spectral-reserve.md) · [条件翻转权](plane-flip-response.md)

## 属于有限质量的原振子

写 $\nu_0(dt)$ 为原零横动量 Stieltjes 振子测度，$\nu_p(dt)$ 为横动量 $p$ 的纤维，$t=2(\cosh h-1)$。在时间能量 $h$ 上，$\nu_p$ 是实际单磁腿谱乘 $2\sinh h$ 后的像。令

$$
\sigma_R^0=(Rh_R)^{-1}(t\mapsto R^2t)_*\nu_0,\qquad
\sigma_{R,k}=(Rh_R)^{-1}(t\mapsto R^2[t-\lambda_\perp(k/R)])_*\nu_{k/R}.
$$

对任一紧横动量集 $U$ 及任一固定 $\phi\in C_c(\mathbb R)$，沿给定 SQ 子列有

$$
\sigma_R^0\ \longrightarrow\ \nu\ \text{模糊},\qquad
\mathop{\rm ess\,sup}_{k\in U}
 \left|\int\phi\,d\sigma_{R,k}-\int\phi\,d\nu\right|\longrightarrow0 .
\tag{2}
$$

证明使用原格的定量径向比较
$|\widehat G(p)-\int(|p|^2+t)^{-1}\nu_0(dt)|\le C/|p|$。放缩后在 $|p_{\rm macro}|\ge c>0$ 的有界环带误差为 $O_c((R^2h_R)^{-1})=o(1)$。因而 $s\mapsto\int(s+\lambda)^{-1}d\sigma_R^0$ 在紧正 $s$ 区间上一致趋于极限协方差的径向 Stieltjes 函数。具体可先在一个实环带用协方差测度的弱收敛及该比较给任一内点处的变换以上界，再用 Stieltjes 核的比值及导数界得到局部紧性。弱谱极限识别每个聚点。对 $(1+\lambda)^{-1}\sigma_R^0$ 在紧化半轴上取弱极限，变换唯一性识别有限部分为 $(1+\lambda)^{-1}\nu$，可能的无穷端点只会给变换常数。SQ 的可积包络已排除本列的体接触项。[原格径向误差与轴测度](spectral-binder-sum.md) · [极限的径向质量表示](positive-shell-jump.md)

对任意典型纤维 $k_R\to k$，取时间 Fourier 变量 $\sqrt{s}/R$，$s>0$。尚未扣去横项的正测度 $(Rh_R)^{-1}(R^2t)_*\nu_{k_R/R}$ 的 Stieltjes 变换，在参数 $R^2\,2(1-\cos(\sqrt{s}/R))\to s$ 处，精确等于 $\widehat G(\sqrt{s}/R,k_R/R)/(R^3h_R)$。同一比较的极限是 $\int(s+|k|^2+\lambda)^{-1}\nu(d\lambda)$。可对可数稠密的 $s$ 统一去掉纤维例外集。用正测度的紧化及 Stieltjes 唯一性，再扣除 $R^2\lambda_\perp(k_R/R)\to |k|^2$，得到 (2) 的第二式。这个论证允许 $k_R$ 随 $R$ 任意移动，也允许有限格距的超额质量坐标在零以下。

上述正质量还有一项跨尺度费用。固定 $0<a<b<\infty$、$\nu((a,b))>0$，在该区间内取非负光滑子权。若 $R_{j+1}/R_j\ge d>1$ 是趋于这份切向的半径，则

$$
                           \sum_j R_jh_{R_j}<\infty .                \tag{3}
$$

由 (2)，$\nu_0([a/R_j^2,b/R_j^2])\ge c_{a,b}R_jh_{R_j}$ 于大 $j$。每个 $t>0$ 至多落在 $1+\lceil\log(b/a)/(2\log d)\rceil$ 个这样的微观窗内，而 $\nu_0$ 总质量有限。选间距更大的子列使这些窗两两不交，还可见原零横动量振子有无穷多个趋零的正能支撑点，即使给定的宏观测度只在有限个质量处有权重。若有一列有界正质量窗的原振子实际份额低于这个支付标准，那列不能实现相应的非 Newton 切向。

## 一张切片上的秩与可读的误差

取 $0\le\beta\in C_c^\infty(\mathbb R)$ 作质量平方窗，$\zeta\in C_c^\infty(\mathbb R^2)$ 作非零横动量盘，留出 $|k|>0$ 的余量。设 $\ell=\zeta\widehat g$ 非零，$W_R=\zeta(\mathsf P)\beta(\Lambda_R)$。记 $X_{g,J_j}$ 是将 $X_g$ 中的 $Z_x$ 逐个替换成 $J_{j,x}$。由 (1)、(2) 及格 Fourier 规范，

$$
\begin{split}
u_{j,R}&=R^{2j}W_R X_{g,J_j}\Omega
       =W_R\Lambda_R^jX_g\Omega,\\
\langle u_{i,R},2R\sinh(H)\,u_{j,R}\rangle
 &\longrightarrow \left(\int_{\mathbb R^2}|\ell(k)|^2
              \frac{d^2k}{(2\pi)^2}\right)
                 \int \lambda^{i+j}\beta(\lambda)^2\,\nu(d\lambda).
                                                               \tag{4}
\end{split}
$$

标准宏观能量振子 $2R\sinh H$ 在紧能窗趋于 $2D$。该式的极限没有 $1/(2E)$，因为它已被振子权抵消。选择 $\beta$ 在 $N$ 个有正质量的互不相交小区间上为正，取 $i,j=0,\ldots,N-1$。质量矩阵的行列式等于 $1/N!$ 乘 $N$ 份 $\beta^2d\nu$ 对 $\prod_{i<j}(\lambda_i-\lambda_j)^2$ 的积分。把每个质量放进不同的小区间，所有排列相加给区间质量之积乘各区间距离平方之积的正下界。因此 Gram 矩阵在固定这些窗后有与格尺度无关的最小特征值下界。

以 $\|\cdot\|_{\rm osc}^2=\langle\,\cdot\,,2R\sinh(H)\,\cdot\,\rangle$ 表示上述范数，设 $\bar\lambda=\int\lambda\beta^2d\nu/\int\beta^2d\nu$。当窗内至少有两个不同支撑点时，

$$
\lim_R\inf_{l_R}
 \|u_{1,R}-W_R X_{l_R}\Omega\|_{\rm osc}^2
=\|\ell\|_{L^2(d^2k/(2\pi)^2)}^2
        \int|\lambda-\bar\lambda|^2\beta(\lambda)^2\,\nu(d\lambda)>0 .
\tag{5}
$$

下确界允许整张格平面上任意确定线性系数，亦可取其有限支持组合的闭包。对固定 $k$，线性估计只能任选一个复系数。格点误差逐纤维取下确界后是该纤维的零至二阶矩给的最小平方误差。由 (2) 这三个矩在动量盘上一致收敛，分母 $\int\beta^2d\sigma_{R,k}$ 与零隔开，所以所得下界趋右端。固定 $l_R=\bar\lambda g$ 即达到同一极限。更高阶对全部先前阶及任意横向系数作同一回归，所得是相应首一正交多项式的平方范数。紧窗中的 $D$ 有正上下界，故正误差同样意味着普通 Hilbert 范数的正下界。

在 (5) 的估计器中再加固定微观半径、逐站一致有界的经典局部奇函数（在固定平面区域内以原磁化规范求和），仍不能降低这个极限。将每个这样的函数以单端 IIC 系数乘本站自旋作均方替换。两中心距离大于 $L$ 的协方差误差至多 $o_L(1)G(x-y)$，平面 SQ 行和为 $O(R^2h_R)$。其余距离的归一费用为 $O_L((R^2h_R)^{-1})$。先取 $R$ 再增大 $L$ 即可，$W_R$ 及其紧窗振子均为有界乘子。上述论断针对原磁化规范，$J_{j,x}$ 实现次阶方向时专门另乘 $R^{2j}$。[局部奇函数的两端一致替换](local-spin-projection.md)

按原单步归一 $R^2h_R\,2\sinh H$ 计算，(4) 的有限质量预算整体另乘 $Rh_R$。有正质量支撑的切向满足 (3)，这个因子趋零；也可由原经典 Coulomb 振幅的唯一性得到。因而这些独立局部方向在紧能窗内的存在，与单步振子的有限总和相容。在 $G(Re_1)$ 以 $R^{-p}$ 正则变化、$1<p\le3/2$ 的候选上，若 $C(r)=c r^{-p}$，则 $\nu(d\lambda)=[2\pi c/\Gamma(p-1)]\lambda^{(p-3)/2}d\lambda$，由 Yukawa 核的 Laplace 积分可直接验证。在任意固定的正质量区间内都可取任意先固定的 $N$，不同方向用到的局域差分阶数和系数随 $N$ 改变。单一正质量的测度只给一个方向。

## 隐藏于同一时间零层的奇变量

在上面动量盘的紧邻域取 $|k|\ge k_0>0$，允许质量零时也只需将 $\beta$ 左端截在 $-k_0^2/4$ 以上。对 $j=1,\ldots,N-1$ 定义

$$
c_j(k)=
\frac{\int\lambda^j\beta(\lambda)(|k|^2+\lambda)^{-1/2}d\nu(\lambda)}
     {\int\beta(\lambda)(|k|^2+\lambda)^{-1/2}d\nu(\lambda)}.
$$

在真实纤维 $\sigma_{R,k}$ 上取同一比值 $c_{j,R}(k)$，将连续根的倒数换成 $(R\sinh h)^{-1}$，其中 $2R^2(\cosh h-1)=\lambda+R^2\lambda_\perp(k/R)$。由 (2)，分母一致隔开零，而且 $c_{j,R}\to c_j$ 在该动量窗上一致，$c_j$ 光滑。原格可取随尺度的 Borel 版本。在窗外不使用这些系数。令

$$
Y_{j,R}=\zeta(\mathsf P)\beta(\Lambda_R)
          [\Lambda_R^j-c_{j,R}(\mathsf P)]X_g\Omega .
$$

这是原转移 Hilbert 空间中用一个固定紧能窗制备的奇态。在平面真空 Doob 表示中，它是完整零层自旋的一个平方可积奇函数。取偶实动量权和有实偶 Fourier 变换的 $g$ 可以使这些函数实值。由条件平均的定义，每个格尺度上 $Y_{j,R}$ 都**精确正交**于整张零层全部单自旋的线性闭张成。另一方面，对任何实或复单位系数列 $v=(v_1,\ldots,v_{N-1})$，有

$$
\lim_{R\to\infty}\left\|\sum_jv_jY_{j,R}\right\|^2=
\int|\ell(k)|^2\frac{d^2k}{(2\pi)^2}
 \int\frac{\beta(\lambda)^2}{2\sqrt{|k|^2+\lambda}}\,
      \left|\sum_j v_j[\lambda^j-c_j(k)]\right|^2d\nu(\lambda)
 \ \ge\ c_N>0 .                                                     \tag{5a}
$$

确实，被积多项式次数至多 $N-1$ 且至少有一个非零的非常数系数，不能在这 $N$ 个不同支撑点全部消失。有限维 Gram 的连续性使下界对单位球一致。上一节的均方局部替换也表明，原磁化规范的有界邻域探针无法检测这些方向。

若沿该列原磁化高斯，还有更强的正交性。对任意固定有限组宏观零层磁化 $\mathbf X_R$ 及其任一有界连续柱函数 $F$，有 $E[Y_{j,R}F(\mathbf X_R)]\to0$。证明时先将 $c_{j,R}$ 换成 $c_j$，范数误差趋零；再将紧能动量乘子以有限个 $e^{-lD}$ 乘固定光滑空间乘子的和一致逼近。每个格项在平面上是未来一枚磁化的实际条件期望。与 $F(\mathbf X_R)$ 配对时可用该未来磁化本身替换，故由原锐层联合收敛传到高斯场。高斯的未来线性源与零层柱函数的配对只取决于它向零层线性空间的投影，极限的 $c_j$ 正好消去了这个投影。先取场极限再令乘子逼近误差趋零即得。这一结论识别了隐藏奇方向的数目和它们对零层磁化的不可见性；它们作为真实平面随机变量的高阶联合律仍无须指定。[实际零层预测与高斯柱回归](plane-markov-spectrum.md)

## 不同质量的双次序返回

在 $\operatorname{supp}\nu$ 取两个不同质量平方。选同一非零横动量 $k_*$ 及其小邻域，使两段质量对应的能量 $E=\sqrt{|k|^2+\lambda}$ 分别处于两个相距 $\Delta>0$ 的固定正窗 $I_1,I_2$。用两枚 Schwartz 线性磁脉冲，正能量转移滤波 $p_i\ge0$ 分别支撑于 $I_i$，空间形状满足 $\widehat g_i\ge0$、支撑于上述动量小盘，并在所需子盘为正。写 $A_i$ 为这样抹平的真实自旋，$\chi_R=A_2 A_1\Omega$。它在同一原转移上有一致范数，偶能 $e$ 属于 $I_1+I_2\subset(0,B]$，总动量也在固定紧集。匹配高斯场中这是两个产生算符的乘积。复磁脉冲对应实、虚部的线性组合。[正频谱磁脉冲与真实能窗](regge-dispersion.md)

对可分乘子 $g(e)h(E)$ 定义

$$
\mathcal B_R[g(e)h(E)]
  =h_R^{-1}\langle\overline{g}(D)\chi_R,\,
                      Z_0h(D)Z_0\Omega\rangle .
$$

有限和按线性延拓。$e,E$ 分别是末端偶能与中间奇能，均以宏观单位计。$Z_0^2=1$ 使 $\mathcal B_R[g(e)]=0$。原单步反对易恒等式 $\{Z_0,T^{-1}Z_0T\}=2\coth(2\beta_c)\mathbf1$ 则给

$$
\mathcal B_R[g(e)w_R(e,E)]=0,\qquad
w_R(e,E)=2R^2\!\left[\cosh\big((E-e/2)/R\big)-1\right].          \tag{6}
$$

确实，反对易式作用在真空的两项为 $Z_0T^{-1}Z_0\Omega$、$T^{-1}Z_0T Z_0\Omega$。在末端先乘 $e^{-e/(2R)}$，两项合成 $2\cosh((E-e/2)/R)$，再用平方恒等式去掉常数。$w_R$ 是三项可分的真转移乘子。固定格尺度下，逆一步作用于单自旋真空的范数由局部共轭付清，末端能量由 $B$ 限制；可固定 $R$ 先耗尽横截面。证明只使用这些有定义的矩阵元。[原反对易式及逆转移传递](one-step-bond.md)

选 $K>B$，$0\le\theta_K(E)\le1$ 光滑，在 $[0,K]$ 为一、$2K$ 以上为零。假设原磁化在所选 SQ 子列高斯，则有两个极限

$$
\operatorname{Re}\mathcal B_R[\theta_K]\longrightarrow a_0>0,\qquad
\operatorname{Re}\mathcal B_R[\theta_K w_R]\longrightarrow a_2,\qquad
      \tfrac14\Delta^2 a_0\le a_2\le B^2a_0 .                      \tag{7}
$$

为计算它们，写 $d\pi(k,\lambda)=d^2k\,\nu(d\lambda)/[(2\pi)^2\,2E]$，$u_i(k,\lambda)=\widehat g_i(k)p_i(E)\ge0$。在 Fock 收缩中，属于 $i=1,2$ 的任一个粒子均可先由单站磁化产生，且它的能量不超过末端总能。因而

$$
a_0=2\iint u_1u_2\,d\pi_1 d\pi_2,\qquad
a_2=2\iint u_1u_2\,\frac{(E_1-E_2)^2}{4}\,d\pi_1 d\pi_2 .
$$

这两枚质量窗的选择保证 $a_0>0$ 及 (7)。在原格的低奇项中，两枚 $Z_0/\sqrt{h_R}$ 都可由固定光滑空间磁源替换。理由是原硬锥使 $\theta_K(D)Z_0\Omega$ 具有固定动量上端，而 $\chi_R$ 的总动量也紧；取 Fourier 变换在所有有关动量转移上等于一的平面形状即可。给末端另加一枚在 $I_1+I_2$ 上为一的固定能量截止，则 $\theta_K w_R$ 是两个能量上共同紧支撑的光滑核，所有固定阶导数一致收敛到 $\theta_K(E)(E-e/2)^2$ 乘末端截止。用两次插入的联合能量核逼近和四个固定磁源的混合矩收敛传至 Wick 值，避免将 $R^2$ 乘在未控的三项误差上。[单站带限空间替换](local-even-formfactor.md) · [联合紧能核的原格传递](energy-transfer-bridge.md)

写 $c_K=(K-B/2)^2$，将 (7) 代入两条原恒等式得到

$$
\begin{split}
\operatorname{Re}\mathcal B_R[1-\theta_K]&\longrightarrow-a_0,\\
\operatorname{Re}\mathcal B_R[(1-\theta_K)w_R]&\longrightarrow-a_2,\\
\operatorname{Re}\mathcal B_R[(1-\theta_K)(w_R-c_K)]
                                     &\longrightarrow c_K a_0-a_2 .
\end{split}                                                        \tag{8}
$$

在 $E\ge K$、$0<e\le B$，$w_R\ge(E-e/2)^2\ge c_K$。因此第一、三行均使用非负高奇谱权，最后一行对充分大的 $K$ 至少为 $cK^2$。两种符号对应可逐项从原转移读取的四磁矩阵元，无须假设两个能量的联合有符号谱必有统一总变差。匹配格高斯场因粒子加能，在这三种高奇读数中逐尺度全为零。可以慢选 $K_R\to\infty$ 同时保留第一行的常数和末行的 $cK_R^2$；此时末行的权也随之改变。这个和规则建立了多质量高斯候选必须承担的双符号补偿。将其压到固定分离磁探针上的连通双交换子仍缺少尺度一致的高奇谱控制，三维非高斯子列尚未证明。
