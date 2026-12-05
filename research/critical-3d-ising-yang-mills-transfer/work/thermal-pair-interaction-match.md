# 无序侧两条磁源的接通宽度与胞内硬自旋平方差

取三维最近邻、单位耦合、无外场 Ising 的原无序态，$m=1/\xi_{\rm ax}(\beta)$、$a=\lceil1/m\rceil$、$c/2\le\beta<c=\beta_c$。$h_a=u_a/a^3$ 是原临界磁量。$\theta$ 为第零层反射，$U$ 为法向平移 $a$，$\tau_z$ 为切向平移。在深度 $[a/4,a/2]$ 内放边长 $a_0\asymp a$ 的立方 $P$，边长取二幂，以 $X=|P|^{-1}\sum_P\sigma$、$Y=X^2-E_\beta X^2$ 为磁源。匹配 Gaussian 用原暖格上准确相同的磁两点和相同的测试。令
$$
 H_{n,z}=\langle\theta Y,U^n\tau_zY\rangle_\beta,\qquad
 K_{n,z}=2\langle\theta X,U^n\tau_z X\rangle_\beta^2,\qquad
 S_{\beta,a}=h_a^{-2}\sum_{n\ge1}n e^{2man}H_{n,0}.
$$
$H$ 是真实偶转移，$K$ 是两套独立奇磁转移的对称张量。$S_{\beta,a}$ 是真实正谱在两粒子阈值的矩。将 $Q=e^{2ma}T^a$ 限在 $Y$ 的循环空间，便是 $h_a^{-2}\langle[Y],Q(1-Q)^{-2}[Y]\rangle$，按正谱积分解释。$H_{n,0}\le K_{n,0}$ 和正谱保证此处 $Q$ 支撑在 $[0,1]$。

