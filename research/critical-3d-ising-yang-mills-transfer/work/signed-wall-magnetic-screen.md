# 有号壁上的整簇翻色与局部磁屏蔽

在三维最近邻单位耦合的精确临界零场无限自由态，按原平方泡 $d\mu_N(r)\propto r^2q(r)^2\,dr$ 取半径。固定整数 $L\ge2$，把自由盒 $S=Q_{L\lfloor r\rfloor}$ 的右面 $F$ 与其镜像以真实近邻键接合，所得自由长方盒为 $D$。在每枚接缝键中插入一枚度二壁号 $\eta_i$，两段耦合均为 $\kappa=\operatorname{atanh}\sqrt{\tanh\beta_c}$。求和消去壁号恰恢复原格。记 $\nu$ 为这些号在 $D$ 的普通零场律，$\theta$ 为接缝反射。给定 $\eta$，两半盒独立，各自在壁场 $\kappa\eta$ 下。写
$$
 \begin{gathered}
 p=0,\quad g_i=G_S^{\rm f}(p,i),\quad b(\eta)=\langle\sigma_p\rangle_{S,\kappa\eta},
 \quad K_{ij}=E_\nu\eta_i\eta_j,\quad k_i=\sum_jK_{ij}g_j,\\
 Y=\sum_i g_i\eta_i,\quad V=E_\nu Y^2=\sum_i g_i k_i,\quad
 D_0=E_\nu b^2=G_D(p,\theta p),\qquad W=\kappa^2 V/D_0 .
 \end{gathered}
$$
若一切原磁化子列高斯，则对每个固定 $B>0$ 与充分大的固定 $T$，
$$
 \liminf_{N\to\infty}\mu_N\{W>BT^2\}
      \ \ge\ c_{L,B}T^{-2/L}(\log T)^{-1/L}.                         \tag{1}
