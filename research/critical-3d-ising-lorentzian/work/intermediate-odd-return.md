# 中间动量功率经过的真实奇态能量

设精确临界三维最近邻 Ising 自由态满足 $q(R)=G(Re_1)=\ell(R)/R$，$\ell>0$ 慢变，$\Lambda_R=1+\sum_{j\le R}q(j)\to\infty$。沿用[两盘功率](two-band-light-cone.md)的原转移 $D=RH$、早盘磁化 $M(p)=\sum_x a(x/R)e^{ipx/R}Z_x/(R^2\sqrt{q(R)})$ 和动量权 $v(p)=m(p/L_R)-m(p/K)\ge0$，其中 $L_R=R/r_R$、$r_R\to\infty$、$\Lambda_{r_R}/\Lambda_R\to0$、$r_R=o(R)$。取另一宏观时间层的两枚固定非负非零光滑空间磁化，记其同层乘积减均值为 $B$，允许两个远盘互相分离。真空为 $\Omega$。以下能量和奇、偶宇称都指同一原转移。

## 硬切去有界奇能

先固定 $t>0$，以 $v_t=e^{-\lfloor tR\rfloor H}B\Omega$ 制备偶试探。对 $A\ge1$、$1\le K<L_R$，把中间谱投影 $P_A={\bf1}_{[0,A]}(D)$ 插在两枚早磁化中间。有逐尺度估计

$$
   \left|\int v(p)\langle v_t,M(p)^*P_A M(p)\Omega\rangle\,d\bar p\right|
                   \le C_{t,a,B,\nu}\,\frac{(1+A)^{3/2+\nu}}{\sqrt K},
                  \qquad d\bar p=\frac{d^2p}{(2\pi)^2}.              \tag{1}
$$

这里 $0<\nu<1/2$，$1\le A\le R$。因此在原[早盘功率与远盘的负协方差](intermediate-momentum-power.md)中，全部正常数缺口要经过 $E_{\rm odd}\to\infty$。例如取 $A=K^\alpha$，任意固定 $\alpha<1/(3+2\nu)$；在先取 $R$ 后取 $K$ 时，将 $P_A$ 换成 $1-P_A$ 仍给原来的严格负极限。对于给定的热制备远端，(1) 也把任意固定有界奇窗的收费排除在内。

证明用两次不同的正迹。令 $k=\lceil R/(1+A)\rceil$，则 $P_A\le e^{2}T^k$，$T=e^{-H}$。对初始态，正迹的无动量截止值有精确式

$$
  \int_{\mathcal T_R}\langle M(p)\Omega,T^k M(p)\Omega\rangle\,d\bar p
           =\frac{\sum_x a(x/R)^2}{R^2q(R)}G(ke_3),\qquad
   \mathcal T_R=[-\pi R,\pi R]^2 .
$$

从中减掉 $m(p/K)$ 那一部分。在位置空间用 $b=R/K$、$k_b(u)=b^{-2}\check m(u/b)$，$\sum k_b=1$；此处 $K<L_R=o(R)$，无频率折叠。$\sum |k_b(u)|(1+|u|/b)^j\le C_j$。对 $|u|\le k/2$，从 $(0,k)$ 到 $(u,k)$ 的梯度代价至多 $C|u|q(\lfloor k/4\rfloor)/k$；$a((x+u)/R)-a(x/R)$ 至多 $C|u|/R$。在余区用 MMS 的 $G(u,k)\le q(k)$，核尾至多 $C\min(1,b/k)$。Potter 界给 $q(\max(1,\lfloor k/4\rfloor))/q(R)\le C_\nu(1+A)^{1+\nu}$，从而

$$
    \int v(p)\|P_A M(p)\Omega\|^2\,d\bar p
                         \le C_{a,\nu}(1+A)^{2+\nu}/K .             \tag{2}
$$

对偶试探，用整个 Brillouin 区的正迹并改用 $T^k$，Parseval 后仅需

$$
   \frac{1}{R^2q(R)}\sum_x a(x/R)^2
          \langle v_t,Z_xT^k Z_x v_t\rangle
                   \le C_{t,a,B,\nu}(1+A)^{1+\nu}.                \tag{3}
