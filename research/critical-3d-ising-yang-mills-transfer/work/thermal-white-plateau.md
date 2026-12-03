# 正质量峰的磁量回升与白平台上的真实热响应

取三维最近邻单位耦合、零场 Ising 无限体积自由态，$c=\beta_c$。记 $u_{\beta,r}=\sum_{Q_r}G_\beta$、$u_r=u_{c,r}$、$q_\beta(r)=G_\beta(\lfloor r\rfloor e_1)$。在[尖层二分的第二支](plane-spectrum-record.md)上取真实峰半径 $R$，写 $U=u_R$、$h_R=U/R^3$、$H=U/R^{3/2}$。这里 $H\to\infty$，$u_t/U\le C_\gamma(t/R)^\gamma$ 对所有 $1\le t\le R$ 成立，$\gamma>1$。临界协方差在 $R$ 单位下为正质量 $m=\sqrt{2/\gamma-1}$ 的单个 Yukawa 核，归一为 $M(1)=1$，$M(D)$ 是它在 $Q_D$ 的质量，$M_\infty=\lim_{D\to\infty}M(D)<\infty$。可先不假定高斯，只使用这里列出的两点及尖层输入。

## 平台再度长出磁质量的最迟半径

记 $V(D)=u_{\lfloor DR\rfloor}/U$，$D\ge1$。原临界两点对全部 $D$ 一致给

$$
 \frac{q_c(DR)}{h_R}\gtrsim_\gamma\frac1{DH^2\sqrt{V(D)}},
 \qquad [V(2D)-V(D)]\sqrt{V(D)}\gtrsim_\gamma D^2/H^2,\qquad
 V(D)\gtrsim_\gamma \max\{1,(D/H)^{4/3}\}.
 \tag{1}
$$

