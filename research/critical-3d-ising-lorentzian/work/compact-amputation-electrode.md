# 一个有限磁平方电极已经能检测负的完整截肢

取 $1\le p<3/2$ 的正则 Riesz 分支，$C(x)=c_p|x|^{-p}$、$\alpha=3-p$、$L=C^{-1}=a_p(-\Delta)^{\alpha/2}$。其中 $p=1$ 给 Newton 核和局部 Laplace 算子。在原磁化的所有切向高斯的反设下，首阶负四点的归一正混合 $U_0$ 满足四线性连续界
$$
 |U_0(q_1,\ldots,q_4)|\le K\prod_j\|q_j\|_{\mathcal A},
 \qquad \|q\|_{\mathcal A}=\sum_{z\in\mathbb Z^3}
                       \sup_{z+[0,1]^3}|q|.
$$
并有四枚非负非零 $g_i\in C_c^\infty(\mathbb R^3)$，其中至少两枚支撑分离，使 $U_0(Lg_1,\ldots,Lg_4)<0$。$1<p<3/2$ 的这一点已证；下节给出 $p=1$ 所需的端点论证。$p=1$ 时归一四阶缺口的逆对数或次幂下界与正慢变二点使首阶构造的指数 $\theta=0$，故 $U_0$ 同样具有密度次数 $-2p$。[原首阶混合及单位盒控制](fractional-retarded-defect.md#从原四端建立齐次一阶极限) · [原宽磁源缺口的下界](annular-screening-binder.md) · [非端点的负截肢证人](nonlocal-vacuum-jump.md#完整截肢在全对角以外有负值)

由此可选**一个**固定的 $b\ge0$、$t>0$ 和四枚固定非负光滑紧源 $f_i$，使
$$
 U_0(S f_1,S f_2,S f_3,S f_4)<0,\qquad
       S=(I+t\,|b\rangle\langle b|\,C)^{-1}.                        \tag{1}
$$
若允许四轴电极分别选择，则各 $f_i$ 还可预先限定在原 $g_i$ 支撑的任意小开邻域内。两种陈述也各有仅用非负光滑紧支撑**乘法势**的版本。特别地，若原模型机制能在相应实验中使 $U_0(S_1 f_1,\ldots,S_4 f_4)$ 对所有这些非负外端为正，就足以推出完全截肢在非负乘积上的正性，从而与已选的 $g_i$ 矛盾。

## 共同紧乘法势与 Newton 端点

设对所有非负紧光滑 $f_i$ 和共同的非负紧光滑乘法势 $W$ 都有 $U_0((I+WC)^{-1}f_1,\ldots,(I+WC)^{-1}f_4)\ge0$。对 $p=1$ 及任意四枚非负 $g_i\in C_c^\infty$，取一枚共同的非负非零 $e\in C_c^\infty$。固定 $\eta>0$，写
$$
             q_i=Lg_i+\eta e,\qquad Cq_i=g_i+\eta Ce>0 .           \tag{1a}
$$
$Lg_i$ 已紧支撑。取一个紧光滑截断在全部 $q_i$ 支撑上为一，乘以有限常数 $t>\max_i\sup_{\operatorname{supp}q_i}(q_i)_-/(Cq_i)$ 作 $W$。则 $f_i=q_i+W Cq_i\ge0$ 为紧光滑函数，且 $(I+WC)^{-1}f_i=q_i$。令 $\eta\downarrow0$，盒范数中 $q_i\to Lg_i$，故 $V=L_1L_2L_3L_4U_0$ 在所有非负乘积测试上取非负值。$p>1$ 时先截去 $Lg_i$ 的可和负尾再加同一个 $\eta e$ 即得同一蕴涵，截断与拓扑在下节给出。

非负联合测试以正的乘积平滑核及非负 Riemann 和逼近，所以 $V$ 是全空间正 Radon 测度。共同平移使其在 $x=x_1$ 及九个相对坐标 $y$ 中为 $dx\,\nu(dy)$。首阶测度密度次数为 $-2p$，四次截肢后密度次数为 $-2p-4(3-p)$，故 $\nu(2E)=2^{2p-3}\nu(E)$。以任意原点中心的紧球 $E$ 代入，$\nu(2E)\ge\nu(E)$ 而 $2^{2p-3}<1$，遂有 $V=0$。

最后取实 Schwartz 低通 $P_D$，尺度 $D$ 为二幂，Fourier 乘子在零邻域为一。$C(I-P_D)F$ 为 Schwartz，因其 Fourier 变换避开零频；用紧光滑截断逼近后，截肢在 $\mathcal A$ 中收敛。于是 $U_0(((I-P_D)F)^4)=0$。另一方面，$|P_D F(x)|\le C_N D^{-3}(1+|x|/D)^{-N}$，二进齐次与四槽 Hölder 给 $U_0(|P_D F|^4)^{1/4}=O(D^{-p/2})$，故前式左边趋于 $U_0(F^4)=1$。因此共同局部势的普遍正性与该首阶极限矛盾。[首阶四点的低通撤去](nonlocal-vacuum-jump.md#完整截肢在全对角以外有负值)

Newton 端点还可要求截肢证人中至少两枚正势分离。否则 $V$ 在全对角外为正测度 $dx\,\nu(dy)$。此时 $\nu(2E)=2^{-1}\nu(E)$，且原格的同时反射给 $\nu(-dy)=\nu(dy)$。对紧光滑联合测试 $\varphi$，设 $\varphi_x(y)=\varphi(x,x+y_2,x+y_3,x+y_4)$。一个保持平移、反射和次数的延拓为
$$
 \frac12\int\nu(dy)\int dx\,
        [\varphi_x(y)+\varphi_x(-y)-2\varphi_x(0)] .               \tag{1b}
$$
小二幂环上的二阶差 $O(|y|^2)$ 足以求和；远端 $\nu$ 有限，对 $x$ 积分也有共同界。它与原 $V$ 的差支撑于全对角。在九个相对坐标上相同次数只容许一阶 Dirac 导数，而同时反射使此项为零。对任意实 Schwartz $g$ 取 $\varphi=g^{\otimes4}$，平移的四因子积分至多为 $\int g^4$，故 (1b) 总不正。对 $g=C(I-P_D)F$ 使用上段低通极限又与 $U_0(F^4)=1$ 矛盾。因而 $p=1$ 也有分离的负截肢证人。若此后还要各轴外磁源保持原位，可在 (1a) 分别取 $e_i=g_i$，$q_i$ 仍仅支撑在原 $g_i$ 处；固定充分小 $\eta$ 后按各轴的有限电极构造即可。

## 直接把紧势变成有限半径的磁源

在 $1<p<3/2$ 取平滑截断 $\chi_M\in[0,1]$，在 $Q_M$ 为一，于 $Q_{2M}$ 外为零；$Q_M$ 包含所有 $g_i$ 的支撑。对任一所选 $g=g_i$，设
$$
             q_M=\chi_M Lg,\qquad r_M=(1-\chi_M)(-Lg).
$$
在支撑外 $Lg(x)=-c\int g(y)|x-y|^{-3-\alpha}dy<0$，所以 $r_M\ge0$、$r_M\not\equiv0$，$q_M=Lg+r_M$。有
$$
 \|q_M-Lg\|_{\mathcal A}\le C_g M^{-\alpha},\qquad
 u_M=Cq_M=g+Cr_M>0 .                                                \tag{2}
$$
恒等式 $C Lg=g$ 可先在 Fourier 端取穿孔动量；这里 $Lg$ 有可积的 $|x|^{-3-\alpha}$ 尾，$CLg$ 的卷积良好定义且在无穷远趋于零，所以两边差中没有零动量多项式。$L$ 把光滑紧源送到光滑函数，$Cq_M$ 与光滑紧源卷积也平滑。固定 $M$ 后，它在每个紧集上都有严格正的最小值。甚至在 $Q_{4M}$ 上，$Cr_M\ge c_g M^{-p-\alpha}=c_g M^{-3}$，只须将积分限于 $8M<|y|_\infty<10M$。单位盒四线性界及逐槽望远镜估计给
$$
 \big|U_0(q_{1,M},q_{2,M},q_{3,M},q_{4,M})-U_0(Lg_1,\ldots,Lg_4)\big|
       \le C_{\mathbf g,U_0} M^{-\alpha}.                          \tag{3}
$$
故已有一个固定有限的 $M$ 保留严格负余量。下文先固定它，简写 $q_i,u_i$。

若 $W=t\vartheta$ 为乘法势，取 $\vartheta\ge0$ 光滑紧支撑，在 $Q_{2M}$ 为一。选有限 $t>\max_i\sup_{Q_{2M}}(q_i)_-/u_i$，令 $f_i=q_i+Wu_i$。则 $f_i$ 光滑紧支撑且处处非负，$(I+WC)^{-1} f_i=q_i$。最后的逆在这些源上由零能能量解唯一指定：$u_i=Cq_i$ 解 $(L+W)u_i=f_i$，有限能无穷远零条件及 $W\ge0$ 排除齐次解。由 (2) 可使 $t=O_{\mathbf g}(M^3)$。不存在格尺度与无限杀灭强度的交换。

若改用同一个秩一电极，取 $b\in C_c^\infty$ 非负、在 $Q_{2M}$ 上至少为一。置 $a_i=\int bu_i>0$，取 $t>\max_i\|(q_i)_-\|_\infty/a_i$，再取 $f_i=q_i+t a_i b$。有
$$
 S f=f-\frac{t\, C(b,f)}{1+t C(b,b)}\,b,\qquad C(b,f)=\int b\,Cf.
                                                                         \tag{4}
$$
逐项代入给 $S f_i=q_i$，证明 (1)。共同的电极形状也可在研究前指定，只要它在一枚开球上有正下界。因 $U_0$ 平移不变并二进齐次，可先将四个紧 $q_i$、四个势和截断域一起平移并按共同二幂缩小到这个球内；$Cq_i$ 仍为正，配对仍严格负。此时电极强度依这个固定实验决定。该项不要求四个输出磁源保持原来的支撑分离。

## 正外端的位置与电极成本

若每轴独立，先给每个 $g_i$ 指定稍大的开邻域 $O_i$。取 $\phi_i\in C_c^\infty(O_i)$、$\phi_i\ge0$、在 $\operatorname{supp}g_i$ 上为一，固定 $f_i=(2+\|Lg_i\|_\infty+\|g_i\|_\infty)\phi_i$。Newton 端点在 (1a) 中取 $e_i=g_i$、$0<\eta\le1$。由于 $q_i$ 在原支撑外非正，有
$$
            v_{i,M}=f_i-q_i\ge0,\qquad
            t_{i,M}=\frac1{\int v_{i,M} u_i}>0 .                    \tag{5}
$$
分母至少为 $\int g_i>0$；$\|v_{i,M}\|_{\mathcal A}\le\|f_i\|_{\mathcal A}+\|Lg_i\|_{\mathcal A}$。其 Gaussian 方差 $C(v_{i,M},v_{i,M})$ 也一致有界，来自 $C$ 的局部可积性与单位盒绝对和。于是非负核 $t_{i,M}|v_{i,M}\rangle\langle v_{i,M}|$ 的无量纲强度 $t_{i,M}C(v_{i,M},v_{i,M})$ 有与截断半径无关的上界。它准确把 $q_i$ 送到 $f_i$。若需要仅有乘法势，取 $W_i(x)=v_{i,M}(x)/u_i(x)$；分母光滑严格正，所以这是光滑非负紧势，同样给出精确等式。四个 $f_i$ 可在 $M$ 选取以前固定。

定强度的另一表述是令 $v_i=f_i-Lg_i\ge0$、$t_i=1/\int v_i g_i$，则 $f_i=(I+t_i|v_i\rangle\langle v_i|C)Lg_i$。$v_i$ 有可和空间尾。以 $\chi_M v_i$ 代替 $v_i$，保持同一有限 $t_i$。式 (4) 在 $\mathcal A$ 中直接给 $S_{i,M}f_i\to Lg_i$，因为 $\|Cq\|_\infty\le C\|q\|_{\mathcal A}$，所以涉及的两个标量双线性型也连续。所有这些逼近都可在达到严格负余量后停止。

## 横跨四窗的共同电极可以任意弱

还有一组源使 (1) 在任意先给的小正强度上成立。这个构造只用 $U_0$ 的非零性、原铁磁四线性界和正的尺度次数；电极是**横跨四窗**的一个磁平方。取非负紧光滑 $f$ 使 $u=U_0(f^4)>0$，$v=C(f,f)>0$。在四个固定相对构形的大立方体中分别均匀独立抽一个平移 $x_i$，每一立方体边长 $M$，相互横向距离在 $[cM,CM]$。置 $f_i=f(\cdot-x_i)$。取 $M$ 为充分大的二幂。每个独立平移的平均源 $\bar f_{i,M}$ 处处至多 $C M^{-3}$，支撑于 $Q_{C'M}$。齐次性和共同平移给
$$
                   U_0(\bar f_{i,M}^4)^{1/4}\le C M^{-p/2}.
$$
若 $U_0(f_{a_1},\ldots,f_{a_4})$ 至少有一个标签仅出现一次，先只平均这枚标签，再用四线性 Hölder，即有总均值至多 $C M^{-p/2}$。其余未全相同的模式只能是 $i,i,j,j$。由原铁磁双槽正性，
$$
 U_0(f_i^2 f_j^2)\le
       \sqrt{U_0(f_i^3 f_j)\,U_0(f_i f_j^3)} .
$$
再对平移用 Cauchy–Schwarz 即得同一估计。全部非纯模式数有限且各项非负，因此能选到一组确定平移，使这些模式的总和 $O(M^{-p/2})$。

令 $b=\sum_i f_i$，则 $C(f_i,b)=v+O(M^{-p})$、$C(b,b)=4v+O(M^{-p})$。在 (4) 写 $Sf_i=f_i-\lambda_i\sum_j f_j$，$\lambda_i=tC(f_i,b)/(1+t C(b,b))$。固定任意 $0<t\le1$ 后，$\lambda_i=\lambda+O(tM^{-p})$，$\lambda=t v/(1+4tv)\in(0,1/4)$。展开四槽，四个全部相同的标签给
$$
             -u\sum_{i=1}^4(1-\lambda_i)\prod_{j\ne i}\lambda_j .
$$
其余项的绝对值合计至多 $C M^{-p/2}$。故当 $M^{-p/2}\le c_f t^3$ 时，得到
$$
           U_0(Sf_1,Sf_2,Sf_3,Sf_4)\le -c_f t^3 .                 \tag{5a}
$$
这里四个外磁端处在四个相互分离的固定窗中，而电极的无量纲强度 $tC(b,b)\le C_f t$。若先指定该强度的任意正上限，先选 $t>0$ 足够小，再固定相应的 $M$ 和四个平移。此弱强度结论利用非局部秩一核。上节的乘法势严格有限，强度另由 (2) 控制。

## 真实磁平方软钉扎下的首阶符号

令 $X_R$ 为单份原方差规范磁化，$C_R$ 为它自己的二点。置 $\delta_R=-\kappa_{4,R}(F^4)\to0$，$U_R=-\kappa_{4,R}/\delta_R$。采用上文同一个固定的 $b,t$，用 $B_R=\exp[-tX_R(b)^2/2]\in(0,1]$ 对原态加权并归一。其分母至少为 $\exp[-t C_R(b,b)/2]$。在四个固定外端成立
$$
 \kappa_{4,R}^{B_R}(f_1,\ldots,f_4)
      =\kappa_{4,R}(S_R f_1,\ldots,S_R f_4)+O(\delta_R^{3/2}),
 \quad S_R f=f-\frac{t C_R(b,f)}{1+t C_R(b,b)}b .                  \tag{6}
$$
这在一份原模型上直接可测。按 (1) 选源后，沿无界尺度子列有 $\kappa_{4,R}^{B_R}(f_1,\ldots,f_4)\ge c\delta_R>0$。加权包含跨格点的负二次相互作用，软钉扎后的律不具有通常铁磁四端符号的自动保证。[另一种用许多原副本实现有限势的公式及有限图翻号例子](signed-overlap-electrode.md#任意强杀灭的实际反铁磁读数)

给出控制全部高阶项的理由。固定有限个非负紧磁源，记单副本线性组合为 $X_R(z)$，$z$ 可为复系数向量。对所有系数在 $[0,1]$ 的组合，Lee–Yang 乘积及单位盒四次上盖给零点倒数四次和 $O(\delta_R)$。所以对每个 $m\ge2$，$\kappa_{2m}(X_R(z)^{2m})/(2m)!$ 的绝对值在这个实立方体上至多 $(C\delta_R)^{m/2}$。这是 $\sum y_j^{-2m}\le(\sum y_j^{-4})^{m/2}$ 的直接结果。该量是系数向量的齐次多项式。在固定维数，从实立方体延到复单位多圆盘只多 $D^{2m}$，例如逐坐标作 Chebyshev 展开，系数由实区间上确界控制，基多项式在固定复圆盘的增长至多为次数的固定指数。再用齐次性及翻号奇阶为零，将所有 $m\ge3$ 的级数求和，得到
$$
 \log E e^{X_R(z)}
  =\tfrac12 C_R(z,z)+\tfrac1{24}\kappa_{4,R}(z^4)
       +O(\delta_R^{3/2}|z|^6),\qquad |z|\le c\delta_R^{-1/4}.       \tag{7}
$$
取足够小的固定 $c$。局部 Taylor 级数的绝对收敛给这片多圆盘的对数分支；也可用其指数与原整个磁母函数的解析唯一性验证。[首阶控制所用的原磁 Lee–Yang 零点](double-tag-vacuum-jump.md#保留宏观格臂所需的一对磁零点)

在带源软钉扎配分函数中取 $h=\sum h_i f_i$，用 $\xi\sim N(0,t)$ 的一维 Fourier 平均把权换为 $E_\xi E e^{X_R(h+i\xi b)}$。在 $|\xi|\le\delta_R^{-1/12}$ 上由 (7) 展开指数到四阶修正，积掉的误差为 $O(\delta_R^{3/2})$，因为 Gaussian 的任意固定矩可积。其余部分的原母函数绝对值由 $E e^{X_R(\operatorname{Re}h)}$ 上盖，固定复 $h_i$ 紧集上一致有界，而 Gaussian 尾超过所需的任意幂精度。原 Gaussian 二次积分的值在零的固定复邻域与零相隔，故可取对数。完成平方后 $\xi$ 的复均值是 $i\lambda_R C_R(h,b)$、协方差为 $\lambda_R=t/(1+t C_R(b,b))$。因此对数中的四阶修正恰为
$$
 \frac1{24}\!\left[
   \kappa_{4,R}((S_R h)^4)
       -6\lambda_R\kappa_{4,R}((S_R h)^2,b,b)
       +3\lambda_R^2\kappa_{4,R}(b^4)\right].
$$
对四个 $h_i$ 各取一导，后两项消失；统一解析余项允许 Cauchy 微分，这就证明 (6)。所有有限磁源先取每个 $R$ 的自由热力学极限。$C_R(b,f)\to C(b,f)$，所以用 $S$ 替 $S_R$ 的四阶误差是 $o(\delta_R)$。形成 $U_0$ 的凸平均只用逃向无穷的尺度，固定四槽上的 $U_R$ 一致有界。如果平均严格负，则可选无界尺度使实际值小于一个固定负数。这给上述单份翻号结论。

## 四份旋转磁化的正权与可见误差

取本单元的 $Y_i=\sum_a H_{ia}X_R^a$ 四轴 Hadamard 规范，四个原副本独立，$\sum_a\prod_{i=1}^4H_{ia}=-1/4$。对固定非负电极块 $b_i$ 和 $t_i>0$，真实一次测量的权为
$$
 D_R=\exp[-\tfrac12\sum_i t_iY_i(b_i)^2],\qquad
 P_R=\prod_iY_i(f_i).
$$
若取共同 $t,b$，$D_R$ 逐样本即为四份原副本各用上述单份 $B_R$ 的乘积。允许四轴各用自己的块时，(7) 可在四个独立原副本上相加，在四个独立 Hubbard 变量上完成平方。Gaussian 协方差在四轴间为零；第 $i$ 轴的外源均值变为 $S_{i,R}h_i$，其中 $S_{i,R}$ 即 (6) 用 $b_i,t_i$ 替换。四阶修正被内部配对所收缩的项最多含二次外源，四个不同外导数只留下四个均值。任意偶数枚轴的整体同时翻号，是原副本的带号置换；$D_R$ 保持这个对称性，故任意两个不同轴的二点精确为零。于是
$$
       \frac{E[D_R P_R]}{E D_R}
         =\frac{\delta_R}{4}
             U_R(S_{1,R}f_1,\ldots,S_{4,R}f_4)
                                      +O(\delta_R^{3/2}).            \tag{8}
$$
选择 (5) 的有限紧电极和原位外源，得某无界子列上 $E[D_R P_R]\le-c\delta_R$，因为 $ED_R$ 有统一正下界。对相同四个外端，条件于局部振幅记录 $r_i(x)=|Y_i(x)|$ 的真实符号平均则满足 $E[P_R\mid r]\ge0$，由原彩色等号图及站点四号约束逐记录成立。[原四磁荷的条件非负性](four-color-charge.md)

这给量化的可见性限制。任何只读 $r$ 的非负估计 $Z_R\in[0,1]$ 在同一列都满足
$$
  \|D_R-Z_R\|_2\ge c'\delta_R,\qquad
  E|D_R-Z_R|\ge \frac{c''\delta_R}{\log^2(e/\delta_R)} .            \tag{9}
$$
因为 $E[Z_R P_R]\ge0$，两读数的误差乘 $|P_R|$ 后的均值至少为 $c\delta_R$。原四磁源各有均匀次高斯尾，故 $P(|P_R|>x)\le C e^{-c\sqrt{x}}$。先用 Cauchy–Schwarz，再将这条尾积分截于 $C\log^2(e/E|D_R-Z_R|)$ 即得两式。特别可取 $Z_R=E[D_R\mid r]$。首阶矛盾需要对这类正权作比 (9) 更准的振幅恢复，或直接限制误差与同一 $P_R$ 的配对；单有平方场在先取尺度极限后的恢复并未给出所需速率。

在微观尺度，正的共同磁平方电极也的确可能破坏四端符号。取四枚独立公平自旋 $s_i$，以 $\exp[-t(\sum_i s_i)^2/2]$ 倾斜。写 $a=e^{-2t}$、$Z=6+8a+2a^4$。按总磁数 $0,\pm2,\pm4$ 的六、八、两种字直接相加，给任意 $i\ne j$ 的二点 $2(a^4-1)/Z$，四点为 $(6-8a+2a^4)/Z$。所以
$$
        \kappa_{4,t}(s_1,s_2,s_3,s_4)
           =8(1-a^2)^3(3+a^2)/Z^2>0,\qquad t>0.                    \tag{9a}
$$
临界无限自由态取四个相互距离趋无穷的格点，非空奇矩为零，二点趋零，四点由 Wick 上盖趋零，故四比特联合律趋于独立公平律。固定 $t>0$ 的权和分母连续，于是 (9a) 的严格翻号同样出现在真正原四个远格点上。(5a) 与 (8) 给的是方差规范宏观磁化的首阶信号。

## 用保留 Gaussian 正磁腿的有限组短程电极

一个远程秩一电极可以先在二点处失去振幅可见性。例如令 $b=f_X+f_Y$，两枚正窗为互相远移的同一个 $f$，$C(f_X,f_X)=C(f_Y,f_Y)=v$、$C(f_X,f_Y)=c_M\to0$。按共同磁平方软钉扎，Gaussian 的同轴跨窗二点成为 $c_M-t(v+c_M)^2/[1+2t(v+c_M)]$，若 $c_M<t(v^2-c_M^2)$ 它便为负。原 $E[Y_i(f_X)Y_i(f_Y)\mid r]$ 却由两枚标签的真实条件字符上盖于非负半轴。因此这种横跨远窗的秩一权甚至可能在零阶与任一正的振幅估计相距一个正常数。

当 $1<p<3/2$，负四端证人也可以只用有限个任意短程的小磁平方，并让相应的 Gaussian 协方差保有正磁腿。保持 (5) 的同一 $M$、同一 $q_i,u_i,f_i$，记 $v_i=f_i-q_i\ge0$ 和 $W_i^{\rm loc}=v_i/u_i$。对固定胞宽 $0<l<1$，取有限重叠的光滑非负单位分解 $\{\psi_{j,l}\}$，每枚直径至多 $C l$。写 $v_{ij}=v_i\psi_{j,l}$，只需保留有限个非零项。定义
$$
 K_{i,l}(x,y)=\sum_j
       \frac{v_{ij}(x)v_{ij}(y)}{\int v_{ij}u_i}.
$$
它是有限个非负秩一势的和，而且 $K_{i,l}u_i=v_i$，故对于每个 $l$ 都有 $(I+K_{i,l}C)^{-1}f_i=q_i$。分子可能接近 $v_i$ 的支撑边缘。为控制在那里很小的分母，对任意非负光滑紧 $d$ 使用 $\|d\|_\infty^2\le C\|D^3d\|_\infty\|d\|_1$。证明取有一、二阶消矩的光滑单位核，在尺度 $s$ 分成 $Cs^{-3}\|d\|_1+Cs^3\|D^3d\|_\infty$ 再优化。此处 $\|D^3v_{ij}\|_\infty\le C_{v_i}l^{-3}$，且 $u_i$ 在其支持附近有固定正下界。于是
$$
 0\le K_{i,l}(x,y)\le C_{\mathbf g,M}l^{-3}
              {\bf1}_{|x-y|\le C l}
       \le C'_{\mathbf g,M}l^\alpha J(x-y),\qquad
                 J(z)=c_{p}|z|^{-3-\alpha}.                         \tag{9b}
$$
任给 $\varepsilon>0$ 可先取 $l$ 使右端至多 $\varepsilon J$。对 $0<\varepsilon<1$，$L+K_{i,l}$ 的积分生成元有非负跳率 $J(x-y)-K_{i,l}(x,y)$，并另在 $x$ 处有非负杀灭率 $\int K_{i,l}(x,y)dy$，由展开 $\int K_{i,l}(x,y)u(y)dy$ 即见。因此每个正源自己的 Gaussian 预解磁势处处非负。逐轴的四个变换后源仍准确为给出严格负读数的那组 $q_i$。这项证人排除了由 Gaussian 两点已在零阶翻号所造成的解释。

短程极限也没有 Gaussian 似然的发散代价。对实测试 $\varphi$ 有
$$
 \langle\varphi,(W_i^{\rm loc}-K_{i,l})\varphi\rangle
   =\sum_j\left(\int v_{ij}u_i\right)
       \operatorname{Var}_{\nu_{ij}}(\varphi/u_i),\qquad
       d\nu_{ij}=\frac{v_{ij}u_i\,dx}{\int v_{ij}u_i}.             \tag{9c}
$$
所以 $0\le K_{i,l}\le W_i^{\rm loc}$ 为算符型上盖。对光滑测试右边在固定紧域由其振荡模趋零，继而在 $L^2$ 强算符拓扑收敛。令 $A_i=C^{1/2}W_i^{\rm loc}C^{1/2}$、$A_{i,l}=C^{1/2}K_{i,l}C^{1/2}$。这里的局部插入可从稠密的穿孔 Fourier 测试定义，因 $\sqrt{W_i^{\rm loc}}\,C\,\sqrt{W_i^{\rm loc}}$ 有有界算符范数而连续延拓。$2p<3$ 又使后一核 Hilbert–Schmidt，故具有相同非零谱的 $A_i$ 也是 Hilbert–Schmidt。式 (9c) 给 $0\le A_i-A_{i,l}\le A_i$ 和强收敛到零，因而 $\|A_i-A_{i,l}\|_{\rm HS}\to0$。例如用 $A_i$ 的有限谱截断及型上盖先得算符范数趋零，再将特征值逐项以上盖 $s_n(A_i)$ 作平方和支配收敛。

就一份 Gaussian 磁场而言，有限秩电极的中心化二次型在均方趋于 $\int W_i^{\rm loc}:\!\Phi_i^2\!:$，由二阶混沌的 Hilbert–Schmidt 等距性得到。其负半指数除以自身期望后在每个固定 $L^s$（$1\le s<\infty$）趋于局部 Wick 平方的相同正似然。确实，若 $\lambda_n$ 为 $A_{i,l}$ 的非零特征值，均值一的正似然的 $s$ 次矩为
$$
     \prod_n\frac{(1+\lambda_n)^{s/2}}{(1+s\lambda_n)^{1/2}}
             \le \exp\!\left(C_s\sum_n\lambda_n^2\right).
$$
对于中心化后、尚未归一的负半指数，其矩也由相同型的平方谱和上盖；结合均方收敛，以更高的固定矩给均匀可积性即可传到所述 $L^s$ 极限。

把每轴的全部短程电极放回原四副本试验，记其未归一正权为 $D_{l,R}$。对任一先固定的 $l$，用有限多维 Hubbard 积分和 (7) 即得 (8) 的同一结论，格点 $S_{i,l,R}f_i\to q_i$。在先前已经选好的同一列，无论 $l$ 有多小，只要固定后再取 $R\to\infty$，总有
$$
 \limsup_{R}\frac{E[D_{l,R}P_R]}{\delta_R E D_{l,R}}\le -c<0 .     \tag{9d}
$$
常数来自同一个 $U_R(q_1,\ldots,q_4)$ 的负余量。每个 $l$ 的余项可依电极数，(9d) 不要求先在格点上取 $l\downarrow0$。因此，均值一的原正似然 $D_{l,R}/ED_{l,R}$ 与任一非负振幅估计的 $L^2$ 距离除以 $\delta_R$，在该列取下极限后仍有与 $l$ 无关的正下界。沿上述先后极限，该正似然在每个固定 $L^s$ 的预算由 Gaussian 行列式上界支付；缺口在首阶的同一四端配对。

## 只有无迹乘法势时的边界

本节取 $1<p<3/2$。若四个乘法势只允许 $\sum_iW_i(x)=0$，各单轴 Schrödinger 预解取保持正性的稳定范围，前面的全截肢逼近不再直接成立。在所有 $g_i$ 支撑外的一枚固定小球，$Lg_i\le-c<0$。若 $q_i\to Lg_i$ 于 $\mathcal A$，则 $Cq_i\to g_i=0$ 一致，而 $q_i=(I+W_i C)^{-1}f_i$、$f_i\ge0$ 保证 $Cq_i=(L+W_i)^{-1}f_i\ge0$。由 $f_i=q_i+W_i Cq_i$，在此球上每个 $W_i$ 都必须趋向正无穷。

这个限制还适用于有快速振荡的弱逼近。令 $u_i=(L+W_i)^{-1}f_i>0$，$\Sigma=\sum_i W_i$。对实 $\varphi\in C_c^\infty$，写 $J(x-y)=c|x-y|^{-3-\alpha}$ 和 $\mathcal E(\varphi,\varphi)=\frac12\iint(\varphi(x)-\varphi(y))^2J(x-y)dxdy$。由分数 Dirichlet 型的展开，逐条腿有地态恒等式
$$
 \mathcal E(\varphi,\varphi)-\int\frac{Lu_i}{u_i}\varphi^2
  =\frac12\iint u_i(x)u_i(y)
       \left(\frac{\varphi(x)}{u_i(x)}-\frac{\varphi(y)}{u_i(y)}\right)^2
                                      J(x-y)\,dx\,dy .
$$
可先对截去对角的对称核作恒等变形，再用局部光滑、紧支撑与 $Lu_i=f_i-W_i u_i$ 传到极限。对任意两枚正距有界球 $A,B$，令 $\varphi$ 支撑在 $B$ 内。由于 $\sum_i Lu_i/u_i=\sum_i f_i/u_i-\Sigma\ge-\Sigma$，这四个非负右端的总和至多 $4\mathcal E(\varphi,\varphi)+\int\Sigma\varphi^2$。对第 $i$ 项保留 $B\times A$ 及对称部分，再在 $B$ 用 Cauchy–Schwarz，得到
$$
 \inf_{B\times A}J(x-y)\left(\int_B|\varphi|\right)^2
                    \frac{\int_Au_i}{\int_B u_i}
      \le 4\mathcal E(\varphi,\varphi)+\int\Sigma\varphi^2 .        \tag{10}
$$
故若标量迹在 $B$ 中这枚固定测试上的费用有共同上界，任一轴有正质量留在 $A$ 就迫使固定份额也留在 $B$。在弱测度拓扑下同样不能以无迹势把非零正势收缩成有界支撑的 $g_i$：取 $A$ 在正区、$B$ 在支撑外，并各留固定余量即可。(10) 直接给出了若要打破这一限制，标量迹必须在哪一处付费。

一个具体的四线性比较是 $U_\mathrm{tr}(\mathbf q)=\int dx\,\sum_i q_i\prod_{j\ne i}Cq_j$，最初取紧光滑源。令 $u_i=Cq_i$，对上述无迹势有 $U_\mathrm{tr}(\mathbf q)=\int\sum_i f_i\prod_{j\ne i}u_j\ge0$。然而其完全截肢在 $g_1$ 与 $g_2=g_3=g_4$ 分离时严格负，来自 $Lg_1$ 在后三势的支撑上的负尾。这个比较核的次数是 $-3p$，本题首阶核的次数为 $-2p$。它说明从无迹调节升到完整截肢需要使用额外信息，同时没有裁决加上准确齐次性的无迹命题。
