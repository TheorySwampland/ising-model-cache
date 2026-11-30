# 一枚真实双真空孔在磁化能量范数中的格距

取三维精确临界最近邻 Ising 无限自由态，设 $q(R)=R^{-p}\ell(R)$，$1\le p<3/2$、$\ell$ 正慢变，令 $h=q(R)$、$N=R^3$。下文在一条方差归一磁化趋于高斯的子列上讨论。对 $p=1$ 的近根融合使用本单元的可和磁腿界。取四个分离的固定三维窗 $A,B,U,V$，各给非负概率权 $\pi_T(z)\le C/N$，由固定非零光滑体源得到。另取略大的 $U^+\Supset U$，仍同其余三窗分离，用其中的均匀概率权 $\pi_{U^+}$。所有窗在有限自由盒内可先留任意固定的宏观余量，再在固定 $R$ 耗尽。

在一份未加源的双真空 $F$ 上按 $\pi_A(u)\pi_B(v)\mathbf1_{\{u\leftrightarrow v\}}$ 同时标记 $u,v$ 并整体归一，$C$ 为这个真实分量。在 $U$ 读其非负质量 $\mu_C(z)=h^{-1}\pi_U(z)\mathbf1_{\{z\in C\}}$。取一枚支撑于 $Q_s$ 的非负光滑格胞核 $\rho_s$，质量为一、逐点至多 $Cs^{-3}$，置
$$
       g_{C,s}=\rho_s*\mu_C-\mu_C,\qquad
       E_J(a,b)=h^{-1}\sum_{x,y}a(x)G_J(x,y)b(y).
$$
删图 $J=H-C$ 中的磁二点向所删位置零延拓。$E_H(a,a)$ 与 $E_{H-C}(a,a)$ 都是实际 Ising 磁化的方差。定义 $P_R$ 是按 $\pi_A(u)\pi_B(v)\pi_{U^+}(b)\pi_V(d)$ 独立取点后，原两有源电流四端接通率 $p(b,d;u,v)$ 的均值。磁腿分母在分离窗上一致可比，其原磁化归一负四阶累积量趋零即给 $P_R\to0$。

对于任何 $0<\eta<3-2p$，有
$$
 E_C E_H(g_{C,s},g_{C,s})\le C_\eta (s/R)^{3-2p-\eta}
                     \qquad(1\le s\le c_0R).                       \tag{1}
$$
而只要 $P_R q(s)/h$ 小于固定的充分小常数，对同一份源系数就有
$$
 P_C\{\,E_{H-C}(g_{C,s},g_{C,s})\ge c,\quad
       E_H(g_{C,s},g_{C,s})\le C_\eta(s/R)^{3-2p-\eta}\,\}\ge c.
                                                                    \tag{2}
$$
这里 $c_0$ 使扩大后的卷积支撑留在 $RU^+$。因而可以选择 $s_R=o(R)$、$s_R\to\infty$，使一份真实格孔对带号磁源的方差放大比至少 $c_\eta(R/s_R)^{3-2p-\eta}$，而有这种现象的两标点孔具有统一正的概率。若 $P_R\le R^{-\theta}$，可取 $s_R=R^{1-\theta/p+\epsilon}$，只要该幂落在 $(0,1)$ 内。式 (2) 的删图范数也能仅用一次同**固定**远磁窗 $V$ 的交叉磁传输给下界。

## 同一个带号空间源

对 $x,y\in RU^+$，两标点真空律的多访圈界给
$$
    c h\le P_C(x\in C)\le C h,\qquad
    P_C(x,y\in C)\le C h\,[h+G(x,y)].                              \tag{3}
