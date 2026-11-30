# 谷值平面白噪声的转移能区与正向交换子

在精确临界无限自由态，设 $P_R=R^{-1/2}\sum_{k\le R}(1+k)G(ke_1)\le A$ 沿一条无界子列成立。沿[谷值轮廓和尖锐平面定理](marginal-shell-scale.md)的进一步子列取极限，体场为无质量 GFF，原切片 $X_{g,R}=b_RR\sum_x g(x/R)Z_x$ 还带强度 $\gamma>0$ 的二维白噪声。$g$ 为固定实光滑紧支撑空间形状，$H$ 为原时间转移的生成元，$E=RH$ 为宏观能量。本篇定位这份额外方差。它离开每个固定宏观能带，也低于 $E\asymp\sqrt R$；原格精确交换子和规则的非零强度则由高于 $\sqrt R$ 的另一部分谱支付。

## 两个尺度之间的能量

记 $\rho_{g,R}$ 为 $X_{g,R}\Omega$ 关于 $RH$ 的正谱。设 $\rho^0_g$ 为谷值体 GFF 的通常迹谱，以其体场规范 $c_\varphi>0$ 写作

$$
   \rho^0_g(dE)=c_\varphi\int_{\mathbb R^2}
      \frac{|\widehat g(p)|^2}{2|p|}\,\delta_{|p|}(dE)\,
      \frac{d^2p}{(2\pi)^2}.
$$

在单点紧化 $[0,\infty]$ 上有

$$
   \rho_{g,R}\ \Longrightarrow\ \rho^0_g+
                   \gamma\|g\|_{L^2(\mathbb R^2)}^2\,\delta_\infty . \tag{1}
$$

确实，正欧氏时间的 Laplace 矩只见体 GFF 两个不同平面间的二点，同一平面的总质量多出所列白噪声。对固定 $t>0$ 可用 $\lfloor tR\rfloor,\lceil tR\rceil$ 两个热核矩夹住。正谱、常数及正时间指数函数决定紧化区间上的测度。极化还给不同形状的交叉结论。若同时记录横向宏观动量 $p$，则无穷能处的谱为 $\gamma|\widehat g(p)|^2 d^2p/(2\pi)^2$。对任意固定空间平移作上述极化即可识别其 Fourier 变换；横向紧性可对 $(U_{e_i}-1)^n X_{g,R}$ 使用平面方差界，离散差分落在 $g$ 上后给 $R^{-n}$ 的范数预算。这些逃逸模式在固定宏观横向动量上有权。

若 $r\le R$ 是较早的同界谷值、$r/R\to0$，置 $Q=\sqrt{R/r}$。对于每个固定 $M\ge2$，充分大的这样的尺度对满足

$$
       \rho_{g,R}([MQ,\infty))
       \le C_{A,g}\left(\sqrt{r/R}+\frac{1+\log M}{M}\right). \tag{2}
$$

由[滑动红外及 MMS](transverse-momentum.md)，$q(n)=G(ne_1)\le C_A/(\sqrt r\,n)$ 对所有 $n\ge r$ 成立。当前 $J_R\le A\sqrt R$ 及 $J_{cR}\le C_c J_R$ 另给 $q(n)\le C_{A,c}\sqrt R/n^2$ 对 $1\le n\le cR$ 成立。令 $C_R(k)=\langle X_{g,R}\Omega,e^{-kH}X_{g,R}\Omega\rangle$。近区 $|x-y|_\infty\le k$ 对两个二点各按平面壳求和，远区从法向零到 $k$ 使用加性梯度 $|\nabla G(z)|\le Cq(\lfloor|z|_\infty/4\rfloor)/|z|_\infty$。由 $b_R^2R^4\asymp_A R^{-1/2}$ 得

$$
  0\le C_R(0)-C_R(k)
  \le \frac{C_{A,g}}{\sqrt R}
          \left[J_{Ck}+ k\sum_{c k\le n\le C_gR}q(n)\right]. \tag{3}
