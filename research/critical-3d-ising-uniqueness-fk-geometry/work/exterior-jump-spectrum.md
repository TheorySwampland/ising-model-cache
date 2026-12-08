# 小球外部条件均值读出高斯切线的精度谱

考虑一条实际最近邻临界磁化场的高斯收敛列。这里对其平稳高斯场 $X$ 采用如下明确的谱假设：对普通 Lebesgue 频率有协方差 Fourier 乘子 $C(|\xi|^2)$，其中
\[
 C(s)=c_\infty+\frac{c_0}{s}+\int_{(0,\infty)}\frac{\rho(dt)}{s+t},
 \qquad c_\infty,c_0\ge0,\quad
 \int (1+t)^{-1}\rho(dt)<\infty .                                        \tag{1}
\]
假定 $C$ 非零，且 Fourier 谱在 $\xi=0$ 没有附加的空间常数随机模。$c_0/s$ 是通常的无质量传播子，$c_\infty$ 是空间接触项。这个类允许不同质量和不同长度尺度共存。下面的两球条件均值计算不要求协方差有齐次指数。

Stieltjes 函数的倒数定理给唯一表示
\[
 \psi(s)=1/C(s)=a+bs+\int_{(0,\infty)}\frac{s}{s+t}\,\nu(dt),\qquad
 a,b\ge0,\quad\int(1+t)^{-1}\nu(dt)<\infty .                              \tag{2}
\]
$\nu$ 是精度的表示测度，通常与磁场协方差的质量测度 $\rho$ 不同。为得到它以空间距离表示的形式，取 $(-\Delta+t)^{-1}$ 的三维核 $e^{-\sqrt t |z|}/(4\pi|z|)$，代入 $s/(s+t)=1-t/(s+t)$。由于此核乘 $t$ 后积分为一，精度的能量就是局部项 $a\|u\|_2^2+b\|\nabla u\|_2^2$ 加
\[
 \tfrac12\iint (u(x)-u(y))^2j(|x-y|)\,dx\,dy,\qquad
 j(r)=\frac1{4\pi r}\int t e^{-\sqrt t r}\,\nu(dt) .                       \tag{3}
\]
对光滑紧支测试先用有限截断的 $\nu$ 计算，再以单调收敛去截断。$r>0$ 时 $j$ 有限连续；$\nu\ne0$ 时处处严格正。其完全拉普拉斯变换在 $r>0$ 的紧区间允许微分，所以 $j$ 在正半轴实解析。[Stieltjes 与完全 Bernstein 函数的倒数定理，定理 7.3](https://doi.org/10.1515/9783110269338)

## 给定固定外部距离时缩小两个球

固定 $x\ne y$，$r=|x-y|$，取 $A=B(x,\epsilon)$、$B=B(y,\epsilon)$。以 $G_U$ 表示精度能量限制到支撑在 $\overline U$ 的零延拓函数后的逆。它正性保持，因为取绝对值不增能量。对这两个球、其并及固定较大的保护域，受限能量有统一的正 $L^2$ 下界。事实上，对支撑体积有上界的 $u$，$|\widehat u|\le C\|u\|_2$，故一个固定足够小的频率球至多承载一半 $L^2$ 质量；其外的 $\psi(|\xi|^2)$ 有正常下界。若从齐次能量完备化出发，(1) 在零频可积；能量空间函数的低频部分由 Fourier Cauchy–Schwarz 控制为有界函数，高频部分属于 $L^2$，故有限支撑的能量函数仍属 $L^2$。能量支撑条件与给定全部球外连续场后的高斯正交补一致，见[两球外部条件均值](disconnected-domain-response.md)。

取任意非零非负光滑窗 $f_\epsilon,g_\epsilon$ 分别支撑于两球，令
\[
 T_U=\langle1,G_U1\rangle,\quad
 m_A(f_\epsilon)=\langle1,G_A f_\epsilon\rangle,\quad
 m_B(g_\epsilon)=\langle1,G_B g_\epsilon\rangle .
\]
它们均为正，且 $T_U\le C|U|$。单球的 $m_U(h)$ 由场的单球条件协方差给出：在 $U$ 内把常数一用有界光滑窗在 $L^2(U)$ 逼近，再与 $h$ 作条件配对即可。以下推导使用这一标定；若磁场归一化改变，协方差的倍数和精度的倒数倍数相应保留。

令 $\Gamma_\epsilon(f_\epsilon,g_\epsilon)$ 为给定两球整个外部连续场后球间的条件协方差。对两个受限能量分量，非对角精度恰为 $-J,-J^*$，$J(u,v)=j(|u-v|)$；局部项对分离支撑的测试为零。能量分量可用光滑空间截断分开：乘截断对局部梯度连续，对跳项用 $\int(1\wedge|z|^2)j(|z|)dz<\infty$；后者由 (3) 中各 Yukawa 概率核的截断二阶矩至多 $C/(1+t)$ 得到。若 $\nu=0$，两球残余协方差恰为零。若 $\nu\ne0$，在 $A\times B$ 写 $m_\epsilon=\inf J$、$M_\epsilon=\sup J$。反复代入 $u_A=G_AJu_B$、$u_B=G_B(g_\epsilon+J^*u_A)$。小球时 $\|G_A\|\|G_B\|\|J\|^2\to0$，因为 $\|J\|\le M_\epsilon\sqrt{|A||B|}$。第一项由 $m_\epsilon m_A(f_\epsilon)m_B(g_\epsilon)$ 从下控制；上界中每次跨隙可将 $J$ 以常核 $M_\epsilon$ 代替，因为全部单球逆保持正性。每添加一轮往返，常核给出的上界多一个因子 $M_\epsilon^2 T_A T_B$。于是
\[
 m_\epsilon\le
 \frac{\Gamma_\epsilon(f_\epsilon,g_\epsilon)}
      {m_A(f_\epsilon)m_B(g_\epsilon)}
 \le\frac{M_\epsilon}{1-M_\epsilon^2 T_A T_B}.
\]
连续性给
\[
 \lim_{\epsilon\downarrow0}
 \frac{\Gamma_\epsilon(f_\epsilon,g_\epsilon)}
      {m_A(f_\epsilon)m_B(g_\epsilon)}=j(r).                               \tag{4}
\]
窗可随球缩小任意变化，只需保持上述正性和支撑。这里先对每个固定球对沿实际格距列取极限，再缩球。

## 在原格分隔面中定位非局部谱

对每个固定球对，最近邻原格在给定所有外部自旋后给出内部条件独立。因而 $\Gamma_\epsilon$ 恰等于两个原外部条件均值在扣去全部连续外部场预测后剩下的交叉协方差，甚至在给定该连续外部场后仍几乎必然取这个确定值。证明是[两球条件恒等式 (5)](disconnected-domain-response.md)，只用高斯性来识别右端的确定条件协方差。故用单球协方差定标，这些原格剩余量随两球缩小逐个给出 $j(r)$。

由 (3)，$4\pi rj(r)$ 是 $t\nu(dt)$ 在 $t\mapsto\sqrt t$ 下推前的 Laplace 变换。所有正 $r$ 上的值唯一确定该测度：用任意 $r_0>0$ 对它指数倾斜即得有限测度，再用有限测度 Laplace 变换的唯一性。因 $t>0$，也恢复 $\nu$。局部系数 $a,b$ 可另由两个不同正频率的 $C(s)$ 值定标：从 $1/C(s)$ 扣除已经恢复的积分项，剩下仿射函数 $a+bs$。若只使用跨隙核，其为零恰好等价于 $\psi(s)=a+bs$；在无空间接触项的 (1) 类中，这时只剩一枚通常的有质量或无质量自由传播子。若允许接触项，常数协方差也在这个零核分支。原模型能否在候选高斯切线上排除 (4) 描述的微观外部残余、或使这些量全格距唯一，仍需原格估计。

## 只留下一个小球时仍有遗漏

给定原格单球 $A_R$ 以外的所有自旋，记窗磁化的条件均值为 $M_{A,R}$。它实际只依赖紧贴 $A_R$ 的一层外部格点，因为耦合仅连最近邻。因此从单球的外部再移除另一个正距球 $B_R$，不改变该原条件均值。令 $P_A=\mathbb E[X(f)\mid X|_{\mathbb R^3\setminus\overline A}]$，允许预测者观察整个球 $B$。在联合切线上，$H_A=M_A-P_A$ 与单球外连续场的所有平方可积函数正交。下述下界适用于每一个这种联合切线。

对称放置同样大小的两球并反射测试窗，使 $V=\mathbb E H_A^2=\mathbb E H_B^2$，$m=m_A(f)=m_B(g)$。为使第一个原格球固定在原点，可把第二球的中心取为最邻近 $Ry$ 的整点，以格点反演加整平移保证各半径完全对称。对每个固定宏观外测试，这一 $O(1/R)$ 移动仍保证其充分晚时属于所需外部。令 $e_A=X(f)-P_A$ 及 $e_B=X(g)-P_B$；在高斯一阶空间的能量表示中它们对应 $G_A f$ 和 $G_Bg$ 的零延拓。因此
\[
 \mathbb E e_Ae_B=-d,\qquad d=\langle G_Af,JG_Bg\rangle>0.
\]
又 $e_A$ 正交于 $X(g)$，$e_B$ 正交于 $X(f)$。结合原格条件独立，$\mathbb E M_AM_B=\mathbb E X(f)X(g)=\mathbb E P_AP_B+d$。其中 $P_B$ 扣去其在 $A$ 外连续场上的投影后，能量空间表示是 $G_AJG_Bg$：确实 $X(g)$ 完全在 $A$ 外，$e_B$ 的能量表示在 $A$ 内的精度源为 $-JG_Bg$。这个剩余量的标准差 $s=\|G_A^{1/2}JG_Bg\|_2\le M_\epsilon m\sqrt{T_A}$，用的是 $0\le JG_Bg\le M_\epsilon m$ 与 $G_A$ 保持正性。交换球得同样估计。展开 $M_A=P_A+H_A$，利用 $H_A,H_B$ 的上述投影正交性，遂有
\[
 d\le V+2s\sqrt V,\qquad
 \frac V{m^2}\ge
 \left(\sqrt{m_\epsilon+M_\epsilon^2T_A}
               -M_\epsilon\sqrt{T_A}\right)^2.                              \tag{5}
\]
最后用了 $d\ge m_\epsilon m^2$。所以即使观察单球自己的整份连续外部，在每个固定尺寸上仍有严格正的均方误差下界。

更进一步，对任一固定球心距离 $r>0$，(5) 给 $\liminf_{\epsilon\downarrow0}V/m^2\ge j(r)$。左端是一个球单独的量：每个单球联合聚点均可进一步加入任一个给定距离的第二球并提取子列，保持第一球边际。若 $\nu\ne0$，从含正 $t\nu(dt)$ 质量的一个紧子区间即得 $j(r)\ge c/r$ 对充分小的 $r>0$ 成立。故任意单球聚点的遗漏均满足
\[
                  V/m_A(f_\epsilon)^2\longrightarrow\infty
                   \qquad(\epsilon\downarrow0).
\]
分母是单球协方差的积分平方。这里的发散指相对这个标定的比值；对固定高度的缩小测试窗，绝对误差仍可趋零。
