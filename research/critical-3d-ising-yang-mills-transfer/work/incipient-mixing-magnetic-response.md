# 下一份磁量出现以前的远端更换与原格热响应

取三维最近邻零场无限自由态，$\beta_c=c$，$q_\beta(s)=G_\beta(0,se_1)$，$u_{\beta,s}=\sum_{Q_s}G_\beta(0,y)$。假设剩余的全高斯反设下有一列旧长度 $a\to\infty$、磁量 $U$，其临界两点测度除以 $U$ 后在 $a$ 单位趋于概率 Yukawa 核 $C_m(y)=m^2e^{-m|y|}/(4\pi|y|)$，$m>0$。本页的原磁端皆可取预先指定的轴上格站。这里除了比较不同端距，也在同一真实两源上只改变两枚端键，给出必须出现的一项磁响应。旧尺度的局部有色边检验已有近一的辨认率。[真实有限格检验及其六面费用 (2)–(8)](incipient-root-mass-balance.md)

## 同一无序温度及可指定的第二枚外端

既可取 $\beta=c$，也可取 $\beta=c-t/U$，其中 $t>0$ 先固定。任给固定温宽 $0\le t\le T$，旧角向两点及盒质量在各个固定倍率上一致保留原核；在严格无序的部分还有
$$
        \chi_\beta/U\longrightarrow\infty,\qquad \xi_\beta/a\longrightarrow\infty .
                                                                         \tag{1}
$$
确实原近根连接给 $(c-\beta)\chi_\beta\to\infty$，于是 $\chi_\beta/U\ge (c-\beta)\chi_\beta/T$。若某列 $\xi_\beta\le K a$，同温的 $\chi_\beta\le C u_{\beta,\lceil\xi_\beta\rceil}$ 及 $u_{c,\lceil Ka\rceil}/U\to C_m(Q_K)\le1$ 与之冲突。旧核用 $\delta u_{c,a}=O_T(1)$ 的真实热窗刚性逐点保到 $\beta$。可再慢选共同 $T_n\to\infty$，但以下各格估计也可在每个已给定的温度上单独读取。[单位热窗的逐点稳定 (1)](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md) · [真实暖长度和易感率 (1)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md) · [临界近根与 $(c-\beta)\chi_\beta$ (2)](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)

在同一温度只由两点选取
$$
 b=\min\{r:u_{\beta,r}\ge3U\},\qquad
 \ell_s=\log[q_\beta(s)/q_\beta(s+1)],\qquad
 j_\kappa=\min\{s\ge1:a\ell_s\le\kappa\},\quad 0<\kappa<m .
$$
取整不影响以下结论。$b$ 有限且 $b/a\to\infty$。在无序侧，由固定大倍 $\xi_\beta$ 内可收取九成易感率，还可取 $b\le C\xi_\beta$。轴向正转移使 $\ell_s$ 非负、非增，尾极限在无序侧为 $1/\xi_\beta$，临界为零。对任一固定 $L>0$，$a\ell_{\lfloor La\rfloor}\to m+1/L$，由旧轴核的一致收敛与对数凸性以两侧割线夹逼。因而 $j_\kappa/a\to\infty$，并有反向距离上盖
$$
        u_{\beta,j_\kappa}\le\tfrac32 U,\qquad
        j_\kappa/a\le (3/\kappa)\log(b/a)+C_{\kappa,m}.                \tag{2}
$$
取固定足够大 $A$，旧核给 $q_\beta(\lfloor Aa\rfloor)\le C_m U a^{-3}e^{-mA}/A$，$u_{\beta,\lfloor Aa\rfloor}\le(1+o(1))U$。从 $Aa$ 直至 $j_\kappa$，轴腿至少按每步 $e^{-\kappa/a}$ 衰减。由 MMS 把整张最大范数半径 $s$ 的壳以 $C s^2 q_\beta(s)$ 上盖，其新增磁量至多为 $C_{\kappa,m}U(A+1)^2e^{-mA}$。这给首式。定义 $b$ 迫使 $j_\kappa<b$ 且 $b^3q_\beta(j_\kappa)\ge c' U$；与刚用的指数上盖合并便得次式。已有在白项加 Coulomb 的两级谱上以指定低带标定的交界；(2) 只需真实磁量第一次增加到 $3U$，容许其间有任意多谱带。[此前两级切核的倾斜谱交界 (8)–(9)](thermal-two-scale-spectrum.md)

