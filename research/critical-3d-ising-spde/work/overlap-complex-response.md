# 重叠观测的有符号谱与两处创新的距离

2026-11-30，作者推导。有限窗的真实逐点布朗观测只要得到非零信息，其响应就不能是完整 Bernstein 函数。普通 Bernstein 性也会在真正的零场双副本上失败，反例只需一条铁磁边。另一项估计适用于题面的精确临界模型。在严格二点记录上，若 Binder 缺口 $d\to0$，两个互补域的共同预测增益在观测时钟 $s\le Cd$ 内必须丢失常数阶斜率。其中有常数阶的净损失来自距离超过 $c(J/d)^{1/3}$ 的成对观测坐标，$J=\chi_R^2/R^3$。相同的空间结论也适用于记录原热浴首次更新的硬揭示时钟。[互补域的初始三阶导数及总量上界](complementary-susceptibility.md)

## 任意有限窗的饱和速度

取两份独立零场铁磁自旋，$O_i=\sigma_i^1\sigma_i^2$，$Y_k=a\cdot\sigma^k$，$\mu Y_k^2=1$，$U,V=(Y_1\pm Y_2)/\sqrt2$。置 $f=E(U^2\mid O)-1$，$g=1-E(V^2\mid O)$。二者都递增，$\operatorname{Cov}(f,g)=d/2$。给定窗 $I$ 中独立的观测 $h_i=t_i O_i+\sqrt{t_i}\,N_i$，后验 $\pi$ 相对重叠律增加逐点场 $h_i$。任意这样的后验及进一步固定若干坐标后的律都满足 FKG。下文 $t_i$ 是单点的原始信噪比，三维记录的宏观布朗时钟 $s$ 对应 $t_i=s/J$。写 $\mathcal L(\mathbf t)=\operatorname{Cov}(\pi f,\pi g)$。[原双副本与条件域](overlap-relaxation.md) · [布朗创新公式 (1)](complementary-susceptibility.md)

在有限窗令 $f_I=E(f\mid O_I)$、$g_I=E(g\mid O_I)$。它们仍递增，$\mathcal L_\infty=\operatorname{Cov}(f_I,g_I)$。在正速度 $t_i=w_i t$ 下，取各场的符号作为 $O_i$ 的估计。任一符号错误的概率至多 $|I|\bar\Phi(\sqrt{w_{\min}t})$，$w_{\min}=\min_{i\in I}w_i$。最优条件均方误差由这个明确估计的误差上盖。全协方差及 Cauchy 不等式给

$$
 0\le\mathcal L_\infty-\mathcal L(t\mathbf w)
 \le4\|f_I\|_\infty\|g_I\|_\infty |I|\bar\Phi(\sqrt{w_{\min}t}).
 \tag{1}
$$