$$

展开中心化 $B$，这里至多是六枚线性磁化的欧氏矩。两点自旋在同一横坐标相隔 $k$ 个时间格；其余四枚分布在两端的固定圆盘层，到最近点自旋的时间距离至少 $\lfloor tR\rfloor$。原铁磁 Ising 的偶矩上盖为所有二点配对之和。两点自旋互配时得到 $q(k)\le C(1+A)^{1+\nu}q(R)$，其余两腿有界；若两点各匹配一个远盘，各条腿至多 $C_t\sqrt{q(R)}$，其余一腿亦有界。放回各磁化的归一化系数即得 (3)，减均值的低阶项用同样上界。对 $P_A M(p)v_t,P_A M(p)\Omega$ 的积分用 Cauchy–Schwarz，并用 (2)、(3) 即得 (1)。全程只用原正谱、物理整数热步及原磁化二点和六点。[原模型梯度与切片矩](sharp-time-trace.md) · [Coulomb 支的统一 Potter 界](nonconstant-coulomb-response.md)

在先 $R$ 后 $K$ 的极限，奇态硬下端还可提高到 $A=cK$，任意固定 $0<c<1$。给定 $A$，积分所有 $p$ 的单磁化谱对 $e^{-tE}$ 的值恰趋于 $\|a\|_2^2/t$，由上述 Parseval 和轴向二点得到；能量取整可在两相邻整数热步之间夹住。这与逐个固定 $p$ 的 GFF 谱在全平面上的积分相等。因此对 $E\le A$，总质量也收敛到连续值，任何多出的横向尾质量都被排除（先用正热权紧截，再用 Laplace 唯一性；连续极限在 $A$ 没有原子）。该连续联合测度为

$$
   d\bar p\int |\widehat a(p-k)|^2\,\frac{2\pi}{|k|}
                              \,\delta_{|k|}(dE)d\bar k .         \tag{3a}
$$

在 $E\le cK$、$|p|>K$，$|p-k|\ge(1-c)K$，故 (2) 左侧的尺度上极限对任意 $N$ 至多 $C_{a,c,N}K^{-N}$。这是对每个固定 $K$ 先识别整个 $E\le cK$ 的谱，再令 $K\to\infty$。与 (3) 的多项式上盖合用，原常数带响应可将中间奇腿硬切为 $E>cK$。这里的 $K$ 是相对动量带的下边缘。

## 任意移动中间尺度的一磁化光锥

前一结论还可在真正移动的相对动量尺度上检验奇入态。任取 $P=P_R\to\infty$、$r=R/P\to\infty$。以 $q(\lfloor r\rfloor)$ 记 $q(r)$，定义正测度

$$
 \nu_R(F)=\frac{q(R)}{q(r)}\int_{\mathcal T_R}
        \langle M(p)\Omega,F(p/P,D/P)M(p)\Omega\rangle d\bar p .
$$

在横动量、能量的每个紧窗模糊收敛，且乘任一固定热权 $e^{-t\mathcal E}$ 后在放缩变量 $(k,\mathcal E)=(p/P,E/P)$ 中弱收敛为相应加热的测度；未加热的极限为

$$
      \nu(dk,d\mathcal E)=\|a\|_2^2\,\frac{2\pi}{|k|}
                                     d\bar k\,\delta_{|k|}(d\mathcal E).
                                                                    \tag{3b}
$$

确实，对 $u=\lfloor r y\rfloor$（逐坐标取整）及 $n=\lfloor tr\rfloor$，以 $e^{iu\cdot p/R}$ 和 $T^n$ 取变换，Parseval 精确给

$$
 \frac{1}{R^2}\sum_x a(x/R)a((x+u)/R)\,\frac{G((u,n))}{q(r)}
          \longrightarrow \frac{\|a\|_2^2}{\sqrt{|y|^2+t^2}} .
$$

