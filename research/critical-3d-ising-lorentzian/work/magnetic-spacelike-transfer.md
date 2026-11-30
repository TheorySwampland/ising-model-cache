# 四盘真空交换子在空间分离区的泄漏与共同能带

早层两盘中心为 $(r,-r),(-r,r)$，晚层两盘中心为 $(r,r),(-r,-r)$，各盘半径小于 $r/2$。取原方差归一化的切片磁化。写 $u$ 为格点能量，$E=Ru$ 为宏观能量，$\nu_R$ 为中心化双磁化的实际偶交叉谱减两种原单磁交叉谱的卷积。令

$$
 W_R(s)=\int e^{-isRu}\,d\nu_R(u),\qquad
 d_R=-\int e^{-Ru}\,d\nu_R(u)>0,\qquad
 \delta_R=(R^2h_R)^{-1},
$$

其中 $h_R$ 是 SQ 的宏观二点单位。固定 $R$ 后先作原横截面的热力学极限。以下 $t$ 是格点实时间。在所有充分大的 SQ 半径，对 $H\ge1$ 有

$$
 \left|\Im W_R(t/R)\right|
   \le C|\nu_R|\{u>H\}+C e^{-cRe^{-H}}
   \quad\text{当 } |t|\le cRe^{-H},\quad Re^{-H}\ge C(1+H).       \tag{1}
$$

常数与 $H,R$ 无关。固定足够小的 $v>0$，$|t|\le vR$ 上泄漏为 $O(\delta_R)$。在正 Coulomb 振幅分支这就是 $O(R^{-1})$。对任意 $\epsilon>0$，整个 $|t|\le R^{1-\epsilon}$ 窗的泄漏还小于任意固定负幂。原有的正时间迟滞积分可从 $s=v$ 开始，所失为 $O(\delta_R)=o(d_R)$。[四盘位置、谱的构造、正时间读数](separated-retarded-bound.md) · [真实逆步矩的局部预算](retarded-shell-weight.md)

## 从对角空间方向读取原欧氏时间频率

取 $C_R(n)=\int e^{-|n|u}d\nu_R(u)$，$n\in\mathbb Z$。对任意充分小但固定的 $\kappa>0$，有实偶序列 $B_R(n)$，其圆周 Fourier 分布支撑在 $[-2\kappa,2\kappa]$，且

$$
 \sup_n |C_R(n)-B_R(n)|\le CR^C e^{-c_\kappa R},\qquad
 \sup_n |B_R(n)|\le CR^C.                                        \tag{2}
$$