在 $S=B_{Ba}$ 数一枚真正 $0,se_1$ 有源加独立真空的根站，总数记 $X$。另可只在 $D=Q_{3Ba}$ 内见证从 $0$ 的连接，记 $X_D$。取固定大 $B$ 后再取 $\kappa>0$ 使 $\kappa B$ 足够小。当 $s\ge j_\kappa+3Ba+3$，MMS 及 $\ell$ 单调给每个 $y\in S$
$$
        e^{-4\kappa B-o(1)}
        \ \le\frac{G_\beta(y,se_1)}{q_\beta(s)}
        \ \le e^{4\kappa B+o(1)},\qquad
        E^{0,se_1;0}_\beta X_D\le E X\le (1+o(1))e^{4\kappa B}U .     \tag{3}
$$
具体以 $q_\beta(s+\lceil3Ba\rceil)$、$q_\beta(s-\lceil Ba\rceil)$ 从两侧夹住分子，再用准确一访。这是对上述距离以外**所有整数端点 $se_1$** 的上盖。

另一侧，在 $s=\lfloor La\rfloor$，先固定 $B,L$ 作格极限，再令 $L\to\infty$、$B\to\infty$，有 $X_D/(BU)\to m/2$ 依概率成立。真实一访与有序两访在这个温度具有相同旧核，六面镜像留在同温；因此原边检验的证明逐项适用。由 (3)，任给误率 $\epsilon$，可固定 $B,\kappa$，使同一检验 $X_D>mBU/4$ 在所有 $s\ge j_\kappa+3Ba+3$ 的概率都小于 $\epsilon$，而在每个充分大固定 $L$ 的端点 $\lfloor La\rfloor e_1$ 都大于 $1-\epsilon$，所需 $n$ 可以依赖 $L$。补入同律真空再积分，使这个差也是两枚指定有限端在 $E(D)$ 上单色原边律的总变差下盖。较远端现在可直接取 $\lceil j_\kappa+3Ba+3\rceil e_1$，它至多需 $O_{\epsilon,m}(a\log(b/a))$ 格。此处只给这一项实际旧胞统计熄灭的距离，没有上盖全部边报告到 IIC 的总变差。[原两访、局部连接及一访配平 (3)–(6)](incipient-root-mass-balance.md)