$$
此式同时计入单质量切核的条件质量尾和其余切核的发散自由盒出口。以下实验都在抽定的同一几何上进行。[泡下尾及两种切核的处理 (11)](bubble-exit-odd-return.md#真实壁号的线性斜率和一枚壁端的热浴)

## 普通样本中一枚伸到远处的同号簇

取插入度二号后的 $D$ 上一张普通自由 FK–Ising 图，独立为每簇等概染色，读此图的全部壁号。在这张图内以 $G_C^2/Z$ 选一簇 $C$，其中 $G_C=\sum_{i:\eta_i\text{ 的站属 }C} g_i$、$Z=\sum_C G_C^2$。保留其余所有簇的颜色，将所选簇分别染成正负，所得两份壁号为 $\eta^{C,+},\eta^{C,-}$。在相应的真实单盒壁场中量
$$
 U_C=\frac{b(\eta^{C,+})-b(\eta^{C,-})}{2\kappa G_C}>0 .
$$
分母是无壁场处沿同一簇的线性磁响应乘以场变幅。记这次图内选择为 $P_0$。对 $d\ge1$ 置 $A_d=1+\sum_{0<|v|_\infty\le 2d,\ v\in\mathbb Z^2}q(|v|_\infty)$。将 $F$ 按格距 $d$ 分方胞，容许边界残胞。只要 $W>BT^2$、$B$ 足够大，就有
$$
 P_0\left\{U_C\le T^{-1},\quad |C\cap F|\ge cT,\quad
  C\text{ 遇到至少 }cT/A_d\text{ 枚两两相隔 }d\text{ 的方胞}\right\}
       \ge c_0>0.                                                      \tag{2}
$$
此处 $C\cap F$ 计接缝上的度二号。每个 $T$ 可预定一个 $d$。在平方边际 $q(s)=s^{-3/2+o(1)}$，可取 $d=\lfloor T^{2-\epsilon}\rfloor$，$0<\epsilon<2$。这时 $T/A_d$ 随 $T$ 发散。对每个固定 $T$ 先按 (1) 取泡下极限。

为证 (2)，临时将 $P_0$ 乘以 $Z/V$，得到 $P_*$。给定无色 FK，有 $E[Y^2\mid{\rm FK}]=Z$。按公平色逐簇求和及零场四矩界，
$$
 E_* U_C=\frac{E_\nu[Yb]}{\kappa V}\le W^{-1/2},\qquad
 E_0(Z/V)^2\le E_\nu Y^4/V^2\le3.                                  \tag{3}
$$
第二界来自条件 Jensen，故任何事件 $E$ 都有 $P_0(E)\ge P_*(E)^2/3$。另外，正关联和接到本面站的一枚 $\kappa$ 键给 $E_\nu[b\eta_i]\ge(\tanh\kappa)g_i$，从而 $\sum_i g_i^2/V\le C_\kappa/\sqrt W$。在 $P_*$ 下，所选簇的方胞质量平方和的期望为
$$
 E_*\sum_{J}\left(\frac{\sum_{i\in C\cap J}g_i}{G_C}\right)^2
   =\frac1V\sum_J\sum_{i,j\in J}g_i g_jK_{ij}
   \le C_\kappa A_d/\sqrt W.                                         \tag{4}
$$
给定消去度二号后的原自旋，各号独立，其均值是 $(\tanh\kappa)(\sigma_i+\sigma_{\theta i})/(1+\tanh^2\kappa)$。由全格磁两点上盖、MMS 及 $2g_ig_j\le g_i^2+g_j^2$ 得最后一步。用 (3)、(4) 的 Markov 界同时取 $d$ 和单站方胞，使坏事件在 $P_*$ 下的总概率小于一半。方胞质量和为一，故占据的胞数至少为质量平方和的倒数。横向固定间隔着色只损常数。再用 (3) 回到原普通 FK 样本即得 (2)。选簇只读无色图。以原来的随机色决定两个读数的先后，两份整壁构型各有 $\nu$ 边际；把首端指定为正，则是给所选簇定正色的条件律。

由 (1)–(2)，若全高斯，$\int E_0 U_C^{-2/L}\,d\mu_N\to\infty$。特别在 $L=2$，上述**普通**取样的整簇翻色屏蔽倍数 $1/U_C$ 若在一列截止有有界泡均值，原场即有非高斯子列。测 $U_C$ 只需两个实际壁场值。沿所选簇把共同场从 $-\kappa$ 调到 $\kappa$，两读数之差也恰是该簇各站截断腿的场积分。[同一背景场下中心热响应与磁腿的逐构型比较 (14)](bubble-exit-odd-return.md#中心六枚临界热键的混合导数)

## 一枚受屏蔽壁端周围的异号边

改用原壁号的单站热浴标记 $P_{\rm hb}$。其站点为 $I$，法则 (12) 只按 $Y$ 的正影响加权，选站后按原条件律补色。对 $H=\kappa\eta$，令 $\Gamma_H(p,i)$ 为单盒截断腿，$\mathcal T_H=\sum_{v\sim p}\partial_{J_{pv}}\Gamma_H(p,i)$，六个导数在临界原键取值。记 $\rho_i=\mathcal T_H/\mathcal T_0$。已有 $\rho_i\asymp \Gamma_H(p,i)/g_i$ 且 $E_{\rm hb}\rho_I\lesssim W^{-1/2}$。对各 $i$ 给定含它的边长 $d$ 方片 $P_d(i)\subset F$，靠边时将整片移回面内。有固定 $\epsilon_0>0$、$d_0<\infty$、$a>0$ 和 $A<\infty$，使每个 $W>BT^2$ 的半径在充分大固定 $B,T$ 下都有
$$
 P_{\rm hb}\!\left\{\begin{gathered}
  \rho_I\le T^{-1},\quad
  \max_{v\sim p}|\partial_{J_{pv}}\Gamma_{\kappa\eta}(p,I)|\le C g_I/T,
  \quad a\sqrt V\le |Y|\le A\sqrt V,\\
  \#\{ij\subset P_d(I):i\sim j,\ \eta_i\ne\eta_j\}\ge\epsilon_0d^2
       \quad(d_0\le d\le L\lfloor r\rfloor)
 \end{gathered}\right\}\ge c_1>0 .                                   \tag{5}
$$
这给同一份局部磁–热报告加上逐尺度的壁号信息。[单站热浴的协方差公式 (12)–(15)](bubble-exit-odd-return.md#真实壁号的线性斜率和一枚壁端的热浴)

在该公式分别取 $f=\eta_i$ 与 $f=\mathbf1_{\{\eta_P\equiv+\}}$，$i\in P$。第一项给精确边际 $\pi_i=P_{\rm hb}(I=i)=g_i k_i/V$。第二项的各站翻差非负，保留单站得
$$
 P_{\rm hb}(\eta_{P\setminus i}\equiv+\mid I=i)
 \le 2\nu(\eta_P\equiv+)\sum_{j\in P} k_j/k_i.                       \tag{6}
$$
确实在依次钉正时，新钉 $j$ 对 $Y$ 均值的增量是当时 $\operatorname{Cov}(Y,\eta_j)/(1+E\eta_j)$，由正场 GHS 至多为 $k_j$。逐点有 $k_i\ge K_{ij}k_j$，沿原面内格路给 $K_{ij}\ge c e^{-C|i-j|_1}$。给定原盒自旋后壁号独立，单号取正的概率一致小于一。负号由翻转对称处理。在 $d$ 方片任取一个指定号型，用其多数号子集并入 $i$ 作 (6) 的 $P$，此号型的条件概率至多为 $C d^2e^{Cd-cd^2}$。至多有 $\epsilon_0d^2$ 条异号边的号型至多 $2\sum_{j\le\epsilon_0d^2}\binom{2d^2}{j}$ 个。先取小 $\epsilon_0$，再对 $d\ge d_0$ 求和，失败率一致趋零。

还可排去原线性磁量的两个极端。以独立的 $U\sim{\rm Unif}[-1,1]$ 换掉所标 $\eta_I$，设 $Y'=Y-g_I\eta_I+g_I U$。热浴协方差公式对 $f(Y)$ 给 $E_{\rm hb}f'(Y')=E_\nu[Yf(Y)]/V$。故 $Y'$ 的密度为 $E_\nu[Y\mathbf1_{\{Y>x\}}]/V\le1/(2\sqrt V)$，且 $E_{\rm hb}(Y')^2=E_\nu Y^4/(3V)\le V$。又 $|Y-Y'|/\sqrt V\le 2\max g_i/\sqrt V\le C W^{-1/4}$。结合 (6) 及中心六键对截断腿的逐构型上盖、(13) 的 Markov 界即得 (5)。这里的真实同号簇可以沿很薄的站集延伸；(5) 只数指定方片内部的异号近邻边。式 (2) 和 (5) 分别用各自的选样律。

## 普通壁的静态残差与镜像差

在同一盒上，独立抽 $I\sim\pi$、$\eta\sim\nu$，记为 $P_{\rm bare}$。单站条件均值 $\bar m_i=E_\nu[\eta_i\mid\eta_{\ne i}]$ 可用释放第 $i$ 个场后的单盒面磁化 $m_{i,*}$ 算出，等于 $2s m_{i,*}/(1+s^2m_{i,*}^2)$，$s=\tanh\kappa$。有限能使下式有定义。置
$$
 z_i=\frac{\eta_i-\bar m_i}{1-\bar m_i^2},\qquad
 S_1=\sum_i k_i z_i,\qquad
 F_r=\frac{E_\nu S_1^2}{V}=1+\frac{E_\nu(S_1-Y)^2}{V}.
$$
确有 $E_\nu[z_i f]=E_\nu[\Delta_i f]/2$，其中 $\Delta_i f=f(\eta^{i,+})-f(\eta^{i,-})$。取 $f=\eta_j$ 得 $E_\nu[z_i\eta_j]=\mathbf1_{i=j}$，从而 $E_\nu[S_1Y]=V$。给定壁号两半独立，个别截断腿的普通平均及其实际归一恰为
$$
 \begin{aligned}
 E_\nu\Gamma_{\kappa\eta}(p,i)&=G_D(p,i)-G_D(p,\theta i),\\
 A_r:=E_{\rm bare}\frac{\Gamma_{\kappa\eta}(p,I)}{g_I}
   &=\frac{\sum_i k_i[G_D(p,i)-G_D(p,\theta i)]}{V}
     \ \le\ C_\kappa\sqrt{F_r/W}.                                   \tag{7}
 \end{aligned}
$$
扣除项正是 $E_\nu[b(\eta)\langle\sigma_i\rangle_{S,\kappa\eta}]$。单站场的二值公式给 $\Gamma_{\kappa\eta}(p,i)\asymp_\kappa\Delta_i b/2$，故 $A_r\asymp_\kappa E_\nu[S_1 b]/V$，再用 Cauchy–Schwarz 得上盖。$E_{\rm bare}\rho_I$ 与 $A_r$ 有尺度一致的双侧比较。

第一式还可在普通单盒源流上分辨。抽 $S$ 的 $pi$ 源加独立真空，取其源分量 $K_0$。对 $A\subset S$ 写 $M_A(H)=\langle e^{H\cdot\sigma}\rangle_{A,0}$、$L_A=\langle\exp(\beta_c\sum_{j\in A\cap F}\sigma_j\tau_j)\rangle_{A,0}^{\otimes2}$。外场换源给 $\Gamma_H(p,i)/g_i=E_{K_0}(M_{S-K_0}(H)/M_S(H))^2$。对正场，这是另设场顶点后令源分量避开它，保留根再在余图求和；有限图清去分母后解析延拓到任意实场。将删根双盒的普通壁号律在缺站用独立公平号补足，记为 $\nu_{K_0}$。在 $H=\kappa\eta$，逐根有
$$
 \left(\frac{M_{S-K_0}}{M_S}\right)^2=
 e^{-\beta_c|K_0\cap F|}\frac{L_{S-K_0}}{L_S}\,
                 \frac{d\nu_{K_0}}{d\nu}(\eta).                     \tag{7a}
$$
实际壁号对公平号的密度正比于 $M_S^2$，其归一是 $e^{\beta_c |F|}L_S$，因为 $\cosh[\kappa(\sigma+\tau)]=e^{\beta_c(1+\sigma\tau)}$。故 (7) 的逐站反射差除以 $g_i$ 就是 (7a) 前两个因子的原源均值；其中保留了同一接缝上的删根配分费。[真实接缝的反对称磁腿与删根公式 (3)](antisymmetric-plane-transport.md#原增广磁根的两种权)

由 (1)、(7)，全高斯必有
$$
       \int F_r^{1/L} A_r^{-2/L}\,d\mu_N\longrightarrow\infty .
                                                                        \tag{8}
$$
确实被积量至少为 $c W^{1/L}$，而在临界矩上 (1) 的尾积分仍发散。特别取 $L=3$，若在**同一**列截止上 $\int F_r\,d\mu_N$ 及 $\int A_r^{-1}\,d\mu_N$ 都有界，Hölder 与 (8) 即给非高斯子列。一般 $L>2$ 所需的前一个矩为 $F_r^{1/(L-2)}$。式 (7) 只用满接缝自由长方盒的磁二点就能测 $A_r$；上盖 $1/A_r$ 比上盖 $E_{\rm bare}[\rho_I^{-1}]$ 所需更弱。该有限盒的反射差和单站静态残差目前均缺独立的所需估计。在整张物理格面的相似翻转分数中，非线性部分已能承担低动量的逆磁谱，有限能本身不足以消去残差。[物理格面的分数谱及非线性部分 (4)–(5)](../../critical-3d-ising-free-tangent/work/plane-odds-stiffness.md#层自旋翻转分数及零动量质量)