先取四个实际格点。在格面对角 $x_1+x_2$ 方向作欧氏转移，以 $(1,1,0)$ 为一个整步，正转移记为 $S$，原时间方向现在是横移酉算子 $U$。两枚早端位于中间，两枚晚端在其两侧，中间自旋与各自的外端之间均有 $g\ge cR$ 个整步。奇偶层至多差一个单层，留在中间。每个外端的向量可写作 $\psi=S^gZ\Omega_{\rm d}$，允许切片内平移。对角切片的每次单层条件期望是收缩，整步是相邻两个互为伴随的单层之积。中间剩余的各层和两次单位自旋乘法给一个范数至多一的算子 $J$，它与原时间的外端位移 $n$ 无关。四点即为 $\langle U^n\psi_4,J U^n\psi_3\rangle$。此处分解发生在完整原欧氏格上，使用原坐标转移的热力学极限，无须假设不对称有限横截面具有对角谱锥。[面对角转移的偶奇层构造，命题 5.4](https://arxiv.org/html/1912.07973v4#S5.SS3)

以 $P_t$ 记 $U$ 的角动量。对每枚单自旋，

$$
       \|\mathbf1_{|P_t|\ge\kappa}S^g Z\Omega_{\rm d}\|
              \le e^{-g m_\kappa},\quad
          m_\kappa=2\operatorname{arsinh}(\sin(\kappa/2))>0.       \tag{3}
$$

确实，$\langle Z\Omega_{\rm d},S^{2g}U^jZ\Omega_{\rm d}\rangle=G(2g,2g,j)$。再沿坐标轴 $x_1$ 计算同一欧氏量，它是 $e^{-2gH_1}U_2^{2g}U_t^j$ 的单自旋真空矩。两边对 $j$ 的全部 Fourier 系数相同，故给同一个 $P_t$ 角测度。取 $|P_t|\ge\kappa$，坐标转移的原硬谱锥给 $H_1\ge m_\kappa$，而 $U_2$ 是与谱投影对易的酉平移。对角侧为所求范数平方，即得 (3)。只用单外端的对角向量估计。[坐标转移的原格硬谱锥](local-transfer-cone.md)

将两个外端各投至 $|P_t|\le\kappa$，得点态一致误差 $O(e^{-c_\kappa R})$。两低带向量的矩阵元序列仅含二者频率之差，所以支撑在 $[-2\kappa,2\kappa]$。严谨地，将两套谱投影分别细分为小区间，对有限个整数 $n$ 以各区间代表相位逼近。光滑圆周测试的 Fourier 系数绝对可和，截尾后再送分区网格趋零即可。这一步不要求 $J$ 给出有限总变差的双谱测度。每个 Wick 跨组单腿只须投一个外端，两个单腿的乘积仍在同一二倍带内，等时常数项也在此带。最后按四盘权求和，每一盘的系数绝对和是 $O(h_R^{-1/2})$，在 SQ 上至多为 $O(R^{3/4})$。可对实偶部再作对称化，得到 (2)。

## 同时作用在正转移谱和低角频弧上的多项式

置 $\eta=e^{-H}$、$N=\lfloor c_0 R\rfloor$。对 $N\eta\ge C(1+H)$、$|t|\le c_1N\eta$，存在只含非负幂的多项式 $P(z)=\sum a_j z^j$，满足

$$
\begin{aligned}
 &|P(z)|\le C && (0\le z\le1),\\
 &|P(z)-z^{it}|\le C e^{-cN\eta} && (\eta\le z\le1),\\
 &|P(z)-z^{it}|\le C e^{-cN} && (|z-1|\le r_0),\\
 &\sum_j|a_j|\le e^{C_1N}. &&
\end{aligned}                                                       \tag{4}
$$

其中 $r_0>0,C_1$ 是绝对常数，复幂取主支。取 $S_N$ 为 $z^{it}$ 在 $1$ 的 $N$ 阶 Taylor 多项式。在圆 $|z-1|=1-\eta/8$ 内，函数模至多 $e^{\pi|t|/2}$。在 $|z-1|\le1-\eta/4$ 的余项至多 $C\eta^{-1}e^{\pi|t|/2-cN\eta}$，在固定小圆盘内则至多 $Ce^{\pi|t|/2-cN}$。整个实段 $[0,1]$ 上，Cauchy 系数界还给 $|S_N|\le C\eta^{-1}\exp[C N\eta+\pi|t|/2]$。

再乘一个二项尾多项式

$$
 Q_M(z)=\sum_{j\ge\lceil M\eta/2\rceil}^{M}
                {M\choose j}z^j(1-z)^{M-j},\qquad M=\lceil C_2 N\rceil .
$$

在实段 $0\le Q_M\le1$。在 $z\le\eta/4$ 时 $Q_M\le e^{-cM\eta}$，在 $z\ge\eta$ 时 $1-Q_M\le e^{-cM\eta}$，均为乘性二项尾估计。在 $|1-z|\le r_0$，对 $1-Q_M$ 使用其低阶二项和。每项含至少 $M/2$ 次 $1-z$，取 $r_0$ 足够小即得 $|1-Q_M|\le e^{-cM}$。令 $P=S_NQ_M$，先取 $C_2$ 大、$c_1$ 小，再在 $N\eta\ge C(1+H)$ 中吸收 $\eta^{-1}$，得前三界。$Q_M$ 的单项式绝对系数和至多 $3^M$，$S_N$ 的对应量由同一 Cauchy 圆至多为 $e^{CN}$。这证明 (4)。

现在 $\int P(e^{-u})d\nu_R=\sum_j a_j C_R(j)$。把 $C_R$ 换为 $B_R$，只付 $e^{-cR}$，因为可在 (2)–(4) 中固定足够小的 $c_0$。取实光滑角截止等于一于 $[-2\kappa,2\kappa]$，并使稍大支撑的共同复邻域均落入 $|e^{ik}-1|<r_0$。对实 $k$，$(e^{ik})^{it}=e^{-tk}$ 为实。由 (4) 第三界及 Cauchy 导数估计，在角截止的支撑内 $P(e^{ik})-e^{-tk}$ 连同前两阶导数均为 $O(e^{-cN})$。实偶序列 $B_R$ 的 Fourier 分布是实分布，其作用在 $C^2$ 测试上的绝对值至多 $CR^C\|\cdot\|_{C^2}$，由 Fourier 系数绝对和直接得到。因此 $\Im\sum_j a_jB_R(j)=O(e^{-cR})$。在真正的正转移谱 $e^{-u}\in[0,1]$ 上应用 (4) 的前两界，$|\nu_R|$ 的总质量有界，便得 (1)。此比较把高能区的绝对误差直接乘以裸谱质量。

在尚未耗尽的有限横截面 $L$ 上，也可保留一项明确的外盒误差。以 $C_{R,L}(j)$ 和 $\nu_{R,L}$ 记该 $T_L$ 的真实热读数及谱，仍用原 $b_R$。置 $\varepsilon_{L,R}=\max_{0\le j\le N+M}|C_{R,L}(j)-C_R(j)|$。同一 $P$ 逐有限矩阵给

$$
 |\Im W_{R,L}(t/R)|\le C|\nu_{R,L}|\{u>H\}
  +C(1+\|\nu_{R,L}\|_{\rm TV})e^{-cRe^{-H}}+e^{C_1N}\varepsilon_{L,R}.
$$

在固定 $R$ 取横截面热力学极限，$\varepsilon_{L,R}\to0$，因为它只含有限个正向整数热步。此不等式也列出改作联合 $L,R$ 极限时，额外须付的精度。

## 真空中固定微观能窗的传播速度

上述证明还给真实能量加权的指数界。在 $0<\lambda<\eta/4$ 上，$Q_M(\lambda)$ 指数小且压住了 $S_N$ 在实段上可能的增长。在其余实段上，$S_N$ 一致逼近 $\lambda^{it}$。因此在**全部**真实正转移谱，$P(e^{-u})$ 与 $Q_M(e^{-u})e^{-itu}$ 之差至多为 $Ce^{-cN\eta}$。沿用对角角频弧的估计即得

$$
   \left|\int Q_M(e^{-u})\sin(tu)\,d\nu_R(u)\right|
                \le C e^{-cRe^{-H}},\qquad |t|\le cRe^{-H},       \tag{4a}
$$

仍取 (1) 的参数范围。这个乘子介于零与一，可在实际偶谱及两个匹配卷积谱上分别使用。实际谱一边等价于对两个双磁真空向量各施以 $Q_M(e^{-H_{\rm phys}})^{1/2}$。这里 $H_{\rm phys}$ 表示真实生成元，(1) 中的 $H$ 只是格点能量截止值。

对一枚预先固定的实偶 $g\in C_c^\infty((-H,H))$，存在依赖固定截止的 $v_H>0$，对每个整数 $k>0$ 均有

$$
       \sup_{|t|\le v_H R}\left|\int g(u)\sin(tu)\,d\nu_R(u)\right|
                           \le C_{g,H,k}R^{-k}.                    \tag{4b}
$$

在 $g$ 支撑内的非负物理能量上，$1-Q_M(e^{-u})$ 一致指数小。对 (4a) 的真实 sine 读数与 $g$ 的实偶逆 Fourier 核作时间卷积，所得到的恰是 $gQ_M$ 加权读数。将速度缩小一半，锥内时间部分用 (4a)，其余用原总变差乘 Schwartz 核在 $|t'|\ge c_H R$ 的绝对尾。若固定窗满足 $\|g^{(j)}\|_1\le C^{j+1}(j!)^\sigma$、$\sigma>1$，优化分部积分次数即将 (4b) 的右端改成 $C_g e^{-c_gR^{1/\sigma}}$。这些窗可以非负且在零能的固定邻域恒为一。

对相距 $D$ 的两枚原格点自旋同样成立 (4a)、(4b)，将 $R$ 换为 $D$，读数换为真实单自旋真空交换子除以 $2i$。只需沿横向位移最大坐标作转移，把一枚自旋隔开至少 $cD$ 层。其原时间高角频真空向量由同一坐标转移的硬锥直接衰减，另一端保持单位范数。未加权时亦得 (1)，单点谱总变差至多一，其尾 $|\rho_{xy}|\{u>H\}\le Ce^{-cH^{3/2}}$ 由单站逆步范数及带权谱 Cauchy–Schwarz 得到。因此 $|t|\le D^{1-\epsilon}$ 上，原单站真空交换子同样超任何距离负幂。以上都是原基态矩阵元。

## 原高能余项与真空实时间窗

有限原转移可写作空间对角半层、逐站单点层、空间对角半层的乘积 $T\propto D B D$。在一枚切片磁盘 $X=\sum_x\theta_x Z_x$ 上，$\sum_x|\theta_x|^2\le C\delta_R$ 而 $\|X\Omega\|\le C$。第二式在全部 SQ 尺度由二维切片二点行和给出。故真实四盘逆矩估计的 SQ 形式为

$$
       \int\sinh(nu)d|\nu_R|(u)\le C\delta_R e^{C(n+1)^3},
                         \qquad 1\le n\le \rho R.                  \tag{5}
$$

具体地，$n$ 步共轭的单站算符只占 $O(n)$ 半径，范数至多 $e^{C(n+1)^3}$。同盘交换子中距离 $O(n)$ 的点对绝对系数和至多 $C(n+1)^2\delta_R$。逆热向量 $\|T^{-n}X\Omega\|^2$ 与正热向量之差同样只从 $O(n)$ 邻对取项，因此前者至多为 $C+\delta_Re^{C(n+1)^3}$。对同层的两盘，取 $\rho$ 小，异盘交换子精确为零。在双块自谱交换子中各项留一个同盘交换子与两枚远盘因子，用前述向量范数支付后者即可。匹配的卷积使用 $\sinh(n(u_1+u_2))$ 加法式，最后对实际与匹配交叉谱各用带权 Cauchy–Schwarz。这是原逆矩证明中将正 Coulomb 的 $1/R$ 换成原盘平方系数的步骤。[整步逆矩估计 (4a)–(4b)](retarded-shell-weight.md) · [格点层及其磁矩](separated-retarded-bound.md)

在 $H_*\le H\le cR^2$，用 $n=\lfloor c'\sqrt H\rfloor$ 得

$$
       |\nu_R|\{u>H\}\le C\delta_R e^{-cH^{3/2}} .                 \tag{6}
$$

将 $H=(\epsilon/2)\log R$ 代入 (1)、(6) 给整个 $|t|\le R^{1-\epsilon}$ 窗的超幂次小量。对固定的小 $v$ 可取 $H=\log(c'/v)$，得到 $\sup_{|t|\le vR}|\Im W_R(t/R)|\le C\delta_R e^{-c[\log(c'/v)]^{3/2}}+C e^{-c_v R}$。这些结论是物理真空上的 Wick 减除四盘矩阵元。推导先在有限横截面取得 (5) 的局部矩，再在热力学极限使用横向原谱和对角欧氏转移。单凭此估计尚无任意态、任意有限横截面中关于 $-\log T$ 的算符范数传播界。