$$

取 $k=\lceil\sqrt{rR}/M\rceil$；固定 $M$ 时最终 $ck\ge r$。第一项至多 $C_A(\sqrt r+k/\sqrt r)$。第二项中的和从 $ck$ 至 $\sqrt{rR}$ 用前一谷值，再向外用当前谷值，得 $C_{A,g}(1+\log M)/\sqrt r$。在 $E\ge MQ$ 有 $1-e^{-kE/R}\ge1-e^{-1}$，故得 (2)。此处实际用到原最近邻二点的[法向梯度](sharp-time-trace.md)；同一平面方差在谷值虽有界，其宏观时间连续性已由额外接触项破坏。

总能选 $r=r(R)\to\infty$ 且 $r/R\to0$，例如取 $\sqrt R$ 以下最后一个已出现的谷值。从 (2) 先固定 $M$ 再送大，得 $\rho_{g,R}([\epsilon\sqrt R,\infty))\to0$ 对每个 $\epsilon>0$ 成立。与 (1) 合用，$\gamma\|g\|_2^2$ 的逃逸部分全在 $1\ll E\ll\sqrt R$ 的双限，可进一步用较早谷值的 $MQ$ 作右端。上下端不预设逃逸速度。

全尺度轴向弱指数 $p_*=\liminf_{n\to\infty}[-\log q(n)]/\log n$ 还能在同一谷值列上改进右端。若 $p_*>1$，取 $1<p<p_*$；则 $q(n)\le C_p(1+n)^{-p}$。直接在 (3) 求和得 $C_R(0)-C_R(k)\le C_{p,g}R^{-1/2}(1+k)^{2-p}$。对 $\Lambda\ge1$ 取 $k=\lceil R/\Lambda\rceil$，故

$$
 \rho_{g,R}([\Lambda,\infty))
   \le C_{p,g} R^{-1/2}(1+R/\Lambda)^{2-p},\qquad
 \rho_{g,R}([R^\theta,\infty))\to0\quad
       \left(\theta>\frac{3-2p_*}{4-2p_*}\right).             \tag{3a}
$$

特别在 $p_*=3/2$ 分支，额外白噪声的宏观能量低于**每一个正幂** $R^\theta$。这里同时让能量逃离固定窗，允许其以次幂速度发散。

## 真转移的和规则

令 $T=e^{-H}$，$\tanh\kappa=e^{-2\beta_c}$，$s_c=\cosh(2\kappa)-G(e_3)>0$。原格对任意实切片系数都有精确恒等式

$$
  \int\sinh(E/R)\,d\rho_{g,R}(E)
            =s_c\,(b_RR)^2\sum_x g(x/R)^2 .                    \tag{4}
$$

在有限圆柱，$[TZ_xT^{-1},Z_y]=0$ 于 $x\ne y$，取真空期望即给异点 $T^{-1}-T$ 的二点矩为零，使用实对称转移和横向反演。对 $x=y$，$\{TZ_xT^{-1},Z_x\}=2\cosh(2\kappa)$，故 $\langle Z_x(T^{-1}-T)Z_x\rangle/2=s_c$。先用圆柱自己的 $G_L(e_3)$，再在固定 $R$ 耗尽，逆转移矩由固定步局部共轭的范数界传递。对 $T^2$，相应异点交换子在图距大于一时为零，余下有限个位移的真空矩均有统一常数界。因此 $\int\sinh(2E/R)d\rho_{g,R}\le C(b_RR)^2\sum_xg(x/R)^2$。[单步反交换子及逆转移定义域](one-step-bond.md) · [固定步的支撑](first-spatial-contact.md)

