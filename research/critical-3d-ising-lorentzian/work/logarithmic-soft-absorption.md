# 禁带内的首阶正软谱迫使对数时间内的原吸收放大

采用[硬磁对的同一制备、两份正谱及首阶假设](forbidden-soft-spectral-response.md)。记 $d_R\downarrow0$（只需趋零）、$\mathcal E_R=RH$，
$$
 D_R(z)=\int e^{-(1+z)E}(\mu_R^{\rm W}-\mu_R^{\rm I})(dE).
$$
两份未归一谱的质量和有常数上界。每个充分大的原格上，$\mu_R^{\rm W}$ 在 $[0,E_0)$ 为零；欧氏首阶的逆拉普拉斯分布 $\nu$ 却在某个 $I\Subset(0,E_0)$ 对一枚非负紧测试给正值。以下只需原整数热层上的首阶收敛。

选任意固定附加热宽 $b\ge0$，取 $b_R=\lfloor bR\rfloor/R$。存在只依软窗到硬带距离的 $C<\infty$，对任意固定 $0<\alpha<1$、$c>0$，
$$
 \lim_{R\to\infty}
 \max_{|t|\le C\log(1/d_R)}
       e^{-c|t|^\alpha}\frac{|D_R(b_R+it)|}{d_R}=\infty .          \tag{1}
$$
此处 $t$ 是同一个原 Hamiltonian 的真实宏观时间。因此原实验可在格时 $O(R\log(1/d_R))$ 以内读到该放大。取 $b>0$ 时，制备态上两枚互补的正谱读数
$$
             \tfrac12[1\pm\cos(t_R\mathcal E_R-\theta_R)]           \tag{2}
$$
分别给出超过 $d_R e^{c|t_R|^\alpha}$ 任意固定倍数的 Wick 吸收盈余及 Ising 吸收盈余。这两个差使用同一包、同一时刻、同一相位；Wick 读数在两份原单磁转移上实施。若放大已出现在有界实时间内，(1) 无需让 $t_R$ 趋于无穷。此前的固定 Schwartz 时间权可有无限尾；(1) 给了有限的实际观测时长。

## 原格正谱给出的冷却门槛