## 两种符号在同一未放大能带的质量

以 $L_R=\log(C_0/d_R)$，$C_0$ 取固定且使 $L_R\ge1$。在全部充分大的 SQ 尺度上，可取固定 $c_*,C_*>0$，使按格点能量写的同一能带

$$
 {\cal B}_R=\{\,c_*\sqrt{d_R}\le Ru\le C_* L_R\,\}
$$

满足

$$
        \nu_R^-({\cal B}_R)\ge c\,d_R,\qquad
        \nu_R^+({\cal B}_R)\ge c\,d_R^{3/2}.                      \tag{7}
$$

这里两者是同一已减 Wick 谱的 Jordan 部分，均只对裸质量计数。正 Coulomb 支 $d_R\log R\to\infty$ 时，上端为 $O(\log\log R)$ 的宏观能量，正质量乘 $(\log R)^{3/2}$ 也趋于无穷。[四盘 Coulomb 读数](logarithmic-retarded-contact.md)

先比较误差。置 $A=R^{3/2}h_R$、$\ell=\log(2+R)$。四盘的原端点及局部占据预算给 $d_R\ge c\max(A^{-2}\ell^{-4},R^{-1/3}\ell^{-2})$。前一项由 $h_R\lambda/(B^2(1+\log B)^2)$、$\lambda\asymp R^3h_R$ 和 $B\le CA^2\ell$ 得出，同一预算适用于两尖锐层。以 $\delta_R=R^{-1/2}/A$ 代入，$d_R^{3/2}/\delta_R$ 至少为 $c\max(R^{1/2}A^{-2}\ell^{-6},A\ell^{-3})$。按 $1/3,2/3$ 取几何平均，得到

