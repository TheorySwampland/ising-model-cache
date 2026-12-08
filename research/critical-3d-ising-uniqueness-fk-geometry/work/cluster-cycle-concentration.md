# 原 FK 簇的回路密度偏差与给定键的白噪声

在三维最近邻、零场 Edwards–Sokal 联合律下令 $p=1-e^{-2\beta}$，$C=C(o)$，$V=|C|$。对每枚有限簇写 $E(C)$ 为其实际开边集，$\beta_1(C)=|E(C)|-V+1$。给定任意 $\epsilon>0$，所有整数 $n\ge1$ 有
\[
 \phi_\beta\big(n\le V<\infty,\ 
  |\beta_1(C)-1-(3p-1)V|\ge\epsilon V\big)
       \le 2\exp(-\epsilon^2 n/3).                                          \tag{1}
\]
这条估计直接支付大簇及其拓扑偏差的联合原概率。临界点给定 $V\ge n$ 后，回路密度相对 $3p_c-1$ 的均方根误差至多 $O(\sqrt{\log(2+n)/n})$。给定 $V=n$ 后每个固定正比例偏差的条件概率也按 $n$ 指数下降，而且允许温度与 $n$ 同时趋临界。另在固定临界温度有给定全部 FK 键的体积平方根尺度白噪声定理，见下文 (5)。

## 探索单簇的指数不等式

给每条格边确定实权 $a_e$，并以 $e\cap C\ne\varnothing$ 表示至少一端在簇中。在 $C$ 有限时置
\[
 S_C(a)=\sum_{e\in E(C)}a_e-\frac p2\sum_{x\in C}\sum_{e\ni x} a_e,qquad
 B_C(a)=\sum_{e\cap C\ne\varnothing}a_e^2.
\]
任意实 $t$ 有
\[
 \mathbb E_\phi[\mathbf1_{V<\infty}\exp\{tS_C(a)-t^2 B_C(a)/8\}]\le1.       \tag{2}
\]
先在联合律中给定全部自旋。按广度优先次序逐点检查每一条接触已发现根分量而尚未检查的键，包括两端均已发现的键，每条只查一次。等自旋边独立地以概率 $p$ 打开，其余边必闭。故所查各边的 $a_e(\omega_e-p\mathbf1_{\sigma_x=\sigma_y})$ 是有界区间长度为 $|a_e|$ 的鞅差。逐项条件 Hoeffding 界给指数超鞅，其二次扣除可以取每次 $t^2a_e^2/8$。结束后停住；先在确定步数取期望，再用 Fatou，仅保留最终结束的轨迹。此时所查键正是接触 $C$ 的全部格边。最后给定全部 FK 键反向平均原簇颜色。内边两端自旋都相同，跨簇键两端等色的概率恰为 $1/2$；边之间无需独立。因此完整鞅和的条件均值恰是 $S_C(a)$，二次扣除只依赖键。条件 Jensen 即证 (2)。给超临界无限簇采用自由态的公平颜色同样适用。

取全部 $a_e=1$，则 $S_C=|E(C)|-3pV$、$B_C\le6V$。对 $S_C\ge\epsilon V,V\ge n$ 取 $t=2\epsilon/3$，负尾换号，即得 (1)。也可只用一个坐标方向的边，此时 $S_C$ 为该方向开边数减 $pV$、$B_C\le2V$，(1) 的指数改成 $-\epsilon^2 n$。在 $V=n$ 条件下用 (1) 除以 $p_\beta(n)=\phi_\beta(V=n)$。对任意 $\beta_j\to\beta_c$、$n_j\to\infty$，已有 $p_{\beta_j}(n_j)=\exp[-o(n_j)]$，故条件下相对 $3p_{\beta_j}-1$ 的固定正比例偏差有指数衰减。[精确体积概率](near-critical-volume-iic.md) 在临界点给定 $V\ge n$ 时除以 $q_{n}=\phi(V\ge n)$；其多项式下界见[单臂估计](one-arm.md)。对 $|S_C/V|^2$ 积分 $\min(1,2e^{-un/3}/q_n)$ 给上界 $3(1+\log(2/q_n))/n$，再计入 $1/V$ 即得所述均方根界。

## 同一个临界样本中的全部窗内簇

