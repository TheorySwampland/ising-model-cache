# 两枚远磁端的扫球差与同一个真实孔

取精确临界、零场、三维最近邻 Ising 的无限体积自由态。写 $D=-\kappa_4$，$G$ 为原磁二点。固定两个正近源 $A,C$，保留其真实电流所产生的同一个孔。在这个孔的磁能差中，两个远端的边界单差可同时用近尺度的 Binder 量支付。局部 Newton 双差在同尺度有线性谱费用。对稳定协方差，删去扫球中跨镜面的长跳会留下正的反射范数，大小可由两球的杀灭 Green 核算出。

## 固定近根后的磁能

先在有限自由图 $H$，将非负格点系数与相应自旋线性组合用同一字母表示。设 $G(A,C)>0$，以 $A(a)C(c)G(a,c)/G(A,C)$ 选两近根，再取 $ac$ 有源电流加独立真空的完整源分量 $K$。两个近源可预先选择不交支撑。对任意实的有限磁源 $f,g$，有

$$
 \begin{aligned}
 B(f,g)&=\tfrac12 D(A,C,f,g)\\
       &=G(A,C)\,[G(f,g)-E G_{H-K}(f,g)],\\
 0&\preceq B\preceq G(A,C)G .
 \end{aligned}                                                       \tag{1}
$$

