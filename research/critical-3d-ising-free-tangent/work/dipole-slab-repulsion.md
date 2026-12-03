# 镜像偶极的热传播集中到分隔层上的平方预测

取三维最近邻临界零场无限自由 Ising 态。让两枚热偶极各自跨过同一镜面，偶极内部间距为 $\rho R$，两枚偶极之间沿镜面相隔 $cR$。给定镜面上全部原自旋后，半空间内部的条件协方差对热传播只给一项可支付的修正。剩余读数是**两个单磁条件均值各自平方后的协方差**，测量对象只在二维分隔层上。所用增长记录无条件存在，允许 $p_*=3/2$。

## 选择尺度与探针

记 $q(n)=\langle\sigma_0\sigma_{ne_1}\rangle$、$\chi_R=\sum_{|z|_\infty\le R}G(z)$、$h_R=\chi_R/R^3$。固定任一 $1<a<3/2$，取 $S=2^n$ 为 $\chi_S/S^a$ 的严格历史纪录，置 $R=S/2$ 和 $p=3-a<2$。由 $\limsup_n n^{-1}\log_2\chi_{2^n}\ge3/2$ 与固定倍率易感率比较，这给一条无界记录，满足
$$
 q(R)\asymp h_R,\qquad
 \chi_s\le C(s/R)^a\chi_R\quad (1\le s\le R),\qquad
 G(z)\le C h_R (R/(1+|z|_\infty))^p\quad (|z|_\infty\le R).
                                                               \tag{1}