将每个比较半径作固定倍率的调整只改常数。为证，记 $A(r)=\sum_{j\le r}(j+2)q_c(j)$。峰的过去磁历史给 $A(R)\lesssim U/R$。滑动红外界和 MMS 给 $q_c(t)\le C U/(R^2t)$ 对 $t\ge R$，且 $V(D)\le C D^2$。在 $S=R\sqrt{V(D)}$ 截开 $A(24DR)$。中段至多 $C US/R^2$，尾段至多 $C u_{24DR}/S$，用 $\sum_{j\le24DR}(j+2)^2q_c(j)\le C u_{C DR}$ 及固定倍率比较。于是 $A(24DR)\le C (U/R)\sqrt{V(D)}$。Duminil-Copin–Panis 定理 1.3 在 $DR$ 至其固定倍数上的分母至多为 $CUD\sqrt{V(D)}$。将这个逐点下界在一片三维真壳求和，给 (1) 前两式。最后用 $V(2D)^{3/2}-V(D)^{3/2}\ge(3/2)\sqrt{V(D)}[V(2D)-V(D)]$ 逐二幂相加。[DCP 的原反射下界](https://arxiv.org/html/2404.05700v2#S1.SS2) · [滑动红外界，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6)

因此任何定倍精度的质量平台 $V(D)\le M$ 都有 $D\le C_M H$。若直到 $2D$ 的平台上下摆幅至多 $\epsilon U$，还有 $D\le C_M H\sqrt\epsilon$。在这样的平台内，若轴值本身仍满足 $q_c(DR)\le C h_R e^{-mD}/D$，则 $mD\le2\log H+O_M(1)$。这区分了同一峰的点态指数尾与整个壳的总质量。

这项下盖可以在更热的真温度上受检验。设 $w=\chi(\beta)=yU\le U$，且该模型的 DCP 锐长度至少 $DR$。此时

$$
 \frac{q_c(DR)}{h_R}\ge\frac{q_\beta(DR)}{h_R}
        \gtrsim_\gamma\frac1{D H^2y^{1-1/\gamma}},\qquad
 D^2\lesssim_\gamma H^2 y^{\,2-1/\gamma}.
 \tag{2}
$$

在锐长度内，DCP 与红外先给 $q_\beta(R)\gtrsim R^{-2}$ 及 $w\gtrsim R$，故 $R y^{1/\gamma}\gtrsim R^{1-1/\gamma}\to\infty$。在此处截开 $\sum(j+2)q_\beta(j)$，内段用峰的过去历史，尾段用 $Cw/(R y^{1/\gamma})$，共同给 $C(U/R)y^{1-1/\gamma}$。代同温 DCP 下界得第一式。再用 $w\ge c(DR)^3 q_\beta(DR)$ 得第二式。若在 $\chi(\beta)=UH^{-\sigma}$ 的实际温度观察到锐长度仍达 $DR$，临界 Yukawa 上盖至多保持至 $mD\le[2-\sigma(1-1/\gamma)]\log H+O(1)$。这是附加的实温读数。

有一个既有的热传输分支可以实际降低先前的 $2/m$。若易感率减半实验的前缀几何均值上极限恰取到旧界 $2^{-22/9}$，原格已有对**全部** $R,w$ 的 $U=R^{9/5+o(1)}$、$q_c(R)=R^{-6/5+o(1)}$、$\xi(\beta(w))=w^{13/18+o(1)}$，其中 $\chi(\beta(w))=w$ 仅在本段用作传入的热钟记号。取 $w=R^{18/13+\zeta}$，$\zeta>0$ 固定较小，则锐长度超过任何 $O(R\log H)$ 的待测距离。对任意 $1<p<6/5$，将 $\sum(j+2)q_\beta(j)$ 在 $w^{1/(3-p)}$ 处分割得 $C_p w^{(2-p)/(3-p)}$。在 $D=O(\log H)$ 的 DCP 分母中保留这份更热的实际易感率和一次矩，继而取 $p\uparrow6/5$、$\zeta\downarrow0$。因 $1+(18/13)(4/9)-6/5=27/65$ 而 $H=R^{3/10+o(1)}$，对每个 $\epsilon>0$，可在所选的真实温度把 $q_\beta(DR)/h_R$ 下盖于 $c D^{-1}H^{-18/13-\epsilon}$。故至 $D=(18/(13m)+\eta)\log H$ 已超过任意固定倍 Yukawa 尾，任意固定 $\eta>0$ 均可用。GKS 将结论一并传至临界。[热传输取到原基线时的两种半径，式 (1)、(3)](../../critical-3d-ising-free-tangent/work/thermal-radius-dispersion.md#全部半径矩与可放入自由盒的内层)

## 用窄横动量的正尖层检验峰宽

在两维横向取非负 Schwartz 窗 $\phi$，其 Fourier 支撑在单位圆内且 $\phi$ 在原点附近有正下界。例如可取紧频光滑函数逆变换的模平方，再缩放频宽。将宽度为 $BR$ 的同一横窗放在时间 $0$、$jR$ 两层，记这两个原磁源的相关为 $C_B(j)$。以首个时间间距 $R$ 的原正转移权倾斜，在 $t=e^{-RE}\in[0,1]$ 上得到概率 $\mu_{R,B}$，其第 $i$ 矩为 $C_B(i+1)/C_B(1)$。对每个先固定的 $B$，尖层迹及正质量切核使任何极限的支撑落在

$$
 [a_B,a],\qquad a=e^{-m},\quad a_B=\exp(-\sqrt{m^2+B^{-2}}).
$$

确实，$\phi$ 的宏观 Fourier 支撑为 $|k|\le1/B$，单质量 Yukawa 转移能量为 $\sqrt{m^2+|k|^2}$。对 Schwartz 窗可先截断其位置尾再用尖层比较，滑动红外的多项式行和界支付截断误差。令 $P_n$ 为第一类 Chebyshev 多项式，定义只使用原格 $2n+1$ 个两点相关的量

$$
 K_{R,n,B}=\int P_n\!\left(\frac{2t-a-a_B}{a-a_B}\right)^2\,d\mu_{R,B}(t).
 \tag{3}
$$

在原峰子列可慢选整数 $B=n\to\infty$ 使 $K_{R,n,n}\le2$，并同时使 $u_{nR}/U\to M_\infty$。对固定 $n$，支撑区间上 $|P_n|\le1$。第二个量则先趋 $M(n)$。以下速率均以实际通过 (3) 的阶数 $n$ 为单位。

取 $t_0=(1+a)/2$，$\Lambda_n=\operatorname{arcosh}[(2t_0-a-a_n)/(a-a_n)]=2\log n+O_m(1)$，$Z=\exp(2n\Lambda_n)$。在 $t\ge t_0$，(3) 的被积多项式平方至少为 $Z/4$。于是

$$
 \frac{C_n(j)}{C_n(1)}\le t_0^{\,j-1}+8/Z,\qquad
 q_c(nR)\le C h_R e^{-c_m n},\qquad q_c(s)\le C h_R/Z,
 \quad s=\lceil D R\rceil,\quad D\asymp_m n\log n .
 \tag{4}
$$

这里 $D$ 可取 $\lceil2n\Lambda_n/|\log t_0|\rceil+n+3$。第一式用正谱积分。$C_n(1)\le C(nR)^4q_c(R)\le C(nR)^4h_R$。对两层各留横向半宽 $nR/20$ 的中央小方块，若有必要再固定缩小以处于 $\phi$ 的正区，MMS 给 $C_n(j)\ge c(nR)^4 q_c((j+n/2)R)$。先取 $j=\lfloor n/2\rfloor$，再取不小于 $2n\Lambda_n/|\log t_0|+1$ 的第一个整数，即得 (4)。由 $D^3e^{-c_mn}\to0$ 及 (4) 的中项，$u_{C s}/U\to M_\infty$ 对每个固定 $C\ge1$ 成立。用 (1) 在 $s$ 的下界遂有

$$
                     H^2\gtrsim Z/D,\qquad
                     (2-o(1))\,n\log n\le\log H .
 \tag{5}
$$

甚至只有 (3) 而尚未取得 $u_{nR}=O(U)$ 时，$V(D)\le CD^2$ 仍给 $H^2\gtrsim Z/D^2$，(5) 的首项系数相同。因此对每个固定 $\epsilon>0$，到 $n\ge(1/2+\epsilon)\log H/\log\log H$ 的等宽时空探针若仍能以 (3) 的精度逼近单极点，即违背真实两点下界。使用的是可由原尖层两点逐项计算的平方多项式，普通定阶弱收敛没有给出 $n$ 的预定增长速度。

## 三个整层差所见的低能重量

有一个在**整条峰子列**上可用的测量。令

$$
 F_j=\sum_{z\in\mathbb Z^2}\big[G_c(j-1,z)-G_c(j+1,z)\big],\qquad
 v_R=\frac{F_{3R}}{F_R}-\left(\frac{F_{2R}}{F_R}\right)^2 .
$$

整层差有正表示 $F_j=\int e^{-j E}\,d\nu(E)$。令 $\mu_R$ 为以 $e^{-RE}/F_R$ 倾斜后 $t=e^{-RE}$ 的概率律。峰上 $F_{\lfloor t'R\rfloor}/(U/R^2)\to c_\gamma e^{-mt'}$ 对每个固定 $t'>0$ 成立。从而 $\mu_R\to\delta_a$，$v_R=\operatorname{Var}_{\mu_R}t\to0$。为验证这一步的零横动量量词，在 $b_1R\le j\le b_2R$ 先对 $F_j$ 求和。逐两层望远镜成为两个端层处实际磁势差的和。横向 $|z|_\infty=l\ge M R$ 的逐项绝对值至多 $C j\,l^{-2}q_c(\lfloor l/2\rfloor)$，由沿长切向的原硬谱锥对两个正弦差求得，等价于两个不同法向距的镜差界。滑动红外把每层外尾压到 $C_{b_1,b_2}(U/R^2)/M$。再取内紧集上给定的穿孔点值，所得区间平均正是三维 Yukawa 核的整平面差积分。最后用 $F_j$ 单调而极限连续，将区间收至一点。[整层差的原正谱，式 (13)](../../critical-3d-ising-lorentzian/work/rotation-spectral-reserve.md#由有限层差逼近真正的剩余振幅) · [原格法向差的两正弦界，式 (3a)](../../critical-3d-ising-free-tangent/work/dipole-slab-repulsion.md)

在任意固定 $a<t_0<1$ 置 $\omega_R=\mu_R([t_0,1])$。以下链给出了一个固定无量纲能量区间中的**真谱**下盖

$$
 q_c(N)\le \frac{C}{N}F_{\lfloor N/2\rfloor},\qquad
 \frac{q_c(DR)}{h_R}\le \frac{C_m}{D}
              [e^{-c_mD}+\omega_R]\quad(D\ge4),\qquad
         c_{m,t_0}H^{-2}\le\omega_R\le C_{m,t_0}v_R .
 \tag{5a}
$$

第一式先取 $j=\lfloor N/2\rfloor$，并在 $2N$ 或 $2N+1$ 取与 $j$ 同奇偶的 $k$。对 $|z|_1\le N/4$，MMS 给 $G_c(j,z)-G_c(k,z)\ge q_c(N)-q_c(2N)$。其余横站的差亦非负。整层望远镜上盖于 $C N F_j$，所以 $q_c(N)-q_c(2N)\le C F_j/N$，沿 $2^iN$ 求和即得。第二式用 $F_{(l+1)R}/F_R=\int t^l\,d\mu_R\le t_0^l+\omega_R$。若 $\omega_R=0$，该式给出真正的指数尾，与临界 DCP 矛盾。取 $D=C_m\log(e/\omega_R)$，常数足够大。由第二式逐壳求和 $V(24D)\le C[1+\omega_R D^2]\le C'$。这时 (1) 的点态下盖与第二式比较即得 $\omega_R\gtrsim H^{-2}$。由于 $F_{2R}/F_R\to a<t_0$，$\operatorname{Var}_{\mu_R}t\ge(t_0-F_{2R}/F_R)^2\omega_R$ 完成证明。相对于三个原整层差算出的方差，此界没有对数损失。

反向比较还给出不要求任何峰或历史的原格点态滑动界。令 $F_{j,\beta}$ 是同温的整层差，则

$$
 F_{j,\beta}\le C j q_\beta(\lfloor j/2\rfloor-1)\quad(j\ge4),
 \qquad
 q_\beta(N)\le C\frac rN q_\beta(r)
       \quad(2\le r\le N,\ 0<\beta\le c).
 \tag{5b}
$$

对横距 $|z|_\infty<j$，沿法向用正转移比较一次时间差，每项绝对值至多 $C q_\beta(\lfloor j/2\rfloor)/j$。对 $l=|z|_\infty\ge j$，沿达到 $l$ 的横轴取转移时间。在双正弦因子中 $|\sin(jk)\sin k|\le Cj\sinh^2(E/2)$，用原谱锥 $\sinh(E/2)\ge|\sin(k/2)|$。保留以下正差，而后沿横轴去掉复相位：

$$
 l^2 e^{-lE}\sinh^2(E/2)
      \le C\left(e^{-\lfloor l/2\rfloor E}-e^{-lE}\right)\quad(l\ge4).
$$

此式在 $lE$ 小时用一阶正差，在 $lE$ 大时由指数上盖。于是外圈总和至多 $Cj\sum_{l\ge j}[q_\beta(\lfloor l/2\rfloor)-q_\beta(l)]/l$。将差展开成单步非负差再交换次序。每个差 $q_\beta(k)-q_\beta(k+1)$ 只用到 $k<l\le2k+1$ 的有界调和和，故所得至多 $Cj q_\beta(\lfloor j/2\rfloor-1)$。这证明第一式。与 (5a) 的下向整层比较及 $F_{j,\beta}$ 非增合用，对 $N\ge16r+O(1)$ 选择中间整层 $8r$，便得第二式。其余固定倍率由 $q_\beta$ 单调直接支付。在 $\beta<c$ 整层和由亚临界指数可和，零横动量的正转移及各向同性硬谱锥对每个此种 $\beta$ 给同一比较常数。在 $c$ 使用上文的整层正谱。[原格谱锥，式 (6) 及其坐标旋转](../../critical-3d-ising-lorentzian/work/lattice-magnetic-cone.md#完整的轴向格点色散下界)

因此，即使只在一枚移动的 $tR$ 上实际量到 $q_c(tR)\le C h_R e^{-mt}/t$，$t\to\infty$，其后就有 $q_c(l)\le C' h_R(R/l)e^{-mt}$ 对所有 $l\ge tR$ 成立。直至半径 $A R$ 的新磁质量至多 $C U A^2 e^{-mt}$。若在 $tR$ 外的同温磁量至少为 $\eta U$，取 $A=c_\eta e^{mt/2}$，则固定份额仍在 $AR$ 之外，且 $\xi_\beta/R\gtrsim_\eta e^{mt/2}$。最后一项用同温正转移从 $2tR$ 以后额外支付 $e^{-l/(2\xi_\beta)}$，$tR$ 至 $2tR$ 仅付 $O(Ut^2e^{-mt})$。仅使用 (3) 的有限宽横窗时，(4) 给出的单壳读数相应保住长度 $R\sqrt{Z/D}$。

下文可取 $Z=1/v_R$，直接使用 (5a)，无需选取阶数。也可用 (3) 的 $Z=e^{2n\Lambda_n}$，在同一慢对角上同时要求将其概率律改为 $\mu_R$ 后的平方多项式期望至多二。对每个固定 $n$ 这是 $\mu_R\to\delta_a$ 的后果，且给 $\omega_R\le8/Z$。两种选择在整条所用子列都有

$$
 Z\longrightarrow\infty,\qquad Z\le C H^2,\qquad
 q_c(tR)/h_R\le C_m\,t^{-1}(e^{-c_m t}+Z^{-1}),\quad t\ge4 .
 \tag{5c}
$$

统一写 $D=C_m\log(e Z)$，$s=\lceil DR\rceil$，其中 $C_m$ 可固定增大。对每个预定 $A$ 先用 $u_{AR}/U\to M(A)$，(5c) 在 $A$ 至 $D$ 的壳积分至多 $C[(1+A)e^{-c_mA}+D^2/Z]$。故这两种取法均有 $b_\infty=u_s/U\to M_\infty$。在高阶取法中，这仅将 (4) 的 $D$ 改动固定倍数。

## 一整段高振幅白窗共用的热测度

取 (5c) 的任一种 $Z$，置 $S_-=\lceil R Z^{1/8}\rceil$、$S_+=\lfloor R Z^{1/4}\rfloor$。对任何固定 $C_0>0$ 及所有 $0\le\beta\le c$，

$$
 0\le u_{\beta,C_0S_+}-u_{\beta,s}\le C_{C_0} U Z^{-1/2}.
$$

确实，按 (5c) 对各壳求和，所得至多 $C U[(1+D)e^{-c_mD}+C_0^2Z^{-1/2}]$。整个 $S_-\le S\le S_+$ 都有 $u_S/S^{3/2}\gtrsim Z^{1/8}\to\infty$。在任意固定前后倍率同样有 $u_{KS}/u_S\to1$，所以它们都是高振幅的真实白窗。

固定任意非负非零光滑紧支撑体源 $f$，定义 $W_{\beta,S}=\operatorname{Var}_\beta M(f_S)/\sum_x f(x/S)^2$。有一个**遍历整个齐次温度区间的总变差界**

$$
 \frac1U\int_0^c\sup_{S_-\le S\le S_+}
       |\partial_\beta W_{\beta,S}-\partial_\beta u_{\beta,s}|\,d\beta
       \le C_f(1+D^2)Z^{-1/4}=:\epsilon_R .
 \tag{6}
$$

写 $W_{\beta,S}=\sum_z a_S(z)G_\beta(z)$。归一自相关满足 $a_S(0)=1$、$0\le a_S\le1$ 以及 $1-a_S(z)\le C_f|z|^2/S^2$，最后一式由平移 $f_S$ 的格上平方差得到。$\partial_\beta G_\beta(z)\ge0$。在 $Q_s$ 内每个系数的误差至多 $C_f D^2 Z^{-1/4}$，在外面只支付截至 $C_f S_+$ 的原临界壳质量。把系数误差的上确界放入正热测度，逐项积分到 $c$ 即得 (6)。两种磁量在 $\beta=0$ 同为一。特别若某窗恰保留临界方差的 $\theta\in(0,1)$ 份额，则在其**实际温度** $\beta_\theta(S)$ 有 $u_{\beta_\theta,s}/U=\theta b_\infty+O_f(\epsilon_R)$，对所有这些 $S$ 一致。[铁磁两点的正热导数与有向电流](../../critical-3d-ising-free-tangent/work/massive-kinetic-clock.md)

定义 $\beta(k)$ 使 $\chi(\beta(k))=kU$，$k\ge1/U$，并置 $b(k)=u_{\beta(k),s}/U$。对任何温度 $\beta<c$，若实测的逃逸磁量 $E=\chi(\beta)/U-u_{\beta,s}/U$ 有正下界，则该温度在半径 $c_E R Z^{1/2}$ 之外仍有至少 $EU/2$ 的磁质量，且轴向指数长度满足

$$
 E\le C_m(1+D)e^{-c'_mD}
             +\frac{C_m}{Z}\left(\frac{1+\xi_\beta}{R}\right)^2,
 \qquad \frac{\xi_\beta}{R}\gtrsim_E Z^{1/2}.
 \tag{7}
$$

当 $E$ 下有固定正数，可用该下界选 $c_E>0$。从 $s$ 至所选半径，以 (5c) 求和至多支付 $U[o(1)+C_m c_E^2]$。指数长度界用原正转移 $q_\beta(j)\le q_c(\lfloor j/2\rfloor)\exp[-\lfloor j/2\rfloor/\xi_\beta]$，对 $j>s$ 用 (5c) 乘以壳面积 $C(j+1)^2$ 求和。三整层差给出的实际长度比至少为 $c_E v_R^{-1/2}$，高阶取法给 $n^{(2+o(1))n}$。[实际亚临界轴谱及长度定义](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md#不需要指数的长度比较)

## 从任一实测易感率积分到临界

在 $\beta(k)$ 独立取两条外磁位移 $X,Y$，各按 $G_\beta/\chi(\beta)$ 抽样，另取独立均匀有向最近邻步 $e$，写 $Z'=X+e+Y$。以两枚相邻内根和这两个外端抽两份同温原有源电流，$\mathcal S$ 为两根在并图中分离的事件。令 $A_l=\{|Z'|_\infty\le l\}$，$\Pr_k$ 表示上述原律。取 $S_-/2\le l\le S_-$。对任何 $k_0$ 使 $b(k_0)\ge b_0>0$，有

$$
 \int_{k_0}^\infty
 \frac{\Pr_k(A_l\mid\mathcal S)-\Pr_k(A_l)}{b(k)^2}\,dk
 =\frac1{b(k_0)}-\frac1{b_\infty}-\frac1{k_0}
     +O_{b_0}(Z^{-1/4}).
 \tag{8}
$$

近邻键热微分及换源给 $\partial_\beta\chi=6\chi^2\Pr_\beta(\mathcal S)$，给 $Q_l$ 中的端差求和后，同一换时精确给 $\partial_k(u_{\beta(k),l}/U)=\Pr_k(A_l\mid\mathcal S)$。它与 $b'(k)$ 的差非负，到无穷的积分至多 $(u_{S_+}-u_s)/U=O(Z^{-1/4})$，并对全体 $l$ 的上确界成立。[实际易感率换时与端点律](../../critical-3d-ising-free-tangent/work/massive-kinetic-clock.md)

在普通律中，两腿都在 $Q_s$ 的贡献恰为 $b(k)^2/k^2$，这时 $2s+1<l$。两腿均在 $Q_{S_+}$ 而至少一条离开 $Q_s$ 的贡献至多 $C Z^{-1/4}/k^2$。若一条超出 $r=S_+$ 而 $A_l$ 仍发生，两腿长度都大于 $r/2$。在每个可能的 $Z'$ 上用 Cauchy–Schwarz，未归一卷积至多 $\sum_{|z|_\infty>r/2}G_\beta(z)^2$。从 $r/2$ 到 $r\sqrt k$ 用 $G_c(z)\le C U/(r^2|z|_\infty)$，这来自 $u_r\le C U$ 和滑动红外界。更远处将一根上盖乘以真实 $\chi(\beta)=kU$，合计 $C U^2\sqrt k/r^3$ 对 $k\ge1$ 成立。对 $b_0\le k\le1$ 直接用 $C U^2/r^3$。除以 $(kU)^2$，对 $O(l^3)$ 个可能端差和平移方向求和，此项在 $k\ge1$ 至多 $C(l/r)^3 k^{-3/2}$，可积至临界。以上所有误差的 $l$ 上确界仍满足同一积分界。因此 (8) 的主项是 $\int_{k_0}^\infty [b'(k)/b(k)^2-1/k^2]\,dk$。此证明使用实际远端，包含两条很长的磁腿在位移和中相消的记录。

在 (6) 的任一 $\theta$ 份额温度，令 $k_\theta=\chi(\beta_\theta)/U$。取 $\theta$ 离零、一有固定距离，(8) 右侧便是 $(1-\theta)/(\theta b_\infty)-1/k_\theta+O_\theta(\epsilon_R)$。特别若半方差时的这份有号热响应趋零，必有 $k_{1/2}\to M_\infty$，其中只有 $(M_\infty/2+o(1))U$ 留在 $Q_s$，另一半按 (7) 逃到真正的远处。若 $k_{1/2}\le2b_\infty/3$，该响应至多 $-1/(2b_\infty)+O(\epsilon_R)$。这两种实温读数可以在同一峰的每一枚外白窗上取得。

## 在有限的实际温度段内区分两种供应

即使先固定任意 $k_0>0$，也有可在原模型中区分的两项结论。令 $e_0=k_0^2/(2b_\infty+k_0)$。若 $k_0-b(k_0)\ge e_0/2$，(7) 在真实的 $\chi(\beta)=k_0 U$ 温度迫出 $\xi_\beta/R\gtrsim_{k_0} Z^{1/2}$，以及这个量级的半径外至少 $c_{k_0}U$ 的磁质量。还可在更热一侧读到它的来源。由正热微分，

$$
 \int_{1/U}^{k_0}\Pr_k(A_l^c\mid\mathcal S)\,dk
     = k_0-u_{\beta(k_0),l}/U\ge e_0/2-o(1).
$$

足够热的 $k<e_0/4$ 至多付 $e_0/4$。于是同一有限的 $d\chi/U$ 段内，较长两条外磁腿的联合端距超出整个中间窗，有固定正热权。

若 $k_0-b(k_0)<e_0/2$，则 $b(k_0)>2b_\infty k_0/(2b_\infty+k_0)$，(8) 的右侧至多 $-1/(2b_\infty)+o(1)$。尾段 $k>K$ 的负贡献绝对值至多为 $1/K+o(1)$，因为普通律的主项为 $b(k)^2/k^2$ 而其误差可积。取 $K>\max(2k_0,8M_\infty)$ 固定。于是存在 $\eta>0$ 和 $E_R\subset[k_0,K]$，$|E_R|\ge\eta$，使以下各式在同一批实际温度、对全部 $S_-/2\le l\le S_-$ 成立：

$$
\begin{split}
 \Pr_k(A_l\mid\mathcal S)-\Pr_k(A_l)&\le-\eta,\\
 \operatorname{Cov}_k(\mathbf1_{A_l},\mathbf1_{\mathcal S})
 &\le-\frac{c_\eta}{B_{C(1+R d_R^\nu)}} .
\end{split}\tag{9}
$$

第一行可将条件事件取在半径上端、普通事件取在半径下端。两端间的额外积分仍由 (8) 证明中的同一壳误差支付。$b(k)$ 下有正常数且概率皆有界，故固定负积分确能给正长度集合。第二行的 $B_t=\sum_{Q_t}G_c^2$，$d_R$ 是同一个固定非负宽窗在精确临界的归一负四阶。$\nu=1/3$ 对所有峰可用。具有 $\gamma>3/2$ 的严格峰可取 $\nu=1/(3-\gamma)$。具体地，由 $b(k)\ge b(k_0)\ge c_{k_0}$，并先取大固定 $M$ 使 $u_s-u_{MR}=o_M(1)U$，有 $u_{\beta(k),MR}\ge c' U$。固定的覆盖磁窗在此温度保留固定比例的临界方差，同温归一四点由临界未归一四点的增键定理上盖。于是实际同温热桥下界给 $\partial_\beta V_{\beta,f}\gtrsim R^3 U^2/B_{C(1+Rd_R^\nu)}$。此处把足够宽但固定的窗当作 $f$，固定倍率、固定窗的 $d_R$ 可用正四槽平移覆盖比较。因为 $\partial_\beta V_{\beta,f}\le \|f_R\|_2^2\partial_\beta\chi$ 且 $\chi\le K U$，实际分离率 $\Pr_k(\mathcal S)=\chi'/(6\chi^2)$ 就有相应下盖。将其乘回第一行即得 (9)。这份有号差最初由原端点磁质量及其热时钟得出。[同温热桥下盖 (5)、(5b)](vacuum-return-scale.md#由平方泡的真实增量选取比较盒)

温段比例使用实际的 $dk=d\chi/U$。在仓内相邻根分离率趋零的结论下，这批温度的物理逆温总宽还满足 $U|\beta(E_R)|\to\infty$，因为 $U\, d\beta/dk=[6k^2\Pr_k(\mathcal S)]^{-1}$ 且 $k_0\le k\le K$。没有用固定物理温度的 Ornstein–Zernike 余项去比较临界极限。[相邻两根的真实易感率导数极限 (2)](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)

这些条件给原证明图一个同列检验。若在全部候选正质量峰上能把三个整层差的实际谱方差做成 $o(H^{-2})$，(5a) 直接排除第二支。另一项检验是，在某个固定 $k_0$ 的真实温度给 (7) 所迫的长腿上界，同时在 (9) 的有限温段给出强于该下界的近根偏置控制。两项若在所有候选峰上同时取得，尖层迹与面非线性就必须同列。仅让 $k_{1/2}\to M_\infty$ 仍容许实际磁量分到极远处。现有估计尚未排除这批原峰，也未证明固定精度的面非线性读数已经传回原磁四点。