改变附加热宽 $s$ 可得到一条原模型上的首阶总变差上盖。对每个整数宏观热间隔 $s=n/R\ge0$，有 $|D_R(s)|\le C d_R$，常数与 $n$ 无关。原四端负累积量是正空间测度；每枚固定紧时、横向 Schwartz 源用单位宏观盒的平移加可和系数上盖。四槽 Hölder 与单盒平移不变性给共同的 $C d_R$，即使两对盒相距任意整数层。[原四槽平移预算](fractional-retarded-defect.md#从原四端建立齐次一阶极限) · [同一硬包的包络](forbidden-soft-spectral-response.md#在两对各带高横动量的磁场上检验三条链) 若 $R$ 非整数，可将包含固定基热宽一的总间隔整体取格层。

Wick 谱从 $E_0$ 开始，两份谱都正，于是
$$
 \begin{aligned}
 \frac{\|e^{-(1+s)E}(\mu_R^{\rm W}-\mu_R^{\rm I})\|_{\rm TV}}{d_R}
 &\le\frac{2\int e^{-(1+s)E}\mu_R^{\rm W}(dE)-D_R(s)}{d_R}
 \le C\big[1+d_R^{-1} e^{-sE_0}\big],\\
 \mu_R^{\rm I}([0,e])&\le C e^{(1+s)e}\big[d_R+e^{-sE_0}\big],
                          \qquad 0\le e<E_0 .                      \tag{3a}
 \end{aligned}
$$
令 $s_R$ 为 $E_0^{-1}\log(1/d_R)$ 向上取格间隔。第一式给 $\sup_t|D_R(s_R+it)|/d_R\le C$；第二式给实际偶态的软能权重 $\mu_R^{\rm I}([0,e])\le C_e d_R^{\,1-e/E_0}$。在 $e\le K/\log(1/d_R)$ 时，上界为 $C_K d_R$。

这个冷却后的真实首阶有解析子极限。总变差由 (3a) 控制，且 $E\ge E_0+\epsilon$ 的加权总变差至多 $C_\epsilon d_R^{\,\epsilon/E_0}$。故弱取子列后得支撑在 $[0,E_0]$ 的有限有号测度；即使再乘任意先固定的 $e^{aE}$，该高能尾仍趋零，可直接在无热的两份正谱质量上取 $\sup_{E\ge E_0+\epsilon}e^{-(1+s_R-a)E}$。于是真 $D_R(s_R+z)/d_R$ 在每个固定复时间紧集经该子列趋于此测度的全纯 Laplace 变换。其在 $[0,E_0)$ 非正；若把热宽再增加任意趋于无穷的量，整份 Wick 正质量也消失。$s_R$ 随尺度增长，这份极限可能为零，仍与固定热宽候选 $L$ 有别。

令 $\lambda_R=\log(1/d_R)$，还能同时把真实时间和冷却时间都放大 $\lambda_R$ 倍。沿子列有一份非负的真实软谱 $\eta$ 使
$$
        D_R(\lambda_R z)/d_R\ \longrightarrow\
                -\int_{[0,\infty)} e^{-zu}\,\eta(du),
                         \qquad \Re z>E_0^{-1},                      \tag{3b}
$$
收敛在每个复紧集一致。证明将 $e^{-E}\mu_R^{\rm I}/d_R$ 按 $u=\lambda_RE$ 推前。对每个 $v>E_0^{-1}$，(3a) 给 $\int e^{-vu}\eta_R(du)\le C$，用邻近的较小整数格热时和谱正性即可脱离网格。先取模糊子列；在任何 $\Re z>v>E_0^{-1}$，$u>U$ 的绝对尾为 $O(e^{-(\Re z-v)U})$。Wick 部分在这个半平面上指数消失，遂得 (3b)。

在额外满足 $\sup_{j\ge0}d_{2^jR}\le C d_R$、$\chi_Rd_R\ge c>0$ 的二幂尺度上，还有一份对数增益。$\chi_R$ 是原盒易感率。[原方差规范的两对远移界 (9)](first-order-magnetic-cluster.md#题面原方差规范下的远移)对相隔 $s\ge2$ 个宏观单位的两枚重复单位盒源给 $Cd_R s^{-1/2}$。四枚独立平移的盒也可用这个上盖：若 $g_1,g_2$ 在早侧，$h_1,h_2$ 在晚侧，对正四槽 $U$ 的两次平方不等式给 $U(g_1,g_2,h_1,h_2)\le\prod_{i,j} U(g_i,g_i,h_j,h_j)^{1/4}$；每个早晚中心距至少 $s-O(1)$，Schwartz 空间包络的盒系数可和。因此 $|D_R(s)|\le Cd_R s^{-1/2}$ 于这些真实热层。取 $s=(\lambda_R+\tfrac12\log\lambda_R)/E_0$ 向上格化，(3a) 中未除 $d_R$ 的冷却总变差为 $O(d_R/\sqrt{\lambda_R})$，$\mu_R^{\rm I}([0,e])\le C_e(d_R/\sqrt{\lambda_R})^{1-e/E_0}$。在 (3b) 也可改除 $d_R/\sqrt{\lambda_R}$，同一正谱紧性论证给其极限满足 $\int e^{-vu}\eta(du)\le C v^{-1/2}$ 于 $v>E_0^{-1}$，从而 $\eta([0,x])\le C\sqrt{x}$ 于小 $x$。这些额外尺度条件不用于 (1) 或 (6)。

## 能隙的正滤波及半线指数的同窗重建

写 $\sigma_R=e^{-(1+b_R)E}(\mu_R^{\rm W}-\mu_R^{\rm I})/d_R$、$\sigma_*=e^{-bE}\nu$。取 $0<\delta$，使一枚检出 $\sigma_*$ 正值的非负测试支撑离 $E_0$ 超过 $2\delta$。给定 $\alpha<\gamma<1$，可把该测试用实非负紧 Gevrey 光滑团卷积，保留严格正值和距离 $\delta$；记结果为 $\psi$。它的 Fourier 变换至多 $C'e^{-c'|t|^\gamma}$。可取标准紧团 $\exp[-(1-x^2)^{-\gamma/(1-\gamma)}]$ 于 $|x|<1$、其余为零并重标，导数为 Gevrey 阶 $1/\gamma$；卷积近似恒等可在固定分布所需的任意有限阶完成。

取 $a=2/\delta$、$N\ge2$，定义
$$
 K_N(v)=c_N\left[\frac{\sin(av)}{av}\right]^{2N},
                      \qquad c_N^{-1}=\int_{\mathbb R}\operatorname{sinc}(av)^{2N}\,dv.
$$
这是非负的概率密度，$\widehat K_N$ 支于 $[-2aN,2aN]$ 且模至多一。它是近似恒等：在原点 $O(N^{-1/2}/a)$ 宽区间积分给 $c_N\le C a\sqrt N$，在任何固定的原点邻域以外用 $|\operatorname{sinc}|<1$ 以及可积的平方尾。因此 $\widehat K_N(t)\to1$ 逐点。在 $|v|\ge\delta$ 还有
$$
                 \int_{|v|\ge\delta}K_N(v)\,dv\le C e^{-c_0 N},      \tag{3}
$$
因为除两次幂留给积分外，其余各因子绝对值至多 $1/2$。取 $N=\lceil 3c_0^{-1}\log(1/d_R)\rceil$，$T_R=2aN$。$\psi_N=K_N*\psi$ 非负，对 $E\ge E_0$ 至多 $C e^{-c_0N}$。由真隙内的符号，直接有
$$
                          \limsup_R\langle\sigma_R,\psi_N\rangle\le0.          \tag{4}
$$
软区中 Ising 谱可以任意大，仍具有 (4) 所需的负号。

反设 (1) 在某子列失效。该列的 $\widehat\sigma_R(t)$ 在 $[-T_R,T_R]$ 内被 $C'e^{c|t|^\alpha}$ 上盖，Fourier 号取 $e^{-itE}$。由加权 $L^\infty$ 弱星紧性再取子列；等价地，对 $\int|\widehat f(t)|e^{c|t|^\alpha}\,dt<\infty$ 的测试得到线性泛函 $\Lambda$，
$$
  \frac1{2\pi}\int_{-T_R}^{T_R}\widehat f(t)\widehat\sigma_R(-t)\,dt
                            \longrightarrow\Lambda(f).
$$
先选定 $\delta$，再固定实 Gevrey 截止 $\chi(E)$，令其在 $[-\delta,\infty)$ 等于一，在 $(-\infty,-2\delta]$ 为零。对 $\Re z>0$ 置 $f_z(E)=\chi(E)e^{-zE}$。其 Fourier 变换在每个 $z$ 紧集上由 $C'e^{-c'|t|^\gamma}$ 上盖，因为 $f_z$ 的各阶导数的 $L^1$ 范数至多 $CA^k(k!)^{1/\gamma}$；积分分部后优化 $k$ 即得。$z\mapsto f_z$ 在上述加权 Fourier 范数下全纯，局部微分只多乘 $-E$。