每个固定 $\beta<c$ 和固定 $a$ 都有 $S_{\beta,a}<\infty$。将 $Y$ 展开为有限个偶自旋单项式，Ott–Velenik 沿这一根固定轴向，逐项将 $e^{2man}H_{n,0}$ 上盖为 $C_{\beta,a}/[n^2\log^2(2+n)]$，重合站的常数已经中心化掉。另一方面，普通两点的 Ornstein–Zernike 渐近给 $e^{2man}K_{n,0}\gtrsim_{\beta,a} n^{-2}$，故同一个 Wick 阈值矩为无穷。固定端集的两个定理均未给趋临界时的一致常数。[Ott–Velenik，定理 1.1、1.2](https://www.unige.ch/~velenik/papers/OV18.pdf#page=3) · [有限原磁窗的两份正转移矩 (1)–(7)](warm-pair-return-length.md)

## 一倍指数长度上的接通宽度

在上述 $P$ 的镜像作近端盒，远端为 $P'=UP$，其概率平均记作 $X'$，以 $F_x=G_\beta(\sigma_x,X')$ 表一条未经改动的磁腿。假定近端盒内 $\kappa h_a\le F_x\le C h_a$，其中 $\kappa>0$ 固定。上界由临界两点及 MMS 给出。下界只需实际温度的一倍长度读数。例如式 (3) 中的真实窄能带 $z_\beta(1)\ge c_0$ 已经足够。这比要求整个协方差为单质量弱，也没有把弱收敛得到的原子当作每个温度的实际最轻态。

将近盒分为边长 $s$ 的二幂子胞。均匀选一胞，再在其中独立均匀取 $x,y$。在 $P'$ 独立均匀取 $z,w$。以 $G_\beta(x,z)G_\beta(y,w)$ 重新加权这四端，再独立取 $xz,yw$ 两份原整数源流。$p_\beta(s)$ 为四端在这两份流的并支撑中同通的概率。令
$$
 K_s=2\,\mathbb E_{x,y}F_xF_y,\qquad
 H_s=\mathbb E_{x,y}\operatorname{Cov}_\beta(\sigma_x\sigma_y,(X')^2).
$$
这里 $\mathbb E_{x,y}$ 是未按磁腿改权的子胞地址平均。交换引理及两个远端的对称性准确给 $p_\beta(s)=1-H_s/K_s$。在所有子胞编排中，含两枚等号近端 $x=y$ 的报告也按原硬自旋计，特别 $p_\beta(1)=1$。定义 $s_\beta$ 为首个满足 $p_\beta(s)\le1/2$ 的二幂，不要求整个距离剖面单调。

写 $\chi=\chi(\beta)$、$b_0(\beta)=\chi'(\beta)/(6\chi^2)$。若所有临界子列高斯，所选一倍长度磁腿条件成立的每列温度最终都有这个首尺度，且
$$
 \boxed{\displaystyle
 c\kappa\,\frac{u_a}{\chi}\,b_0(\beta)^{-1/2}
       \ \le\ s_\beta\ \le\
 C\kappa^{-2/3}a\,d_{Ca}^{1/3},\qquad
 c'\kappa^2\le p_\beta(s_\beta)\le\frac12 .}                         \tag{A}
$$
左端在三维剩余分支趋于无穷，而右端是 $o(a)$。这给出一份真正未加场的四端报告，其接通与分离都有固定概率。两枚远磁端离近胞 $\asymp a$，而近端是在首个过渡宽度内制备。只要在一列保住远腿的温度独立证明 $s_\beta/a$ 有正下界，即得 $d_{Ca}$ 有正下界。当前证明只从热导给出 (A) 左端。

**从微观近邻到整个近胞。** 对每个实际远平方 $Y'=(X')^2$，定义
$$
 M_{xy}=\frac{-\kappa_{4,\beta}(\sigma_x,\sigma_y,X',X')}{2F_xF_y}.
$$
这是单位向量的 Gram 矩阵。对任意有限实数列 $v$，Ding–Song–Sun 逐对给 $\operatorname{Var}_{t v}(X')\le\operatorname{Var}_0(X')$，因 $X'$ 的系数非负。沿有号实场在 $t=0$ 取二阶便得未归一矩阵正半定。硬站 $\sigma_x^2=1$ 给对角元为一。有限盒先取导、再耗尽局部磁端即可。于是对相应单位向量 $v_x$ 有
$$
 \|v_x-v_y\|^2=2(1-M_{xy})
  =\frac{\operatorname{Cov}_\beta(\sigma_x\sigma_y,Y')}{F_xF_y}.     \tag{B}
$$
固定一枚真近邻 $e=ij$。该协方差是两种跨配对的磁权乘各自的原双源分离率。放开远端的 $P'$ 限制，并保留远端权重上盖 $|P'|^{-2}$，得到
$$
 0\le\operatorname{Cov}_\beta(\sigma_i\sigma_j,Y')
  \le \frac{2\chi^2}{|P'|^2} b_0(\beta).
$$
$b_0$ 确是按 $G_\beta(i,z)G_\beta(j,w)/\chi^2$ 从全格取两远端、再取两份有源流的分离概率。将全格磁易感率对全部无向格键求导，用三轴平移对称和两种配对，系数即为六。在同一子胞内沿格路用 (B) 的三角不等式，遂有
$$
 1-p_\beta(s)\le C s^2\,b_0(\beta)
                                  \left(\frac{\chi}{\kappa u_a}\right)^2 .
                                                                         \tag{C}
$$
这一步使用原态的热导，未向两条磁路添加真空。[任意有号外场下的磁协方差比较](https://arxiv.org/abs/2107.09243) · [相邻磁根的真实温度微分及三维极限 (2)](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)

$b_0(\beta)\to0$ 在这里用三维的输入。Panis 定理 3.1 适用于 $d\ge3$。其 (3.2) 是无序侧以磁易感率取端点的局部极限，(3.1) 才是在已到精确临界后指定两远端的极限。在此三维 $rG_c(re_1)\to0$ 的分支，两个临界有源 IIC 在联合整数支撑中几乎必有一条有限路接通两固定根。先要求该见证留在固定盒，再用 (3.2) 对未限制的暖端点取极限，最后扩大见证盒，于是 $b_0\to0$。远窗中的取样只用前面的正权上盖转回这条暖积分。另一方面，$\chi\le C u_a$ 总成立，保住 $F_x$ 又给 $\chi\ge |P'|F_x\ge c\kappa u_a$。因此外围取样真正支付的 $\chi/u_a$ 夹在已知两侧。[Panis 定理 3.1，式 (3.1)、(3.2)](https://arxiv.org/html/2406.15243v2#S3.SS1) · [暖磁量与轴向指数长度 (1)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

另一方向只在近岸融合。所有 $s$ 胞平均后的 $(x,y)$ 联合地址权至多为整枚近盒独立地址权的 $|P|/s^3$ 倍。负四阶对各站非负，四槽 Hölder 和临界大平台上盖遂给 $p_\beta(s)K_s\le C d(a/s)^3 h_a^2$。因 $K_s\ge2\kappa^2 h_a^2$，取 $s\ge C\kappa^{-2/3}a d^{1/3}$ 即到达分离率至少一半的区间。取整只改常数。反过来，在母胞内独立取两站有 $1/8$ 的概率沿用同一子胞，故 $p_\beta(s)K_s\ge p_\beta(s/2)K_{s/2}/8$。在首尺度，右边的接通率超过一半，且 $K_{s/2}/K_s\ge c\kappa^2$。所以 $p_\beta(s_\beta)$ 本身也有正常数下盖。合 (C) 得 (A)。

## 真实单磁谱在扩散宽度内的量

记 $A_\beta(j)=\sum_zG_\beta(z,j)=\int_m^\infty e^{-jE}\nu_\beta(dE)$，
$$
 z_\beta(t)=\min\{1,(a/u_a)\nu_\beta([m,m+t/a])\}.
$$
若所有临界磁场子列高斯，取 $d=d_{Ca}$ 为覆盖原窗的固定平台缺口，$L=\log(1/d)$。平方边际给 $h_a=a^{-3/2+o(1)}$、$L=o(\log a)$，$L\to\infty$。有原量的下盖
$$
 S_{\beta,a}\ \ge\ c_1\sum_{1\le n\le c_2 L}
                      \frac{z_\beta(1/n)^2}{n}-o(1).                 \tag{1}
$$
因此若真正极点保有 $a\nu_\beta(\{m\})\ge c_0u_a$，则 $S_{\beta,a}\gtrsim_{c_0}\log L$。哪怕极点变轻，(1) 仍测试所有实际窄能带。若沿一列温度其和发散，而真偶阈值矩有界，便得原场非高斯子列。

证明需要在 $n$ 随温度增大时有一粒子下盖。原模型的坐标、面对角反射及轴磁 Stieltjes 表示给任意固定 $0<\epsilon<1/4$
$$
 \left|G_\beta(x)-\int_m^\infty
 \frac{2\sinh E}{4\pi |x|}\,
          e^{-2\sinh(E/2)|x|}\,\nu_\beta(dE)\right|
                    \le C_\epsilon |x|^{-2+\epsilon}\quad(|x|\ge1).
                                                                         \tag{2}
$$
这里使用角向比较的绝对误差，常数可对 $c/2\le\beta<c$ 取一致。其动量证明只用同一原格各坐标及面对角方向的正圆周 Poisson 表示、立方对称、单站振子总质量上盖，及实轴红外上盖 $C/|k|^2$。这些输入在此温段有相同上盖。故 $|\widehat G_\beta(k)-F_\beta(|k|^2)|\le C/|k|$，$F_\beta(v)=\int (v+2(\cosh E-1))^{-1}(2\sinh E)\nu_\beta(dE)$。实空间反演所需任意固定阶 $j$ 的方向差分，在 $|v\cdot x|\gtrsim |x|$ 时由同温正转移及红外界给 $C_j|x|^{-1-j}$。动量壳的分部、选 $j$ 使误差为 $O_\epsilon(|x|^{-2+\epsilon})$，亦不随温度。这里没有延拓固定 $\beta$ 的 OZ 误差。[全角动量比较的证明 (1)、(4)–(5)](../../critical-3d-ising-lorentzian/work/spectral-binder-sum.md#原格的定量角向比较) · [实空间分部及同一质量测度](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md) · [随温度一致的方向差分](../../critical-3d-ising-lorentzian/work/rotation-spectral-reserve.md)

对于 $\theta P$ 与 $U^n\tau_z P$ 中的任一端对，若 $|z|_\infty\le C_0 a\sqrt n$，则其欧氏间距 $r$ 落在 $na\le r\le na+C'a$。保留 (2) 中 $E\le m+1/(an)$ 的真谱，$\sinh E\ge m$，且在 $n\le O(L)$ 时此能带有 $2\sinh(E/2)r\le man+C''$。因此每一条跨腿有
$$
 \frac{e^{man}G_\beta(x-y)}{h_a}
        \ \ge\ \frac{c\,z_\beta(1/n)}{n}-a^{-1/2+\epsilon+o(1)}
                \qquad(1\le n\le C L).                              \tag{3}
$$
左端非负。由 $\chi(\beta)\le C u_a$，径向积分及其一阶径向导数也分别至多 $C h_a e^{-man}/n$ 及 $C(h_a/a)e^{-man}/n$。确实 $s=2\sinh(E/2)\ge m$，测度 $s^{-2}(2\sinh E)\nu_\beta(dE)$ 的总量恰是 $\chi(\beta)$，而 $\sup_{s\ge m}s^k e^{-sr}\le C_k a^{-k}e^{-man}$ 对 $r\ge na,\ n\ge1$ 及所需的 $k$ 成立。

原四槽 Hölder 与原临界未归一四阶的增键上盖给 $0\le K_{n,z}-H_{n,z}\le C d h_a^2$，常数不随 $n,z$。在 (3) 平方后以 $(v-w)_+^2\ge v^2/2-w^2$ 扣除绝对误差，再乘归一阈值权求和。取固定 $c_2>0$ 足够小使 $d \sum_{n\le c_2L} n e^{2man}=o(1)$，即证 (1)。两根真实暖磁腿由此均留在同一个扩散宽度的中心区。还可将 (1) 的左端换为
$$
      \frac{1}{a^2h_a^2}\sum_{n\ge1} e^{2man}
                     \sum_{|z|_\infty\le c'a\sqrt n} H_{n,z}.        \tag{4}
$$
每个 $n$ 有 $\asymp a^2 n$ 枚实中心地址。固定温度 (4) 仍有限，只用法向反射 Cauchy–Schwarz 及横向平移给 $0\le H_{n,z}\le H_{n,0}$。对偶关联无需调用随方向变化的 OZ 常数。

## 真正局部的硬平方差与逐胞匹配

以下在真实极点保重 $z_\beta(0)\ge c_0>0$ 的温列。取固定 $0<\gamma<1/3$，令 $b$ 为与 $a d^\gamma$ 可比的二幂，分 $P$ 为边长 $b$ 的同形子胞。在每个子胞 $B$ 写 $M_B=|B|^{-1}\sum_{x\in B}\sigma_x$。测量同一盒中各胞磁化的内部方差
$$
 D_b=\frac{1}{|P|}\sum_B\sum_{x\in B}(\sigma_x-M_B)^2
     =\frac{1}{2|P|\,b^3}\sum_B\sum_{x,y\in B}(\sigma_x-\sigma_y)^2 .
$$
匹配 Gaussian 在相同格站和相同胞定义同一正平方差。记两端的短阈值钟为
$$
 {\cal B}(F,Y)=h_a^{-2}\sum_{n=1}^{\lfloor c_\gamma L\rfloor}
            n e^{2man}\operatorname{Cov}_\beta(\theta F,U^nY)
$$
及其同二点 Gaussian 值 $\mathcal B^{\rm G}$。取 $c_\gamma>0$ 足够小，只依固定窗和 $\gamma$。对每个充分晚的这些温度，有
$$
       {\cal B}(D_b,Y)\le-c_{0}'\log L,\qquad
       0\le{\cal B}^{\rm G}(D_b,Y)
                     \le C (b/a)^2\log(2+L)+o(1)=o(1).              \tag{5}
$$
真值还可在 (5) 的每个时间独立收费，$\operatorname{Cov}_\beta(\theta D_b,U^nY)\le-c'_0 h_a^2 e^{-2man}/n^2$。全部格内差分只跨 $O(b)=o(a)$，而远端始终是原尺度同一枚未改的磁化平方。

硬自旋 $\sigma_x^2=1$ 使 $D_b=1-\sum_B (|B|/|P|)M_B^2$。对每个端窗 $B$，真实 $\operatorname{Cov}(\theta M_B^2,U^n Y)$ 是两根横跨 Gibbs 磁腿的 Wick 项加真实负四阶。按均匀胞平均，近对两个端点的联合权相对于从 $P$ 独立取两点最多增大 $|P|/b^3$，另一端仍按 $P$ 自身独立取样。逐项四阶的确定符号给损失上盖 $C d (a/b)^3 h_a^2$，此处仅在一岸融合。由 (3)，对所有 $1\le n\le c_\gamma L$，Wick 项下盖 $c_0' h_a^2e^{-2man}/n^2$。取 $2(ma)c_\gamma<1-3\gamma$ 并留固定余量，四阶损在整个所取区间可吸收。求和即得 (5) 的真值。此论证直接测量实际偶磁观测。

对 Gaussian，每对 $(x,y)$ 的平方差与远平方的协方差是 $2[G_\beta(\theta x,U^n X)-G_\beta(\theta y,U^n X)]^2$。径向核的梯度上盖给这组磁腿之差至多 $C(b/a)h_a e^{-man}/n+O_\epsilon((an)^{-2+\epsilon})$。误差直接来自 (2) 两个端点的加性上盖。其归一平方在 $n\le c_\gamma L$ 的总预算为 $o(1)$。对实际胞内地址平均再求和，得到 (5) 的 Gaussian 值。

在 $P$ 的同一棵二幂分块树上令 $D_1=0$。逐构型，$D_{2s}-D_s$ 等于各 $s$ 胞磁化减去其母胞磁化的平方按胞体积作平均，故是非负 Haar 平方和。每个这样的 Gaussian 平方对远磁化平方的协方差都非负。式 (5) 因而给
$$
 \sum_{\substack{s<b\\s\ {\rm 二幂}}}
       [-{\cal B}(D_{2s}-D_s,Y)]_+ \ \ge\ c_0'\log L,
 \qquad
 \max_{\substack{s<b\\s\ {\rm 二幂}}}[-{\cal B}(D_{2s}-D_s,Y)]_+
                   \ \ge\frac{c'_0\log L}{1+\log_2 b}.              \tag{6}
$$
还可用 (B) 扣除一段明示的内部层。固定 $0<\eta<1/2$，$k$ 为与 $b_0(\beta)^{-\eta}$ 可比的二幂。令 $N$ 为 $c_{\gamma,\eta}\min\{L,\log(1/b_0)\}$ 的向下整数部分，以 $\mathcal B_N$ 表只保留前 $N$ 项的同一阈值钟。在 $n\le N$，P 中各站到原远窗的腿均与 $h_a e^{-man}/n$ 可比，因式 (2)、(3) 及真实极点保重。重复 (B) 的邻键比较时，各局部 $F_x$ 的比值有一致上盖，故
$$
 |\mathcal B_N(D_k,Y)|\le C k^2 b_0\,N^2e^{2maN}=o(1),\qquad
 \sum_{\substack{k\le s<b\\s\ {\rm 二幂}}}
       [-\mathcal B_N(D_{2s}-D_s,Y)]_+ \ \ge\ c\log N .             \tag{6a}
$$
取 $c_{\gamma,\eta}$ 足够小即可吸收指数。这里 $k<b$ 最终成立，由 (A) 的两侧及 $\eta<1/2,\ \gamma<1/3$ 即得。故真正的反号要越过 $b_0^{-\eta}$ 格，最迟已在 $a d^\gamma$ 格的胞内出现。后者在格单位仍可有 $a^{1-o(1)}$。

每个收费项使用同一暖态、同一远端、同一组实际层距及同一磁归一。至少一个内部长度承担真正的反号。式 (6) 仍容许该项趋零，且所有承担者的物理尺寸都可以趋零。欲闭合这一类，可在一列保重温度上把左端独立上盖为 $o(\log L)$，或直接证明 (1) 的真偶阈值矩有界。仅将接触位移为自由两体张量的硬吸收边界未给这种上盖。

这个吸收近似在一枚真实近邻处已有定量限制。取相邻 $x,y$，$g=G_\beta(x,y)\in(0,1)$。以 $xx,yy,xy$ 为两体输入，Wick 协方差减真实偶协方差所得矩阵为
$$
 2\begin{pmatrix}1&g^2&g\\g^2&1&g\\g&g&g^2\end{pmatrix}.
$$
扣除前两对的 Schur 补为 $-2g^2(1-g^2)/(1+g^2)<0$。因此有号源下不能将这个差假定为正半定，再将每个硬碰撞当成 Gaussian 接触投影反复扣去。(5)–(6) 用正的原两点和实际硬自旋恒等式在同一外端付费，未使用这个矩阵序。

## 大横截面上任一最近邻键能可见的谱边

另一个可校准量是有限柱的质量位移。取奇数边长 $W\ge5$ 的真实二维横环面、法向无限，$m_{\rm o}(W)$ 是最低奇能量，$m_e(W)$ 是任意指定横向近邻键的中心化键能能激发的最低能量。无须高斯反设，只要 $mW\ge C_0\log W$，便有
$$
          0\le m_e(W)-2m_{\rm o}(W)\le C\frac{\log W}{W}.            \tag{7}
$$
因此 $W/(a\log W)\to\infty$ 时，连一枚固定真实键的可见谱边位移在物理能量单位中也趋零。固定宽高比、该边附近的谱重、以及 (1) 的阈值矩仍可带有相互作用。

先令 $B_{ij}=\sigma_i\sigma_j-G_W(i,j)$，$i\ne j$ 在同一层。所有 $B_{ij}$ 在柱中可见的最低能相同。取两独立原副本 $\sigma,\tau$，每层以 $D=\{x:\sigma_x=\tau_x\}$ 及第一份符号表示。固定 $D$ 后，符号空间用 Walsh 标记集 $V$。同类横邻键权为 $\exp(2\beta\sigma_x\sigma_y)$，异类键权为一。法向单站若前后异类只保留未标记的 Fourier 通道。同类时标与未标的时间本征值都正。因此双转移在 $|V\cap D|$、$|V\setminus D|$ 分别为奇的空间逐项非负。

这部分转移矩阵不可约。每个未标站可先改变类别。同类横邻站可以同时增删两标，亦可把一标移到空邻站。$W$ 奇使两色标数均奇时总有空位。任两同色标 $x,y$ 相遇消去时，保持这两标不动，利用删去 $x,y$ 后仍连通的二维横环面把空位滑到下一目标站，再将 $x$ 朝 $y$ 移一格。每次将空位改成待移标的类别即可。重复至两标相邻后消去，最终每色只余一标。各此类状态也能用空位互达，且每个基本动作可逆。双副本基态在该 Walsh 表示的零标系数于每个 $D$ 严格正，其它系数非负，后者可由非负转移对全空系数起始向量迭代得到。插入 $\sigma_i\sigma_j-\tau_i\tau_j=2{\bf1}_{D(i)\ne D(j)}\sigma_i\sigma_j$ 后，各 $i\ne j$ 的端向量均在上述奇奇空间非负非零，与同一个 Perron 态有正重叠。它的自相关恰是 $B_{ij}$ 自相关的两倍。由此可用一对很远的格站定谱边再回到指定近邻。[双副本 Walsh 转移的原扇区及有限谱隙 (1)](../../critical-3d-ising-lorentzian/work/parity-gap-order.md)

置 $n=\lfloor W/20\rfloor$，横移 $z=(\lfloor W/2\rfloor,0)$。GKS 先按两条法向腿分组，给
$$
 \langle B_{0z},T^n B_{0z}\rangle
        \ge G_W(0,ne_3)^2-G_W(0,z)^2 .
$$
取 $r=\lfloor W/1000\rfloor$、$m'=m-C_1(\log W)/W>0$。以半宽 $r$ 的原自由小盒切一枚磁腿，盒嵌在柱中，各出边磁权 $k(u)$ 由全格 $q_\beta(r)\le e^{-mr}$ 上盖。故 $C_1$ 预先取得足够大时 $\sum k(u)e^{m'|u|_\infty}\le C r^2 e^{-(m-m')r}\le1/2$。在某一坐标用图距离（环向用环距），反复切至与目标相距 $\le r+1$ 的带便停。所有停止路径的累计位移至少等于初距减 $r+1$，未停的几何尾趋零。因而 $G_W(i,j)\le C e^{-m'(\operatorname{dist}_{\rm coord}(i,j)-r-1)_+}$。沿法向取无限距，单磁端与奇 Perron 态的正重叠给 $m_{\rm o}(W)\ge m'$。上述常数可在有限的小 $W$ 用放大 $C_0$ 处理。

在全格，$A_\beta(n)\ge e^{-mn}$。横距 $W/8$ 外的层和至多 $C W^2 e^{-mW/8}=o(e^{-mn})$，增大 $C_0$ 即可。每站两点由轴腿上盖，遂得 $G_\beta(0,ne_3)\ge c W^{-2}e^{-mn}$。以原点为心切半宽 $\lfloor W/3\rfloor$ 的自由立方。逐出边 Lebowitz 及全格指数界给这枚腿的总损失至多 $C W^2 e^{-m(2W/3-n-O(1))}$。增域回到柱得到 $G_W(0,ne_3)\ge c' W^{-2}e^{-mn}$。上述横向首出上盖又给 $G_W(0,z)\le G_W(0,ne_3)/2$。以 $\operatorname{Var} B_{0z}\le1$ 用正谱定理得 $m_{B_{0z}}\le2m+C\log(W)/W$。任一 $B_{ij}$ 的跨层协方差都以两条奇磁腿的 Lebowitz 配对上盖，故其谱边至少 $2m_{\rm o}(W)$。结合 $m_{\rm o}(W)\ge m'$ 与同一 Perron 态的辨认即为 (7)。