$$
                  d_R^{3/2}/\delta_R\ge c R^{1/6}\ell^{-4}.       \tag{8}
$$

这也证明了 (1) 所用的 $\delta_R=o(d_R)$。真实有符号谱满足 $|\nu_R|\{Ru\le b\}\le Cb^2$ 于 $0<b\le1$，且总变差有界。由 $\int e^{-E}d\nu_R^-\ge d_R$，负谱在 $a\sqrt{d_R}\le E\le b_0 L_R$ 内的热权质量至少为 $d_R/2$，取固定 $a$ 小、$b_0$ 大即可。[占据和原 SQ 系数](tetrahedron-occupation.md) · [四盘预算与二次低能上界](separated-retarded-bound.md)

为对正谱使用短时抵消，取固定小 $v>0$ 如 (1)。令 $\psi_0$ 正比于 $e^s\mathbf1_{[-1/8,1/8]}(s)$ 并归一为概率密度。其 Fourier 模平方介于 $c/(1+x^2)$、$C/(1+x^2)$ 之间，因两端指数值不同。再与 $m$ 份支撑在 $[-1/(8m),1/(8m)]$ 的均匀概率卷积为 $\psi_m$。置

$$
     K_m(x)=x|\widehat\psi_m(x)|^2
            =x|\widehat\psi_0(x)|^2
                \operatorname{sinc}(x/(8m))^{2m}.
