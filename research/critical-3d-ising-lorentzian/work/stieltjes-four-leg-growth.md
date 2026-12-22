# 一般径向磁核的全截肢与易感率增长

令 $\chi_R=\sum_{|x|_\infty\le R}\langle\sigma_0\sigma_x\rangle$。三维最近邻精确临界零场无限自由态有如下充分条件：
$$
 \text{对某个整数二幂 }K>1,\qquad
 \liminf_{R\to\infty}\frac{\chi_{KR}}{\chi_R}>K^{3/2}
 \quad\Longrightarrow\quad
 \text{原方差归一磁化场有非 Gaussian 标度子列。}                 \tag{1}
$$
这里允许轴向磁腿的局部斜率持续振荡。下证仅需一个跨尺度不等式：存在固定 $a<3/2,\ C<\infty$ 使所有 $R\ge s\ge1$ 满足
$$
                  q(s)/q(R)\le C(R/s)^a,\qquad q(r)=G(r e_1).
                                                                    \tag{2}
$$
旧稿 (HG3)–(HG5) 已证明欧氏球上的固定倍率严格增长、所有尺度对的 $3/2+\varepsilon$ 增长与二点质量反集中等价，也包括从某一足够大尺度开始的量词。此处改用立方盒，以 $B_R\subset Q_R\subset B_{\sqrt3 R}$ 将相对增长 (HG4) 传到另一几何，当 $R/r$ 有界时用单调性调整常数，再取充分大的固定二幂即可回到 (HG5)。为用轴向 $q$ 定四腿规范，取一个固定倍率使外壳质量至少为 $\chi_r$，MMS 使该壳的磁腿至多为 $Cq(r)$，内格壳反向给 $\chi_r\gtrsim r^3q(r)$，故 $q(r)\asymp\chi_r/r^3$。后文使用真实四源与转移谱从该增长条件推出非高斯子列。[空间反集中与增长判据 (HG3)–(HG5)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-spatial-growth-criterion.md)

## 同一实际尺度上的四点与磁核

反设全部切向均为 Gaussian。取一道固定平滑非负宽源 $F$，在容纳所需各区域的盒内为一。记 $d_j=-\kappa_4(\Psi_{2^j}(F)^4)>0$，$\Psi_R$ 始终用题面的真实 $b_R$。此反设给 $d_j\to0$，有 (2) 时还必须有
$$
                          \limsup_j d_j^{1/j}=1 .                    \tag{3}