固定每个严格无序 $\beta$ 和该次有限旧胞，也可先把轴端 $N e_1$ 送至无穷。真正的 Ornstein–Zernike 渐近给 $G_\beta(y,Ne_1)/q_\beta(N)\to e^{y_1/\xi_\beta}$；轴向质量范数的梯度由格对称性确定。再取 (1) 的温列，这个比在旧胞单位趋一。此处仅在每个固定温度使用远距渐近，(2)–(3) 则直接给足够远的一枚有限格站，未要求 Ornstein–Zernike 误差随温度一致。[Campanino–Ioffe–Velenik，定理 A、B](https://arxiv.org/html/math/0111274)

## 必须出现一对有超出逆平方响应的真实端键

仍在 (2) 的**同一温度**，取 $\kappa<m$。存在 $s/a\to\infty$、$s\le j_\kappa$ 的实际轴距，使
$$
             s^2 D_\beta(s)\longrightarrow\infty,\qquad
 D_\beta(s)=\frac{q_\beta(s-1)q_\beta(s+1)}{q_\beta(s)^2}-1\ge0 .
                                                                         \tag{4}
$$
事实上对每个大固定 $L$，从 $\lfloor La\rfloor$ 至 $j_\kappa$ 的 $\ell_{s-1}-\ell_s=\log(1+D_\beta(s))$ 之和至少 $(m-\kappa-o(1))/a$。而在 $s\ge La$ 全段，$\sum s^{-2}\le C/(La)$。故该区间内的 $\max_s s^2D_\beta(s)\ge c(m-\kappa)L$。先取格极限再缓慢增加 $L$。多枚中间谱带平分总斜率降幅时，该结论也成立。

令 $e=(0,e_1)$、$f=(se_1,(s+1)e_1)$。两枚真实近邻键方向相同，一枚从起端向内，另一枚从终端向外。在原齐次温度只对它们的耦合 $J_e,J_f$ 求混合热导，记 $E_{ij}=\sigma_i\sigma_j$。用 $\sigma_x^2=1$，有
$$
 -\partial_{J_e}\partial_{J_f}\log G_\beta(0,se_1)
    =D_\beta(s)+\operatorname{Cov}_\beta(E_e,E_f).                    \tag{5}
$$
对磁配分而非其对数同时插入两键，原磁端正好被换为 $e_1,(s+1)e_1$，其腿仍为 $q_\beta(s)$。分别插一键则给 $q_\beta(s-1)$ 和 $q_\beta(s+1)$。普通配分的二阶对数导另给非负键能协方差，遂得 (5)。这一选向使两项同号。它的第一项也等于先前两枚外向奇边的归一协方差在相邻半径上平移所得的量。[原两端奇边的协方差及其泡平均 (3)–(4)](marginal-kinetic-matching.md#同一对真实磁源的两枚近邻键与两颗星)

两键各加预定强度 $\lambda>0$ 仍可读到这个差。写 $G^e,G^f,G^{ef}$ 为加相应键后的同一两端磁腿，$t=\tanh\lambda$、$u=q_\beta(s-1)/q_\beta(s)$、$w=q_\beta(s+1)/q_\beta(s)$。每枚键乘 $1+tE$ 的共同 $\cosh\lambda$ 抵消，故
$$
 \log\frac{G^eG^f}{G_\beta G^{ef}}
 \ \ge\ -\log\!\left(1-\frac{t^2D_\beta(s)}{(1+tu)(1+tw)}\right)
 \ \ge\ c_\lambda D_\beta(s).                                         \tag{6}
$$
实际普通自旋配分另乘的因子至少为一，由 GKS。$u,w$ 对所有近临界温度有界，局部 GKS 可用 $\tanh\beta$ 的倒数支付。于是同一真实端点与一对固定大小的热扰动在 (4) 的距离上有严格超出 $s^{-2}$ 的混合响应。若独立证出 (5) 或 (6) 的 $C/s^2$ 上盖，则排除单质量泡分支。

在原精确临界，该读数还有整段对数质量。令 $A_s$ 为 (5) 的右端。全高斯时 $q_c(s)=s^{-3/2+o(1)}$，且分离的普通键能相关至多 $s^{-3+o(1)}$。因而
$$
 \frac1{\log R}\sum_{s=2}^R s A_s\to\tfrac32,\qquad
 \frac1{\log R}\sum_{s=2}^R s(A_s-s^{-2})\to\tfrac12 .               \tag{7}
$$
分部求和给 $\sum_{s=1}^R s\log(1+D_c(s))=-\log q_c(R)-R\ell_R$。由单调性 $R\ell_R\le C\log[q_c(\lfloor R/2\rfloor)/q_c(R)]=o(\log R)$，而 $\ell_s\to0$ 允许把对数换为 $D_c(s)$。普通热协方差的加权和有限。单位 $s^{-2}$ 是三维单质量 Yukawa 在相同两枚端键磁比中的领先项，(4) 还把异常大的一次原响应定位在下一份磁量归集以前。[分离原键的热尾 (9)–(11a)](local-bond-damage.md)

两组真实磁源也可读同一个差。为简洁以 $j$ 代表轴站 $je_1$。取 $(0,s+1),(1,s)$ 的两份有源流，记两源分量在总图中分离的普通率为 $p_{\rm 外}$。改取 $(0,s),(1,s+1)$ 的两份，记同一事件概率为 $p_{\rm 平}$。只更换最远的相邻两枚格端。switching 使总图四端全连的未归一整数权严格相同，故
$$
  p_{\rm 外}-p_{\rm 平}
   =\frac{D_\beta(s)}{1+D_\beta(s)}(1-p_{\rm 平})\ge0 .                \tag{7a}
$$
沿 $\beta\to c$、$s\to\infty$，固定近端 $0,1$ 的两份有源流以趋一概率实际接在一起。先由临界 IIC 在某枚固定盒中的有限连接见证取得任给精度，再由 Panis 的局部近临界混合同时移到足够晚的真实温度与足够远的两个磁端。因而 $p_{\rm 平}\to0$。在 (4) 的旧温列还有 $D_\beta(s)\to0$：对固定大 $L$ 和 $s\ge La$，$\ell_{s-1}\le C_{L,m}/a$。所以同一列必有 $s^2(p_{\rm 外}-p_{\rm 平})\to\infty$。精确临界的整段式 (7) 也给 $(\log R)^{-1}\sum_{s\le R}s(p_{\rm 外}-p_{\rm 平})\to3/2$。在旧核温列上，若能独立控制这种只交换相邻外端的实际分离率差为 $O(s^{-2})$，就直接排除单质量泡，无需先上盖整胞报告的总变差。[临界相邻两根的有限见证与近临界联合极限](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md#有限体积中相邻磁根的热斜率)

## 谱底在真实温度获得多少磁量

在独立的温度读数中，固定 $K<\infty$、$0<k<m$。对所有无序温度 $\xi_\gamma\le K a$，设 $\nu_\gamma$ 为零横向动量转移的正谱，层和 $A_\gamma(j)=\int e^{-|j|E}\nu_\gamma(dE)$。则一致有
$$
        \frac1U\int_{E\le k/a}\coth(E/2)\,\nu_\gamma(dE)\to0 .
                                                                         \tag{8}
$$
若仍有固定正份额，按轴向的完整层和在 $|x_1|\ge j a$ 读磁量。每个 $E\le k/a$ 的几何尾占其自身总层和至少 $c e^{-kj}$，故暖磁测度该处至少有 $c'U e^{-kj}$。对 $\xi_\gamma\le K a$，暖空间测度在 $a$ 单位一致紧。确实在 $s\ge a$ 用 $q_\gamma(s)\le q_c(\lfloor a/2\rfloor)e^{-(s-a/2-O(1))/(Ka)}$ 逐壳求和。其任一子极限又由 (1) 的临界概率 Yukawa 磁测度从上支配，轴向投影为 $(m/2)e^{-m|x_1|}dx_1$ 的上界。先取格极限、再取大 $j$ 即与 $k<m$ 矛盾。此推导允许整枚低带含有多个近极点。[真实磁层谱与易感率规范](warm-length-endpoint-weight.md)

更具体地，若这里 $\chi_\gamma/U\to\theta>0$，把 $\coth(E/2)\nu_\gamma/U$ 推到 $e=aE$。任何子极限 $\lambda$ 都有总量 $\theta$、支撑于 $[m,\infty)$ 且 $\int e\,d\lambda\le m$。在 $e=\infty$ 有原子会让上述轴向边际在零处有原子，由临界连续上盖排除。其余部分的轴向密度为 $\tfrac12\int e e^{-e|x_1|}d\lambda(e)$，在 $x_1\to0$ 给一阶矩上盖。特别 $\lambda([m+\epsilon,\infty))\le m(1-\theta)/\epsilon$。若 $\chi_\gamma/U$ 接近一，而 $\xi_\gamma/a$ 是充分大的固定倍数，则磁量仍集中在旧带，真正贴近暖谱底的整段能量只能负担 $o(U)$。

这个低带约束可在整段真实温度中累加。令 $m_\gamma=1/\xi_\gamma$，$P_\gamma$ 为真最低极点所占易感率份额，$P_{\gamma,L}$ 为带 $m_\gamma\le E\le Lm_\gamma$ 的份额。取温段 $I=[\gamma_1,\gamma_2]$，实际指数长度从 $r_0$ 增到 $2^n r_0$，令 $r_j=2^jr_0$、$h_j=r_j^3 q_c(\lfloor r_j/2\rfloor)$、$H_I=\sum_{j=0}^{n-1}h_j$。对 $\xi_\gamma\in[r_j,2r_j]$ 有
$$
 \chi_\gamma P_{\gamma,L}\le C_L h_j,\qquad
 \gamma_2-\gamma_1\ge \frac{c n^2}{\omega(\gamma_1)H_I},\qquad
 \chi_{\gamma_1}^{-1}-\chi_{\gamma_2}^{-1}
      \ge \frac{c n^2}{B_{C2^n r_0}\omega(\gamma_1)H_I}.             \tag{9}
$$
$\omega(\gamma_1)\to0$ 是同温相邻两源对所有相反指数倾斜的分离率上包络。每个低带能量在 $r_j\le |x_1|\le2r_j$ 负担其易感率的至少一个 $L$ 相关正常数。在最大范数外壳 $s\ge r_j$，MMS、正转移及 $q_\gamma(s)\le q_c(\lfloor r_j/2\rfloor)e^{-(s-r_j/2-O(1))/(2r_j)}$ 给总磁量上盖 $C h_j$。原模型的热导给 $d\log\xi/d\gamma\le C\omega(\gamma_1)\chi_\gamma P_\gamma$，每倍程付一次 $\log2$。合计后用 $\sum_j h_j^{-1}\ge n^2/H_I$。最后一式来自 $-\partial_\gamma\chi_\gamma^{-1}=6b_0(\gamma)\gtrsim1/B_\gamma$，$B_\gamma\le C B_{C2^nr_0}$。[同一温度、倾斜磁源的热导 (1)–(5)](warm-length-endpoint-weight.md) · [真实暖泡上盖 (1)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

例如选回真实平台内的一段 $a\ll r_0<2^n r_0\ll b_0$，其中每个固定 $L$ 有 $u_{c,Lb_0}/U\to1$。这样的 $b_0$ 可由一枚旧核选出。将每个 $h_j$ 以互不交的内侧体积壳支付，得 $H_I=o(U)$。若起温仍有 $\chi_{\gamma_1}\gtrsim U$，则真实温度平均上的方向效应必须发散。写 $b_\gamma^\circ$ 为热质量导数所读的谱底相反倾斜的两源分离率，$b_0(\gamma)$ 为零倾斜时的原两源分离率，$\Delta y=\chi_{\gamma_1}^{-1}-\chi_{\gamma_2}^{-1}$。以 $d\log\xi/(n\log2)$ 在该温段采样，对 $0<\eta<1$ 有
$$
 \Pr\!\left\{\frac{b_\gamma^\circ}{b_0(\gamma)}
          \le \frac{\eta n^2}{H_I\Delta y}\right\}\le C\sqrt\eta .
                                                                         \tag{10}
$$
确实 $d\log\xi\le C h_j(b_\gamma^\circ/b_0(\gamma))(-d\chi_\gamma^{-1})$。$h_j>H_I/(\sqrt\eta n)$ 的倍程至多 $\sqrt\eta n$ 枚。在其余倍程把事件上的两个因子上界代入，消费的 $d\log\xi$ 合计至多 $C\sqrt\eta n$。于是 $\chi_{\gamma_1}\gtrsim U$、$H_I=o(U)$ 时，任一固定正分位上的典型比值至少按 $n^2U/H_I$ 的量级增长，常数依所取分位。$b_\gamma^\circ$ 按真实极点的单侧热导定义，允许只在几乎处处的温度读取。若这种方向分离比在同一段上有正份额维持有界，必有 $\chi_{\gamma_1}/U\to0$ 或上述平台假设失效。[只用旧核选出的原磁量平台 (1)–(4)](multiscale-white-magnetic-mass.md)

(2)–(6) 在原格定位了一个终端热响应异常及一项实际方向测试失效的距离。(8)–(10) 则限制谱底在同一物理温度能用多少磁量来移动。当前尚缺对两个端键的混合磁功、或原低带启动时的方向分离比的一项独立上盖；仅有有限旧窗中的 Brownian 占时律不足以完成非高斯证明。
