# 单自旋磁谱的热端与同一频率的四点响应

取三维最近邻 Ising 原无限自由态，$c=\beta_c$，$u_R=\sum_{Q_R}G_c$，$v=\chi(\beta)$，$\xi_\beta$ 为轴向指数关联长度。先确定单位易感率温窗与真正亚临界质量的关系，再为[磁谱滤波 (6)](covariance-spectrum.md)构造可在同一半径、同一横向动量上比较的热端。下文的一倍率条件指某固定二幂 $K>1$ 满足 $\liminf_R u_{KR}/u_R>K^{3/2}$。

## 单位温窗里的指数长度

对所有原半径 $R\to\infty$，每个固定 $0<T<\infty$ 和任意 $0<t=(c-\beta)u_R\le T$，一致有

$$
             V:=v/u_R\longrightarrow\infty,\qquad
             \xi_\beta/R\ \ge c_0\sqrt{V}\longrightarrow\infty .       \tag{1}
$$

确实，由近根电流相通及易感率热微分，原模型已有 $\lim_{\beta\uparrow c}(c-\beta)v=\infty$。故 $V\ge(c-\beta)v/T$。轴向正转移的前段磁腿上盖给 $v\le C u_{\lceil\xi_\beta\rceil}$，所以最后的长度大于 $R$。再用滑动红外 $u_s/u_R\le C(s/R)^2$ 即得 (1)。这同时适用于库仑窗和曲率窗，无需让两种尺度重合。[原亚临界易感率的严格改进 (2)](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md) · [无对数的原长度比较 (1)–(2)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

例如固定横动量 $u/R$、$u=(1/4,1/4)$ 时，$|u|\xi_\beta/R\to\infty$。固定 $\beta$ 的 Ornstein–Zernike 渐近先送法向层距到无穷，在横动量零处识别底部极点。式 (1) 把所需的观测长度 $R$ 放在指数长度以内，横动量以质量为单位还趋于无穷。直接搬用固定温度下的极点余量，没有同一尺度的精度保证。[固定温度的真实极点及留数 (1)–(2)](../../critical-3d-ising-free-tangent/work/massive-pole-weight.md)

## 同一切核在所有相对频率的下盖

若 $6/5\le p_*\le3/2$ 且一倍率条件失败，给定 $3/4\le\theta\le(3-p_*)/2$，可将原滤波判据的半径选成一列使

$$
                        F(s)/F(1)\ge s^{-\theta}\qquad (0<s<\infty) .  \tag{2}
$$

特别这一枚切核同时给 $\mathbb EX=\theta$、$\operatorname{Var}X\ge\theta(1-\theta)/2$。前一等式和后一不等式由 $\log F(e^t)-\log F(1)+\theta t$ 在零点取极小及 [Stieltjes 导数公式](covariance-spectrum.md) 得出。这个极小点还排除了有正质量隙的切核，且在两端频率上都给出显式约束。

令 $g(t)=\widehat G_c(2^{-t}(1,1,1)/\sqrt3)$，$w(t)=\log_2 g(t)-2\theta t$。原二点紧性给 $g(t)\asymp u_{\lfloor 2^t\rfloor}$，每个长度为一的区间上 $w$ 的振幅一致有界。先取 $3/2<2\theta<3-p_*$。固定倍率失败意味着对每个正整数 $m$ 有任意晚的 $t$ 满足 $w(t+m)-w(t)\le-(2\theta-3/2)m+O(1)$，常数独立于 $m$。这由失败条件先对 $K=2^m$ 选真实整数 $R$，再用统一的 $g$ 与 $u$ 可比得到。另一方面 $\limsup_{s\to\infty}w(s)/s=3-p_*-2\theta>0$。在刚选 $t+m$ 之后再取 $t'$ 使 $w(t')>w(t)+m$。取 $[t,t']$ 上 $w$ 的极小点 $\tau$，它与两个端点的距离均趋于无穷，因一侧至少降 $(2\theta-3/2)m-O(1)$，另一侧至少升 $m$。对每个固定实 $h$ 最终有 $g(\tau+h)/g(\tau)\ge2^{2\theta h}$。沿 $R=\lfloor2^\tau\rfloor$ 抽切向，令 $s=2^{-2h}$ 即得 (2)。两个端点 $\theta$ 均可由严格内点趋近，紧性与对角选择保持全部正有理 $s$，再用连续性。

若 $p_*=3/2$，原点态临界下盖给 $\log_2 u_{2^t}=\tfrac32 t+o(t)$，从而在 $\theta=3/4$ 有 $w(t)=o(t)$。固定 $\epsilon>0$ 与晚中心 $N$，在 $t\ge0$ 最小化 $w(t)+\epsilon|t-N|$。当 $N\to\infty$，极小点趋于无穷，且其两侧固定距离上的 $w$ 降幅均至多 $\epsilon|h|$。再对角送 $\epsilon\downarrow0$ 即得 (2)。[端点的原尺度增长及双向记录](../../critical-3d-ising-free-tangent/work/joint-record-amputation.md)

写 $X\in[0,1]$ 为以 $F(1)$ 倾斜的极限滤波变量，$F(s)/F(1)=\mathbb E[1+(s-1)X]^{-1}$。式 (2) 迫使所有尺度的两端谱权满足

$$
 \begin{aligned}
 \Pr(X>1-\epsilon)&\ge 2^{-1/\theta}\epsilon^{(1-\theta)/\theta},\\
 \Pr(X<\epsilon)&\ge \tfrac12(\epsilon/2)^{\theta/(1-\theta)}
                    \qquad(0<\epsilon<1).
 \end{aligned}                                                        \tag{3}
$$

第一式取 $s=(\epsilon/2)^{1/\theta}$，在补集上 resolvent 至多 $1/\epsilon$，全体至多 $1/s$。第二式取 $s=(2/\epsilon)^{1/(1-\theta)}$，在补集上 resolvent 至多 $1/(s\epsilon)=s^{-\theta}/2$，全体至多一。两者的严格区间可把下界作为原格概率的下极限。它们对 (1) 的任意固定温窗在**同一列** $R$ 上成立，依据是该窗中实空间协方差的局部质量损失 $o(u_R)$ 及纤维滤波分布的唯一性。[原格滤波与热窗的点值传递](covariance-spectrum.md) · [热窗稳定 (1)](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md)

## 用真实易感率确定可比较的热端

以下在 (2) 的同一列上取

$$
  H=\frac{u_R}{R^{3/2}},\quad
  P=R^{-1/2}\sum_{j\le R}(j+2)G_c(je_1),\quad
  L=1+H(1+P),\quad B_R=\sum_{Q_R}G_c^2.
$$

固定充分小的 $\eta>0$。以实际易感率唯一确定热端 $\beta_h$，令 $v_h=\eta u_R/L^2$。它满足 $v_h\to\infty$，且对 $t_h=(c-\beta_h)u_R$ 有

$$
              t_h\longrightarrow\infty,\qquad
              t_h\le C\eta^{-1} B_R L^2 .                            \tag{4}
$$

确实取 $1<q<p_*$，$q<3/2$。临界幂上盖给 $u_R\le C_q R^{3-q},\ 1+P\le C_q R^{3/2-q}$，所以 $u_R/L^2\gtrsim_q\min(u_R,R^{3q-3})\to\infty$。若 $t_h$ 有界则与 (1) 矛盾。对 $V=v/u_R\le1$，同温热微分的原估计给 $tV\le C B_R$，代入 $V_h=\eta/L^2$ 得上界。定义 $r=\xi_h/R$，锐长度内 Duminil-Copin–Panis 点态下盖已有

$$
               r\le C[(V_hH)^{2/3}+\sqrt{V_hH(P+V_hH)}] .
$$

由 $H\lesssim P$、$L\ge 1+H$、$L\ge HP$ 得

$$
             \frac{r^4}{V_h}\le C\big[V_h^{5/3}H^{8/3}
                    +V_h H^2 P^2+V_h^3 H^4\big]\le C'\eta .         \tag{5}
$$

三项分别使用 $L^{10/3}\ge H^{8/3}$、$L^2\ge H^2P^2$ 和 $L^6\ge H^4$。特别 $r\le C\sqrt\eta$，故 $\eta$ 可预先取小使热端低动量谱稳定。[真实热钟与长度比较 (3)–(5)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

## 哪一项物理热响应必须扩展磁谱

仍取 $k_R(s)=(u/R,\,2\arcsin(\sqrt{s}/(2R)))$ 与 $b=7/8$；记 $g_\beta(s)=\widehat G_\beta(k_R(s))$、$Q_\beta(s)=1/g_\beta(s)$。按 $b$ 的单自旋磁权倾斜，从真实正转移得到精确恒等式

$$
          -\tfrac12\partial_s^2 Q_\beta(b)=Q_\beta(b)
                                            \operatorname{Var}_\beta X_R,
 \quad X_R=\big[b+2R^2(\cosh E-1)\big]^{-1}.                         \tag{6}
$$

这是原磁谱变换 $g_\beta(b+h)/g_\beta(b)=\mathbb E_\beta(1+hX_R)^{-1}$ 在 $h=0$ 的二阶式。每个亚临界横向纤维的时间转移能量 $E\ge1/\xi_\beta$：其各层矩的绝对值至多零横动量处的正层和，而该层和的指数率正是轴质量，亦可用轴向上盖逐平面求和保留同一指数率。热端因而有 $X_R\le r^2$；二阶距 $\mathbb E_{G_{\beta_h}/v_h}|x|^2\le C(1+\xi_h)^2$ 与余弦下盖给 $g_{\beta_h}(b)\ge v_h/2$。由 (5) 得

$$
           0\le u_R Q_{\beta_h}(b)\operatorname{Var}_{\beta_h}X_R
                                                        \le C\eta.   \tag{7}
$$

这里保留了热端与临界端不同的磁谱绝对幅度。单独把热端的归一方差压低，不能控制以冷端逆传播子为单位的误差。

现取任一固定 $T>0$ 与冷端 $\beta_\ell=c-T/u_R$，并写

$$
 e_\beta(k)=
 \frac{\displaystyle\sum_x e^{ik\cdot x}\sum_{y,i}
            [-\kappa_{4,\beta}(\sigma_0,\sigma_x,\sigma_y,\sigma_{y+e_i})]}
      {\widehat G_\beta(k)^2}.
$$

原近邻 Gibbs 热微分给 $\partial_\beta Q_\beta(s)=\lambda(k_R(s))-6+e_\beta(k_R(s))$。格动能 $\lambda(k_R(s))$ 对 $s$ 精确仿射；各固定 $R$ 的闭亚临界温段可由指数衰减交换两次 $s$ 导数。这给出同一个物理量的原格收支

$$
 \begin{aligned}
 -\frac12\int_{\beta_h}^{\beta_\ell}\!
       \left.\partial_s^2 e_\beta(k_R(s))\right|_{s=b}\,d\beta
    &=Q_{\beta_\ell}(b)\operatorname{Var}_{\beta_\ell}X_R
       -Q_{\beta_h}(b)\operatorname{Var}_{\beta_h}X_R,\\[2mm]
 \liminf_R\
 \frac{-1}{2Q_c(b)}\int_{\beta_h}^{\beta_\ell}\!
       \left.\partial_s^2 e_\beta(k_R(s))\right|_{s=b}\,d\beta
    &\ge \frac{\theta(1-\theta)}2-C\eta .
 \end{aligned}                                                        \tag{8}
$$

最后一步用同一温窗的 $Q_{\beta_\ell}(b)/Q_c(b)\to1$、$Q_c(b)\asymp1/u_R$、(2) 和 (7)。被积项是两枚外磁端与一枚真正近邻键的四点，经真实磁谱倒数作了定标。在相同温度任一仿射逆谱单极点对 (6) 的贡献精确为零。每个实测 $R$ 的热宽由 (4) 决定，故带内某个亚临界实际温度有 $-\partial_s^2 e_\beta(k_R(s))|_{s=b}\ge c_{\theta,\eta}/(B_R L^2)$。在 $p_*=3/2$ 时 $B_RL^2=R^{o(1)}$，带与读数均按当前磁历史定价。[近邻键插入与真实热微分 (2)](../../critical-3d-ising-free-tangent/work/ym-propagator.md) · [条件于相邻两根分离的端点律 (1)–(3)](../../critical-3d-ising-free-tangent/work/massive-kinetic-clock.md)

原热端确实压低了同一滤波的宽度；从这个热端到有界 $t$ 冷窗，(8) 强制原相互作用积出常数量级的逆谱宽度。由于 $T$ 可取任意固定大数，任何有界 $t$ 温窗都不能承担这份净增量。

## 一次无导数的有源电流读数

同一温带还能给一个**有界、已扣除普通磁腿均值**的物理端点测试。固定 $a=1/8,\ b=7/8,\ d=31/8$ 三个法向参数，以 $k_j=k_R(j)$ 简写。用真实易感率 $w$ 作时钟，写 $g_j=\widehat G_{\beta(w)}(k_j)$，$A(w)=5/g_b-1/g_d-4/g_a$。取两条从最近邻根伸出的原磁腿，其独立自由外端和有向格步合为位移 $Z$，$S$ 表示两份附源电流在并图中分离。给定当前温度的磁二点，定义

$$
   f_w(z)=5\cos(k_b\cdot z)
    -(g_b/g_d)^2\cos(k_d\cdot z)-4(g_b/g_a)^2\cos(k_a\cdot z).
$$

三个频率共用同一横向转移，故 $0<g_b/g_d\le d/b$、$0<g_b/g_a\le1$，$\|f_w\|_\infty$ 有绝对上界。并且有准确关系

$$
 \mathbb E_w f_w(Z)=0,\qquad
             g_b^2 A'(w)=-\mathbb E_w[f_w(Z)\mid S] .               \tag{9}
$$

普通磁腿的 $\mathbb E_w\cos(k\cdot Z)=\varphi(k)(\widehat G_\beta(k)/w)^2$，其中 $\varphi=\sum_i\cos k_i/3$ 对所选 $s$ 仿射。三项消去它正好给零。求导则用真实热微分 $\partial_w\widehat G_{\beta(w)}(k)=\mathbb E_w[\cos(k\cdot Z)\mid S]$。[原磁腿的条件热时钟 (1)–(3)](../../critical-3d-ising-free-tangent/work/massive-kinetic-clock.md)

设 $T=1$。当 $\eta$ 取得依 $\theta$ 足够小，带内必有实际温度满足

$$
                 -\mathbb E_w[f_w(Z)\mid S]\ge
                                  \frac{c_{\theta,\eta}}{B_R^2 L^4}. \tag{10}
$$

确实，冷端由 (2) 有 $A(v_\ell)/Q_c(b)\ge 5-4^\theta-4^{1-\theta}-o(1)>0$。在热端 $X_R\le r^2$，同一滤波的 Schur 补给 $A(v_h)/Q_{\beta_h}(b)\le C\operatorname{Var}_{\beta_h}X_R$，常数对小 $r$ 一致，故由 (7) 有 $u_R A(v_h)\le C\eta$。从而 $A(v_\ell)-A(v_h)\ge c_\theta/u_R$。

在整个温段 $g_b\ge c v_h$。为见此，由 $r$ 小和亚临界端点二阶矩界，$\chi_R(\beta_h)\ge v_h/2$，升温度参数 $\beta$ 后由 GKS 保住实空间盒内的这份质量。坐标轴低频 $\widehat G_\beta(K e_3/R)\ge c_K\chi_R(\beta)$ 对每个固定 $K$ 成立，由正高斯空间窗及轴转移 Poisson 核的单调比值，近零处费用 $|p|^{-2}$ 在三维可积。再以足够大的固定 $K$ 使 $\|k_b\|_1\le K/R$，原动量比较给 $g_b\ge \widehat G_\beta(K e_3/R)-C/\beta$。因 $v_h\to\infty$，加性误差可吸收。[轴动量的磁质量下盖 (4b) 前的证明](../../critical-3d-ising-free-tangent/work/massive-momentum-window.md) · [正八分体的原动量比较，推论 5.5](https://arxiv.org/html/1912.07973v4#S5)

最后，$t_\ell=1$ 的同尺度温度上界给 $v_\ell/u_R\le C(B_R+H^4)\le C'B_R^2$。故对 (9) 从热端积到冷端，$\int dw/g_b^2\le C v_\ell/v_h^2\le C_\eta B_R^2 L^4/u_R$，与刚证的 $A$ 净增量比较即为 (10)。$p_*=3/2$ 时 (10) 为 $R^{-o(1)}$。它读的是同一真实温度、同一对端点、同一个有界函数在分离条件下的偏置，避免了对有源端点的无界位移矩取导。零外场原模型尚缺对此偏置或 (8) 的相反上盖，也尚缺把融合近邻键传到四根固定宏观磁腿的估计。

## 超长相关长度尾的端点检验

固定[第三阶有号滤波](kinetic-remainder.md)中的四个正频率和一个足够小的步长 $h$，沿其中的 $\theta=3/4$ 原曲率锚。消除从某一温度 $\beta(v)$ 到临界的**净**热积分，只需在这一个实际温度传递 $\mathcal L_hq$。有一个正的单窗试验，无需在整段取绝对值。写

$$
  w_R(z)=e^{-|z|_2^2/R^2},\qquad W_R(v)=\sum_z w_R(z)G_{\beta(v)}(z),\qquad
  W_R(\infty)=\sum_z w_R(z)G_c(z)\asymp u_R .
$$

按 (9) 中两条有源磁腿的相邻根分离事件 $S$ 定义 $p_R(w)=\mathbb E_w[w_R(Z)\mid S]$。原正热时钟给出

$$
 D_R(v):=1-\frac{W_R(v)}{W_R(\infty)}
       =\frac{1}{W_R(\infty)}\int_v^\infty p_R(w)\,dw .             \tag{11}
$$

确实，$W_R(1)=1$，其对真实易感率求导正是 $p_R$；积分后在临界端按 $G_\beta\uparrow G_c$ 取极限。$(1+\int_1^\infty p_R)/W_R(\infty)=1$，于是 (11) 是抽一枚高斯空间窗磁端对时，其相关性在给定易感率以后才建立的质量份额。

给定任意 $\varepsilon>0$，有固定 $\delta(h,\varepsilon)>0$，使上述尺度上 $D_R(v)\le\delta(h,\varepsilon)$ 蕴含

$$
          |\mathcal L_h(q_{\beta(v)}-q_c)|\le\varepsilon q_c(b)
          \qquad(R\text{ 充分大}).                                    \tag{12}
$$

为说明固定门槛的量词，有限个频率均在放缩正八分体某个紧集内，各 $g_\beta/U$ 有统一上界和局部 Lipschitz 界，$U=u_R$。上界由坐标单调、局部频率平均及 $G_\beta\le G_c$ 对 Schwartz 正包络的控制给出；Lipschitz 界由正转移 Poisson 核的各坐标对数导数在该紧集上一致有界。把每个频率在宽 $\tau$ 的小球用固定光滑核平均，只损 $C_h\tau$ 个 $U$ 单位。平滑后差值在 $Q_{MR}$ 内的绝对费用至多 $C e^{3M^2}D_R(v)U$，因为实空间差核逐项非负。外尾至多 $C_{\tau,N}M^{-N}U$，来自平滑核的 Schwartz 衰减与共同的多项式质量界。先选 $\tau$、$M$，再选上述 $\delta$，即可使四个频率的差均小于任意预定的 $U$ 比例。$g_c\asymp_h U$ 使取倒数及固定线性组合保留所需精度。尤其可取 $\varepsilon<3/2048$；不必把 (11) 的每个正尾都做到 $o(1)$。

当 $L=1+H(1+P)$ 在这些锚上有界，易感率钟和长度钟对这个**两次取限**的问题可以互换。事实上 $v=A U$ 的温度由长度比较给 $\xi/R\le C_L(1+A)$，反向用 (1) 证明中的原格不等式得 $v/U\le C(1+\xi/R)^2$。由于 (11) 随 $v$ 非增，下列两项等价：

$$
 \lim_{A\to\infty}\limsup_R D_R(AU)=0,\qquad
 \lim_{A\to\infty}\limsup_R
       \sup_{\xi_\beta\ge AR}D_R(\chi(\beta))=0.                    \tag{13}
$$

具体地，长 $\xi/R$ 迫使 $v/U$ 大；足够大的 $v/U$ 也迫使 $\xi/R$ 大。若证得左式，在 (12) 的固定精度下就可先取一个**固定** $A$ 和 $\beta(AU)$ 作冷端，此端之前 $\xi/R\le C_L(1+A)$；这与平滑内部磁槽的固定长度截断次序兼容。一个允许非均匀易感率速度的充分输入是，某 $\gamma>0$、$A_0,C<\infty$ 使全部晚锚与 $V\ge A_0$ 满足

$$
        \int_{VU}^{2VU}\mathbb E_w[w_R(Z)\mid S]\,dw
                                        \le C\,U\,V^{-\gamma}.       \tag{14}
$$

对以 $V,2V,\ldots$ 为下端的区间求和即得 (13)。这里按**已分离的真实两根**抽取外端，只需证其落回当前窗的易感率累计质量。特别 $p_R(w)\le C(U/w)^{1+\gamma}$ 足够。原来的 $\Pr_w(S)\to0$ 单独不能上盖此条件概率。若只求 (12) 的固定门槛，对相应 $A$ 将 (11) 的未归一尾上盖到 $\delta(h,\varepsilon)W_R(\infty)$ 也足够。

在一般锚上，原有热窗可以无条件吃掉更远的一端。由 $t\le C[B_R/V+H^2/\sqrt V]$（$V=v/U\ge1$）和原窗稳定，对每个固定 $T\ge1$，只要 $V\ge\max(1,B_R/T+H^4/T^2)$，便有 $t\le C'T$，因而 (12) 的左端为 $o(q_c(b))$。可按原窗的次序取一枚慢发散的 $T_R$，同时使此端点仍匹配。相应长度上界是 $C[(VH)^{2/3}+\sqrt{VHP}+VH]R$。在 $p_*=3/2$ 时 $B_R,H,P=R^{o(1)}$，所以 $\xi\ge R^{1+\epsilon}$ 的尾对每个固定 $\epsilon>0$ 已在可匹配的一侧。这项推论把剩余差额局限于次幂长尾；它未让 $A_R$ 以支付平滑误差所要求的任意慢速率增大。[真实长度及温度上盖 (3)–(5)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md) · [有界热窗与慢对角](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md)

还有一项仅在 $L\le L_0$ 的原曲率锚上的实际长尾下盖。沿任意 $\xi_\beta/R\to\infty$，对每个固定 $s>0$，

$$
          \liminf_R \frac{sR^3}{u_R}G_\beta(\lfloor sR\rfloor e_1)
                    \ge c/L_0 .                                      \tag{15}
$$

常数与 $s$ 无关。为证，$P$ 在这些锚上必趋无穷，否则沿 $P$ 有界的进一步子列，原临界切核已由厚壳筛分确定为无质量 GFF，滤波均值为一，与 $\theta=3/4$ 矛盾。故 $H\to0$。令 $J_r=\sum_{j\le r}(j+2)G_c(je_1)$。对任意固定 $a>0$ 有 $J_{\lfloor aR\rfloor}/J_R\to1$，因为两半径之间的差至多 $C_a u_R/R$ 而 $H/P\to0$。在 $\lfloor sR\rfloor$ 处，实际亚临界锐长度以内的 Duminil-Copin–Panis 下界以 $C[\chi_{4sR}(\beta)+sR J_{4sR}(\beta)]$ 为分母。第一项相对于 $sR J_R$ 趋零，由 $\chi_{4sR}(\beta)\le C_s u_R$；第二项至多 $(1+o_s(1))sR J_R$。因 $u_R J_R/R^2=HP\le L_0$ 得 (15)。MMS 及轴向单调性经有限分壳还给每一个相应的亚临界距离测度聚点在穿孔空间下盖 $(c'/L_0)|z|^{-1}dz$。此为实空间正测度比较，未要求变温切向的旋转不变性。它排除这个子类中宏观传播整体消失，剩余的谱权或接触质量仍可改变四频曲率。[厚壳筛分与临界有限费用的式 (5)–(7)](../../critical-3d-ising-lorentzian/work/gaussian-scale-orbit.md) · [亚临界锐长度内点态下界，定理 1.3](https://arxiv.org/html/2404.05700v2#S1)

## 两个长度能否代替原热端位置律

有一个在**每个给定锚**都能选择温度的条件性原模型检验。若旧稿的热传输下界达到等号，它证明 $p_*=6/5$，对全体 $R,v$ 有 $u_R=R^{9/5+o(1)}$、$\xi_{\beta(v)}=v^{13/18+o(1)}$。此时任取 $18/13<a<9/5$，在每个原曲率半径取 $v=R^a$。则 $\xi/R=R^{13a/18-1+o(1)}\to\infty$，四个固定频率却都满足 $g_\beta/g_c\le C v/u_R\to0$。因此，欲仅凭 $\xi/R\to\infty$ 普遍传递原结构因子的相对振幅，须先排除这个未决等号分支。这里的振幅比较本身未决定已消仿射的 $\mathcal L_h q$ 的符号。[原热传输等号的两个全尺度结论 (1)、(3)](../../critical-3d-ising-free-tangent/work/thermal-radius-dispersion.md)

对边际 $p_*=3/2$，下面给出一个反射正格点高斯协方差族。它在同一 $R$ 上有 $\xi/R\to\infty$、$v/u_R\to\infty$、每个固定亚临界参数的孤立最低极点，以及单位 $t$ 窗内的两点匹配；已消仿射的冷尾仍保留正常数。构造只测试这些两点及温窗结论的推论范围。它没有硬自旋最近邻规格及其热微分恒等式。

令 $\lambda(k)=2\sum_j(1-\cos k_j)$、$t_n=n^{-2}$。在每个 $t_n$ 放权

$$
 a_{j,n}=\int_{t_{n+1}}^{t_n}t^{-3/4}[\log(e/t)]^j\,dt,\qquad
 f_{j,m}(z)=\sum_{n\ge1}\frac{a_{j,n}}{z+\max(t_n,m^2)},\quad j=0,4 .
$$

每项都是三维格上正的 massive Gaussian free field 协方差，故其正和在各格轴反射正，实空间协方差也随质量下截降低而递增。每个固定 $m>0$ 的全部 $t_n\le m^2$ 合为位于 $m^2$ 的正极点，与下一不同质量之间有真隙。$t_{n+1}/t_n\to1$，故在 $z\downarrow0$ 有 $f_{j,0}(z)\sim c_j z^{-3/4}[\log(1/z)]^j$：先在积分中换 $t=zs$，用 $s^{-3/4}/(1+s)$ 吸收对数的固定幂，再在小 $t$ 的相邻区间比较两端分母，固定远离零的区间只给有界余量。同样，$f_{j,m}(0)\asymp m^{-3/2}[\log(1/m)]^j$；在 $z\ll m^2$ 时它仍与此值相当。

用 $l\to\infty$ 作冷却参数，$d=l(\log l)^5,\ \Delta=l^{-3/2}$。置

$$
  \widehat C_l(k)=f_{4,1/l}(\lambda(k))+f_{0,1/d}(\lambda(k)),\qquad
  \widehat C_c(k)=f_{4,0}(\lambda(k))+f_{0,0}(\lambda(k)).
$$

需要固定单站方差时可缩放到 $C_c(0)=1$ 并补 $1-C_l(0)$ 的接触项，以下量级不变。临界盒磁质量 $u_R\asymp R^{3/2}(\log R)^4$：用正空间的高斯窗，Fourier 积分在 $R^{-1}$ 量级给出此阶。它与立方质量相当，因为格 Yukawa 核逐坐标非增，外层多项式质量可由高斯尾支付。所有原半径在以 $F(1)$ 归一的标度下给同一 $F(s)=s^{-3/4}$。有限参数的精确轴质量为 $2\operatorname{arsinh}(1/(2d))$，由最低格 Yukawa 极点得 $\xi\sim d$；该极点实际具有正磁权。若 $\Delta u_R\le T$，则 $R/l\to0$。两个质量下截均在探针动量平方以下，四个固定正频率的两点与临界比值趋一。例如被下截部分的相对改变量至多 $m^2/\lambda(k)$。同一核的局部空间质量也稳定，由正实空间差与高斯窗的 Fourier 积分得到。

现对每个大 $l$ 选 $R=\lfloor l\log l\rfloor$。在同一个曲率锚上，用 $g_1,g_2$ 表这四个正频率处热端的两份结构因子，逐频率有

$$
 \begin{aligned}
 &u_R\asymp l^{3/2}(\log l)^{11/2},\qquad
   v=\widehat C_l(0)\asymp l^{3/2}(\log l)^{15/2},\\
 &g_1\asymp l^{3/2}(\log l)^4,\qquad
   g_2\asymp l^{3/2}(\log l)^{3/2}.
 \end{aligned}
$$

故 $\xi/R\asymp(\log l)^4$、$v/u_R\asymp(\log l)^2$，热端结构因子与临界的比却是 $O((\log l)^{-3/2})$。还可直接支付有号的四频截肢量。单独 $g_1$ 的法向滤波变量 $X_R\le(l/R)^2$，所以其归一逆谱在扣掉常数及一次项后，四个节点的余量都是 $O_h((l/R)^4)$，由 $g_1(b+h)/g_1(b)=\mathbb E(1+hX_R)^{-1}$ 展开即得。加 $g_2$ 后各点的逆谱变化至多 $g_2/g_1^2$。于是

$$
        u_R|\mathcal L_h(1/\widehat C_l)|
          \le C_h\left[\frac{u_R}{g_1}(l/R)^4
                          +\frac{u_Rg_2}{g_1^2}\right]
          =O_h((\log l)^{-1}) .
$$

同一尺度的临界 $\mathcal L_h q_c/q_c(b)$ 趋向分数幂核给的严格正常数。因此即使只算端点，超长 $\xi$、超大 $v/u_R$、临界分数幂、固定温度磁极点与有界 $\Delta u_R$ 温窗这几项合在一起，仍允许冷尾占据整份有号曲率。这个对照的 $L$ 发散；有界 $L$ 原锚的问题有更强的原模型限制，式 (13)–(15) 给出了该分支可用的真实端点试验和库仑下盖。