相同的 $K_N$ 能以指数精度重建正半线上的指数测试。在 $E\ge0$、$|v|\le\delta$ 时有 $f_z(E-v)=e^{-zE}e^{zv}$，因此
$$
 (K_N*f_z)(E)=c_N(z)e^{-zE}+O_z(e^{-c_0N}),\qquad
                   c_N(z)=\int_{|v|\le\delta}K_N(v)e^{zv}\,dv\to1 .             \tag{5}
$$
余项对所有 $E\ge0$ 一致，常数只依 $z$ 的紧集。用 $\|\sigma_R\|_{\rm TV}\le C/d_R$，(5) 的余项仍趋零。在正实轴以 $z_R=\lfloor zR\rfloor/R$ 代入，左边配对的极限由弱星紧性、$\widehat K_N\to1$ 及加权支配收敛给 $\Lambda(f_z)$，右边由实际整数热层给 $L(b+z)$。故 $\Lambda(f_z)=L(b+z)$，再由全纯性延至右半平面。

固定 $s>0$，令 $\psi_1(E)=e^{sE}\psi(E)$，则 $f_s\psi_1=\psi$。把 $\psi_1$ 作 Fourier 反演，$\Lambda(f_s e^{itE})=L(b+s-it)$；逐项积分合法，因为 $\|\widehat{f_s e^{itE}}\|_{L^1(e^{c|\cdot|^\alpha})}\le e^{c|t|^\alpha}\|\widehat f_s\|_{L^1(e^{c|\cdot|^\alpha})}$，$\widehat\psi_1$ 有更快的 Gevrey 衰减。候选缓增分布对同一积分给同一个值，故 $\Lambda(\psi)=\langle\sigma_*,\psi\rangle>0$。另一方面 $\widehat\psi_N=\widehat K_N\widehat\psi$ 只需上述有限实时间窗，弱星收敛和 $\widehat K_N\to1$ 给 $\langle\sigma_R,\psi_N\rangle\to\Lambda(\psi)$，与 (4) 矛盾。所有 $C$ 可取为固定常数乘 $1/\delta$，不依赖 $\alpha,c$。这证明 (1)。

在 (1) 选近最大点，令 $\theta_R$ 使余弦配对读出 $|D_R(b_R+it_R)|$。固定 $b>0$ 时 $D_R(b_R)/d_R\to L(b)$，故 (2) 两个补读数的有符号差恰为 $[D_R(b_R)\pm |D_R(b_R+it_R)|]/2$，给文首所述相反的吸收盈余。正差须由真实硬带中的 Wick 盈余付款。

## 只使用整数原热步的有限阶检验