$$
后一式由 MMS 及 $\chi_s\gtrsim s^3q(s)$。$3/2$ 是构造记录所需的外侧增长门槛，局部估计供给的是 $p<2$。[增长记录及磁腿下界](shell-thermal-response.md) · [原临界二点下界](https://arxiv.org/html/2404.05700v2#S1)

取镜面 $B=\{x_3=0\}$、反射 $\theta$。取两枚非负总和一的真实体磁化 $P,Q$，系数来自固定光滑概率密度的平移和尺度 $\rho R$ 的缩放，分别支撑在横向相距 $cR$、距面高度在 $[\rho R,3\rho R]$ 的小盒内，$c>0$ 固定；$P,\theta P,Q,\theta Q$ 之间的 $\ell^1$ 总直径小于 $R$。$\rho$ 先固定，足够小使两横向盒分开。磁腿 $G_{PQ}=\mathbb E[PQ]$、$G_{P\theta Q}=\mathbb E[P\theta Q]$ 均与 $h_R$ 可比，比较常数在所有小 $\rho$ 上统一。$(1)$ 还给 $\operatorname{Var}P,\operatorname{Var}Q\le C h_R\rho^{-p}$。以下估计的 $R$ 极限始终沿上述同一批记录取。

## 条件独立和两个法向距离因子

所有条件期望都给定整张 $B$ 的实际自旋。置
$$
 m_P=\mathbb E[P\mid B],\quad m_Q=\mathbb E[Q\mid B],\quad
 K=\operatorname{Cov}(P,Q\mid B),\quad
 H=\operatorname{Cov}(P\theta P,Q\theta Q).
$$
由最近邻 Markov 性和反射对称性，两半的条件律相同且相互独立，因而
$$
 H=\operatorname{Cov}(m_P^2,m_Q^2)
       +\mathbb E[K^2+2K m_Pm_Q],\qquad
 \mathbb E K=G_{PQ}-G_{P\theta Q}.                                  \tag{2}
$$
可在镜面对称的有限自由盒先写这些式子。无限自由态中的镜面 Markov 性可由中心渐增盒及上下半空间极限取得；也可用旧稿的原格层转移，其双侧平稳层链直接给出此条件分解。[原镜面的条件平方与全局 Markov 性](../../critical-3d-ising-lorentzian/work/plane-markov-spectrum.md)

给定整个镜面后取正半空间 Ising，第一层带由实际镜面自旋产生的有号外场。任意外场下的 FKG 给出自旋协方差非负，Ding–Song–Sun 使它受零场自由半空间二点所界，再补网得到 $0\le K\le G_{PQ}\le C h_R$。这些上盖也可先在有限镜面图逐个记录成立，再耗尽。[任意外场二点比较，推论 1.3](https://arxiv.org/html/2107.09243v3#S1)

进一步有
$$
             \limsup_{R\to\infty} \frac{\mathbb E K}{h_R}\le C\rho^2 .
                                                                    \tag{3}
$$
确实，任取子列再取同一归一磁核切向。按 $h_R$ 作穿孔点值规范，其位置密度在非零半径上为 $k(t)$，可写 $t k(t)=\int e^{-mt}\nu(dm)$；含接触项也不影响此处。小区间 $c/3\le t\le2c$ 内有统一的 $|k'|$ 上盖，可将 $m e^{-mt}$ 盖在 $C_c e^{-mt/2}$ 上再用 (1) 或原滑动红外界。对来自两个横向分离窗的 $x,z$，宏观坐标上的平方距离之差为 $|x-\theta z|^2-|x-z|^2=4x_3z_3=O(\rho^2)$，而分母 $|x-\theta z|+|x-z|$ 下有正常数。因此两个径向核值的差至多 $C\rho^2$，固定 $\rho$ 的平滑积分保留该界。逐子列即证 (3)。此处没有要求在 $\rho=\rho_R\to0$ 时直接将格点各向异性误差除以 $\rho_R^2$。[径向二点及正质量表示](../../critical-3d-ising-lorentzian/work/positive-shell-jump.md) · [三维协方差的旋转不变性](https://arxiv.org/abs/2611.35889)

在原各向同性最近邻无限自由格上，库内还有仅用单磁谱的格点版本。沿两盒横向分离的第一坐标取真转移时间。设 $L=|x_1-z_1|\asymp R$，两点的镜面高度为正整数 $u=x_3,v=z_3$。单自旋的能量动量联合正谱 $d\mu(E,k_2,k_3)$ 在 $k_3\mapsto-k_3$ 下不变，且 $|\sin(k_3/2)|\le\sinh(E/2)$。这个硬谱锥采用完整无限格的坐标及面对角反射，有限横截面不必具有相同支撑。因而
$$
 \left|G(x,z)-G(x,\theta z)\right|
 =\left|2\int e^{-LE}e^{ik_2(x_2-z_2)}
               \sin(uk_3)\sin(vk_3)\,d\mu\right|
 \le C\frac{uv}{L^2}\,q(\lfloor L/2\rfloor).                      \tag{3a}
$$
用 $|\sin(uk_3)|\le2u|\sin(k_3/2)|$，并对 $L\ge4$ 用 $e^{-LE}\sinh^2(E/2)\le C L^{-2}e^{-\lfloor L/2\rfloor E}$ 即得。(1) 对 $L\asymp R$ 给 $q(\lfloor L/2\rfloor)\le C h_R$。这一原格上盖容许两个实际宽度 $r,s$ 独立取遍 $1$ 至 $c_0R$，此时 $\mathbb E K\le C h_R rs/R^2$。仅采用连续二点切向时，(3) 的原有固定比例量词仍足够。[原格单磁谱的精确下边缘](../../critical-3d-ising-lorentzian/work/lattice-magnetic-cone.md) · [整个真转移的格点谱锥 (1)](../../critical-3d-ising-lorentzian/work/local-transfer-cone.md)

## 半空间余项的定量上界

原 Ising 偶矩 Wick 上盖及条件 Jensen 给
$$
 \|m_P\|_{2k}+\|m_Q\|_{2k}
       \le C\sqrt{k h_R}\,\rho^{-p/2},\qquad k\ge2.
$$
写 $b_R'=\mathbb E K/(C h_R)\le1$，则 $\mathbb E K^2\le C h_R\mathbb E K$。另由 Hölder，
$$
 |\mathbb E[K m_Pm_Q]|\le C k h_R^2\rho^{-p}(b_R')^{1-1/k}.
$$
对每个固定 $\rho$ 取 $k=\max(2,\lceil\log(1/\rho)\rceil)$。由 (2)–(3) 得
$$
 \limsup_{R\to\infty}
 \frac{|H-\operatorname{Cov}(m_P^2,m_Q^2)|}{h_R^2}
   \le C\big[\rho^2+\rho^{2-p}(1+|\log\rho|)\big].                \tag{4}
$$
所以在任意上述无条件记录上，先 $R\to\infty$ 再 $\rho\downarrow0$，半空间内部传播在同一远磁规范内消失。用 $a=5/4$ 即可得到显式 $2-p=1/4$；任意 $a<3/2$ 均可用。在四维自由标度处 $p=2$，这一步的幂收益消失。该观察没有预言四维条件余项本身的极限。

用 (3a) 时可在有限尺度直接写出双宽度上盖。两包分别归一到总质量一，其高度、各方向边长分别与 $r,s$ 同阶时，置 $b=rs/R^2$，有
$$
 \frac{|H-\operatorname{Cov}(m_P^2,m_Q^2)|}{h_R^2}
  \le C_p\big[b+b^{1-p/2}(1+|\log b|)\big].                         \tag{4a}
$$
两包的次矩预算此时各自使用 $(R/r)^p$、$(R/s)^p$。此绝对余项对 $r,s$ 分别遍历 $[1,\rho R]$ 的二幂宽度可双重求和，总和至多 $C'_p\rho^{2-p}(1+|\log\rho|)$。因此也可在整条尺度串上定位热传播，微观截止的大小无需预定。

两个跨区的 Wick 配对给 $W=G_{PQ}^2+G_{P\theta Q}^2\asymp h_R^2$。若原磁化场全高斯，每个固定 $\rho$ 的光滑量均有 $(H-W)/h_R^2\to0$，所以
$$
 \lim_{\rho\downarrow0}\limsup_{R\to\infty}
     \left|\frac{\operatorname{Cov}(m_P^2,m_Q^2)}{W}-1\right|=0 .     \tag{5}
$$
反过来，若可在某串任意小的固定 $\rho$ 上，使沿无界记录的这个比值小于 $1-\epsilon$、$\epsilon>0$ 统一，则先固定一个足够小的 $\rho$，(4) 即给 $W-H\ge c\epsilon h_R^2$ 于子列。四个体源都被同一固定外包络的系数逐点支配，付出的常数只依赖已固定的 $\rho$。从而原方差规范的 Binder 缺口有正下界，得到非高斯子列。原模型尚欠二维分隔层平方预测的独立上盖。条件均值依赖完整层自旋，单个切片自旋的恒等式 $\sigma_x^2=1$ 尚未支付其在 $\rho R$ 宏观宽度下的平方协方差。

## 光滑磁包的一步衰减有线性的四点费用

对 [一步转移](even-transfer-rate.md) 的固定宽度光滑体磁包，还可提高从衰减差到原 Binder 的定量比较。沿用该文的 $D(n)=W(n)-H(n)$、广源 $\Phi_R$、$d_R=-\kappa_4(\Phi_R)/V_R^2$ 及 $n/R\in[a,b]$。把外包络一次取得足够宽，在所需的有限平移范围内支配测试及其给定有限阶导数。对每个固定整数 $m\ge0$，
$$
           |\Delta^m D(n)|\le C_{\rho,m} R^{-m}d_R .                   \tag{6}
$$
事实上 $D(n)$ 是同一原格逐点非负核 $-U_4/V_R^2$ 对两枚固定、两枚随 $n$ 同移的自旋系数之积积分。把格差分直接作用于后两枚系数。Leibniz 有限差分公式中的每项在它们之间分摊 $m$ 次差分，逐槽系数受 $C_{\rho,m}R^{-m}$ 乘四个广源系数之积所界，稍移的支撑仍在同一包络内。对正核求和即得 (6)。系数若使用盒指标，这个逐点导数估计需要另行替换。

同理 $|\Delta W(n)|\le C_\rho/R$，此处用两点核的非负性。$d_R$ 充分小时 $H,W\ge c_\rho$。比较两个相对衰减率的分母，由 (6) 得
$$
       \sup_{aR\le n\le bR} R|e_H(n)-e_W(n)|\le C_\rho d_R.         \tag{7}
$$
因此真实偶态与两份独立磁态在一次层更新中的差额，若在一个允许的宏观滞后为 $\zeta/R$，所支付的固定探针缺口下界可取 $\min(d_0,c_\rho\zeta)$。微观宽度的点源没有 (6) 的同一费用；原估计利用热矩处理较粗糙的时间方向时仍可使用。

## 单个原自旋的层预测也有高矩预算

现取 $f_y(\eta)=\eta_y$ 为时间零层的一个自旋，$T$ 为垂直镜面的平稳 Markov 转移，$m_{r,y}=T^r f_y$，$r\ge1$。这是只预报一个站点的条件均值。对 (1) 的同一批原半径、$1\le r\le c_0R$ 和整数 $k\ge2$，有
$$
 \|m_{r,y}\|_{2k}\le C_p k^{(1+p)/2}
             \sqrt{h_R}(R/r)^{p/2}.                                \tag{8}
$$
这个上盖在真实平稳切片律下成立，即使没有给全加边界的点态磁化率一个幂次上盖也可使用。

在无限格的二维横动量环面取单位分解，低带半径 $\asymp r^{-1}$；第 $j\ge1$ 带满足 $|k_\parallel|_\infty\asymp 2^j/r$，最大 $j$ 取到 $2^j\asymp r$。可用紧光滑截断的差，最后一带补为恒等减最后低通。对应卷积在第 $j$ 带记为 $K_j$，$\ell=\max(1,r/2^j)$。其系数绝对值受 $C_M\ell^{-2}(1+|z|/\ell)^{-M}$ 上盖，常数与带号无关；这由光滑 Fourier 系数的分部积分得到，最后的格点质量也满足 $\ell\asymp1$ 时的同一界。$j=0$ 指整枚低通。

对于 $K_j f_y$，先用绝对系数和逐点非负偶矩代替有号系数，再用零场 Ising 的偶矩 Wick 上盖。二维平面上的两个绝对核卷积仍有同尺度的快速尾，由 $p<2$ 及 (1) 得
$$
 \sum_{z,z'}|K_j(z)K_j(z')|G((z-z',0))
      \le C_p h_R(R/\ell)^p .
$$
对超过 $R$ 的距离只需用 $G((u,0))\le q(R)\le C h_R$。故 $\|K_j f_y\|_{4k}\le C_p\sqrt k\sqrt{h_R}(R/\ell)^{p/2}$。原 Markov 转移在 $L^{4k}$ 上收缩。另一方面，(3a) 所用的磁谱锥在布里渊区上亦给 $E\ge c|k_\parallel|_\infty$，于是
$$
 \|T^r K_j f_y\|_2\le C_p e^{-c2^j}
                         \sqrt{h_R}(R/\ell)^{p/2}.
$$
$j=0$ 时用调整后的常数。两式在同一个真实层概率空间插值。$L^{2k}$ 所用的 $L^2$ 指数为 $1/(2k-1)$，故求和只付 $\sum_j 2^{jp/2}e^{-c2^j/(2k-1)}\le C_pk^{p/2}$，得到 (8)。这里需要平面上的平方磁涨落以二维体积计数，正是 $p<2$ 的用途。

这个论证还给层预测的 $L^4$ 平移模数。若 $|v|_\infty\le\delta r$、$|l|\le\delta r$、$0\le\delta\le1/4$（实际取整点），则
$$
 \|m_{r+l,y+v}-m_{r,y}\|_4
    \le C_p\delta^{1/3}\sqrt{h_R}(R/r)^{p/2}.                     \tag{9}
$$
在第 $j$ 带，横向相位差至多 $C\delta2^j$，法向热差用 $|1-e^{-|l|E}|\le|l|E$ 并留下 $r/2$ 步的阻尼。因而上面的 $L^2$ 式多一因子 $C\delta(1+2^j)$，指数常数可减小；$L^8$ 仍用两项收缩和。插值的 $L^2$ 指数 $1/3$，余下带和收敛。这一估计也验证用 $o(r)$ 的平均窗口换取单点层预测时的费用。

(2) 的源现在可直接取两个站点。两点条件协方差仍受 $C h_R$ 上盖，(3a) 仍成立。以 (8) 支付两个条件均值，(4a) 对点探针保持成立，将最后的对数因子改为 $(1+|\log b|)^{1+p}$ 即足够。这份点读数在终端只涉及平面 Markov 转移 $T^r f$。若在某些任意小的固定 $\rho>0$、$r=s=\lfloor\rho R\rfloor$ 时，两个横距 $\lfloor cR\rfloor$ 的单点平方预测协方差低于对应 $W$ 的固定比例，则也能得到真正的平滑磁化缺口。具体地，先从这些 $\rho$ 中固定一枚，使 (4) 的误差小于该余量。再用宽 $\delta r$ 的平滑体包替换两站，(8)–(9) 与 Cauchy–Schwarz 使平方预测协方差的改变量至多 $C_p\delta^{1/3}h_R^2\rho^{-2p}$。两枚平滑源条件均值的高矩可直接由 (8) 的点平均支付，所以此替换后的半空间余项也有上述带 $(1+|\log b|)^{1+p}$ 的上盖，常数独立于 $\delta$。两种 $W$ 的远磁腿改变量为 $o_\delta(1)h_R^2$，可用任一穿孔局部一致的连续切向，或在横向分离的真转移上用谱锥和平移差。给所固定的 $\rho$ 选足够小的固定 $\delta$，全部损失仍小于余量。最终四枚光滑探针的形状均固定。若从单点出发，选取 $\rho$ 时应以点读数的对数上盖支付余项。

两端可以取不同的宽度。若近端的两个格点固定，而远端的两个格点均离开每个有限集，仓内原双有源电流的移根结论给两种交叉配对的实际接通概率均趋一。因此对于固定整数 $r$，远处高度 $1\le s\le c_0R$ 的镜像点偶极均有 $H_{r,s}/h_R^2\to0$。这使用了 (1) 对两条远磁腿的一致上盖。再用点读数的 (4a)，得到
$$
 \sup_{1\le s\le c_0R}
 \frac{|\operatorname{Cov}(m_{r,0}^2,m_{s,\lfloor cR\rfloor e_1}^2)|}
      {h_R^2}\longrightarrow0
      \qquad(r\text{ 固定}).                                        \tag{10}
$$
相反，若所有磁化切向为高斯，固定 $\rho>0$、$r=s=\lfloor\rho R\rfloor$ 时，可先对平滑包用 (5)，再由 (8)–(9) 令 $\delta\downarrow0$。所得点平方预测的 $\operatorname{Cov}/W$ 在先 $R\to\infty$ 再 $\rho\downarrow0$ 的次序下趋一。这样两端都落在同一原函数序列 $(T^r f_y)^2$ 上，两端之间的半空间余项有可和上盖。[两份原有源电流移根后的接通，式 (2)](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)

在层上还保有一个逐格的正性约束。令 $\Gamma_i(y)=T[(T^i f_y)^2]-(T^{i+1}f_y)^2\ge0$ 为给定当前层、向下一层作一次真正更新的条件方差。因为 $f_y^2=1$，有
$$
 1-m_{r,y}^2=\sum_{i=0}^{r-1} T^{r-1-i}\Gamma_i(y),\qquad
 \mathbb E\Gamma_i(y)=q(2i)-q(2i+2).
                                                                    \tag{11}
$$
因此 (10) 与全高斯时的宏观读数所约束的，是二维层上这些正条件方差的空间协方差，而非未知的有号微观算符匹配。每枚 $\Gamma_i$ 的均值由两点确定。尚须估计两处远隔层更新方差的共同波动，单靠它们的各自均值不能闭合。

同一有限格镜像差也控制积掉两个半空间以后平面有效作用的混合差分。这些条件耦合的远尾及实际分数场的非线性余项见[平面有效作用的二点增量](plane-odds-stiffness.md)。