在 $R\ge2$ 取固定实光滑紧支源 $f$，$f_x=f(x/R)$，$a_{xy}=(f_x+f_y)/2$。取固定立方体 $Q$ 包住 $f$ 的支撑并留正的内边距。记 $M_C=|C\cap RQ|$ 及
\[
 U_C(f)=\sum_{x\in C}f_x\big(\deg_\omega(x)/2-3p_c\big)
        =S_C(a)+(p_c/4)\sum_{x\in C}(\Delta_{\rm lat} f)_x .
\]
则对每个 $A>0$ 有常数 $K=K(A,f,Q)$，以至少 $1-KR^{-A}$ 的概率，对全部 $M_C\ge1$ 的原簇同时有
\[
            |U_C(f)|\le K\big[\sqrt{M_C\log(2+R)}+R^{-2}M_C\big].            \tag{3}
\]
事实上 $B_C(a)\le C_f M_C$，拉普拉斯余项由 (3) 的第二项控制。在 $m\le M_C<2m$ 时，从每个可能根分别在 (2) 中取 $t$ 的两种符号并优化，便得 $\Pr(|S_C(a)|>u,\ m\le M_C<2m)\le2e^{-u^2/(C_f m)}$。候选根至多 $C_QR^3$ 个，$M_C$ 只需覆盖 $O(\log R)$ 个二进壳，即得 (3)；常数可覆盖有限初段。即使事后按几何挑选各簇，该估计仍同时成立。沿整数半径，取 $A>2$ 后 (3) 几乎必最终成立。它控制的是原簇相对于其实际局部点数的误差。

## 同一修正的两种条件白噪声

记 $b_R$ 为题面窗的方差归一化，$\varepsilon_C$ 为原簇独立颜色。对两个实紧支光滑探针 $f,g$，记
\[
 z_C=R^{-3/2}U_C(f),\qquad x_C=b_R\sum_{x\in C}g(x/R),\qquad
 Z_R(f)=\sum_C\varepsilon_C z_C,\quad X_R(g)=\sum_C\varepsilon_C x_C .
\]
已知给定全部**原自旋**，$Z_R$ 在有限组探针上趋于确定空间白噪声，方差密度
$v=3p_c(1-p_c)\Pr(\sigma_0=\sigma_{e_1})$；条件均值一致为 $O_f(R^{-1/2})$，条件方差有界且几乎必趋于 $v\int f^2$。[离散拉普拉斯和独立键计算](cluster-cycle-kernel.md) 以下得到**给定全部原键**的对应结果，且保持与原磁场的同簇着色：
\[
 \begin{split}
 &\sum_C z_C^2\longrightarrow v\int f^2\quad\text{于每个有限 }L^p,\qquad
       \mathbb E\Big|\sum_C z_C x_C\Big|^2\longrightarrow0,                     \tag{4}\\
 &\mathbb E_\varepsilon e^{iZ_R(f)+iX_R(g)}
       -e^{-v\int f^2/2}\,\mathbb E_\varepsilon e^{iX_R(g)}
                    \longrightarrow0 \quad\text{于 }L^1(\phi).                 \tag{5}
 \end{split}
\]
因此同一份修正在两种条件化下给相同强度的白噪声。在 (5) 中可联合任何有极限的无色几何资料与任意有限原磁探针。

先证 $\max_C|z_C|\to0$ 于概率。由 $\mathbb E\sum_C M_C^2\le C R^3\chi_{C_QR}\le C_QR^5$，以趋一概率 $\max_C M_C\le R^{11/4}$，代入 (3) 即得。写 $H_R=\sum_C z_C^2$、$Q_R=\sum_C x_C^2$。给定自旋的 Hoeffding 界与上述一致的小均值使 $Z_R$ 的任意固定阶矩一致有界。给定几何后对颜色用 Jensen，有 $\mathbb E H_R^k\le\mathbb E Z_R^{2k}$；$Q_R$ 同样由原磁场的 Wick 界控制。因此 $H_R$ 紧，$\prod_C\cos(tz_C)-e^{-t^2H_R/2}\to0$ 于概率及 $L^1$，用 $\max |z_C|$ 和 $\sum z_C^4\le H_R\max z_C^2$ 展开即可。退火 $Z_R$ 已知趋于方差 $v\int f^2$ 的单一高斯，故任一 $H_R$ 聚点的 Laplace 变换准确等于该常数的 Laplace 变换。所有聚点都等于它，任意有限 $L^p$ 收敛由矩界得到。

在同一颜色上精确展开有
\[
 \mathbb E_\varepsilon Z_R^2 X_R^2
     =H_RQ_R+2(\sum_C z_C x_C)^2-2\sum_C z_C^2 x_C^2 .
\]
末项绝对值至多 $2\max_C z_C^2 Q_R$，其期望趋零，由 $H_R,Q_R$ 的矩界可得一致可积性。第一项期望是 $(v\int f^2)\,\mathbb E X_R^2+o(1)$。左侧总期望也是这个量：给定原自旋时 $X_R$ 已确定，而 $\mathbb E(Z_R^2\mid\sigma)\to v\int f^2$，有统一上界。用 $X_R$ 的一致四阶矩即可。故交叉型在 $L^2$ 趋零。