还可把被测的有界效应完全写成真整数转移的多项式。固定 $\tau,b>0$，$r_R=\lfloor\tau R\rfloor$，$P_R=e^{-(r_R/R)\mathcal E_R}=T^{r_R}$；在 Wick 制备上使用相同次数的两份原单磁转移乘积。写 $T_j^{\rm Ch}$ 为 Chebyshev 多项式，避免与原转移混淆。令
$$
 c_{j,R}=\int T_j^{\rm Ch}(2e^{-(r_R/R)E}-1)\,
                       e^{-(1+b_R)E}(\mu_R^{\rm W}-\mu_R^{\rm I})(dE).
$$
存在 $C_\tau<\infty$，使对同样的任意 $c>0$、$0<\alpha<1$，
$$
 \lim_R \max_{0\le j\le C_\tau\log(1/d_R)}
                     e^{-c j^\alpha}|c_{j,R}|/d_R=\infty.           \tag{6}
$$
这里可选 $j_R\to\infty$，因每个固定多项式只有有限个已经识别的整数热矩。两枚互补正收缩 $[1\pm T_{j_R}^{\rm Ch}(2P_R-1)]/2$ 给和 (2) 同型的两笔吸收差。每个效果的原算符范数至多一；若用单项式逐项估算，系数的绝对和可随阶数指数增长。

证明令 $x=e^{-(r_R/R)E}$，$\bar\sigma_R$ 为 $\sigma_R$ 的推前，候选 $\bar\sigma_*$ 用 $x=e^{-\tau E}$。因 $b>0$，$e^{-bE}\nu$ 对 $[0,1]$ 上光滑函数的这一推前是有限阶分布。每个 $x^j$ 的两者配对都收敛，包括 $j=0$。在候选正软窗的像内取非负 Gevrey 测试 $\phi$，使 $\langle\bar\sigma_*,\phi\rangle>0$。真实硬带位于 $x\le e^{-(r_R/R)E_0}$，最终与 $\operatorname{supp}\phi$ 相距固定。取 Bernstein 多项式
$$
      Q_N(x)=\sum_{l=0}^N\phi(l/N)\binom Nl x^l(1-x)^{N-l} .
$$
$Q_N\ge0$，在硬带以二项偏差界上盖为 $Ce^{-c_1N}$。其每阶导数的上界为 $\|\phi^{(k)}\|_\infty$，来自 $N!/(N-k)!$ 乘网距 $1/N$ 的 $k$ 次差分；同一公式与二项集中给 $Q_N\to\phi$ 在每个固定 $C^k[0,1]$ 范数成立。因此所有 $Q_N((1+\cos\theta)/2)$ 都有统一的 Gevrey-$1/\gamma$ 导数界，$k$ 次链式法则中解析内函数只把 $CA^k(k!)^{1/\gamma}$ 的 $C,A$ 增大固定倍数。其至多 $N$ 个余弦阶数的系数均由 $Ce^{-c'j^\gamma}$ 上盖，且每个固定阶的系数收敛。

取 $N=\lceil3c_1^{-1}\log(1/d_R)\rceil$。硬泄漏和 Ising 谱符号给 $\limsup\langle\bar\sigma_R,Q_N\rangle\le0$。若 (6) 有一条有界子列，对 $Q_N$ 的 Chebyshev 展开逐项使用固定热矩收敛，统一的 $e^{-c'j^\gamma+cj^\alpha}$ 尾可求和，所得极限却为 $\langle\bar\sigma_*,\phi\rangle>0$。候选有限阶还保证其自身的 Chebyshev 矩只按 $j$ 的固定幂增长，故同一次展开在候选侧也合法。此即 (6)。

仅凭正谱和欧氏首阶，(1) 的时长一般不能改为 $o(\log(1/d_R))$。[现成硬谱例的式 (6)–(7)](relay-chain-hard-pair.md#正转移在对数长热窗中如何产生表观软谱)在 $|t|\le\kappa m$、固定附加热宽 $b$ 的 $b+it$ 上，其二项级数绝对尾也至多 $e^{-c'm}$：取 $\kappa$ 小使 $|1-e^{-s_m(b+it)}|\le y_0$，用 $\sum_{k>m}(\lambda_m)_k y_0^k/k!\le2^{-m}(1-2y_0)^{-\lambda_m}$；谱卷积的额外误差是 $O(m e^{-m})$。该例的 $\log(1/d_m)\asymp m$，整段真实时间可以保持有界的归一响应。

两个检验给出的都是同一原吸收相对 $d_R$ 的放大，绝对值仍可能趋零。若从原最近邻动力学证明 (1) 或 (6) 的左边对某个 $\alpha<1,c>0$ 沿子列有界，即可排除正软谱首阶；目前未取得这个上盖。只给每个固定检查次数或每个固定热时的首阶收敛，与 (6) 相容。