$$

它是奇函数，$x\ge0$ 时非负，$|K_m|\le C$。其逆 Fourier 变换由 $\psi_m$ 自相关的导数给出，支撑在 $[-1,1]$，$L^1$ 范数一致有界。确实固定 $\psi_0$ 有界变差，将其导数与剩余概率卷积即可。故由 (1) 和 (8)，

$$
                 \left|\int K_m(vRu)\,d\nu_R(u)\right|
                      \le C_v\delta_R=o(d_R^{3/2}) .              \tag{9}
$$

取 $m=\lceil C_2 L_R\rceil$，常数足够大。在 $E\le b_0 L_R$，有 $\operatorname{sinc}(vE/(8m))^{2m}\ge\exp[-C v^2 E^2/m]\ge e^{-E/2}$。所以在刚才的负谱热窗上 $K_m(vE)\ge c_v\sqrt{d_R}e^{-E}$，其中用 $Ee^{E/2}/(1+v^2 E^2)\ge cE$。负部分的 $K_m$ 积分至少为 $c_1 d_R^{3/2}$，(9) 将同阶质量传给了正部分的 $K_m$ 积分。再把真正正谱的窗口两端截去。在 $E<c_*\sqrt{d_R}$，由 $K_m(vE)\le CvE$ 及二次低能量界，所失至多 $C_v c_*^3d_R^{3/2}$。在 $E>16m/v$，$|\operatorname{sinc}(vE/(8m))|\le1/2$，故所失至多 $C4^{-m}$。选择前述常数后，窗内正谱的加权质量至少为 $c_1d_R^{3/2}/2$。用 $K_m\le C$ 即得 (7)。能带上端只取一个固定的 $C_*L_R$。窗内测量无需逆转移矩乘子。

上述短时抑制将已有非零迟滞信号移出一个固定的早期实时间窗，也迫使正负谱在低得多的真实能量上同时留有质量。这里的 $d_R$ 仍可随尺度趋零，非高斯子列所需的常数下界尚待证明。