最后给定键，取 $0<\delta<1/8$，对 $|x_C|>\delta$ 的至多 $Q_R/\delta^2$ 项，逐项去掉 $z_C$ 所花的乘积误差至多 $Q_R\max|z_C|/\delta^2$。这些项对 $\sum z_Cx_C$ 及 $H_R$ 的贡献对固定 $\delta$ 也依概率趋零，由 $Q_R$ 紧及 $\max|z_C|\to0$。在其它项中，$|z_C|\le\delta$ 以趋一概率同时成立。对 $\log\cos(x_C+z_C)-\log\cos x_C$ 展开至二阶，主项为 $-x_Cz_C-z_C^2/2$，总余项绝对值至多 $C\delta^2(\sqrt{Q_R H_R}+H_R)$。先用 (4) 再令 $\delta\downarrow0$，即得 (5)。有限组探针只须在同一论证中分别取实线性组合。此处确定的是给定几何的抽样误差及其与原磁场的独立性，宏观簇质量在不同实格距的联合律仍待识别。

## 与相邻簇的整行接触

上面的单簇探索还有一条保留外部颜色涨落的精确公式。写 $H_{CD}(a)=\sum_{e:C\text{ 与 }D\text{ 邻接}}a_e$，每条格边只有两个端点所在簇不同时才计入，所有这样的边必闭。取有限支撑的 $a$，在临界自由态令 $l_e=\log(1-p+p e^{t a_e})$。有
\[
 \mathbb E_\phi \left[
  \exp\left(t\sum_{e\in E(C)}a_e-\tfrac12\sum_{x\in C,e\ni x}l_e\right)
        \prod_{D\ne C}\cosh\left(\tfrac12
                     \sum_{e:C\text{ 与 }D\text{ 邻接}}l_e\right)\right]=1 .    \tag{6}
\]
只须在探索中以每条等色边精确的对数矩母函数 $l_e$ 代替二次上界，异色边的对数矩母函数为零。所取的指数是期望为一的鞅，因 $a$ 支撑有限而全程有确定上界；展开完根簇后再平均颜色。在同簇边上需扣整个 $l_e$，而邻接一枚不同簇 $D$ 的所有边同时等色或同时异色，给出相应的双曲余弦。于 $t=0$ 两次求导得
\[
 \mathbb E S_C(a)^2+\frac{p^2}{4}\mathbb E\sum_{D\ne C}H_{CD}(a)^2
   =\frac{p(1-p)}2\mathbb E\sum_{x\in C,e\ni x} a_e^2 .                       \tag{7}
\]
特别地，这是对任意实际根 $o$、任意位置与正负号的边探针成立的二点恒等式。

对不限支撑的常权 $a_e=1$ 写 $h_D=H_{CD}(1)$。在 $V<\infty$ 时，给定原键及根颜色，完整探索鞅和 $M$ 的条件分布为 $S_C(1)-(p/2)\sum_{D\ne C}\epsilon_D h_D$，其中 $\epsilon_D$ 是独立公平符号。其条件二阶矩 $U=S_C(1)^2+(p^2/4)\sum h_D^2$，条件四阶矩至多 $3U^2$。Paley–Zygmund 给 $U>0$ 时 $|M|\ge\sqrt{U/2}$ 的条件概率至少 $1/12$。原探索中 $B_C(1)\le6V$，与 (1) 相同的停止鞅界由此给出
\[
 \phi_\beta\left(n\le V<\infty,\ 
    S_C(1)^2+\frac{p^2}{4}\sum_{D\ne C} h_D^2\ge\epsilon^2 V^2\right)
                    \le24\exp(-\epsilon^2 n/6).                              \tag{8}
\]
此处的增长代价按同一邻簇的所有触边合并后才平方，允许外部几何形成任意多次重接。临界硬门槛下，$\mathbb E[\sum h_D^2/V^2\mid V\ge n]=O(\log n/n)$；精确体积或变温的精确体积条件下同一量为 $o(1)$，由 (8) 积分及 $p_{\beta_j}(n_j)=e^{-o(n_j)}$。例如即便看完所有原键再选至多 $k$ 枚不同的邻簇，这些邻簇的总接触边数除以 $V$ 在临界硬门槛下也有均方根上界 $C\sqrt{k\log n/n}$。以 $H_{CD}(a)$ 替换常权行，同一条件四阶论证也将 (3) 中的 $\sqrt{M_C\log R}$ 上界同时给到 $\big(\sum_D H_{CD}(a)^2\big)^{1/2}$。