$u/R\to0$，而 $r$ 本身走在原模型 Coulomb 协方差的标度范围。热权测度的横动量在 $p/P$ 中一致紧：在 (2) 的位移证明中把 $k$ 换为 $n\asymp tr$，高动量门槛换为 $MP$，原位移宽 $R/(MP)=r/M$，再乘 $q(R)/q(r)$，得到 $C_t/M$ 上界。跨 Brillouin 边界前先固定 $M$。因此 Fourier 变量中的 $u/r$ 可换成 $y$。热能尾用另一半热权及 $y=0$ 的总迹控制，热时间取整同样由正谱压住。Fourier–Laplace 唯一性给 (3b)。特别地，在 $P<|p|<2P$、$D/P$ 有界，远离 $D/P=|p|/P$ 的真空一磁化谱质量是 $o(q(r)/q(R))$。这是任何移动中间尺度上的原色散结论；带功率没有除以这个可以发散的壳层质量，因此它尚未保证异常四点返回本身只使用锥上部分。

## 两枚早磁化之间加入真实热时间

记 $s=k/R$，令

$$
  Y_{R,K}(s)=(1-|\Omega\rangle\langle\Omega|)
            \int v(p)M(p)^*e^{-sD}M(p)\Omega\,d\bar p .          \tag{4}
$$

这是两枚有空间位移的原磁化，在其间恰好经过 $k$ 步奇转移。对每个固定 $s_0>0$，取 $s=\lfloor s_0R\rfloor/R$。对任意固定 $f\in C_c((0,\infty))$ 有

$$
    \lim_{K\to\infty}\limsup_{R\to\infty}
           |\langle f(D)B\Omega, Y_{R,K}(s)\rangle|=0 .          \tag{5}
$$

先让末态仍为 $v_t$。将 (2) 的 $P_A$ 改成 $e^{-sD/2}$；现在热间隔为 $s_0R+O(1)$，相同位移比较给高相对动量迹 $O_{s_0}(1/K)$。在 (3) 用同一真实热步，第二正迹有常数上界。因此对所有固定 $t>0$，该配对为 $O_{t,s_0}(K^{-1/2})$。

为传到 (5) 的**固定紧偶窗**，需要对 (4) 自身付热范数。统一于 $k\ge0$，

$$
    \|{\bf1}_{[0,E]}(D)Y_{R,K}(k/R)\|^2
                               \le C_{a,\nu}(1+E)^{2\nu}.          \tag{6}
$$

用两侧核的绝对行和归约为固定位移 $u$ 的向量。其对角热核是在四个递增时间 $0,k,k+l,2k+l$ 的两对自旋的协方差；$l$ 为隔开两整组的整数热步。当 $l=0$ 也允许中间两枚共时。Lebowitz 以两条跨组二点的乘积上盖，两条跨腿的法向距离均至少 $l$。对两枚中心的横向位移按二维平方核求和，Potter 给与原功率相同的 $C(1+E)^{2\nu}$，取 $l=\lceil R/E\rceil$（$E>R$ 可取零）。只需在远离原点时用 MMS 上盖，不要求四点旋转。位移向量先中心化，再用绝对行和的三角不等式得到 (6)。[无内部热步的同一平方核预算](two-band-light-cone.md)

于是交叉谱在每个有界能区都有总变差上界，正热尾一致可积。前述所有固定正热时间的估计、Laplace 唯一性及 $K\to\infty$ 即给 (5)；格热时间与连续固定热时间的差也可用 (6) 截尾后取整。该论证没有把热制备试探的 (3) 直接用于带硬投影的末态。

另一方面，取整数 $n_R\to\infty$、$n_R=o(R)$，满足 $\Lambda_{\max(n_R,r_R)}/\Lambda_R\to0$，例如 $n_R=r_R$；设 $s_R=n_R/R$。对于同一 $f$，

$$
 \lim_{K\to\infty}\limsup_{R\to\infty}
  |\langle f(D)B\Omega,\,Y_{R,K}(s_R)-Y_{R,K}(0)\rangle|=0 .    \tag{7}
$$