$$
这是三点同簇的二点三角乘积比较和四点同簇 Hamilton 圈上盖，除以两标点同簇的 $G(u,v)^2$。因此 $c\le E_C\mu_C(1)\le C$，$E_C\mu_C(1)^2\le C$；有固定的正概率使 $\mu_C(1)$ 位于某个 $[c_1,C_1]$。一切期望在真实双真空的标记律取。[原四槽同簇圈界](vacuum-magnetic-angle.md#同一真空分量里的四个标记) · [三点同簇量](vacuum-palm-occupation.md#同端点两份有源电流及两次独立真空增广)

在完整图上，展开 $g_{C,s}$ 的两份差。对 $|x-y|_\infty\le 4s$，无平移的磁核按 $G(x,y)$ 计，一次或两次卷积的核都至多 $Cq(s)$，因为卷积权至多 $Cs^{-3}$ 且 $\sum_{|z|\le 6s}G(z)\le Cs^3q(s)$。将 (3) 的两访及两空间概率权代入，近对贡献至多
$$
    \frac{C}{Nh^2}\sum_{|z|\le4s}[h+G(z)]\, [q(s)+G(z)]
                        \le C_\eta (s/R)^{3-2p-\eta}.
$$
对 $r=|x-y|_\infty>4s$，四个平移项的权和为零。用原格梯度 $|\nabla G|\le C q(cr)/r$，其核至多 $C(s/r)q(r)$。点距最多为固定倍 $R$，所以所得远对贡献至多 $C (Nh^2)^{-1}\sum_{s<r\le CR} r^2(s/r)q(r)^2$。用 Potter 界 $q(r)/h\le C_\delta(R/r)^{p+\delta}$，取 $2\delta<\eta$，逐壳求和仍给 (1)；$p=1$ 的边界对数由 $\eta$ 余量支付。这里对带号磁源的抵消只使用平移不变的完整原格。[格点磁梯度](sharp-time-trace.md) · [正则磁腿行和](anomalous-retarded-contact.md)

在 $H-C$ 中，$\mu_C$ 各项全落在删点上，故测量只剩 $\rho_s*\mu_C$。对 $b\in RU^+$ 令
$$
       L_C(b)=h^{-1}\sum_d\pi_V(d)[G_H(b,d)-G_{H-C}(b,d)]\in[0,C].
$$
双标点删孔磁势的正平方恒等式给 $E_C\sum_b \pi_{U^+}(b)L_C(b)\le C P_R$。不同端点的 $G(u,v)^2$ 处处与 $h^2$ 可比，故 Palm 权同 $P_R$ 的独立权只差固定倍数。另一方面，(3)、$\rho_s$ 的格胞上界与局部行和给
$$
       E_C \left[N\sum_b \big((\rho_s*\mu_C)(b)\big)^2\right]
                          \le C\,q(s)/h .
$$
确实，两卷积权的乘积对 $b$ 求和至多 $Cs^{-3}\mathbf1_{|x-y|\le2s}$；再对 $x,y$ 用 (3) 求和。现在在位置 $b$ 及随机孔中同时用 Cauchy–Schwarz，有
$$
 E_C\sum_b(\rho_s*\mu_C)(b)L_C(b)
                        \le C\sqrt{P_R\,q(s)/h}.                    \tag{4}
$$
在完整图中，$E_H(\rho_s*\mu_C,\pi_V)\ge c_2\mu_C(1)$，因为卷积权非负且跨窗磁腿除以 $h$ 均有正下界。在 $\mu_C(1)\in[c_1,C_1]$ 的记录上，(4) 及 Markov 允许以仍有统一正份额的概率，把 (4) 左侧的随机损失压在 $c_1c_2/2$ 以下。于是 $E_{H-C}(g_{C,s},\pi_V)\ge c_1c_2/2$。$E_{H-C}(\pi_V,\pi_V)\le E_H(\pi_V,\pi_V)\le C$，用真实删图的方差 Cauchy–Schwarz 得 (2) 第一项。再对 (1) 用 Markov 即可在同批随机孔上加入第二项。[删孔磁腿的双标点平方恒等式 (5)](neutral-bridge-extension.md#从同一份真空分量的已标点附近开始)

## 缩至介观近邻后传输消失

在同一磁孔、同一 $U,V$ 和 $0<k<(3-2p)/(2-p)$ 上，
$$
 \sup_{1\le s\le R^k} E_C E_{H-C}(\rho_s*\mu_C,\pi_V)
                                \longrightarrow0 .                 \tag{5}
$$
对 $x\in C\cap RU$ 展开 $\mu_C(x)$，把原先选的同簇标记 $u,v,x$ 改按 $x$、$v$ 两标点先取。对每个 $x,v$，余下 $u\in A$ 及同簇指示的概率权，除以 $h$ 后正是 $\mu_C(A)=h^{-1}\sum_u\pi_A(u)\mathbf1_{\{u\in C\}}$。由 (3) 的同一四访估计，在 $x,v$ 标点律下这个随机量的二阶矩一致有界。重取标点的二点平方因子 $G(x,v)^2$ 除以原标记归一也是一致有界的。实际剩下的跨腿系数 $G(b,d)/h$ 有界，而 $b$ 在 $x+Q_s$ 内。对固定 $x,v,b,d$，在该标点律下，由双标点删孔式与 $0\le G_{H-C}/G_H\le1$ 得
$$
 E_C\!\left[\mu_C(A)\frac{G_{H-C}(b,d)}{G_H(b,d)}
                                              \,\bigg|\,x\leftrightarrow v\right]
                   \le C[1-p(b,d;x,v)]^{1/2}.
$$
远端 $v,d$ 在预定分离的平滑体窗。对这些端点及近根 $x$、位于 $x+Q_s$ 的 $b$ 作原空间平均，近根融合使右端一致趋零。这给 (5)。它检验的是同一孔的原格磁势。式 (2) 中可观测的正传输与这里的趋零传输对应两种真正不同的空间分辨率。[原近根分离率的空间平均](annular-magnetic-survival.md) · [双标点孔的近根传输](neutral-bridge-extension.md#从同一份真空分量的已标点附近开始)

若在 (2) 所用的随机孔和这批特定的移动电荷上能建立一致的 $E_{H-C}(g_{C,s},g_{C,s})\le C E_H(g_{C,s},g_{C,s})$，即排除这个高斯分支。现有普通磁二点的耦合单调性给每对位置的正核上盖；(1) 中的原磁梯度则要借成对符号抵消才有趋零方差。在这些实际删孔记录上，后一步的空间正则估计尚待建立。
