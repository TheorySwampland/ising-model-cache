# 尖层有迹时的真实预测，及另一支的单质量记录

取三维最近邻、精确临界、零场的无限体积自由态，记 $u_R=\chi_R$、$q(r)=G(re_1)$、$H_R=u_R/R^{3/2}$。在尚未由两点充分条件处理的 $6/5\le p_*\le3/2$ 内反设所有原磁化切向均为高斯。对固定光滑紧支撑正体源 $X_R$，其时间支撑与反射面 $\Pi$ 相距 $cR$，磁化以 $(R^3u_R)^{-1/2}$ 归一。称尖层有迹，指对任意固定平滑紧支撑横窗 $a$，真实单层磁化 $Y_R(a)=R(R^3u_R)^{-1/2}\sum_z a(z/R)\sigma_{z,0}$ 能以厚度 $\epsilon R$ 的平滑体源在先取子列、再令 $\epsilon\downarrow0$ 时均方逼近。令 $\delta_R(X)=E[X_R\theta X_R]-\|P_\Pi X_R\|_2^2$，其中 $P_\Pi$ 投到所有原格点线性面自旋。此量是完整格面条件预测的非线性部分的平方范数。[原面条件独立及投影公式 (1)](magnetic-plane-prediction.md)

以下二者至少成立一项。

* 有一列原半径同时具有尖层迹，且某一固定非负远体源满足 $\liminf\delta_R(X)>0$。
* 对每个先固定的 $1<\gamma<3-p_*$，有一列原半径 $R$，同时具有直至格距的 $u_r/u_R\le C_\gamma(r/R)^\gamma$ 历史和尖层迹，且原体协方差的 Fourier 切核为单个正质量极点，在总动量平方 $s=1$ 处归一后恰为
  $$
       \frac{F(s)}{F(1)}=\frac{1+m^2}{s+m^2},
           \qquad m^2=2/\gamma-1>0.                                \tag{1}
  $$
  同一列上 $H_R\to\infty$。外向有任意宽的真实易感率平台，向内则有任意宽的库仑增长段。在这列上任何固定远磁窗的真实完整面条件方差都趋于确定的常数，下文给出由原四磁源检验这件事的恒等式。

第二项的各列允许随 $\gamma$ 改变。实际半径的选择均用原两点的纪录，不用在尺度轨道上取平移不变经验极限。

## 选一个尖层可积的峰

若对某固定二幂 $K>1$ 有 $\liminf_R u_{KR}/u_R>K$，则取 $1<\gamma<2$ 使全尾比率大于 $K^\gamma$。迭代、单调及有限初段给 $u_r/u_R\le C(r/R)^\gamma$ 对所有整数 $1\le r\le R$ 成立。由 MMS 可得
$$
 q(r)\le C\frac{u_R}{R^3}\left(\frac{R}{1+r}\right)^{3-\gamma}.
                                                                    \tag{2}