在 $L_R$ 的全低通端仍以位置位移 $u$ 展开。对 $|u|\le Tr_R$，靠近的两根这次相距至多 $Tr_R+n_R$；其 $\Lambda$ 相对 $\Lambda_R$ 一致趋零，因为固定倍数的差由三维红外界支付。在固定正的组间热时间，两条跨组腿都有宏观距离。原双源电流的近根接通估计使每个这样的两对自旋的协方差相对其跨腿积一致趋零。对角热核也可用同一估计；余下 $|u|>Tr_R$ 由绝对核尾及普通 Wick 预算支付。所以全 $L_R$ 端在每个正外热时间的范数趋零。低通 $K$ 固定时，内部 $s_R\to0$ 的四枚普通磁化层的矩收敛到原锐层的 Wick 值；这是欧氏随机变量的层平移连续性与统一固定矩预算，高度取整不影响。固定 $K$ 的动量积分用有界矩支配。以上对自配对和远端配对均成立，再用 (6) 传递紧偶窗即得 (7)。[完整原有源并图的近根接通率](nonconstant-coulomb-response.md)

由 (5)、(7)，原带功率的固定偶能读数全部保留在**中间奇能量乘子**

$$
                        e^{-s_R E_{\rm odd}}-e^{-s_0E_{\rm odd}} \tag{8}
$$

中，任意 $s_0>0$ 都可先固定。具体地，存在非零 $f\ge0$、$f\in C_c((0,\infty))$，使 $\langle f(D)B\Omega,Y_{R,K}(0)\rangle$ 的迭代极限严格为负。其正外热时间 Laplace 变换是 $-2\int a(x)^2 C_{t,g}(x)C_{t,h}(x)\,d^2x<0$，且随 $t\to\infty$ 趋零；交叉谱多项式界排除无穷能残项，零能亦没有原子，所以可选择一枚正的紧能窗测试。由此得到同一真实转移的低偶试探和不消失的中间带返回。若一侧乃至两侧的相对动量功率都插入 $n_R$ 个内热步，(6)、全 $L_R$ 端的正外热时间范数消失和固定 $K$ 的四磁化极限还将[原双带光锥读数 (1)–(4)](two-band-light-cone.md)原样传递。

这里有两种能区定位。(1) 对热制备远端使用真正的奇能硬投影；(5)–(8) 则在真正的固定紧偶窗中用原热转移选择中间能量。若还要同时使用两端的硬投影，直接的 Cauchy–Schwarz 证明需要控制 (3) 中 $v_t$ 改为 $f(D)B\Omega$ 后的局部磁化正迹。整数热时间六点上界已支付 $v_t$，任意紧能乘子可能有符号。固定宏观相对动量上的四枚测试在本分支本来就有 GFF 极限；这些返回建立在越来越高的相对动量上，尚未成为方差归一原磁化的非高斯标度子列。

## 切去微观高能以及双硬窗所需的原边界费用

令 $U_R=2(R/n_R)\log(1/q(R))$。可以把 (8) 再乘真正的奇谱投影 $\mathbf1_{E\le U_R}$，即使末端取 (7) 的固定紧偶窗也不改变结果。确实，对任意单位向量 $\xi$，在全 Brillouin 区有 $\int\|M(p)\xi\|^2d\bar p=\sum_xa(x/R)^2/[R^2q(R)]$，来自 $Z_x^2=1$。对 $M(p)\xi$ 与 $M(p)\Omega$ 作 Cauchy–Schwarz，去掉 $E>U_R$ 的向量范数至多 $Cq(R)^{-1}e^{-s_R U_R}=O(q(R))$。在正 Coulomb 振幅 $q(R)\sim c/R$ 时，取 $n_R=r_R=\lceil e^{\sqrt{\log R}}\rceil$ 即有 $U_R=o(R)$。所以固定偶窗的整个常数读数可由**原微观能量 $H=o(1)$** 的奇态承担。若只需保留严格正份额，可取 $n_R=r_R=\lfloor R^\alpha\rfloor$，固定 $\alpha>0$ 足够小；原近根热范数误差至多 $C[1+\log(1/\alpha)]^{-1/4}$，与 $K$ 无关。对选定的 $f$ 再取 $\alpha$ 足够小即可。此时奇能硬上端为 $O(R^{1-\alpha}\log R)$。[正 Coulomb 的近根速率](nonconstant-coulomb-response.md)