将 (4) 的测度乘 $\sqrt R$。其总质量趋于 $s_c\|g\|_2^2\lim b_R^2R^{9/2}>0$（$g\ne0$），其中归一化标量由所选谷值轮廓固定。对任意固定 $B$，它在 $E\le B\sqrt R$ 的质量趋零。确实，在 $E\le\epsilon\sqrt R$ 上权重 $\sqrt R\sinh(E/R)\le C\epsilon$，其余至 $B\sqrt R$ 的未加权质量由 (2) 趋零。另一端 $E>LR$ 的加权质量至多 $C/\cosh L$，用 $\sinh(2H)=2\cosh H\sinh H$ 和二步界。因此总和集中在 $\sqrt R\ll E\lesssim R$，而白噪声集中在其下方。两者共享的原格归一化并未把它们强迫到同一能区。

## 裸因果响应的尺度积分

写 $W_R(s)=\langle X_{g,R}(s)X_{g,R}\rangle=\int e^{-isE}d\rho_{g,R}$。对每个固定 $h\in L^1(\mathbb R)$，由 (1) 及 Riemann–Lebesgue，有 $\int h(s)W_R(s)ds\to\int h(s)W^0_g(s)ds$。所以固定正宏观时间窗的任何预定光滑二点迟滞脉冲都只读到通常 GFF。另一方面，在任意这样的窗内取非负单位质量 $h$，则真实幺正时间位移满足

$$
  \int h(s)\|(X_{g,R}(s)-X_{g,R})\Omega\|^2 ds
     \longrightarrow \int h(s)\|(X^0_g(s)-X^0_g)\Omega_0\|^2 ds
                       +2\gamma\|g\|_2^2 .                       \tag{5}
$$

展开范数平方即得。这个与窗的位置无关的额外项来自同一时刻的两次测量。

全部逃逸方差还可由原线性自旋的**裸迟滞交换子**正向收回。取 $a>0$，令

$$
 K_R(a)=a\int_0^{1/a}(1-as)[-\operatorname{Im} W_R(s)]\,ds
     =\int\Phi(E/a)d\rho_{g,R},\qquad
 \Phi(t)=\frac{1-\sin(t)/t}{t}\quad(\Phi(0)=0).
$$

$-\operatorname{Im}W_R(s)$ 为原交换子除以 $-2i$。尽管它本身可变号，每个能量在 $K_R$ 中的权都非负，且 $\Phi(t)\le C\min(t,t^{-1})$。由 $\sin(t)/t=\int_0^1\cos(ut)du$ 得 $\int_0^\infty\Phi(t)dt/t=\pi/4$。存在可慢选的 $A_R,M_R\to\infty$，$A_R<M_R Q$、$M_R Q=o(\sqrt R)$，使

$$
      \int_{A_R}^{M_RQ}K_R(a)\frac{da}{a}
             \longrightarrow \frac{\pi}{4}\gamma\|g\|_2^2 .    \tag{6}
$$

对固定 $A_0$，积分 $a\ge A_0$ 的核是 $\int_0^{E/A_0}\Phi(t)dt/t$，在紧化区间连续并在无穷取 $\pi/4$。先用 (1)，再令 $A_0\to\infty$ 消去 $\rho_g^0$。舍去 $a>M Q$ 的误差在 $E\le\sqrt M Q$ 时至多 $C/\sqrt M$，其余由 (2) 控制，再令 $M\to\infty$。取对角列还可要求 $M_R\le\min(Q,r^{1/4})$。纯 GFF 在 (6) 的贡献趋零。因此若 $g\ne0$，每个充分大谷值都有某个 $a_R\in[A_R,M_RQ]$ 满足 $K_R(a_R)-K^0_g(a_R)\ge c_g/\log(R/r)$。实验只用真时间 $0<s<1/a_R$ 的分段线性脉冲；(6) 显示必须允许观测窗随尺度缩小。