对于实正轴上非负的完整 Bernstein 函数，Pick 表示为 $a+bt+\int_0^\infty t/(t+x)\,d\rho(x)$，$b\ge0$，$\rho\ge0$。若有有限极限且非常数，则 $b=0$，$\rho$ 有限且在某个正的紧区间有正质量，故至极限的差至少为 $c/(1+t)$。因此 (1) 排除了原有限窗的这类表示。随 $R$ 改变的有限窗不受一个共同的译码速率下界约束。普通 Bernstein 函数容许指数饱和，需另行检验。[Pick 函数的一元积分表示](https://arxiv.org/abs/1705.10562)

## 一枚真实重叠自旋的符号谱

设 $Q=\pm1$，$E Q=m\in(-1,1)$，$h=\operatorname{atanh}m$。用原始时钟 $t$ 观察 $tQ+\sqrt t N$。条件均方误差 $R_m(t)=E\operatorname{Var}(Q\mid tQ+\sqrt tN)$ 精确为

$$
 R_m(t)=\sqrt{1-m^2}\, e^{-t/2}E\operatorname{sech}(h+\sqrt tN)
 =\frac{\sqrt{1-m^2}}{2}\int_{\mathbb R}
        e^{-(1+k^2)t/2}\operatorname{sech}(\pi k/2)\cos(kh)\,dk .
 \tag{2}
$$

确实，资料相对 $N(0,t)$ 的密度是 $e^{-t/2}\cosh(h+x)/\cosh h$，后验均值是 $\tanh(h+x)$。对 $\operatorname{sech}^2(h+x)$ 积分得前式。以 $y=e^{2x}$ 化为 Beta 积分，可得 $\int e^{-ikx}\operatorname{sech}x\,dx=\pi/\cosh(\pi k/2)$，Fourier 反演给后式。$m=0$ 时右端为正的 Laplace 谱。任意 $m\ne0$ 时，推到 $\lambda=(1+k^2)/2$ 的密度在开区间上严格为负；$k,-k$ 的两项同号。有限测度的 Laplace 变换唯一，所以此时 $R_m$ 不是完全单调函数。特别是，同时平均 $m$ 和 $-m$ 两种等可能历史也保留这个障碍。

这个偏置来自原铁磁系统本身。取一条无量纲耦合 $\beta>0$ 的零场自由边，选探针 $Y=\sigma_2$，于是 $f=g=O_2$。重叠二点为 $r=\tanh^2\beta$。先通过一次硬揭示读出 $O_1$，随后布朗观测 $O_2$，第二段的剩余方差正是 $R_r(t)$。这在取 $\beta=\beta_c(\mathbb Z^3)$ 时亦成立，图仍只是一条边。令 $V=1-m^2$。在这一段的起点，增益斜率为 $V^2$，二阶导数为 $2V^2(3m^2-1)$，可从后验均值的创新 $dM=(1-M^2)dW$ 求得。若 $m=1/2$，斜率平方除以负的二阶导数为 $9/8$，实际可得的总增益仅 $3/4$。若 $m^2$ 从下方趋于 $1/3$，该比值无界而总量保持有界。正 Laplace 谱给出的两导数矩不等式在这些真实的条件历程中失败。

还有同时从零开始的反例。在同一条边上，两个坐标从零分别以速度 $K,1$ 观测。写 $R^{(K)}(t)$ 为 $O_2$ 的剩余方差，$h=\operatorname{atanh}r$。则 $R^{(K)}(t)-R_r(t)$ 是一个有限有符号测度的 Laplace 变换，其谱支撑在 $[(K+1)/2,\infty)$。因此

$$
 K>\left[\frac{\pi}{2\operatorname{atanh}(\tanh^2\beta)}\right]^2
 \quad\Longrightarrow\quad
 R^{(K)}\ \text{不是完全单调函数}.
 \tag{3}
$$

特别地，当 $\operatorname{atanh}(\tanh^2\beta)>\pi/2$，一条有限耦合边的**同速**观测已给反例。对任意 $\beta>0$，(3) 给一个显式的有限速度比。

证明谱支撑。给定两场 $x,y$，再揭示 $O_1$。令 $M(x,y)=\cosh x\cosh y+r\sinh x\sinh y$，$D(y)=[\tanh(y+h)-\tanh(y-h)]/2$。额外揭示所解释的 $O_2$ 方差为 $D(y)^2\operatorname{Var}(O_1\mid x,y)$。而 $M^2-(\partial_xM)^2=\cosh^2y-r^2\sinh^2y$。将其乘以资料密度，得到

$$
 R^{(K)}(t)-R_r(t)=e^{-(K+1)t/2}
 E\,B(\sqrt{Kt}N_1,\sqrt tN_2),\qquad
 B(x,y)=D(y)^2\frac{\cosh^2y-r^2\sinh^2y}{M(x,y)} .
$$

因 $M\ge(1-r)\cosh x\cosh y$，$D(y)=\sinh(2h)/[\cosh(2y)+\cosh(2h)]$，$B$ 及其任意固定阶导数均由常数乘 $\operatorname{sech}x\,\operatorname{sech}^3y$ 上盖。故 $\widehat B$ 可积，二维 Fourier 反演在率 $(K+1+Kk_1^2+k_2^2)/2$ 处给出所称有限有符号测度。若 (3) 成立，可取 $\pi/(2h)<k<\min\{3\pi/(2h),\sqrt K\}$，于是 (2) 在低于 $(K+1)/2$ 的某段率上已有负密度，修正谱无法相抵。以上反例限制的是由二元后验、双副本对称及 FKG 普遍推出单变量函数类别的办法。原三维常耦合、同速大窗上的普通 Bernstein 性仍待判定。

## 对任意其余资料一致的低率谱段

固定其它坐标任意观测强度，只改变一个格点 $i$ 的原始时钟 $\tau$。令 $\pi_0$ 表示还没读 $i$ 时给定其它资料的后验，$m_i=\pi_0 O_i$，$v_i=1-m_i^2$，$A_i=\operatorname{Cov}_{\pi_0}(f,O_i)$、$B_i=\operatorname{Cov}_{\pi_0}(g,O_i)$。完整揭示 $i$ 与读到 $\tau$ 的增益差恰为

$$
 \mathcal L(\infty_i,\mathbf t_{-i})-\mathcal L(\tau_i,\mathbf t_{-i})
   =E\left[\frac{A_iB_i}{v_i^2}\,R_{m_i}(\tau)\right].
 \tag{3a}
$$

这是条件于二元 $O_i$ 的两条精确线性回归，两斜率分别为 $A_i/v_i,B_i/v_i$。改变 $i$ 的资料后，这两处预测的增量仅通过后验的 $O_i$ 均值发生。FKG 保证每个背景的权重非负。此公式也适用于在其它格点选任意硬揭示遮罩。

对原三维最近邻图，$|\operatorname{atanh}m_i|\le H_*=\tfrac12\log\cosh(12\beta_c)$，与外盒及其它资料无关。确实，给定全部其余重叠时 $O_i=+$ 与 $-$ 的条件赔率为两个插点配分比的商，每个插点配分比介于 $1$ 和 $\cosh(12\beta_c)$。只给定在其余位置收集的资料时，单点概率是这些条件概率的凸组合。[重叠域的插点比及真实近邻更新 (1)](overlap-relaxation.md)

令 $k_*=\min\{1,\pi/(3H_*)\}$。取 (2) 在 $0\le |k|\le k_*$ 的部分，所有这些背景都有 $\cos(k\operatorname{atanh}m_i)\ge1/2$。故 (3a) 的有符号谱在率区间 $[1/2,(1+k_*^2)/2]$ 上是正测度，且该段质量介于
$c_{\beta_c}\partial_i\mathcal L(0_i,\mathbf t_{-i})$ 与 $C_{\beta_c}\partial_i\mathcal L(0_i,\mathbf t_{-i})$。还可在真实时钟上得到完整尾部

$$
 \mathcal L(\infty_i,\mathbf t_{-i})-\mathcal L(\tau_i,\mathbf t_{-i})
 \asymp_{\beta_c}\frac{e^{-\tau/2}}{\sqrt{1+\tau}}\,
                    \partial_i\mathcal L(0_i,\mathbf t_{-i}) .
 \tag{3b}
$$

因为 $e^{-H_*}\operatorname{sech}x\le\operatorname{sech}(h+x)\le e^{H_*}\operatorname{sech}x$，且 $E\operatorname{sech}(\sqrt\tau N)\asymp(1+\tau)^{-1/2}$。后一式由在 $|\sqrt\tau N|\le1$ 保留下界，并用 $\int\operatorname{sech}x\,dx<\infty$ 与正态密度上界得到。于是即使整份有符号谱存在负段，单点的低率权及长时剩余量仍由该点的初始创新强度双向控制。下节考察同时改变许多坐标所付的混合导数。

## 两个独立观测方向的微分界

以下直接用实际的多坐标后验，容许不同坐标的强度不同。令 $a_i=\operatorname{Cov}_\pi(f,O_i)$、$b_i=\operatorname{Cov}_\pi(g,O_i)$，此节 $a_i$ 表示响应，磁化系数不再使用。对任意原始强度向量，在各坐标已有资料后再加独立布朗增量，有

$$
 \partial_i\mathcal L=E[a_i b_i],\qquad
 |\partial_j\partial_i\mathcal L|
 \le 6\min(\partial_i\mathcal L,\partial_j\mathcal L).
 \tag{4}
$$

该界同样适用于任意两个递增函数及任意保持完整格条件的二元先验。对 $m_j=\pi O_j$、$v_j=1-m_j^2$、$C_{ij}=\operatorname{Cov}_\pi(O_i,O_j)$，加第 $j$ 个独立创新时有

$$
 da_i=\kappa_\pi(f,O_i,O_j)\,dI_j-a_j C_{ij}\,dt_j .
$$

这是对 $\pi(fO_i)-(\pi f)(\pi O_i)$ 使用标量滤波恒等式及 Itô 乘积法则。故混合二阶导数为

$$
 E\!\left[\kappa_\pi(f,O_i,O_j)\kappa_\pi(g,O_i,O_j)
                    -C_{ij}(a_jb_i+a_ib_j)\right].
 \tag{5}
$$

为了逐项估计，固定 $O_j$，写 $a_i^{(j)}=\operatorname{Cov}_\pi(f,O_i\mid O_j)\ge0$。二元回归及全协方差给

$$
 a_i=\pi a_i^{(j)}+a_j C_{ij}/v_j,\qquad
 \kappa_\pi(f,O_i,O_j)
   =\pi[(O_j-m_j)a_i^{(j)}]-2m_j a_j C_{ij}/v_j .
$$

两项 $\pi a_i^{(j)}$ 与 $a_j C_{ij}/v_j$ 各自非负，故 $|\kappa_\pi(f,O_i,O_j)|\le2a_i$，交换 $i,j$ 得到 $2\min(a_i,a_j)$。也有 $C_{ij}a_j\le v_j a_i$。对 $g$ 同理，于是 (5) 内三项的绝对值分别至多为 $4,1,1$ 倍的 $\min(a_i b_i,a_j b_j)$。重复指标时同一公式成立。若某坐标已确定，则相应响应为零，可略去。每个有限窗有限强度下分母为正，所有读数有界，增量微分可先在有限图执行。因为给定观测窗即可先将 $f,g$ 换成 $f_I,g_I$，同一证明也用于固定 $R$ 的无限自由态。

## 丢失初始斜率所需的距离

在本单元的三维严格二点记录上，保持固定体窗 $I$ 与归一化 $J=\chi_R^2/R^3\to\infty$。写 $l(s)=\mathcal L((s/J)\mathbf1_I)$。已有 $l'(0)=J^{-1}\sum_{i\in I}F_i^4\ge c_0>0$、$0\le l(s)\le d/2$。对窗上任何确定有序对集 $E$，若每个首点至多带出 $\Delta$ 个次点，则 (4) 给

$$
 \int_0^S J^{-2}\sum_{(i,j)\in E}
   |\partial_i\partial_j\mathcal L((s/J)\mathbf1_I)|\,ds
 \le \frac{6\Delta}{J}\,l(S)
 \le \frac{3\Delta d}{J}.
 \tag{6}
$$

故在 $d\to0$ 的假设下，存在固定 $c,C,\epsilon>0$ 及 $s_1\le Cd$，使

$$
 \int_0^{s_1} J^{-2}
   \sum_{\substack{i,j\in I\\|i-j|_\infty>\epsilon(J/d)^{1/3}}}
        (-\partial_i\partial_j\mathcal L)((s/J)\mathbf1_I)\,ds
       \ge c .
 \tag{7}
$$

具体地，取 $C$ 充分大，均值定理在该时间窗给 $l'(s_1)\le1/(2C)<c_0/2$，对 $-l''$ 积分得到至少 $c_0/2$。近对含重合点，最大行数至多 $C_1[1+\epsilon^3 J/d]$。取小的固定 $\epsilon$ 用 (6) 扣去即可。(7) 保留两处**相异的独立创新**，时间积分的是有符号的净冗余量，其中各项由同一份真实后验的 (5) 计算。在某个实际强度 $s\le Cd$，远区的负混合曲率总和乘 $J^{-2}$ 至少为 $c'/d$。原零时的二三阶公式只给单一强度参数的导数，(6)–(7) 同时限制能承担下降的物理坐标对。[三维初始斜率及严格记录](complementary-susceptibility.md)

在可以用速率一热浴首次提议实施的硬揭示上，保留同样的结论。给每点发出独立的指数时钟，在原始年龄 $t_i$ 前响过就精确记录它的初始重叠，同时保留遮罩。设给定任意背景揭示资料，在下一点 $i$ 完全揭示时新增的预测协方差为 $I_i=a_i b_i/v_i\ge0$。未响的概率为 $e^{-t_i}$，因此 $\partial_i\mathcal L=e^{-t_i}E_{-i}I_i$。再改变第 $j$ 个时钟，混合差分为 $e^{-t_i-t_j}$ 乘上在屏蔽 $i,j$ 的共同背景中“揭示 $j$ 之后的平均 $I_i$ 减去原 $I_i$”。前项非负，且 $\partial_i\mathcal L$ 包含所有未揭示 $j$ 的原 $I_i$ 权重，故

$$
 -\partial_i\partial_j\mathcal L\le
 \min(\partial_i\mathcal L,\partial_j\mathcal L)\quad(i\ne j),
 \qquad -\partial_i^2\mathcal L=\partial_i\mathcal L .
 \tag{8}
$$

这里 (6) 对负部成立，常数 $6$ 可换成 $1$，足以扣掉近坐标对能承担的斜率损失。零场公平边际给相同的 $l'(0)$，每份硬揭示后的 FKG 给相同的 $l(s)\le d/2$，故 (7) 对这套时钟也成立。两原副本各用独立均匀数、共享与初态独立的逐点提议时钟。首次提议之前，该点的两枚自旋仍是初值，因而它确实是一份原热浴可记录的资料。[逐点热浴遮罩的实现与两点式 (2)](overlap-reveal.md)

要用这个下降矛盾排除三维高斯化，仍须在严格记录上将 (7) 左侧从上控制到小于 $c$。单边二元复谱的反例与单点、近点预算均未给出这一远区估计。