删后磁源在孔内取零。逐个端点对 $x,y$ 的分离换源给第一行的核，再分别在四槽求和。$x=y$ 时，孔前后的单点方差差正是该点在孔内的指示，其均值为 $G(a,x)G(c,x)/G(a,c)$。下侧的二次型不等式来自任意实外场 $sf$ 下 $A,C$ 的协方差在 $s=0$ 取极大，上侧用每个删后自由协方差本身的正性。一个固定孔的核差在未删点的对角线上为零，而非对角可以有改变量，(1) 的下界需保留实际孔律的平均。有限源先自由耗尽即可。[原两源电流的同孔分离式](rooted-arc-rescaling.md) · [Ding、Song、Sun，推论 1.3](https://arxiv.org/html/2107.09243v3#S1)

当 $P\ge0$ 时还有 $B(P,P)\le G(A,P)G(C,P)$。这是 $\operatorname{Cov}(\sigma_a\sigma_c,\sigma_x\sigma_y)\ge0$ 的配对展开。对固定点根令 $e_x=\sigma_x/\sqrt{G(a,x)G(c,x)}$，把 $B$ 的零空间取商并完备化。逐点有

$$
 \|e_x\|_B=1,\qquad
 B(e_x,e_y)=\sqrt{p^{ax,cy}\,p^{ay,cx}},                            \tag{2}
$$

两项都表示对应两份有源电流并图中的实际四端接通率。二者乘积的平方根来自对同一 $D(a,c,x,y)$ 各使用一次配对。在同一点取对角值一。原双 IIC 定理使 (2) 在 $x,y$ 都去无穷时一致趋一，因此 $e_x$ 强收敛到同一个单位向量 $e_\infty$。置 $h_{ac}(x)=B(\sigma_x,e_\infty)$，有

$$
 h_{ac}(f)^2\le G(a,c)\,[G(f,f)-E G_{H-K}(f,f)],\qquad
 \frac{h_{ac}(x)}{\sqrt{G(a,x)G(c,x)}}\longrightarrow1 .             \tag{3}
$$

这给出真正一次删孔的秩一二次型下界，对任意带号 $f$ 成立。$h_{ac}(a)=h_{ac}(c)=G(a,c)$，由重合自旋及固定平移的远端二点比趋一直接取得。这里先固定两个近根再送远端去无穷。[原两远端接通极限 (2)](current-ergodic-intersection.md)

## 随机内半径与两个边界项

以下近根先验 $A,C$ 是尺度 $t$ 上质量为一的非负格权，每项至多 $C_0 t^{-3}$，都在同一固定倍 $t$ 盒内。这是近根 Palm 换源中每个工作盒所允许的两份先验。记 $q_t=G(te_1)$，近整数尺度作取整。取光滑非负 $F$ 在稍大盒上至少为一，写 $F_t(x)=t^{-3}F(x/t)$、$b_t=D(F_t^4)/q_t^2$。移动工作盒时同步平移包络。任意两个远端 $P,Q\ge0$ 已按长腿归一，使 $G(A,P),G(C,P),G(A,Q),G(C,Q)\le C_1$。给两端各自选一枚正终源 $T,S$，满足

$$
                    T,S\le k q_t^{-1} F_t .                          \tag{4}
$$

逐点四阶量非负给 $B(T,T),B(S,S)\le C k^2 b_t$，而 (1) 后的乘积界给 $B(P,P),B(Q,Q)\le C$。因此

$$
 \begin{aligned}
 B(P,Q)&=B(P-T,Q-S)+B(P,S)+B(T,Q)-B(T,S),\\
 |B(P,Q)-B(P-T,Q-S)|&\le C(k\sqrt{b_t}+k^2 b_t).
 \end{aligned}                                                       \tag{5}
$$

这对远近距比一致，并允许两枚远端具有不同的正形状。三个单边或终端配对用同一 $B$ 内的 Cauchy–Schwarz，保持原有两份近根。特别地，一旦 $B(P,Q)\ge c>0$、$k\sqrt{b_t}\to0$，就有

$$
 \max_{f=P-T,Q-S}
       [G(f,f)-E G_{H-K}(f,f)]\ge \frac{c/2}{G(A,C)} .               \tag{6}
$$

确实 $B(P-T,Q-S)\ge c/2$，再对 $B$ 使用 Cauchy–Schwarz。平均工作盒时可先按正盒权将 (1) 的半内积作直和，推导相同。固定 $t$ 时原两远 IIC 极限使满足通常长腿二点两侧比较的两份远窗有 $B(P,Q)\ge c$ 于充分大的 $R=R(t)$。故小 $b_t$ 的近根如果遇到足够远的两端，选取 $k=O(1)$ 的终源就必须有 (6) 的实际孔能差。得到给定 $R/t$ 上的估计还涉及两根随 $t$ 移动的速率。[原近根试验和工作盒先验](running-palm-relay.md)

球扫可以产生 (4) 的体权。设原点在近盒中心，外端到原点在 $[cR,CR]$，其初始概率除以 $q_R$。选择固定充分大的 $M$，独立将每条行程的内半径 $s$ 在 $[Mt,2Mt]$ 均匀选取，设 $R\ge C_Mt$。先用连续首入分布，再把落点送入最近格胞。对于普通三维 Brownian，首达半径 $s$ 的概率为 $s/|x|$，在首达条件下落点相对于均匀球面的密度有统一上界。随机半径使最终的未条件磁源每格至多 $C t/(R q_R)t^{-3}$。

令协方差的稳定幂为 $p=3-\alpha$，$0<\alpha<2$，并写 $q_R=R^{-p}\ell_R$。从 $x$ 在球外出发的各向同性稳定过程首入 $B_s$ 的未条件次概率密度是

$$
 c_\alpha\,\frac{(|x|^2-s^2)^{\alpha/2}}
                      {(s^2-|y|^2)^{\alpha/2}|x-y|^3}
             {\bf1}_{|y|<s}\,dy .                                    \tag{7}
$$

在规定内半径上平均 $(s^2-|y|^2)^{-\alpha/2}{\bf1}_{|y|<s}$ 至多 $C_{\alpha,M}t^{-\alpha}$。当 $|y|\le Mt/2$ 可直接界分母，其余位置从球面向外积分一次 $(s-|y|)^{-\alpha/2}$。所以归一终源每格至多 $C q_R^{-1}R^{-p}t^{-\alpha}=C (\ell_t/\ell_R)q_t^{-1}t^{-3}$。普通 Brownian 对 $p=1,\ell_r=rq_r$ 给完全相同的系数。若使用 $h(x)=|x|^{-p}$ 的条件行程，密度中的 $h(y)/h(x)$ 与还原磁源时的逆比相消，进入 (4) 的仍是未条件次概率。还可把终源单独乘 $\ell_R/\ell_t$ 来取 $k=O(1)$。逐层望远镜时必须保留这个磁振幅比的变化。[Blumenthal、Getoor、Ray 的球首入公式](https://doi.org/10.1090/S0002-9947-1961-0126885-4)

## 双差在各层的分解

给两端分别预定嵌套目标球，它们的首入次核依次作用于正磁源，令 $P_0=P,P_n=T$ 和 $Q_0=Q,Q_m=S$。稳定路径如已在某个后续内球内，该步保持原位置。最内的随机半径可先独立选好。写 $u_i=P_i-P_{i+1}$、$w_l=Q_l-Q_{l+1}$，有准确的同孔望远镜

$$
 B(P-T,Q-S)
    =\sum_{i=0}^{n-1}\sum_{l=0}^{m-1} B(u_i,w_l)
    =G(A,C)\sum_{i,l}[G(u_i,w_l)-E G_{H-K}(u_i,w_l)].              \tag{8}
$$

任意中间半径的正源都可加上预定的校准因子，只要 $u_i,w_l$ 用校准后的两个相邻源作差。(6) 还给同一条行程的单层必需费用。若 (5) 的误差小且 $B(P,Q)\ge c$，则至少一条行程，比如含 $n$ 层的第一条，满足 $\sum_i\sqrt{B(u_i,u_i)}\ge\sqrt{c/2}$，从而 $\sum_i B(u_i,u_i)\ge c/(2n)$。取两端层数共同为 $n$ 时，至少一个单层删后磁能差达到 $c/[2 n^2 G(A,C)]$。两份行程的分布均可用独立路径定义。只在当前二元位置才决定移动哪个端点的顺序本身不提供 (8) 内两个单独的核乘积。

在同尺度且四个输入都有体抹平时，一格的双差有更小的费用。取尺度 $s=2^j$，以 $q_s^{-1/2}$ 归一每枚质量有界、格密度 $O(s^{-3})$ 的源，假设所用磁二点与 $v_j/s$ 可比。两枚球扫差 $U,V$ 各由一枚这样的磁源在平移的小球作普通 Brownian 停止得到，每球及保留的源支撑都与使用的真实格镜面留正的 $s$ 比例余量。球半径与 $s$ 为固定比例，球核取随初始点平移的固定停止律，因此两枚带号源及其反射的格密度仍有同阶上盖，可用取整前的平滑体起点来实现。$U$ 在一侧，另外三枚 $V,X,Y$ 在另一侧。用 $d_U,d_V$ 分别上盖这两枚单磁差在同一镜面的归一反射范数平方，可按原磁谱取对应尺度的 $C(v_k-v_{k+1})/v_k$，其中有界个相邻 $k$ 可取和。则

$$
 |D(U,V,X,Y)|\le C\sqrt{d_U}\,(\sqrt{d_V}+\sqrt{b_s}).             \tag{9}
$$

把 $V,X,Y$ 用原二点 Wick 正规序。在协方差匹配的高斯模型，其反射范数平方仅有六个全跨面配对，含 $V,\theta V$ 的两条端最多付 $C d_V$。在原模型，匹配六矩、四矩的差由 $C b_s$ 支付，可将带号的平滑系数拆正负，再对共用正包络使用 Lee–Yang 六阶界及极化。与 $U$ 配对时反射 Cauchy–Schwarz 给 (9)。此证明的 $b_s$ 用于**这三个槽及其镜像**的共同宏观包络。若两近根缩到任意窄的 $t\ll s$ 格盒，用 $s^{-3}$ 上盖它们时系数也要放大。[真实磁差及其谱费用 (3)](running-near-root-shell.md) · [原三磁源正规序与六阶费用 (4)](linearized-magnetic-equation.md)

当只有原磁二点被扫、两个球互距较大时，还有明确的层间衰减。设球心距 $L$，球半径 $r,r'\le L/4$，各从球心扫到整个均匀球面，写 $\zeta_r,\zeta_{r'}$ 为各自的点减球面测度。对 $K_m(L)=e^{-mL}/(4\pi L)$，球面平均在球心给乘子 $M(u)=\sinh(u)/u$，因为 $K_m$ 在所扫球中满足 $\Delta K_m=m^2K_m$。连续参照中准确有

$$
 K_m(\zeta_r,\zeta_{r'})=K_m(L)[M(mr)-1][M(mr')-1].               \tag{10}
$$

对原径向谱 $d\nu(m^2)$ 积分，主项至多为 $C r^2 r'^2 L^{-5}\int(mL)^4e^{-mL/2}d\nu(m^2)$。原格取整及核比较再付 $O(L^{-3/2})$。该式也适用于任选一球先反射，$L$ 换成反射后的球心距。它控制 (8) 中的第一枚 $G$。同一个 $K$ 需保留在另一枚 $G_{H-K}$ 中。[原格实位置谱及取整 (4)–(5)](near-pair-magnetic-shell.md)

## 两外端位于一个真层的相反侧

设两近源 $A,C\ge0$ 支撑在同一格点镜面，$f,g$ 的全部支撑分处两个开半空间。令 $S$ 是该层的全部自旋，$U=E[\sigma_f\mid S]$、$V=E[\sigma_g\mid S]$。此处写 $\sigma_f$ 以区别磁源系数与其随机值。置

$$
 N=\sqrt{G(A,A)G(C,C)},\quad
 M=\sqrt{G(|f|,|f|)G(|g|,|g|)},\quad
 \varepsilon=\|U\|_2\|V\|_2/M .
$$

在 $M>0$ 时 $0\le\varepsilon\le1$，有原自旋不等式

$$
          |D(A,C,f,g)|\le C N M\,\varepsilon\log(e/\varepsilon).     \tag{11}
$$

零值按连续延拓。两枚条件预测的二矩准确等于其真实反射二矩，因为给出完整一层后两侧独立、互为反射。由同一条件独立性，$D$ 等于两个跨侧 Wick 配对之和减 $E[(\sigma_A\sigma_C-G(A,C)) UV]$。前两项各至多 $N M\varepsilon$。原正磁源的 Wick 偶矩上盖使 $Z=(\sigma_A\sigma_C-G(A,C))/N$ 有统一指数尾，对任意 $K\ge1$ 有 $\|Z{\bf1}_{|Z|>K}\|_2\le C e^{-cK}$。对带号源，逐项取格权绝对值再用四矩 Wick 上盖、条件 Jensen，得 $\|UV\|_2\le C M$。截断后保留的乘积至多 $N K M\varepsilon$，余项至多 $C N M e^{-cK}$。选择 $K=C'\log(e/\varepsilon)$ 即得 (11)。可先在对称自由盒作条件平方，再耗尽。[原完整格层的条件平方](stopped-plane-prediction.md)

例如两枚 $t$ 尺度正面盘各有方差 $O(q_t)$，两外扫源的绝对值包络各有方差 $O(q_s)$，真实反射二矩分别至多 $C q_s d_1,C q_s d_2$。则混合误差至多 $C q_tq_s\sqrt{d_1d_2}\log(e/\sqrt{d_1d_2})$，对小 $d_i$ 常数一致。$t\asymp s$ 时得到 $d\log(e/d)$ 的同层费用，不用六阶 Binder。对 $t\ll s$，除以两条真实远磁腿的 $q_s^2$ 后仍有 $q_t/q_s$。

## 稳定球穿过反射面的费用

设归一二点为 $C(x)=c|x|^{\alpha-3}$，$0<\alpha<2$。置 $U=B(x,r)$，球心到镜面距离 $L\ge4r$，整个球在正半空间。用 $\omega$ 表以 $x$ 为起点、首次离球位置的完整稳定分布，$\omega_-,\omega_+$ 为其在负、正半空间的限制。写 $z=\delta_x-\omega$，$z_+=\delta_x-\omega_+=z+\omega_-$。相应 Green 核的单位取为该稳定过程的占据单位。停止给 $Cz=g_U(x,\cdot)$，其中杀灭 Green 函数在 $U$ 外为零。因而

$$
 \begin{aligned}
 J&=\int_U g_U(x,y)\,(\theta\omega)(dy)>0,\\
 C(z,\theta z)&=-J,\qquad
 C(z_+,\theta z_+)=J+C(\omega_-,\theta\omega_-),\\
 C(z_+,\theta z_+)&\asymp_\alpha
       r^{2\alpha}L^{-3-\alpha}=L^{-(3-\alpha)}(r/L)^{2\alpha}.
 \end{aligned}                                                      \tag{12}
$$

因为 $\theta x\notin U$，第一项带负号。在 $U$ 内，$\theta\omega$ 全由 $\theta\omega_-$ 给出，所以展开 $z_+$ 的两个交叉项各恰为 $J$。中心出球的密度为 $c_\alpha r^\alpha[(|y-x|^2-r^2)^{\alpha/2}|y-x|^3]^{-1}$。在 $\theta U$ 上它与 $r^\alpha L^{-3-\alpha}$ 可比，且 $\int g_U(x,y)dy=E_x\tau_U\asymp r^\alpha$，得 $J$ 的两面界。负侧的密度在单位 $L$ 放缩后由 $C(r/L)^\alpha(1+|y|)^{-3-\alpha}$ 上盖。两份这种密度与局部可积的 $C$ 配对，再付 $L^{-(3-\alpha)}$，给余项的同阶上界。[稳定球的退出密度，定理 3.1](https://warwick.ac.uk/fac/sci/statistics/staff/academic-research/kyprianou/IMAJNA.pdf)

在实际 $q_R=R^{-p}\ell_R$、$p=3-\alpha\le3/2$ 的纯幂切向，对固定放缩 $r,L$ 可以直接取格胞权并在原反射二点得到 (12) 的极限。保留的源 $z_+$ 与其镜像只有在镜面附近才会接近，那里两份退出密度均有界。点源与镜像球缘留正距，球缘奇性可积。近镜面对角费用由 Potter 界下的 $C|u-v|^{-p-\eta}$ 积掉，取 $p+\eta<3$。无穷远用两份退出密度的幂尾。故固定 $r/L>0$ 时的一侧化已经有正的原二点读数，即使四阶 Binder 很小也仍在。[原稳定协方差与分数磁源](fractional-retarded-defect.md)

这笔费用对越面质量的重新分配也稳定。记 $H^+$ 为保留的闭半空间、$W=\omega_-$，令 $\eta$ 遍历支撑在 $H^+$、总变差不超过 $W(\mathbb R^3)$ 的带号有限测度。反射范数允许取无穷。则

$$
 \inf_\eta \|z_+-\eta\|_\theta^2
       \asymp_\alpha L^{-p}(r/L)^{2\alpha},
                 \qquad 0<r\le L/4 .                                  \tag{13}
$$

其中包括将全部跨面落点反射、另择正侧着陆点或停回球心。上盖已由 (12) 给出。为证下盖，放缩至 $L=1$，设有例外 $r_i\to r_*\in[0,1/4]$ 使 $r_i^{-\alpha}(z_{+,i}-\eta_i)$ 的反射范数趋零。因 $W(\mathbb R^3)\le C_\alpha r_i^\alpha$，可取 $r_i^{-\alpha}\eta_i$ 的模糊极限 $\lambda$。若 $r_*>0$，则 $r_i^{-\alpha}z_{+,i}$ 趋于 $r_*^{-\alpha}(\delta_x-\omega_{+,*})$，其总变差为 $r_*^{-\alpha}(2-W_*(\mathbb R^3))$，严格大于 $\|\lambda\|_{\rm TV}\le r_*^{-\alpha}W_*(\mathbb R^3)$。若 $r_*=0$，记 $\mathcal L=C^{-1}$，由 $Cz_i=g_{U_i}(x,\cdot)$ 及 $\int g_{U_i}=c_\alpha' r_i^\alpha$，在分布意义有

$$
 r_i^{-\alpha} z_{+,i}
   \longrightarrow c_\alpha'\mathcal L\delta_x+w_- .
$$

这里 $w_-$ 是 $r_i^{-\alpha}W_i$ 在负半空间的极限，密度为正常数乘 $|y-x|^{-3-\alpha}$。由出球密度可直接受控收敛。$c_\alpha'\mathcal L\delta_x$ 在 $x$ 附近不能由有限测度给出。确实取光滑紧支撑 $\phi$ 在零严格取全局最大，以 $\phi((y-x)/\epsilon)$ 测试，得到非零常数乘 $\epsilon^{-\alpha}$。另一项 $w_-$ 与 $x$ 有正距离。

对两种 $r_*$，极限差 $\zeta$ 都支撑在 $H^+$，并由反射 Cauchy–Schwarz 得到 $C(\zeta,\theta\psi)=0$ 于每枚紧支撑在正半空间内部的光滑 $\psi$。取极限时 $C(\theta\psi)$ 在 $H^+$ 光滑且趋零，故有限测度项可用模糊收敛。对 $z_i$ 项还可直接使用 $C(z_i,\theta\psi)=0$。稳定协方差对上述一侧分布有唯一性。具体地，$|k|^{-\alpha}$ 的 Stieltjes 质量密度为正常数乘 $t^{-\alpha/2}$，在每个 $t>0$ 严格正。对法向负位置 $-s$ 的零势取横向 Fourier 变换，得到对每个 $s>0$ 为零的 Laplace 变换，其被积函数在 $E>|k_\parallel|$ 是

$$
 c_\alpha (E^2-|k_\parallel|^2)^{-\alpha/2}
   \left\langle\zeta,e^{-E y_3-i k_\parallel\cdot y_\parallel}\right\rangle .
$$

先取几乎处处 $k_\parallel\ne0$，密度在下端可积，在上端被 $e^{-sE}$ 控制。括号对 $E>0$ 实解析。两次 Laplace 唯一性及横向 Fourier 唯一性给 $\zeta=0$。上述有限测度和局部有限阶分布均可作这些变换。对后者先在 $x$ 的紧邻域截出其有限阶部分，其余是总变差有限的尾。于是两个 $r_*$ 情形都与各自的极限差非零矛盾，得到 (13)。同一试验也约束实际格图上任意随格距选择的回投测度。在每个先固定的 $r,L$ 上与上述光滑负侧测试配对，因两侧有正距离，原二点在紧集上一致收敛。远尾由 Potter 界一致趋零。故先作原格尺度极限，再变更 $r/L$，保留 (13) 的下盖。

在 $\widehat C(k)=|k|^{-\alpha}$ 的规范下，(13) 的常数当 $\alpha\uparrow2$ 有明确阶数。对所有充分接近二的 $\alpha<2$ 及 $0<r\le L/4$，有

$$
 \inf_\eta\|z_+-\eta\|_\theta^2
             \asymp (2-\alpha)L^{-p}(r/L)^{2\alpha} .               \tag{14}
$$

出球密度的系数是与 $\alpha$ 无关的常数乘 $\sin(\pi\alpha/2)$，记为 $a_\alpha\asymp 2-\alpha$。单位球中心出界的平均时间在此区间有统一正上下界。下界对球内光滑截断函数用 Dynkin 公式，其分数 Laplacian 的一致上界可由 Fourier 积分给出。上界逐个单位时间使用 $P(|X_1|>2)$ 的统一正下界，其存在来自 $e^{-|k|^\alpha}$ 收敛至 Brownian 特征函数。因此 (12) 中 $J\asymp a_\alpha L^{-p}(r/L)^{2\alpha}$。又因对任何负侧测试均有 $C(z,\cdot)=0$，准确展开为

$$
 \|z_+-\eta\|_\theta^2
  =J+C(W,\theta W)-2C(W,\theta\eta)+C(\eta,\theta\eta).
$$

负侧的 $W$ 密度在 $L$ 单位下由 $C a_\alpha(r/L)^\alpha(1+|y|)^{-3-\alpha}$ 上盖，故 $\sup_{H^-}|CW|\le C a_\alpha L^{-p}(r/L)^\alpha$。乘 $\|\eta\|_{\rm TV}\le C a_\alpha(r/L)^\alpha$ 后，唯一可能为负的交叉项至多为 $C a_\alpha^2 L^{-p}(r/L)^{2\alpha}$。最后一项的反射正性与取 $\eta=0$ 给 (14) 两侧。普通 Brownian 在 $\alpha=2$ 的相应球扫反射范数准确为零。

## 两个分离球间的跳跃

更一般地，令 $C$ 是原磁二点的一枚从属 Brownian 协方差，或由原径向 Stieltjes 谱制成的连续参照。令 $j(|z|)$ 为其逆协方差对应过程的 Lévy 跳密度，用 $g_U(x,du)$ 表示杀灭占据测度。这一写法包括接触质量。对有正间距的两闭球 $\overline U,\overline V$，从 $x\in U,y\in V$ 首次离球，分别定义 $z_U=\delta_x-\omega_U$、$z_V=\delta_y-\omega_V$。则有准确带号式

$$
 -C(z_U,z_V)
    =\int_U\!\int_V j(|u-v|)\,g_V(y,dv)\,g_U(x,du) .                \tag{15}
$$

事实上 $Cz_U=g_U$ 在球外为零，而 $\omega_V$ 落到 $U$ 必须由从 $V$ 内跳出的一跳产生。把该跳用 Lévy 补偿式积分，正得 (15)。直接杀灭只给次概率，连续离球的部分落在 $\partial V$，在 (15) 中均无贡献。普通 Brownian 对分离球给零。若对一枚这样的双差测得显著正的 $B$，则 (1) 中同孔删后磁端配对须比整个协方差的负跳跃项更负。该符号由 (15) 在连续协方差上给出，将它用于随尺度移动的原格测试时还须支付原核比较误差。[原轴向 Stieltjes 磁谱与从属发生元](positive-shell-jump.md) · [Lévy 出界补偿与半空间 Green 核](jump-plane-entrance.md)

取 $V=\theta U$，两球中心相距 $2L$、半径均为 $r<L$。记 $T_r=g_U(x,U)$、$\Lambda(d)=\int_{|v|\ge d} j(|v|)\,dv$，$I_C(L)$ 为 $C$ 在原点半径 $L$ 球中的总质量。从属 Brownian 的 $j$ 与 $C$ 的离原点密度都径向递减。式 (15) 给 $J\ge T_r^2 j(2L+2r)$。负侧退出密度由 $T_r j(L-r)$ 上盖，其总质量至多 $T_r\Lambda(L-r)$。在计算 $CW$ 时，以观测点为心分开半径 $L$ 内外，分别使用前述密度和总质量界，于是对于 (13) 的全部回投均有

$$
 \|z_+-\eta\|_\theta^2 \ge T_r^2
 \left\{j(2L+2r)-2\Lambda(L-r)
   [j(L-r)I_C(L)+C(L)\Lambda(L-r)]\right\}.                         \tag{16}
$$

此式将单次球间跳与一侧回投可补偿的二次尾项分开。它适用于具有普通 Brownian 部分的从属过程。对运行振幅，要由 (16) 给出规定的层间费用，仍需比较原逆协方差在这几种距离的跳密度及尾质量。

式 (5) 把两项边界费用放在真正的近根尺度上，(8) 保留所有异层配对。要将每层的 $d+\sqrt{d b}$ 从 (9) 送入整个 $t\ll R$ 行程，仍需控制同孔 $G_{H-K}(u_i,w_l)$ 的异层和，以及两近根收缩时三磁源的反射范数。式 (13)–(16) 给出稳定支的一侧长跳及其可补偿部分。现有估计尚未排除快于 $e^{-\sqrt{\log R}}$ 的慢变振幅，也未给稳定幂支一个尺度无关的原磁四点下界。
