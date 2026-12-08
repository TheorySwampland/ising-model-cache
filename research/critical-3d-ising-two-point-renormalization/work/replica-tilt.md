# 两层重叠倾斜与宏观磁化

令 $\sigma^1,\sigma^2$ 是两份独立的三维临界最近邻零场 Ising 自旋。用实的层间铁磁键倾斜
$$
 S_R(f)=\sum_x f(x/R)\sigma_x^1\sigma_x^2,\qquad
 \frac{dP_h}{dP_0}=e^{hS_R(f)}/Z_R(h),\qquad h\ge0,
$$
其中 $f\ge0$ 为固定非零紧支撑光滑窗。记 $H=\chi_R=\sum_{Q_R}G$，
$B=B_R=\sum_{Q_R}G^2,\ s^2=R^3B,\ d=H^2/s^2,\ V=E_0 S_R(f)^2$，
$M_i(g)=(R^3H)^{-1/2}\sum_xg(x/R)\sigma_x^i$。取足够小的 $c>0$，在 $hH\le c$ 有以下全半径估计，常数可依赖所列固定窗。

## 磁响应与第一阶系数

对任意固定非负磁源，即有限个 $\lambda_a\ge0,\ g_a\ge0$ 与层号 $i_a$，置 $L=\sum_a\lambda_a M_{i_a}(g_a)$。有
$$
 0\le\log E_h e^L-\log E_0 e^L\le C hH.
                                                                            \tag{1}
$$
若所有磁源在同一层，上盖为 $C(hH)^2$。对于非负非零的 $g,k$，
$$
 \begin{split}
 E_h[M_1(g)M_2(k)]&=h\,L_R(g,k;f)+O((hH)^3),\\
 L_R(g,k;f)&=\frac1{R^3H}\sum_z f(z/R)
   \left(\sum_x G(x-z)g(x/R)\right)\left(\sum_y G(z-y)k(y/R)\right)
   \asymp_{f,g,k} H .                                                     \tag{2}
 \end{split}
$$
在任意带符号的固定 $g,k$ 上，等式及误差仍成立。

先在有限自由盒中证明。只保留一个含所有窗的 $Q_{CR}$ 上的两层协方差子矩阵 $C_b$；由于耦合键仅在窗内，子矩阵的微分估计封闭。磁场取零，故单自旋均值为零。记 $F=\operatorname{diag}(f(x/R))$，$P_b$ 为同层块，$X_b$ 为跨层块，两层交换对称，$X_0=0$。GKS 给两块逐元非负且随 $b$ 不减。Lebowitz 四点上盖逐元给
$$
 0\le P'_b\le P_b F X_b+X_b F P_b,\qquad
 X'_b\le P_b F P_b+X_b F X_b .
$$
记 $\|\cdot\|_\infty$ 为绝对行和范数。初值 $\|P_0\|_\infty\le C H$，由平移、域单调性和固定倍径比较成立。合并两块，
$\|C_b\|_\infty\le C H+\|F\|_\infty\int_0^b\|C_t\|_\infty^2dt$；
比较标量方程得 $\|C_b\|_\infty\le C'H$ 对 $bH\le c$ 一致。代回两式先后得
$$
 \|X_b\|_\infty\le C bH^2,\qquad \|P_b-P_0\|_\infty\le C b^2H^3.         \tag{3}
$$
零场随机流切换对每种配对均给 $-U_4\le2G_{ab}G_{cd}$；它同样适用于带层间边的有限铁磁图，重合站由 $\sigma_x^2=1$ 或同一切换式处理。在跨层导数中使用两条交叉边所对应的配对，得
$X'_b\ge P_bFP_b-X_bFX_b$。因此
$$
 \|X_b-bP_0FP_0\|_\infty\le C b^3 H^4 .
$$
将其与两个磁窗配对并除以 $R^3H$，即得 (2) 的误差。
对充分大的 $R$，正窗主项的下界用 [原格平面删键估计](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md) 与 MMS 给的
$G(x-z)\ge c H/R^3$ 对 $|x-z|\le C'R$ 成立；上界由行和。宏观磁化均值在倾斜后仍为零，由两层同时翻转。
以上各估计的常数与外盒无关。先取外盒极限，固定 $R$ 的倾斜密度只依赖有限个站且有界，便得原无限自由态的各式。

为证 (1)，写真实磁场向量为 $\ell\ge0$，其上确界 $\le C(R^3H)^{-1/2}$。
在带层间键 $b$ 的模型上，GHS 给加入 $\ell$ 后的连通协方差逐元至多为零场值，积分沿 $t\ell,\ 0\le t\le1$ 得磁化 $0\le m\le C_b\ell$。GKS 则给每条层间边的自旋乘积期望随这些磁场不减。于是
$$
 0\le\partial_b\log E_b e^L
 =\sum_x f(x/R)\big[\langle\sigma_x^1\sigma_x^2\rangle_{b,\ell}
                      -\langle\sigma_x^1\sigma_x^2\rangle_{b,0}\big]
 \le\sum_x f(x/R)m_x^1m_x^2 .