若 $p_*=3/2$，由 (3a) 可将 (6) 的上端取为 $R^{o(1)}$：逐个选足够迟的尺度，使高于 $R^{1/(2n)}$ 的谱质量小于 $1/n$，并用 $R^{1/n}$ 作第 $n$ 段积分上端。可让上下端同时充分慢地发散。这时积分区间的对数长度是 $o(\log R)$，故可选 $1\ll a_R=R^{o(1)}$ 满足 $[K_R(a_R)-K^0_g(a_R)]\log R\to\infty$。对应的物理观测时长 $R/a_R$ 仍为 $R^{1-o(1)}$ 个格点时间单位。

## 固定时间窗的相干与消相干

对原 Ising，固定正时间区间 $J$ 上裸交换子的振荡可以等价地检验一枚移动能带。由 (1) 慢选 $D_R\to\infty$，使 $E\le D_R$ 部分的 Fourier 变换在 $J$ 一致收敛到 $W^0_g$；逐个在 $\rho_g^0$ 的连续点截断再作对角选择即可。写 $\mu_R={\bf1}_{E>D_R}\rho_{g,R}$。则

$$
 \limsup_R\|\operatorname{Im}(W_R-W_g^0)\|_{L^2(J)}>0
 \quad\Longleftrightarrow\quad
 \begin{gathered}
  \text{存在子列和 } e_R\to\infty,\quad
       \mu_R(e_R+d\xi)\longrightarrow\nu(d\xi)\ \text{（模糊收敛）},\\
  \widehat\nu\text{ 在 }J^\circ\text{ 上不恒为零。}
 \end{gathered}                                                   \tag{7}
$$

确实，对 $h\in C_c^\infty(J^\circ)$ 有 $\int h(s)\widehat\mu_R(s)^2ds=o(1)$，因为展开后的频率和至少 $2D_R$、总质量有界。故对非负 $h$，裸交换子额外振荡的加权均方渐近为完整复余项均方的一半；以 $L^1$ 逼近也可取区间指标。若该均方具有正上极限，在一枚固定非负 $h$ 上仍能保留。恒等式 $\int h|\widehat\mu_R|^2=\int\mu_R(de)\int\widehat h(E-e)\mu_R(dE)$ 使某个 $e=e_R$ 的内积分实部保有正常数；因 $\widehat h$ 快速衰减，移频测度的进一步模糊极限有 $\operatorname{Re}\int\widehat h\,d\nu>0$。反过来，只要某个极限在 $J^\circ$ 有非零 Fourier 配对，对应的原始配对等于 $\int h(s)e^{ise_R}\widehat\mu_R(s)ds$ 的极限，以 Cauchy–Schwarz 即得固定窗均方的正下界。尤其若 $\sup_x\mu_R([x,x+1])\to0$，则原裸交换子在 $J$ 的额外部分均方消失。只需将 $\widehat h(E-e)$ 按单位能宽求和即可。若 (7) 左边成立，(2) 还允许选 $e_R\le C_J\sqrt{R/r}$ 于该子列（取足够大的常数使外部质量小于所保留的均方）；$p_*=3/2$ 时由 (3a) 可让 $e_R=R^{o(1)}$。这样能带内的单位宽结构才决定固定正实时间窗的相干。

以下是两套**广义高斯格场**，用来区别 (1) 的弱时间极限与单时刻振荡。各套都在一张固定三维立方格上定义，相邻谷值来自同一模型。取 $R_j=\lceil e^{(j+2)^2}\rceil$，$a_j=R_j^{-1/2}$、$w_j=a_{j-1}-a_j$、$\ell_j=\sqrt{R_{j-1}R_j}$、$m_j=1/\ell_j$。令协方差为下列正和，$\Delta$ 为最近邻格 Laplacian，

$$
    \sum_{j\ge1} w_j \int ((c m_j)^2-\Delta)^{-1}\,F(dc).
$$

