# 原磁四槽正性排除三条磁腿的同点接触

设三维协方差 $C$ 的 Fourier 密度是非零径向 Stieltjes 函数，位置空间没有接触原子。写 $C(x)=H(|x|)$，$rH(r)$ 是正质量测度的 Laplace 变换，$H$ 局部可积且 $H(r)\ge c/r$ 于 $r\le1$。令 $L=C^{-1}$，对测试的卷积记为 $Cq$。考察一个未卷积磁源同三条磁势在一点的对称接触
$$
 T(q_1,q_2,q_3,q_4)=
               \sum_{i=1}^4\int q_i(x)\prod_{j\ne i}(Cq_j)(x)\,dx .
 \tag{1}
$$
真实的一阶负四累积量满足 $U(f,f,g,h)\ge0$ 对全部实 $f$ 和非负 $g,h$ 成立。对 (1) 可在任一这样的核上取 $g=h\ge0$ 及 $f=Lz$、$z\ge0$ 紧光滑，使 $T(f,f,g,g)<0$。允许有质量、扩散及长程跳跃，二点无须有幂律。单独对四个有稳定预解的无迹势 $\sum W_i=0$ 测试 (1) 时，令 $u_i=(L+W_i)^{-1}q_i\ge0$，原槽变换为 $Lu_i=q_i-W_i u_i$。四个额外项逐点相消，剩下 $\sum_i\int q_i\prod_{j\ne i}u_j\ge0$。这说明持续使用真实磁模型的完整四槽正性带来独立限制。[原四槽正性](first-order-magnetic-cluster.md#对四个正磁源的-hölder-不等式) · [Ding–Song–Sun 的原不等式](https://arxiv.org/abs/2107.09243)

## 在同一磁 Green 势的每一层积累负读数

取非负光滑概率 $g_\delta$ 支撑在 $B_\delta(0)$，$v=Cg_\delta$。在该支撑上 $v\ge H(2\delta)$。选 $0\le\chi\le1$ 紧光滑，等于一在 $B_2$，令
$$
       F(t)=(1+t)^{-1/2},\quad G(t)=t^2 F(t),\qquad
       z=\chi F(v),\quad f=Lz .
$$
$f$ 属于连续函数的单位盒上确界和空间 $\mathcal A$，并有 $Cf=z$。前者来自完全 Bernstein 生成元对紧光滑测试的 Brown 从属公式，后者可用势半群 $\int_0^t P_s Lz\,ds=z-P_tz$ 后取极限；对紧测试 $P_tz\to0$，可由 $\widehat z\in L^1$ 及 $\phi(|k|^2)>0$ 于 $k\ne0$ 得到。所有 $f$ 可先乘光滑紧截断再在 $\mathcal A$ 中还原。原 DSS 在此拓展下保留。[一般逆谱的生成元与测试规范](stieltjes-four-leg-growth.md#以同一吸收时钟在全空间截肢)

写 $\mathcal E$ 为 $L$ 的对称 Dirichlet 型，有
$$
  \tfrac12 T(f,f,g_\delta,g_\delta)
       =\mathcal E(z,v^2z)+\int g_\delta v z^2
       \ \le\  C-c\log H(2\delta).                                    \tag{2}
$$
右端的常数对所有充分小 $\delta$ 统一。第二项至多一，因为 $v F(v)^2\le1$。为证第一项，令 $k(t)=-F'(t)G'(t)$。$|F'|$ 单调递减、$G'$ 单调递增，$k(t)\sim 3/(4t)$。在 $a>b\ge0$ 上对这两个相反单调的导数作积分乘积比较，给出
$$
 [F(a)-F(b)][G(a)-G(b)]
            \le -(a-b)\int_b^a k(t)\,dt.                              \tag{3}
$$
扩散的对应梯度积恰为 $-k(v)|\nabla v|^2$。对大但固定 $T_0$，取光滑的 $0\le\eta\le k\,\mathbf1_{[T_0,H(2\delta)]}$，使 $m=\int\eta\ge c\log(H(2\delta)/T_0)-C$。令 $\psi(s)=\int_0^s\eta(t)dt$。源方程准确给
$$
                  \mathcal E(v,\psi(v))=\int g_\delta\psi(v)=m .
 \tag{4}
$$
这里 $\psi(v)$ 是紧支撑光滑测试；$v$ 对每个固定 $\delta$ 光滑，势恒等式也可直接在 Fourier 上验证。

具体地，$\mathcal E$ 含 $a_0\int uv$、$b_0\int\nabla u\cdot\nabla v$ 及 $\frac12\iint (u(x)-u(y))(v(x)-v(y))J(x-y)\,dxdy$ 三项，$a_0,b_0\ge0$，$J\ge0$ 满足 $\int(1\wedge |h|^2)J(h)dh<\infty$。这由从属 Brown 的正 Lévy 表示给出，扩散或跳项皆容许为零。取 $D=B_1$，$T_0$ 足够大使 $\{v>T_0\}\subset B_{1/2}$ 于充分小 $\delta$ 一致成立。除 (4) 中两端皆在 $D$ 的跳边及 $D$ 内的扩散外，余下费用至多
$$
            m\left(a_0+\int_{|h|\ge1/2}J(h)\,dh\right)
                            \int_{\{v>T_0\}}v(x)\,dx .
$$
因为 $\psi(v)=0$ 于低势区，且其最大值为 $m$。对任意 $r<1/2$，先用 $H(r/2)$ 上盖 $B_r$ 以外的势，$\delta<r/2$；在 $B_r$ 内有 $\int v\le\int_{B_{2r}}C(dx)$。故可把表示式中的系数和积分的乘积压在 $1/2$ 以下，并将 $T_0$ 固定。于是 $D$ 的内跳与扩散至少承受 $m/2$。由 (3)，在 $\mathcal E(z,v^2z)$ 的这些位置得到至多 $-m/2$。

其余位置的正费用一致有界。内杀至多 $a_0\int_{\operatorname{supp}\chi}v$。不靠中心时，$v$ 及一阶导数在紧环一致有界，远处由径向正质量公式有同样上盖；两项 $\chi F(v),\chi G(v)$ 在此均光滑紧支撑。用 $J$ 的二阶截断矩及有限远跳率即可控制两端都在 $B_{1/2}^c$ 的跳边和外区扩散。对一端在 $B_{1/2}$ 而另一端在 $D$ 以外的跳边，只须用
$$
 (z(x)-z(y))(v(x)^2z(x)-v(y)^2z(y))
                 \le v(x)^2z(x)^2+v(y)^2z(y)^2 .
$$
该端积至多 $\chi^2v$，而跨越距离至少 $1/2$。所有余量均与 $\delta$ 无关。代回 (4) 即证 (2)；完全局部的 Newton 和有长跳的分数核使用同一测试。[完全 Bernstein 乘子及其从属表示](https://www.degruyterbrill.com/document/doi/10.1515/9783110269338/html)

## 在普通顶点和分散的三腿顶点中取出同点原子

设一份可能的首阶表示为
$$
 U(\mathbf q)
    =\int\prod_j(Cq_j)(x_j)\,V_0(d\mathbf x)
      +\sum_{i=1}^4\int q_i(x_i)\prod_{j\ne i}(Cq_j)(x_j)\,V_i(d\mathbf x),
                                                                    \tag{5}
$$
其中 $V_0,\ldots,V_4$ 是共同平移不变的正 Radon 测度。假设非负紧测试的各积分有限，且 $U$ 具真实四槽 $\mathcal A$ 连续性。可将该表示按四个槽置换平均，使各 $V_i,\ i\ge1$ 的全对角系数相同，记为 $\gamma$。若 $C$ 在一列 $\ell\downarrow0$ 的归一放大中有无接触切核，则
$$
                U(f,f,g,g)\ge0\text{ 对所有实 }f,\ g\ge0
                            \quad\Longrightarrow\quad \gamma=0 .    \tag{6}
$$
(5) 容许任意局部有限、总量无界的普通四腿顶点，亦容许各三腿顶点在部分对角上有质量。它们均不能抵消同点项。关于**表示 (5) 本身存在**以及可能的带号分量，此结论没有作推定。

为证，写 $N_\ell=C(B_\ell)$，$H_\ell=N_\ell/\ell^3$，$C_\ell(dx)=C(\ell\,dx)/N_\ell$、$L_\ell=C_\ell^{-1}$。因原核无接触，$N_\ell\to0$ 且 $H_\ell\ge c/\ell$。沿选定列设 $C_\ell\to C_*$；球界没有质量，$C_*$ 非零。归一的 Stieltjes 乘子及其逆在任意非零固定动量处收敛。为说明，$C_\ell$ 在半径 $r\ge1$ 的球质量至多 $Cr^2$，用逐质量 Yukawa 或径向单调的 $rH(r)$ 取得。在 Fourier 中 $F_\ell(s)/F_\ell(1)$ 介于 $\min(1,s^{-1})$ 和 $\max(1,s^{-1})$。将空间 Gaussian 配对在两端计算给 $F_\ell(1)\asymp1$；Stieltjes 表示的导数在正半轴各紧段有统一界，故弱极限识别穿孔乘子及其逆。特别 $\phi_\ell(|k|^2)\le C(1+|k|^2)$，其中 $\phi_\ell=1/F_\ell$。

先在 $C_*$ 上用 (2) 选好一枚固定的 $g\ge0$ 和一枚固定 $Z\ge0$ 紧光滑，使 $T_*(L_*Z,L_*Z,g,g)<0$。在 $C$ 本身使用物理测试
$$
 g_\ell(x)=\ell^{-3}g(x/\ell),\quad z_\ell(x)=Z(x/\ell),\quad
 f_\ell(x)=N_\ell^{-1}(L_\ell Z)(x/\ell).
$$
准确有 $C f_\ell=z_\ell$，$(Cg_\ell)(\ell x)=H_\ell(C_\ell g)(x)$。$L_\ell Z\to L_*Z$ 一致，来自上述多项式乘子界及 Fourier 反演；$C_\ell g\to C_*g$ 在紧集一致。特别 $(L_\ell Z)^+$ 一致有界，且支撑在固定的 $\operatorname{supp}Z$，因为在其外生成元只对非负 $Z$ 付负跳跃。每个固定 $\ell$ 的带号测试可用 $\mathcal A$ 截断。其在 (5) 的绝对可积性先以各槽的绝对值及原正源表示支配。

把 $V_i$ 写成任一锚坐标的 Lebesgue 测度乘三个相对坐标中的 $\nu_i$。在 $H_\ell^{-1}U(f_\ell,f_\ell,g_\ell,g_\ell)$ 中，把一枚放 $Z$ 或 $g$ 的锚坐标换成 $\ell x$，其 $x$ 仅走固定紧集。$V_0$ 的系数为 $\ell^3H_\ell=N_\ell$，每个三腿 $V_i$ 的系数为一。令 $w_\ell=C_\ell g$。对锚点的有界 $x$、每个固定偏移 $\xi\ne0$，有 $w_\ell(x+\xi/\ell)\to0$；分子是远离原点的有界磁核卷积，除以 $H_\ell$ 即得。且对全部 $x,\xi$ 可用固定比较势 $C g_0(\xi)$ 的常数倍支配，$g_0$ 取足够宽的非负紧源。确实缩放后的核卷积处处有界，由 $C_\ell$ 的局部球质量及径向递减性可见；$\xi$ 在紧集时 $Cg_0$ 有正下界。对于远 $\xi$，$H(|\xi|-1)$ 由 $Cg_0(\xi)$ 的固定倍上盖，在磁源内向 $\xi$ 方向取一枚小球即可；这里 $\ell$ 已足够小，$H_\ell$ 有统一正下界。

例如未卷积的槽是 $f_\ell$，以另一 $z_\ell$ 作锚，同次正规化后正部由
$$
 C\,\mathbf 1_{|\xi_f|\le C}\,(Cg_0)(\xi_{g,1})(Cg_0)(\xi_{g,2})
$$
支配。若 $\xi_f\ne0$，未卷积槽最终只有非正值；若 $\xi_f=0$ 而另外一枚偏移不为零，对应 $w_\ell$ 趋零。未卷积槽为 $g_\ell$ 时以该槽作锚，两枚 $Z$ 都限在紧区，余一份 $w_\ell$ 随非零偏移趋零。$V_0$ 只需一份紧相对指标及两份比较势。以上各比较在对应 $\nu_i$ 下可积：给 (5) 的各物理槽以充分宽的正紧源，并将锚点在一枚固定小球上积分，能从下支配上述权。使用更宽一号的远源可统一比较锚点的有界位移。这一步用每份 $V_i$ 的正性，不要求相对顶点的总质量有限。

故 $V_0$ 项为 $O(N_\ell)$。在每份 $V_i$ 的全对角补集上，归一积分的正部趋零。在全对角的原子上由局部一致收敛得到
$$
       \limsup_{\ell\to0}H_\ell^{-1}U(f_\ell,f_\ell,g_\ell,g_\ell)
                       \le\gamma T_*(L_*Z,L_*Z,g,g).
$$
左侧非负，(6) 随即成立。若原切核有 $H(r)\le C r^{-a}$ 于 $r\le1$、$a<3$，则确有用于上述论证的无接触放大。取 $a<a'<3$，从 $2^{-a'm}[2^{3m}C(B_{2^{-m}})]\to0$ 取其后缀最大点；在这些尺度放大后每个小球质量至多 $C r^{3-a'}$，遂有无接触聚点。特别局部平方可积核已足够，因为 Cauchy–Schwarz 给 $C(B_r)\le C r^{3/2}$，同一后缀选择可直接用于该球质量。

## 有限组中心和相对顶点的正幂预算

(6) 可以定位到任意固定相对配置。将 (5) 按四槽置换平均后，单裸腿的四份测度等价于一份有指定裸腿的正测度 $\mu$，其余三腿对称；对测试取所有槽指派的平均。用指定裸腿作相对坐标的原点，以下仍以 $\mu$ 表示九个相对坐标的正测度。则
$$
                       \mu(\{\xi\})=0\quad\text{对每个 }\xi\in\mathbb R^9 .
                                                                    \tag{7}
$$
给 $\xi=(\xi_2,\xi_3,\xi_4)$，在有限集合 $S=\{0,\xi_2,\xi_3,\xi_4\}\subset\mathbb R^3$ 的每个不同点，都放同样的一份上节 $g_\ell,z_\ell$，各自求和，并取 $f_\ell=Lz_\ell$。令
$$
       P(S)=\{(s_2-s_1,s_3-s_1,s_4-s_1):s_j\in S\}.
$$
固定相对布局在 $P(S)$ 外时，没有共同平移能使四个顶点均落在 $S$。在每份有界的锚点积分中，至少一枚测试在远处；对该槽取正部仍趋零，由紧支撑或前述 $w_\ell$ 的远衰减即得。在 $P(S)$ 中匹配成功的一次共同平移留下四个相同微观模板。其它中心的 $C_\ell g$ 交叉贡献趋零，$L_\ell Z$ 的异地贡献也趋零，因为它全空间一致趋于属于 $\mathcal A$ 的 $L_*Z$。可匹配的共同平移数只由四个实际位置决定，在把 $f,f,g,g$ 指派给它们时保持相同。于是对称指派所得恰是匹配数乘 $T_*(L_*Z,L_*Z,g,g)/4<0$。部分匹配的正部趋零；用上节有限个平移后的比较势作可积支配。对 $P(S)$ 内所有原子求和，若 $\mu(\{\xi\})>0$，则总上极限严格负，违背 DSS。这证明 (7)。

对一族一致排除 UV 接触的磁核还有定量版本。假设有 $b>0,K<\infty$，对一切 $0<s\le r\le r_0$ 满足
$$
                   N_s/N_r\le K(s/r)^b .
                                                                    \tag{8}
$$
此条件适用于 Riesz 磁核。则存在 $\zeta>0$，使对每个固定 $\xi$ 有
$$
                   \mu(B(\xi,s))\le C_\xi s^\zeta\qquad(0<s<1).
                                                                    \tag{9}
$$
先说明同点布局 $S=\{0\}$ 的估计。由 (8)，所有归一微观协方差的聚点均无接触，且尺度切核构成紧集。对每个使用 (2) 选择严格负的 $g,Z$，测试连续依赖局部磁核及穿孔逆谱。有限子覆盖给有限份测试和共同的负余量。它们的 $C_\ell g,L_\ell Z$ 有共同的局部一致连续性，前者用紧窗磁质量和测试的一阶导数，后者用统一多项式 Fourier 上盖。故对全部小 $\ell$，可选其中一份，其置换平均后的相对核在 $|\xi|\le c_0\ell$ 都至多 $-\kappa$。

其正部在 $c_0\ell<|\xi|\le1$ 至多 $C\min(1,\ell/|\xi|)$。若四点有正贡献，未卷积 $f$ 的正部或 $g$ 以及两次测试中的至少一枚 $Z$ 都限在固定倍 $\ell$；任何相距远的张开布置至少有一条 $C_\ell g$ 远腿，或整个正部为零。归一 $C_\ell g$ 在距锚 $d\ge C$ 处至多 $C/d$，由 $rH(r)$ 递减和 $H_\ell\ge cH(\ell)$ 得到。在真实距 $|\xi|>1$，又可在原有可积比较势中对任一固定正距的远腿提出 $H_\ell^{-1}\le C\ell$。普通顶点的正项是 $O(N_\ell)$。于是 (5) 与 DSS 给
$$
 \mu(B_s)\le A\int_{s<|\xi|\le1}(s/|\xi|)\,d\mu(\xi)+C(s+s^b),
                          \qquad s=c_0\ell .                         \tag{10}
$$
球可取闭球，边界放在内项。对有限 $S$ 使用 $r(\xi)=\operatorname{dist}(\xi,P(S))$ 和 $M(s)=\mu\{r(\xi)\le s\}$。当 $r(\xi)\le c_0\ell$，各完全匹配的平移保留同一负余量；其它指派若有正部，至少有一腿距其它匹配中心固定正距，贡献 $O_S(\ell)$，可在局部吸收。固定 $S$ 后只需让 $\ell$ 小于其有限个不同相对差的最小间距的固定倍。在 $r(\xi)> c_0\ell$ 区，每个锚点若有正贡献，仍必有一腿离所有允许匹配至少 $c\,r(\xi)$，或某个紧槽使该项为零。因此同样的 (10) 对 $M$ 成立；远区比较势可依 $S$ 作有限平移。内区的 $A$ 只依共同负余量、有限模板及匹配数量的上界 $4^4$，小尺度起点及加性常数可依 $S$。

以 $M$ 在半径上的 Stieltjes 积分作分部，(10) 化为
$$
       M(s)\le\theta s\int_s^1 M(t)t^{-2}dt+C_S(s+s^b),
               \qquad \theta=\frac A{1+A}<1 .
$$
对于一般 $S$ 可将上限换成充分小的固定 $s_0(S)$，较远部分只付 $O_S(s)$。令 $J(s)=\int_s^{s_0}M(t)t^{-2}dt$，用 $-J'(s)=M(s)/s^2$ 积分这条一阶不等式，就有 $M(s)\le C_{S,\zeta}s^\zeta$ 于任意 $0<\zeta<\min(b,1-\theta)$。给每个 $\xi$ 取如 (7) 的 $S$，由 $\xi\in P(S)$ 得 (9)。该幂增益控制三枚相对位移**同时**受限时的单裸腿费用；仅让其中一枚位移趋零时可仍有部分对角质量。

## 有负截肢但满足两种正性的格上对照

在 $\mathbb Z^3$ 取 $L=A\,I-\operatorname{Adj}$，$A\ge6$，$C=L^{-1}$ 为相应格 Green 核；$A=6$ 用瞬时三维简单随机游走的质量零极限。对一根无向最近邻键 $xy$，在和式中固定任一方向，因为所用的全部二元子集给同一对称和。定义
$$
 \begin{split}
 V(v_1,\ldots,v_4)&=\sum_x\prod_i v_i(x)
       -\epsilon\sum_{xy}\ \sum_{|S|=2}\prod_{i\in S}v_i(x)
                                        \prod_{j\notin S}v_j(y),\\
 U(q_1,\ldots,q_4)&=V(Cq_1,\ldots,Cq_4).
 \end{split}                                                       \tag{11}
$$
紧格源时全部求和收敛，质量零时四个远腿的积是可和的 $O(|x|^{-4})$。对充分小但固定的 $\epsilon>0$，(11) 同时满足全部可用无迹预解正性与 $U(f,f,g,h)\ge0$，而其完整截肢在邻键的 $2+2$ 布置处严格负。

对无迹势 $\sum_i W_i=0$，只需取相应正稳定 Green 势 $v_i=(L+W_i)^{-1}g_i>0$，$g_i\ge0$，并使所用积分有限。逐站除以 $v_i(x)$ 后相加，得到
$$
                  \sum_{i=1}^4\sum_{y\sim x} v_i(y)/v_i(x)\le4A .
$$
所以每一份混合邻键乘积至多 $(4A)^2\prod_i v_i(x)$，有界度的全部六种混合均被正项支付。取 $W_i=0$ 也得到普通四槽正测度。对于 DSS，令 $u=Cf$ 可带号，$v=Cg,w=Ch$ 正；$v,w$ 在每根邻键两端的任一方向比都至多 $A$。故每种混合的绝对值至多 $A^2[u(x)^2v(x)w(x)+u(y)^2v(y)w(y)]$，带号的两项异地时用 $2|u(x)u(y)|\le u(x)^2+u(y)^2$。对全部邻键求和后，固定充分小的 $\epsilon$ 保留 DSS。最后在两个不同邻点分别给两枚截肢腿放单位点源，$V$ 的第一项为零，第二项严格负。该例的 $U$ 是一个确定的四线性核，没有把它作为最近邻 Ising 的物理累积量。它给出两种形式正性在单个离散尺度上的严格边界；(5) 的正测度表示或连续极限中的全截肢正性仍需要额外输入。

## 连续 Newton 核中的弥散正三腿与负全截肢

取 $C=N=(-\Delta)^{-1}$ 为整个 $\mathbb R^3$ 的无质量 Newton 磁核，$P$ 为一枚固定半径的球平均。用 $v_i=Nq_i$ 定义
$$
 V(v_1,v_2,v_3,v_4)=\int\prod_i v_i(x)\,dx
                 -\varepsilon\int\prod_i (Pv_i)(x)\,dx,\qquad
 U(\mathbf q)=V(Nq_1,Nq_2,Nq_3,Nq_4).                              \tag{12}
$$
存在 $\varepsilon>0$，使 $U$ 同时满足完整 DSS 和对所有稳定无迹平滑紧势的预解正性。$U$ 本身具有 (5) 的**正**表示。另一方面，取四枚支撑两两不交、同时位于平均球半径三分之一范围内的非零非负光滑 $v_i$，(12) 的第一项为零、第二项严格负。故这一明确的连续 $U$ 无法有正的完整截肢。实际原四点的共同平方正矩仍可能提供更强输入。

先证无迹预解。取 $q_i\ge0$ 非零，$v_i=(-\Delta+W_i)^{-1}q_i>0$ 为对应稳定 Green 势，$\sum_iW_i=0$。置 $a_i=\log v_i$。逐方程除以 $v_i$ 相加，有 $\sum_i(-\Delta a_i)\ge\sum_i|\nabla a_i|^2$。测试任意实紧光滑 $\eta$，分部积分并配方得
$$
              \sum_{i=1}^4\|\nabla\eta-\eta\nabla a_i\|_2^2
                            \le4\|\nabla\eta\|_2^2 .                 \tag{13}
$$
因此在任一半径 $r$ 的球 $B$ 有 $\int_B|\nabla a_i|^2\le Cr$，以 $2B$ 的截断代入即可。Poincaré 给 $a_i$ 一致的 BMO 范数；John–Nirenberg 给某个共同 $p_*>0$，使 $(\fint_{2B}v_i^p)^{1/p}\le C_p\exp(\fint_{2B}a_i)$ 于 $0<p\le p_*$ 成立。[John–Nirenberg 原定理](https://doi.org/10.1002/cpa.3160140317)

说明如何升到需要的一次幂，以免把任意大小的 BMO 指数直接代入。在 (13) 取 $\eta=v_i^\lambda\chi$。写 $X=\chi v_i^\lambda\nabla a_i$、$Y=v_i^\lambda\nabla\chi$。保留第 $i$ 项得 $\|Y-(1-\lambda)X\|_2\le2\|Y+\lambda X\|_2$，从而 $(1-3\lambda)\|X\|_2\le3\|Y\|_2$。对 $0<\lambda\le1/6$，故 $\|\nabla(\chi v_i^\lambda)\|_2\le C\|v_i^\lambda\nabla\chi\|_2$。三维 Sobolev 从 $2B$ 中一枚稍大球上的 $p=2\lambda$ 阶平均控制稍小球上的 $3p$ 阶平均，归一常数只依两球半径比及 $p$。取 $p_0=3^{-m}\le p_*$，沿 $2B$ 到 $B$ 的 $m$ 枚嵌套截断逐次乘三，最大的输入指数为 $1/3$。这给
$$
        \fint_B v_i\le C\exp(\fint_{2B}\log v_i),\qquad
        \prod_i\fint_B v_i\le C'\fint_{2B}\prod_i v_i .              \tag{14}
$$
第二步用 Jensen。以所有球心积分，得 $\int\prod Pv_i\le C'\int\prod v_i$，与四枚势和源无关。于是充分小的 $\varepsilon$ 给 (12) 在全部这类预解变换之后的正性。此证明对任何光滑正 $v_i$ 满足 $\sum_i(-\Delta v_i)/v_i\ge0$ 且积分存在也成立。含零源的情形由多线性直接得到。

对于 DSS，写 $u=Nf$ 带号，$v=Ng,w=Nh$ 来自非负源。超调和的球平均性给 $Pv\le v,Pw\le w$，还有
$$
                          P(vw)(y)\le C v(y)w(y).
$$
事实上 $\fint_{B_r(y)}|x-a|^{-2}dx\le C |y-a|^{-2}$。在两根 Newton 点势的球平均积上用 Cauchy–Schwarz，再分别按 $g,h$ 积分即可。由 Jensen 和 $P$ 对称，
$$
       \int (Pu)^2(Pv)(Pw)\le \int P(u^2)\,vw
                  =\int u^2P(vw)\le C\int u^2vw .
$$
再缩小 $\varepsilon$，得到 $U(f,f,g,h)\ge0$。紧源产生的各项积分均有限，$N$ 的近部分核属 $L^1$、远部分核属 $L^4$，故也有四槽的 $\mathcal A$ 连续性。

最后，Newton 的球均值给 $D=N-PN\ge0$，且 $D$ 在平均球外恒零、在球内局部可积。于是每个 $v_i-Pv_i=D*q_i$。写
$$
 \prod_i v_i-\varepsilon\prod_i Pv_i
  =(1-\varepsilon)\prod_i v_i
   +\varepsilon\sum_i (D*q_i)\prod_{j<i}Pv_j\prod_{j>i}v_j .
$$
将四个槽置换平均并在中心积分，首项是一枚普通正顶点，余下每项是一份真实正卷积 $D$ 后的裸源及三枚正磁势，正是 (5)。$D$ 的相对位置没有原子；其中部分磁势仍能共用顶点坐标。由此 (6)–(9) 的同点排除及正幂预算、全部无迹预解正性与完整 DSS，可以与在四个分离势上严格负的全截肢同时成立。这里的 $U$ 是连续四线性候选，未将它识别成原 Ising 标度极限。