$$
指数 $3-\gamma<2$ 使二维切片近端可积。格点梯度及分壳求和给一次时间平移 $n\le R$ 的均方差至多 $C_a(n/R)^{\gamma-1}$，因而各层可与固定体场一同取极限。在全高斯反设下，更强的 $K^{3/2}$ 一倍率条件按仓内条件定理失败，而全频率下盖记录上的固定正体源已具有 $\liminf\delta_R(X)>0$。全尾的 (2) 可直接用于这些半径，得到第一项。[尖层平移的原格求和 (7)](../../critical-3d-ising-lorentzian/work/coulomb-scale-selection.md) · [全频率谷点](thermal-spectrum.md#同一切核在所有相对频率的下盖) · [同纤维原面差额](magnetic-plane-prediction.md#在一条真实尺度列上跨越宏观距离的面观测)

现在对每个固定二幂 $K$ 都有 $\liminf_R u_{KR}/u_R\le K$。写 $v=(1,1,1)/\sqrt 3$，$g(t)=\widehat G(2^{-t}v)$，$w(t)=\log_2g(t)-\gamma t$，$t\ge0$。同一方向的磁谱正则代表连续，且 $g(t)\asymp u_{\lfloor2^t\rfloor}$，单位时段振幅一致有界。$\limsup_{t\to\infty}(\log_2g(t))/t=3-p_*$，故 $w$ 的历史最大值无界。令整数 $M\to\infty$，先等到历史最大值超过 $M$，再取其后任意晚的 $t$ 使
$$
                   w(t+M)-w(t)\le -(\gamma-1)M+O(1).
$$
固定倍率失败以 $K=2^M$ 直接给真实起始整数半径，$g$ 与 $u$ 的比较只在两个端点付常数。取 $[0,t+M]$ 上 $w$ 的任一最大点 $\tau$。其高度趋于无穷，且距右端至少 $c_\gamma M-O(1)$。因此对左侧直至格距有 $g(\tau+h)/g(\tau)\le2^{\gamma h}$，对任给的有限右侧位移最终也有同一上界。取 $R=\lfloor2^\tau\rfloor$ 并抽协方差子列即得
$$
 \frac{u_r}{u_R}\le C(r/R)^\gamma\quad(1\le r\le R),\qquad
 \frac{F(s)}{F(1)}\le s^{-\gamma/2}\quad(0<s<\infty).              \tag{3}
$$
前式用固定倍径比较与取整，后式取 $s=2^{-2h}$、用穿孔动量紧集的局部一致收敛。两种归一只差一枚正标量。由 (2) 同一列已有尖层迹，$F$ 的正 Stieltjes 表示中也无体接触。这是取前缀最大值，与热谱中取极小值得到的下盖使用不同的原列。[原临界两点的 Fourier 比较、记录及紧性](thermal-spectrum.md#同一切核在所有相对频率的下盖)

若此列切核含两个不同的分离质量，在任一紧含正八分面的非零横动量窗内，取固定非负远时间脉冲 $h$。逐纤维的 $\int h(t)e^{-t\sqrt{|k|^2+m^2}}dt$ 在两个相离的紧质量段之间有正常数间隔。用原时间转移谱的正 Poisson 权在一个固定正法向动量处倾斜，其尺度极限由 $F$ 的 Stieltjes 变换唯一决定，原始谱在该两段的质量均至少为 $c u_R/R$。每条纤维先作相对于常数的最佳拟合，再以 Fourier 模在小窗有下盖的固定正横窗积分，即得第一项的正体源和残差。这个步骤允许所有微观线性面形状。若第一项失败，任何上述峰聚点都只有一个质量，$F(s)=A/(s+m^2)$。在 (3) 的 $s=1$ 等号处取对数导数，得 $1/(1+m^2)=\gamma/2$。这给出 (1)，也排除了无质量极点。由此二分容许多层质量在其他尺度逃到无穷。[原格纤维的测度辨认](covariance-spectrum.md#在真实亚临界温度保留两点谱的展宽) · [原面两带的逐纤维证明](magnetic-plane-prediction.md#在一条真实尺度列上跨越宏观距离的面观测)

## 有效正质量实际能持续多远

在 (1) 的同一列，写 $U=u_R$，$J_r=\sum_{n\le r}(n+2)q(n)$。从 (2) 有 $J_R\le C U/R$。滑动红外给 $u_{4DR}\le C D^2U$，MMS 给 $q(r)\le C u_r/r^3$，故 $J_{4DR}\le C D U/R$ 对所有实 $D\ge1$ 成立，取整计入常数。Duminil-Copin–Panis 在临界的分母 $u_{4DR}+DRJ_{4DR}$ 给
$$
     \frac{q(\lfloor DR\rfloor)}{U/R^3}
                \ge \frac{c}{D^2 H_R^2}\qquad(D\ge1).              \tag{4}
$$
按 $U/R^3$ 归一的 $q(\lfloor DR\rfloor)$ 在固定 $D>0$ 的极限为 $A_\gamma e^{-mD}/D$，常数由单位立方质量确定。这用分离点的原格局部一致收敛。先固定 $D$ 在 (4) 取极限，再令 $D\to\infty$，必有 $H_R\to\infty$。更具体地，预设任意 $C_0,\epsilon>0$，在 $D_R=(2/m+\epsilon)\log(2+H_R)$ 处，真实磁腿必超过 $C_0(U/R^3)e^{-mD_R}/D_R$。这里只给有效正质量上盖终止的最迟半径。点 (4) 在此处的绝对大小可以很小。[原锐长度内的两点分母](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md) · [临界点态下盖，定理 1.3](https://arxiv.org/html/2404.05700v2#S1)

令 $M(D)$ 是该 Yukawa 核在 $Q_D$ 中的质量，$M(1)=1$。则 $M(D)\asymp_\gamma\min(D^2,1)$，$u_{\lfloor DR\rfloor}/U\to M(D)$ 对各个固定 $D>0$ 成立。慢对角选二幂 $D_R\to\infty$，可使 $[R/D_R,RD_R]$ 中所有二幂相对倍率都按固定常数满足该比较。这给同一峰的内段 $u_r\asymp U(r/R)^2$ 和外段 $u_r\asymp U$。内段与外段均是真实尺度，宽度没有先验的幂次速率。

实际只须在高振幅尺度排除白噪声，便必有第一项的同列。确实，还可在上述对角中取 $S_R=A_RR$，其中 $A_R\to\infty$、$A_R^2\le D_R$、$A_R^{3/2}=o(H_R)$。对各个预先固定的正二幂 $K$，可同时保证 $u_{KS_R}/U-M(KA_R)\to0$，先固定整数 $A$ 时做有限项逼近再缓慢增大 $A$ 即可。因 $M(\infty)$ 有限非零及单调性，得到
$$
   H_{S_R}\longrightarrow\infty,\qquad
   \frac{u_{\lfloor KS_R\rfloor}}{u_{S_R}}\longrightarrow1
                                \quad(0<K<\infty).                 \tag{4a}
$$
按 $u_{S_R}$ 归一的磁二点测度遂趋单位点质量，切向协方差是白噪声。因此下列纯原两点条件足以得到尖层迹与面非线性的共同子列：对某个固定 $K>1,\eta>0,H_0<\infty$，所有充分晚且 $H_S\ge H_0$ 的半径都满足 $u_{\lfloor KS\rfloor}/u_S\ge1+\eta$。也可以只要求任一 $H_S\to\infty$ 的列都不出现白噪声协方差。所需倍率增益只须与一有固定间隔，且只用在高振幅半径。尚未证得原格必满足这个条件。

若 $p_*<3/2$，可选 $3/2<\gamma<3-p_*$。在这个更强的峰上，若全部切向高斯，内段的实际归一四点须放大。令 $d_j$ 为边长 $2^j$ 的立方平均的负四阶累积量除以其方差平方。取 $b=\lfloor\log_2 R\rfloor$，有一列 $L\to\infty$、$a=b-L\to\infty$ 满足
$$
       \liminf \frac{\log_2(d_b/d_a)}{L}\ge1,
       \qquad \frac{u_{2^b}}{u_{2^a}}\asymp 2^{2L}.                 \tag{5}
$$
为证，固定 $3/2<\lambda<\gamma$，取整数 $k>1$ 使 $(k-1)(\gamma-\lambda)>2-\gamma$。放慢 $L$ 以使峰的局部库仑比较从 $2^{b-kL}$ 一直有效至 $2^b$。对每个 $r=2^j$、$a\le j\le b$，以及 $2^{b-kL}\le s\le r$，有 $u_s/u_r\le C(s/r)^2$。更小的 $s$ 用 (3) 及 $u_r\gtrsim U(r/R)^2$，给
$$
             u_s/u_r\le C(s/r)^\gamma(R/r)^{2-\gamma}
                      \le C'(s/r)^\lambda .
$$
因此从 $a$ 到 $b$ 的**每一个**时标都满足到格距的同一严格平方历史，指数 $3-\lambda<3/2$。在此窗调用原四磁源截肢的长窗结论，沿用其待独立复核的证明状态。置 $x_j=\log_2 u_{2^j}-3j/2+O(1)$ 为原块振幅对数，$y_j=\log_2 d_j$，它给 $\limsup [2(x_b-x_a)-(y_b-y_a)]/L\le0$。真内段使 $x_b-x_a=L/2+O(1)$，遂有 (5)。这限定的是两个实际四点的比值，二者仍可同时趋零。[严格历史长窗的真实四磁源比较 (5)](susceptibility-record.md#同一前缀中的切向)

## 完整格面上的条件能量

取 (1) 的原列和固定光滑非负远体磁窗 $X_R$，记 $v_R=EX_R^2$、$c_R=EX_R\theta X_R$。单质量协方差的时间演化在横向 Fourier 上乘 $e^{-t\sqrt{|k|^2+m^2}}$。把 $X_R$ 的极限测试每一时间截面乘以该乘子再沿时间积分，所得横向形状 $l$ 给出最佳线性面预测。为在格上实施，先把 $l$ 以平滑非负紧截断逼近。正质量 Poisson 核有指数尾，极限尖层方差范数中的截断误差趋零。固定截断时 (2) 传递原场与尖层的所有混合矩，再作慢对角取得真实线性 $L_R=Y_R(l_R)$，使
$$
 e_R=E[(X_R-L_R)(\theta X_R-L_R)]\longrightarrow0.
$$
确实在极限的单质量纤维里减去 $l$ 后镜像行的范数恰为零。对角可同时控制四阶及八阶矩，或先在各式固定截断最后移去。由原反射和给定 $\Pi$ 后的条件独立，写 $W_R=X_R-L_R$，得到原格恒等式
$$
 \begin{aligned}
 e_R&=\|E[W_R\mid\sigma_\Pi]\|_2^2,\\
 \operatorname{Var}\big(E[W_R^2\mid\sigma_\Pi]\big)
     &=2e_R^2+\kappa_4(W_R,W_R,\theta W_R,\theta W_R).
 \end{aligned}                                                        \tag{6}
$$
第二行只需展开 $E[W_R^2(\theta W_R)^2]$。全高斯反设和尖层迹使右侧混合四点趋零。八阶矩和第一行还使 $E[W_R\mid\sigma_\Pi]\to0$ 于 $L^4$。由于 $E W_R^2=v_R-c_R+e_R$，得到
$$
       \big\|\operatorname{Var}(X_R\mid\sigma_\Pi)
                       -(v_R-c_R)\big\|_2\longrightarrow0 .          \tag{7}
$$
所以在这种有质量的真实临界峰上，若某个远体窗被整张平面条件化后，其物理磁方差仍有正常数的均方波动，(6) 已能用原体四点排除全高斯。这里面上可揭全部原自旋。反过来，若保留全高斯，用原指数倾斜的精确镜像公式，固定体剂量的面律还在总变差中趋于具体的 Poisson 线性面场所生的面律；同一结论适用于典型的稀疏真硬种子。先固定 $l$ 的截断，用原指数矩收敛得卡方距离的极限为 $\exp(t^2 e)-1$，再令截断误差 $e\downarrow0$；硬种子由原面边际的均方比较接入。[真实体倾斜与线性面场 (2) 及有限剂量硬种子 (6)](magnetic-plane-prediction.md)

有尖层迹的单极点峰与热谱谷点上远离一切线性面场的真实界面响应，因而可以在同一临界模型中分别检验。式 (4)–(7) 没有排除不同质量层在相距发散的尺度上轮流占优。还需从原三维界面或四磁源取得 (7) 的反向估计，或在第一项的同一真实尺度列检测到有限精度面磁观测的非线性响应。