第一例 $F=\delta_1$；第二例取紧含 $(1/2,2)$ 的光滑概率密度，满足 $\int c^{-1}F(dc)=1$（可将一左一右两个小源作凸组合）。它们都立方对称、反射正，是独立最近邻有质量高斯格场的线性叠加。各横向晶格动量 $p$ 的单质量谱为 $[2\sinh\omega_c(p)]^{-1}\delta_{\omega_c(p)}$，其中 $\cosh\omega_c(p)=1+[(cm_j)^2+4\sum_{i=1}^2\sin^2(p_i/2)]/2$。故精确的一步 $\sinh H$ 和规则为常数 $\sum w_j/2$，整体乘标量即可指定其数值。$\sinh(n\omega)/\sinh\omega$ 为 $\cosh\omega$ 的 $n-1$ 次多项式，逆横向 Fourier 变换也有原一步规则所示的有限步支撑。

在 $R_j$，较轻的 $i>j$ 权重恰为 $a_j$，且 $m_{j+1}R_j\to0$，放缩后产生同一体 Coulomb 核和通常迹。较重各层的体贡献可直接估计：与任一固定光滑体源配对后的放缩谱积分由常数乘 $a_j^{-1}\sum_{i\le j}w_i(R_jm_i)^{-2}=O(\sqrt{R_{j-1}/R_j})$ 上盖。在平面上 $i<j$ 的额外质量为 $O(R_j^{-1/2}\sum_{i<j}w_i\ell_i)=o(1)$，而 $R_j^{-1/2}w_j\ell_j\to1$，第 $j$ 层正好供给一份二维白噪声。上述估计先按 $b_R^2R^{9/2}=1$ 核算，换成固定体测试的方差规范只乘一个趋于相同正常数的标量。格点 Green 核的 $O(e^{-cm|x|}/(1+|x|))$ 界和 $m|x|\le1$ 时的反向 Coulomb 界给 $J_{R_j}\asymp\sqrt{R_j}$；轻质量的中间尺度也满足 $r q(r)J_r\gtrsim1$。具体在 $\ell_j\le r\le\ell_{j+1}$ 下，$j$ 层已给 $J_r\gtrsim w_j\ell_j\asymp\sqrt{R_j}$，而 $j+1$ 层给 $r q(r)\gtrsim w_{j+1}\asymp1/\sqrt{R_j}$。这些模型保有谷值所依的二点数量级。[Michta–Slade 的格 Green 核渐近与近临界界](https://arxiv.org/abs/2101.04717)

该选择还使两个例子都满足全尺度弱指数 $-\log q(r)/\log r\to3/2$。确实，$\ell_j\le r\le\ell_{j+1}$ 时 $r=R_j^{1+o(1)}$，$i\ge j$ 的总权为 $a_{j-1}=R_j^{-1/2+o(1)}$，而 $i<j$ 的 Green 核共同有 $e^{-c\ell_j/\ell_{j-1}}/r$ 的上盖。与上段 $w_{j+1}/r$ 下界合用即可。

对固定有界宏观横向动量 $k$，$R_j[\omega_c(k/R_j)-\omega_c(0)]=O(|k|^2/(R_jm_j))=o(1)$，对 $c$ 一致。较重或较轻层的实时间误差分别由其小平面范数或显式轻质谱收敛控制；可先截断 $k$ 再用光滑横向测试的快速 Fourier 衰减。在第一例，白噪声的实时间余项在每个有界窗上是 $\gamma\|g\|_2^2 e^{-isR_j\omega_1(0)}+o(1)$，均方振幅保留。在第二例，这一项是相应的 $c$ 积分，权渐近正比 $F(dc)/c$，且 $\partial_c[R_j\omega_c(0)]\asymp R_jm_j\to\infty$。一次分部积分使它在每个固定 $0<u\le s\le v$ 一致趋零。原 Ising 在这两种单时刻行为间的选择仍需额外的原模型谱宽信息。两例均为实值高斯线性场，未满足原 $\pm1$ 自旋的最近邻 Gibbs 条件；(1)–(7) 则是在原 Ising 态内所得。