$$
由 (3)，每个 $m_x^i\le C H/\sqrt{R^3H}$；若磁源只在第一层，第二层另有因子 $CbH$。对 $x$ 求和及 $b\in[0,h]$ 积分给 (1)。

## 可检测的重叠与不变的磁场极限

沿任意 $d\to0$ 的半径列，置 $v=\int_{\mathbb R^3}f^2>0$。[重叠白噪声及有限耦合估计](overlap-white-noise.md)给
$Y=S_R(f)/s\Rightarrow N(0,v),\ V/s^2\to v$，及
$\log Z_R(h)=h^2 V/2+O((hH)^4)$。则
$$
 \|P_{t/s}-P_0\|_{\mathrm{TV}}\longrightarrow 2\Phi(t\sqrt v/2)-1
       \quad(t\ge0\ \text{固定}),\qquad
 \|P_h-P_0\|_{\mathrm{TV}}\longrightarrow1
       \quad(hs\to\infty,\ hH\to0).                                    \tag{4}
$$
在后一窗口，两层任意有限组宏观磁窗在 $P_h,P_0$ 下具有相同的子列极限，按相同半径配对。第一式中，似然比弱收敛为 $e^{tN-t^2v/2}$，其二阶矩由 $Z_R(2t/s)/Z_R(t/s)^2$ 一致控制。故可在半绝对差期望中取极限，所得值为两同方差高斯之间的总变差，$\Phi$ 为标准正态分布函数。第二式中，事件 $S_R(f)>hV/2$ 的原概率至多 $4/(h^2V)$，而其补事件在 $P_h$ 下的概率至多
$e^{h^2V/4}Z_R(h/2)/Z_R(h)=\exp[-h^2V/8+O((hH)^4)]$。

磁窗子列结论先对任意有限组非负测试使用 (1) 的所有非负系数，同时翻转两层可将每个分量的负指数矩转回正指数矩。GHS 及零场行和控制在任意固定源强给一致的高斯型磁矩母函数上界。因而联合律紧，任意子列极限由正参数开集上的矩母函数唯一确定，各固定正指数矩在取极限时均一致可积（用两倍参数）。任意带符号测试分成正部与负部，两者一起列入原向量，再取差；连续紧支撑的两部同样满足上述格点估计。这里无须将 GHS 应用于异号外场。

## 与两层磁场的联合独立

在 $P_0$ 下，沿 $d\to0$ 且两份磁场有联合极限的任意子列，原位重叠场
$f\mapsto S_R(f)/s$ 与这两份磁场联合收敛到独立的标准空间白噪声及原磁场极限。可同时取任意有限组重叠窗 $f_a$ 与任意有限组磁窗。确切地，先取 $t_a\ge0,\ f_a\ge0$，置 $F_*=\sum_a t_a f_a$。恒等式
$$
 E_0\exp\!\left\{s^{-1}S_R(F_*)+L\right\}
   =E_0 e^{s^{-1}S_R(F_*)}\ E^{\,F_*}_{1/s}e^L
$$
中，按 $F_*$ 作正层间倾斜后，(1) 给第二因子与无倾斜磁源矩母函数的对数差 $O_{F_*,L}(\sqrt d)$；第一因子趋 $\exp(\int F_*^2/2)$。这证明正参数开集上的联合矩母函数分解。各分量联合紧，两倍正参数的同一估计给一致可积。零倾斜时任一非负重叠窗的负指数矩与正指数矩相同，可翻转一层；磁分量由自旋翻转控制。Hölder 遂给原点邻域的所有联合指数矩，保证上述分解确实选出独立极限。将所有带符号的测试同时分成两部得一般陈述。若要求两部仍然光滑，可选非负光滑截断 $\psi=1$ 于测试的支撑上，把 $f$ 写成 $(f+\|f\|_\infty\psi)-\|f\|_\infty\psi$。

若将场视为随机分布，局部二阶矩对固定支撑上的测试满足 $E|M_i(g)|^2\le C\|g\|_\infty^2$、$E|S_R(f)/s|^2\le C\|f\|_\infty^2$，两式分别由行和与平方泡求和给出。加紧支撑截断后在有限环面取 Fourier 基，求和得到任意 $a>3/2$ 的一致 $H^{-a}$ 二阶矩。紧嵌入至 $H^{-a'}$（$a'>a$）及紧支撑穷举给局部联合紧性。可数稠密测试识别的白噪声因此与两层整个极限磁场生成的 $\sigma$ 代数独立。这里的独立性及 (4) 均沿指定的 $d\to0$ 尺度；磁场自身的全尺度唯一性与二点固定振幅仍待建立。