对于真正的双硬窗，设 $m_j^+$ 为半宽 $j$ 的正边界立方盒中心磁化。有以下适用于任意两枚能窗的原转移估计（$n\ge2$ 为整数）：

$$
 \|\mathbf1_{D\le A} Z_x\mathbf1_{D\le B_0}\|_{\rm op}
       \le \exp[n(A+B_0)/R]\,m^+_{\lfloor n/2\rfloor}.         \tag{9}
$$

在自旋基底，$T^n Z_x T^n$ 的每个矩阵元除以 $T^{2n}$ 的相应矩阵元，是给定前后两个平面配置的条件磁化。再对中点附近半宽 $\lfloor n/2\rfloor$ 的立方盒外部条件化，其绝对值由加号边界上盖。故以逐项绝对值支配 $|T^n Z_x T^n|\le m^+_{\lfloor n/2\rfloor} T^{2n}$；正核 $T^{2n}$ 在 $\ell^2$ 上收缩。插入两端能量投影并在其上撤去热衰减就得 (9)，横向有限盒先取足够大再耗尽。

如果 $f$ 支撑于 $[0,B_0]$，在 (3) 中换成 $v=f(D)B\Omega$，用 Parseval 和 (9) 付 $C\exp[2n(A+B_0)/R](m^+_{\lfloor n/2\rfloor})^2/q(R)$。因此固定 $A,B_0,t'>0$、$n=\lceil t'R\rceil$ 时，真正双硬窗内的低奇腿对高相对动量带的贡献至多

$$
   C_{A,B_0,t',a,B,f}\,
             \frac{m^+_{\lfloor n/2\rfloor}}{\sqrt{K q(R)}}.     \tag{10}
$$

这也适用于在 $[0,A]$ 额外乘任意绝对值不超过一的中间谱权。沿一条 $K_R\to\infty$ 的实际带缺口记录，若对某个固定 $t'>0$ 有 $m^+_{\lfloor t'R/2\rfloor}=o(\sqrt{K_R q(R)})$，则 (7) 的非消失紧偶窗返回可以同时硬切去每个固定 $[0,A]$，再慢选 $A_R\to\infty$。反之，若给定记录和紧偶窗的返回始终由某个有界奇窗承担固定份额，则原加号边界的磁化须至少是 $c\sqrt{K_Rq(R)}$。这是有尺度的边界磁化代价，(1)–(8) 没有预设该比值的升降。

## 把调制动量换成原平移谱的硬支撑

取 $U_z Z_x U_z^{-1}=Z_{x+z}$、$U_z=\exp(-iz\cdot\mathsf P/R)$，$\mathsf P$ 为 Brillouin 区中的真实宏观动量。任给 $0<\gamma<1$，取光滑 $0\le\vartheta\le1$，单位圆盘内为一、半径二之外为零。可以在 (8) 的中间奇谱上同时乘

$$
    J_p=\vartheta\!\left((\mathsf P-p)/(1+|p|)^\gamma\right).   \tag{11}
$$

差值以环面上的代表理解；$\lvert p\rvert\le2L_R=o(R)$，(11) 的支撑最终避开边界。在偶输出的上述固定正能窗还可同时乘一枚固定紧支撑的真实横向动量乘子 $\zeta(\mathsf P)$，并保有正常数返回。于是奇入态的**实际**横动量同相对调制 $p$ 相差至多 $2(1+|p|)^\gamma$，末端偶态同时有固定能量及固定动量硬上端。

证明时在真空上精确写 $(1-J_p)M(p)\Omega=M_{a_{\rm tail}}(p)\Omega$，就是对包络 $a$ 作横向高通。在格 Fourier 中包络变为
$(1-\vartheta(k/(1+|p|)^\gamma))\sum_{m\in\mathbb Z^2}\widehat a(k+2\pi Rm)$，随格规范取逆变换。对任意固定 $N,l$ 有 $|a_{\rm tail}(x/R)|\le C_{N,l}(1+|p|)^{-N}(1+|x|/R)^{-l}$；这是光滑紧源 Fourier 快降及有限次分部积分，周期化的余项在所用 $|p|=o(R)$ 内同样受控。原切片上 $M_a(p)$ 的 $L^4$ 范数由绝对系数包络、GHS 与 Potter 核统一上盖；高通后的磁化在同一范数中另得 $(1+|p|)^{-N}$。任何整数 $k\ge0$ 的真空 Doob 转移 $T^k$ 在 $L^4$ 收缩，故