$$
为说明这一步，(2) 给 $\chi_{\lfloor T^{1+\eta}\rfloor}/\chi_T\to\infty$ 对所有 $\eta>0$ 成立。原多壳换端因而排除四枚固定空间磁盘的尖层负四点在全部二幂尺度 $\le C2^{-\delta j}$。由 (2)，所有尺度的尖层具有相同的局部 $3/2$ 次上包络。尖层平移 $\le\epsilon R$ 的 $L^2$ 代价至多 $C(\epsilon+R^{-1})^{1/4}$，在四阶矩及 Wick 配对中，其余三个槽的乘积 $L^2$ 由六阶 Wick 上盖支付。各盘时间分别在宽 $\epsilon R$ 的整数区间均匀平均，所得四负累积量至多 $C\epsilon^{-4}d_j$，这里 $\epsilon R\ge2$，宽源逐坐标支配且四点有确定符号。因此若 $d_j\le C2^{-\delta j}$ 全尾成立，取 $\epsilon=2^{-j\min(\delta/8,1/2)}$ 即与尖层结论冲突。[比例幂区间的易感率与原四盘，式 (5)–(6)](susceptibility-marked-shell.md#全尺度固定幂上盖会强迫长的易感率平台) · [尖层平移的原 $L^2$ 估计](sharp-time-trace.md#一次切片平移)

由 (3) 可选 $j_i\to\infty,\ \eta_i\downarrow0$，使对所有 $j_i+k\ge0$ 都有
$$
                  d_{j_i+k}/d_{j_i}\le2^{\eta_i |k|}.              \tag{4}
$$
固定 $\eta>0$，取 $\log_2 d_J=o(J)$ 的无界 $J$，最大化 $d_l2^{-\eta|l-J|}$。其最大点 $j$ 满足全尾不等式，且 $|j-J|\le o(J)/\eta$ 由 $d_l\le C$ 得到；对 $\eta\downarrow0$ 作对角选择。

在这条原尺度列上共同提取方差协方差 $C$、以及 $U=\lim(-\kappa_{4,R})/d_{j_i}$。$U$ 是共同平移不变的正测度，$U(F^4)=1$，且有原四槽 Hölder 及单位格盒平移上盖。$C$ 局部平方可积、在穿孔紧集上一致收敛，因 (2)、格点梯度及 $b_R^2 R^6 q(R)\asymp1$。其径向密度写为 $H(r)$；$r H(r)$ 是正质量测度的 Laplace 变换。对 $s=2^k$ 记 $M(s)=\int_{[-s,s]^3}C(dz)$，$v(s)^2=\operatorname{Var}_C(\varphi(\cdot/s))$，$\varphi$ 为方差归一参考源。由原尺度变换与 (4)，
$$
 U(F_s^4)\le v(s)^4,\qquad v(s)^2\asymp s^3 M(s),\qquad
 M(s)\asymp s^3 H(s),\qquad F_s(x)=F(x/s).                         \tag{5}
$$
中间的可比来自正源和径向核的常倍球质量比较，最后一式用 (2)；两个可比常数对 $s$ 统一。$M(s)\le Cs^2$ 于 $s\ge1$ 对任何原协方差成立。在 (2) 下另有 $M(s)\ge c s^{3-a}$ 对 $s\ge1$。[原协方差的伸缩及正质量表示](gaussian-scale-orbit.md#两种归一化的尺度变换) · [四槽 Hölder 及单位盒连续性](fractional-retarded-defect.md#从原四端建立齐次一阶极限)

## 在同一个非幂核上撤去点分裂

在这对确定的 $(C,U)$ 上，四种势可独立取任意非负光滑紧 $W_i$，各固定 $\lambda\ge0$ 满足
$$
            U\big((I+\lambda W_i C)^{-1}g_i:\ i=1,\ldots,4\big)
                \ge0\qquad (g_i\in C_c^\infty,\ g_i\ge0).
                                                                    \tag{6}
$$
给出使[共同 Wick 迹的原证明](marked-wick-trace-amputation.md)适用于此处的一般核估计。先在真实尺度取**固定**的每一份点分裂。唯一四阶块的一阶累积量公式及逐格配对都与核的形状无关。任一短回接边在二幂相对壳 $e$ 上的首阶归一费用至多 $C e^{3-2a-\eta_i/2}$，两条不交回接付各自一份；这是两个小盒四槽 Hölder、(2)、(4) 的直接乘积。长链或圈用 $C_R$ 在紧窗局部 $L^2$ 的统一近端预算 $C e^{3-2a}$。其余位置取分离截断以后，在 Gaussian 切向四枚互异真实尖端的 Wick 偏差一致趋零，单副本宽源六阶以上累积量由 Lee–Yang 上盖于 $O(d_{j_i}^{3/2})$。所以固定宽度时传到同一个 $C,U$ 上的有标 Wick 图，不作协方差混合。[原回接两边与向后缺口的估计](bilayer-overlap-fourpoint.md#将一枚原四点插入全部真实耦合阶数) · [一般平方可积记录的尖端识别](point-vacuum-clearing.md#保留两个确切且分开的格点)

取 $\epsilon$ 为二幂，令 $h=H(\epsilon)$。正质量表示给 $h\ge c/\epsilon$。以同一非负紧光滑概率核 $\rho_\epsilon$ 点分裂时，真实融合因子 $c_\epsilon=\iint\rho_\epsilon(u)\rho_\epsilon(v)C(u-v)du\,dv\asymp h$；下界用 $H(2\epsilon)\asymp h$，上界用 $H(t)\le C h(\epsilon/t)^a$ 于 $t\le\epsilon$。Wick 二阶项的偏移是支持 $O(\epsilon)$ 的概率，四阶剩余块各付 $C/h$。在固定紧盒，令 $E_{ij}=\{|w_i-w_j|\le C_0\epsilon\}$ 为两根靠近事件。(5) 使每个小盒的 $U$ 四阶根成本至多 $C\epsilon^3 h^{1/2}$。先用半正定的两槽 Cauchy–Schwarz 把双根盒拆成三个根及一个根的两项，再按盒求和，得到
$$
        U(E_{12})\le C\epsilon^3 h^{3/4},\qquad
        U(E_{12}\cap E_{34})\le C\epsilon^6 h^{3/2}.                \tag{7}
$$
具体地，$\sum_I U(I,I,I,F)\le C\epsilon^{-3}(\epsilon^3h^{1/2})^3$，而 $\sum_I U(I,F,F,F)\le C$。对 $U(I,I,J,J)$ 以 $U(I,I,I,J)U(I,J,J,J)$ 开平方，再求和，给同一三根预算。这也排除各部分对角的质量。

在至多两个同宽四阶剩余块中，每个未积远腿的上界可取 $H_\epsilon(z)=C\min\{h,H(|z|)\}$（固定紧图内常数并入）。近于 $O(\epsilon)$ 时将子节点按 $\epsilon$ 缩放，边上用 $H(\epsilon u)/h\le C|u|^{-a}$，每个自由节点度数至多二；相邻两边的行平方可积且没有固定同色根间的直接边。远于该范围时靠 (2) 的常倍比较。由此可用与幂核相同的链计数。为给出各类余量，记每块的直接根数为 $m_A,m_B$，其额外一条边接到的根数为 $l_A,l_B$，块间直线数为 $k$。仍有 $l_i\le 2-m_i$ 及 $m_A+m_B+l_A+l_B+k\le4$。

* 一块 $m=0$ 时付 $O(1/h)$，$m=1$ 时至多再有一磁线，其除以 $h$ 一致有界且在不同根处趋零。$m=2$ 时付 $\epsilon^{-3}U(E_{12})/h\le C h^{-1/4}$。
* 两块 $m_A=m_B=0$ 时，先积 $A$ 的中心，对它的 $k+l_A$ 条边用 Hölder；再积 $B$ 的至多两条外线。最坏的四次行积分除以 $h^2$ 趋零，因为 $H_\epsilon^4/h^2\le C H^2$ 且离零点趋零；三次或以下同理。不同中心的行可分别平移，不改积分上盖。若一侧无直接根，另一侧有一枚，中心积分后附加至多 $h^{l_B}$；当 $l_B=1$ 时至多余两条同行边，为 $O(1/h)$，当 $l_B=0$ 时至多三条，同样 $O(1/h)$。另一侧有两枚时至多两条同行边，额外的 $\epsilon^{-3}U(E_{12})/h^2$ 由 (7) 消去。
* $(1,1)$ 时余下至多两条截断磁线，除以 $h^2$ 后一致有界且在四根互异处趋零。$(1,2)$ 或 $(2,1)$ 至多再付一条 $O(h)$ 磁线，用一近对的 (7) 得 $O(h^{-1/4})$。$(2,2)$ 用双近对得 $O(h^{-1/2})$。

二阶概率偏移在各条已截短的链中趋向零偏移，截短误差由 $C\in L^2_{\rm loc}$ 的行平移连续性支付。这完成逐宽度的替换；真实平方多项式中同一宽度至多出现两次。固定紧势的 $\sqrt W C\sqrt W$ 仍为正 Hilbert–Schmidt，原四标矩生成式、Hamburger 正性及沿正轴的 Laplace 延拓依次给 (6)。[逐对撤宽及正势 Laplace 公式](marked-wick-trace-amputation.md#以逐对撤宽恢复正矩泛函)

## 以同一吸收时钟在全空间截肢

这一步仅要求 (6)、共同平移不变以及单位盒和的四槽连续性，容许 Stieltjes 核另带接触项或正质量。令 $\mathcal A$ 为连续函数中紧光滑测试关于 $\|u\|_{\mathcal A}=\sum_{z\in\mathbb Z^3}\sup_{z+[0,1]^3}|u|$ 的闭包。写 $\widehat C(k)=F_0(|k|^2)$，$\phi=1/F_0$ 是完全 Bernstein 函数。$L=\phi(-\Delta)$ 的对称从属 Brown 半群 $P_t$ 可带内杀或有限强度跳跃；$C$ 是其势。平移在 $\mathcal A$ 上一致有界且强连续，故 $P_t$ 在 $\mathcal A$ 上强连续。对任意紧光滑 $g$，生成元的 Brown 从属表示
$$
        Lg=a_0g-b_0\Delta g+
               \int_0^\infty(g-e^{v\Delta}g)\,\Pi(dv)
$$
也在 $\mathcal A$ 中收敛，因为被积范数至多 $C_g(1\wedge v)$。[Stieltjes 倒数及从属半群](https://www.degruyterbrill.com/document/doi/10.1515/9783110269338/html)

对 $g\ge0$，$\lambda>0$，取 $0\le W_M\le1$ 紧光滑，等于一于扩展盒。单腿写成 $g-\lambda W_M(L+\lambda W_M)^{-1}g$。从初始密度 $g$ 出发，在同一条从属路径的寿命内按速率 $\lambda$ 投带均匀标记的 Poisson 钟，保留标记不超过 $W_M$ 的首响。对称性及 Feynman–Kac 给首响位置的次概率密度正是 $\lambda W_M(L+\lambda W_M)^{-1}g$。全空间钟在寿命内有首响时，其位置对一切充分大的 $M$ 均落在 $W_M=1$ 的盒内；无首响则所有截断钟均没有。这个耦合给吸收位置的次概率测度按总变差趋于 $\lambda(L+\lambda)^{-1}g$。因而单腿 $S_{\lambda,W_M}g$ 在 $L^1$ 趋于 $S_\lambda g=g-\lambda(L+\lambda)^{-1}g$。

(6) 中各腿的 $W_M$ 和 $g$ 可分别按同一位移平移，四个位移彼此独立。以一枚紧光滑正概率 $\zeta$ 分别积分四个位移，就已得到 $U((S_{\lambda,W_M}g_i)*\zeta:\ i=1,\dots,4)\ge0$。卷 $\zeta$ 将 $L^1$ 有界地送入 $\mathcal A$，故可取 $M\to\infty$。再以 $\lambda S_\lambda g=\lambda(L+\lambda)^{-1}Lg\to Lg$ 在 $L^1$ 的强收敛取 $\lambda\to\infty$。最后把 $\zeta$ 取作紧近似恒等核，在 $\mathcal A$ 中撤去。这证明 $V=L_1L_2L_3L_4U$ 为正 Radon 测度；张量非负性对任意非负联合测试的推广只需正的乘积卷积及 Riemann 和。将不需截的腿取 $W_i=0$，同样给出各部分截肢的正性。

## 正顶点所需的远磁质量

设 (5) 的大尺度上盖成立。则有精确的正源表示和定量界
$$
 \begin{split}
 U(g_1,g_2,g_3,g_4)
     &=\int \prod_i (C g_i)(x_i)\,V(d\boldsymbol x),\qquad
         V(d\boldsymbol x)=dx_1\,\nu(d(x_2-x_1),d(x_3-x_1),d(x_4-x_1)),\\
 0<\nu(\mathbb R^9),\qquad
           \nu(B_{c r})&\le C \frac{r^3}{M(r)^2},\qquad r=2^k\ge1 .
 \end{split}                                                       \tag{8}
$$
先取每个 $g_i$ 为非负紧光滑。对 $A_tg=\int_0^t P_s g\,ds$，有 $LA_tg=g-P_tg$。对各坐标独立平均有限时间和半群的正位移，Tonelli 给
$$
            \int\prod_i (A_tg_i)(x_i)\,dV
                           =U(g_i-P_tg_i:\ i=1,\ldots,4).
$$
两端均可由有限平移正和逼近，因为 $Lg_i\in\mathcal A$。写 $N_U(h)=U(|h|^4)^{1/4}$，四槽 Hölder 给三角不等式，故以正位移和表示 $P_t$ 有 $N_U(P_t h)\le N_U(h)$。取低通 $J_D$，光滑 Fourier 乘子在 $|k|\le1/D$ 为一，支撑于 $|k|\le2/D$。由 $|J_Dg(x)|\le C_N D^{-3}(1+|x|/D)^{-N}$ 和 (5)，以宽 $D$ 的平移盒覆盖，得 $N_U(J_D g)\le C D^{-3}v(D)\le CD^{-1/2}$。另一方面固定 $D$ 时，$P_t(I-J_D)g\to0$ 于 $\mathcal A$，因为 $\phi(|k|^2)$ 在余下频带有正下界，所有固定阶导数在该带上至多多项式增长（由 Bernstein 表示直接微分），故 Fourier 乘子连同固定有限阶导数乘 Schwartz 测试均趋零。先送 $t\to\infty$ 再送 $D\to\infty$，得到 $N_U(P_tg)\to0$。左端单调趋向 (8) 第一式。共同平移不变分解 $V$；$U(F^4)=1$ 使 $\nu$ 非零。以正负部平滑支配，可将表示按多线性延至带号测试。

置 $g_i=F_r$。当 $x_1$ 在 $F_r=1$ 区深处的一枚体积 $c r^3$ 盒内且三个相对坐标均在 $B_{cr}$ 时，每个 $(CF_r)(x_i)\ge M(cr)\ge c'M(r)$。与 (5) 的 $C r^6 M(r)^2$ 上盖比较，便得 (8)。若 $\limsup_{r\to\infty}M(r)/r^{3/2}=\infty$，扩大的球将沿子列质量趋零，违背 $\nu\ne0$。在 (2) 下有 $M(r)\ge c r^{3-a}$，因而 (1) 成立。这个矛盾没有给 $C$ 或 $U$ 指定伸缩次数。

还有一个位于阈值的必要结构。若一枚满足上述首阶正性和增长上盖的切向有 $\limsup M(r)/r^{3/2}>0$，则 (8) 给 $0<\nu(\mathbb R^9)<\infty$。沿任何 $r\to\infty$ 使 $C^{[r]}(dz)=C(r\,dz)/M(r)\to C_*$，有
$$
 \frac{U(g_1(\cdot/r),\ldots,g_4(\cdot/r))}{r^3 M(r)^4}
   \longrightarrow \nu(\mathbb R^9)
                  \int_{\mathbb R^3}\prod_{i=1}^4(C_*g_i)(z)\,dz . \tag{9}
$$
在 (8) 中将 $x_1=r z$，各相对位移除以 $r$。各 $C^{[r]}g_i$ 在紧集局部一致收敛，来自局部质量界及平滑。外区的径向密度至多 $C/|z|$，因为 $\rho H(\rho)$ 非增且 $M(r)\ge c r^3H(r)$；因而其四次幂在三维一致可积。对固定相对位移先过 $z$ 积分，任意位移下的同一积分又被四个 $L^4$ 范数乘积统一上盖。对有限 $\nu$ 应用支配收敛即得 (9)。它刻画阈值处再次放缩时的全对角四点顶点；(6) 在原格的构造仍须控制平方磁腿及带标记的共同 Wick 迹，故不能把它自动用于全局平方临界核或任意振荡尺度列。

## 一批原尺度的过去和未来

还有一个只查询同批二幂原尺度的版本。令
$$
        x_j=\log_2(\chi_{2^j}/2^{3j/2}),\qquad y_j=\log_2 d_j .
$$
给定 $j_i\to\infty$，假设存在 $\delta>0$、$C_0<\infty$ 和 $0\le\eta<\min(4\delta,2/3)$，使所有 $0\le m\le j_i$ 满足
$$
        x_{j_i}-x_{j_i-m}\ge\delta m-C_0,\qquad
        y_{j_i-m}-y_{j_i}\le\eta m+C_0.                              \tag{10}
$$
对各固定整数 $k$ 共同取进一步子列使这些尺度差收敛。它们对固定 $k$ 有界：易感率有固定倍率比较，四点的宽窗放大或缩小可各由有限个平移正窗覆盖，再用四槽 Hölder 及真方差的固定倍率比较。若还有
$$
       \limsup_{k\to\infty}\lim_i
        \{2(x_{j_i+k}-x_{j_i})-(y_{j_i+k}-y_{j_i})\}=\infty ,
                                                                    \tag{11}
$$
则原磁化场有非 Gaussian 标度子列。(10) 对早先的全部格历史给预算；(11) 先固定后来的倍率，再送原格尺度趋无穷。

取 $a=3/2-\delta$，必要时稍减 $\delta$ 保留 $4\delta>\eta$ 且使 $a\ge1$。在 $R=2^{j_i}$ 用 $h_R=\chi_R/R^3$ 作同阶磁高度，MMS 和 (10) 给 $G(z)/h_R\le C[(1+|z|_\infty)/R]^{-a}$ 于原近区。真实固定点分裂的短回接求和仍有正余量 $3-2a-\eta/2>0$。所得 $C$ 没有接触，$H(s)\le Cs^{-a}$ 于 $s\le1$，且 $H(s)\ge c/s$。这里的向后估计不要求每个较小半径本身均为好尺度。

把 $a<a'<3/2$ 固定。从 $2^{-a'm}H(2^{-m})\to0$ 取其无界的后缀最大点 $m$。仅用这些 $\epsilon=2^{-m}$ 撤去点分裂，便有 $H(t)\le C H(\epsilon)(\epsilon/t)^{a'}$ 于每个 $t\le\epsilon$。取磨光核的支撑半径小于 $\epsilon/2$，即有 $c_\epsilon\asymp H(\epsilon)$。一般远腿可上盖以 $C\min(H(\epsilon),H(|z|/2))$，其未截的行仍局部平方可积。(7) 的单近对多付 $\epsilon^{-3\eta/8}$，双近对多付 $\epsilon^{-3\eta/4}$。因为每个小盒的四阶根费用现在为 $C\epsilon^3H(\epsilon)^{1/2}\epsilon^{-\eta/4}$，沿所选 $\epsilon$ 有 $M(c\epsilon)\le C_c\epsilon^3 H(\epsilon)$，根盒的计算逐项成立。每个曾由 $h^{-1/4}$ 消去的单近对现在付 $h^{-1/4}\epsilon^{-3\eta/8}\to0$，正是 $\eta<2/3$。其余已列的双块余量仍消失。故继续得到 (6) 与全截肢正性。

定义 $s(k)=\lim_i d_{j_i+k}/d_{j_i}$。现在 $U(F_{2^k}^4)=s(k)v(2^k)^4$。由原协方差伸缩，两高度增量满足 $2^{x_{j_i+k}-x_{j_i}}\to M(2^k)/(M(1)2^{3k/2})$，故 (11) 给一列 $r=2^k\to\infty$ 上 $r^3s(k)/M(r)^2\to0$。这也足以撤去零动量。事实上宽 $r$ 平移盒给 $N_U(J_r g)\le C r^{-3/2}M(r)^{1/2}s(k)^{1/4}=o(r^{-9/4}M(r))=o(1)$，因为 $M(r)\le Cr^2$。因此精确表示 (8) 的证明仍适用，而正相对质量现在满足 $\nu(B_{cr})\le C r^3s(k)/M(r)^2$。这与 $\nu\ne0$ 冲突。单个严格的易感率前缀纪录本身并不供应 (10) 的向后四点控制或 (11) 的未来增益。

## 全 Gaussian 反设中的复返协方差

用 $C_\mu$ 表任一原协方差切向归一至 $C_\mu(Q)=1$ 的位移测度；$M_\mu(r)=C_\mu(rQ)$，$Q=[-1,1]^3$。作为 (1) 的推论，若全部原磁化切向均为 Gaussian，则至少有一个复返切向满足
$$
     \lim_{k\to\infty}\frac{\log_2M_\mu(2^k)}{k}
       =\lim_{k\to\infty}\frac{\log_2M_\mu(2^{-k})}{-k}\le3/2 .     \tag{12}
$$
每个 $m$ 可取任意大的 $R_m$，使 $\chi_{2^mR_m}/\chi_{R_m}\le 2\,2^{3m/2}$。以这些原尺度开头的 $m$ 个二幂时刻作均匀平均，在原协方差与其固定倍率记录的紧空间取极限。移去首末时刻使平均移位不变，逐步的 $\log_2(\chi_{2s}/\chi_s)$ 望远镜和的极限不超过 $3/2$。在实际切向上逐步增量是连续的 $\log_2 M_\mu(2)$，因为正径向核的立方体边界质量为零，原点的可能接触也不在边界上。至少一个遍历分量的平均增量至多 $3/2$。在该分量内同时取正反向 Birkhoff 典型点及 Poincaré 复返点，即得 (12)。如果还知道 $\limsup_R\log\chi_R/\log R=\gamma>3/2$，改用从固定起点至实现此上极限的前缀作平均，另得一个复返切向，其正反两个指数均至少 $\gamma$；固定初始项不影响极限。这两枚协方差的尺度大窗可以区分。特别当原协方差尺度流唯一遍历且上述 $\gamma>3/2$ 时，非 Gaussian 子列存在；未要求唯一场或精确伸缩不变。[实际尺度的紧流、连续倍率及复返](gaussian-scale-orbit.md#两种归一化的尺度变换)