$$
   \|M(p)^*T^k(1-J_p)M(p)\Omega\|
                                \le C_N(1+|p|)^{-N} .             \tag{12}
$$

该误差可对全部带积分，末端再加投影也不增加。对于前节的硬能上端，先在保留 (11) 的表达式上用同一个 $U_R$ 的 Parseval 截尾，$J_p$ 是收缩，误差仍为 $O(q(R))$。另一方面，固定平面磁源的离散空间差分在每个固定矩内都付 $R^{-1}$，对 $B$ 乘积用离散 Leibniz。故 $B\Omega$ 的横向尾小于任意指定小量，只需将固定动量窗取得足够大。用 (6) 的固定偶窗范数即可付清 $\zeta$ 的替换误差。

这使双硬能窗的缺口可以直接用**单点的原能量动量谱**标定。对固定 $A>0$、$b>A$ 置

$$
     \epsilon_R(A,b)=\frac{\langle Z_0\Omega,
        {\bf1}_{D\le A,\ |\mathsf P|\ge b}\, Z_0\Omega\rangle}{q(R)}
                      \longrightarrow0 .                         \tag{13}
$$

取 $(u,n)=(\lfloor Ry\rfloor,\lfloor Rt\rfloor)$，单点联合谱的热 Fourier 系数恰为 $G((u,n))/q(R)$；用 (3b) 的热迹紧性证明（此时无包络自相关），极限仍是质量零锥上的 $(2\pi/|k|)d\bar k\,\delta_{|k|}(dE)$。因此额外的 $|\mathsf P|\ge b$ 与 $D\le A$ 没有极限质量。对 $K$ 足够大，只要 $|p|>K$，(11) 的支撑均有 $|\mathsf P|\ge b$。用对易的能动投影及 Parseval，第一正迹这时至多

$$
   \int_{\mathcal T_R}\!
        \|{\bf1}_{D\le A,\,|\mathsf P|\ge b} M(p)\Omega\|^2d\bar p
      =\left[R^{-2}\sum_x a(x/R)^2\right]\epsilon_R(A,b).
$$

与 (9) 给的第二正迹合用，可将 (10) 对保留 (11) 的低奇部分的右边改善为

$$
    C_{A,B_0,t',a,B,f}\,
                   \frac{m^+_{\lfloor n/2\rfloor}}{\sqrt{q(R)}}
                                    \sqrt{\epsilon_R(A,b)}.       \tag{14}
$$

例如若对每个固定 $A$ 有一个 $b>A$ 使 $(m^+_{\lfloor t'R/2\rfloor})^2\epsilon_R(A,b)/q(R)\to0$，则固定低能低动量偶窗的常数返回可以同时删去每个真正的有界奇能窗；再以对角选择让硬下端发散。反过来，若给定低奇窗在该固定偶窗中承担正常数振幅，则 (14) 强制 $\langle Z_0\Omega,{\bf1}_{D\le A,|\mathsf P|\ge b}Z_0\Omega\rangle$ 至少为 $c q(R)^2/(m^+_{\lfloor n/2\rfloor})^2$，也强制对应偶试探的第二正迹至少为 $c/\epsilon_R(A,b)$。这份低奇态必须具有真正的类空能动量。对较窄的类空区，(13) 定性控制单磁化的极限质量。对 $b>A/c$ 的足够深类空区，利用另证的原格硬谱锥 $H\ge c|k|_\infty$（换 Euclidean 范数只需调整 $c$），(13) 的分子在每个格尺度已经严格为零。因而将 (11) 放在充分大的 $|p|$ 上实际排除了有界奇能承担该固定偶窗的可能；此处不用估计加号比值。[原格磁化谱锥及非消失的严格下行返回](lattice-magnetic-cone.md)
