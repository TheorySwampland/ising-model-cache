# 给定原 FK 几何的磁化大偏差下界

取方差一的正窗磁化 $X=X_{1/R}(\psi)=\sum_i\varepsilon_i u_i$，符号为给定 FK 后的独立公平颜色。对 $2\le r\le cR$ 的整数令
\[
 N=(R/r)^3,\qquad v=\chi_r/\chi_R .
\]
存在只依赖原窗的正常数，使下式在概率至少 $1-C\sqrt{r/R}$ 的原 FK 键配置上成立：
\[
        \mathbb P_\varepsilon\{X\ge c\sqrt{Nv}\mid\omega\}\ge e^{-CN}.
                                                                            \tag{1}
\]
这是一个格距一致的尾概率，保持给定几何后的原颜色权重。特别地，存在 $x_0,c_0,C>0$，当 $x_0\le x\le c_0\sqrt R$ 时，
\[
 \mathbb P_{\rm FK}\!\left\{
   \mathbb P_\varepsilon(X>x\mid\omega)\ge e^{-Cx^6}\right\}\ge 1-C/x.
                                                                            \tag{2}
\]
对任一联合记录切线，几乎每个几何样本在所有充分大的 $x$ 都满足相同阶的下界，且每条退火场切线满足 $\mathbb P(X(\psi)>x)\ge \tfrac12 e^{-Cx^6}$（统一充分大的 $x$）。对称性给负尾。

## 固定簇质量下的颜色概率

对递减系数 $u_i\ge0$ 的平方可和符号级数，允许另加方差 $D\ge0$ 的独立中心高斯。写 $A_j=\sum_{i\le j}u_i$、$Z_j=D+\sum_{i>j}u_i^2$，缺项补零。对每个正整数 $j$，
\[
 \mathbb P\{X\ge c(A_j+\sqrt{j Z_j})\}\ge e^{-Cj}.                       \tag{3}
\]
以概率至少 $2^{-j}$ 固定头部颜色全正，尾部 $Y$ 仍独立对称。若 $A_j\ge\sqrt{j Z_j}$，只需 $Y\ge0$。余下情形中 $u_{j+1}\le A_j/j<\sqrt{Z_j/j}$，$Z_j>0$。取 $s=\sqrt{j/Z_j}$，由 $\log\cosh z\asymp z^2$ 于 $|z|\le1$ 得 $\log\mathbb E e^{sY}\ge c_1j$；$\mathbb Ee^{2sY}\le e^{2j}$。对 $e^{sY}$ 使用 Paley–Zygmund，以 $e^{-c_1j/2}$ 作阈值比例，得 $Y\ge c_1\sqrt{jZ_j}/2$ 的概率至少 $c_2e^{-2j}$，从而得 (3)。原尺度没有附加高斯；切线上的 $D$ 由[独立簇尘分解](deterministic-fk-dust.md)给出。

## 在原立方块支付符号费用

将窗的正内部划出 $\asymp N$ 个不交的边长 $r$ 格块。[真实格块二阶与四阶的同时估计 (2)–(3)](cluster-mass-tail.md)在同一个好事件上对**所有** $j$ 给出
\[
             A_j^2<c_3Nv\ \Longrightarrow\ Z_j\ge c_4 v .
\]
这里保留原稿中的 $N^2b(1/R)^2 r^3\chi_r\asymp Nv$，好事件概率至少 $1-C\sqrt{r/R}$。取 $j=\lceil N\rceil$，则 $A_j+\sqrt{jZ_j}\ge c\sqrt{Nv}$，(3) 即证 (1)。

滑动红外比较 $v\ge c(r/R)^2$ 给 $\sqrt{Nv}\ge c(R/r)^{1/2}$。对大 $x$，取 $r$ 为接近 $\gamma R/x^2$ 的整数，$\gamma>0$ 固定足够小；$x\le c_0\sqrt R$ 保证 $r\ge2$，并可使 (1) 的磁化阈值至少为 $2x$。此时 $N\asymp x^6$，得到 (2)。对切线取二进 $s=r/R$。格块估计传递后，不等式对 $A_j,Z_j$ 的坏事件为严格开条件，且概率至多 $C\sqrt s$（必要时缩小常数）。Borel–Cantelli 使几乎处处全部充分细的二进 $s$ 同时是好尺度。(3) 证得对所有充分大 $x$ 的条件下界。退火估计直接从 (2) 先对 $2x$ 应用、再用闭集上界传到极限。特别地每条切线在正实强源上满足 $\log\mathbb E e^{tX(\psi)}\ge c t^{6/5}$，由 $tx-Cx^6$ 的优化得到。

若某条子列在固定二进 $s$ 上有 $\liminf_R\chi_{\lfloor sR\rfloor}/\chi_R\ge c s^d$，其中 $0<d\le2$、常数对小 $s$ 一致，则在这条切线上可在上面保留 $v\ge c s^d$，得到几乎处处最终
\[
 \mathbb P_\varepsilon\{X>x\mid\omega\}\ge
            \exp[-C x^{6/(3-d)}],\qquad
 \log\mathbb E_\varepsilon e^{tX}\ge c t^{6/(3+d)} .
                                                                            \tag{4}
\]
每个 $s$ 先取格距极限，再沿二进网格选 $s\asymp x^{-2/(3-d)}$。这两项只需单侧磁化率增长。

## 单臂上界成立时的两侧尾

在[单臂与磁化率条件 (3)](one-arm-rank.md) 下，$p=6/(3+d)$，$D=0$，几乎处处 $u_i\asymp i^{-1/p}$ 对所有充分大的秩成立。对同一几何，实正源 $t$ 充分大时
\[
 \log\mathbb E_\varepsilon e^{tX}\asymp t^p,\qquad
 -\log\mathbb P_\varepsilon(X>x)\asymp x^{p/(p-1)} .
                                                                            \tag{5}
\]
上界对 $i\le t^p$ 用 $\log\cosh(tu_i)\le t u_i$，尾部用二次上界；有限个随机的最早系数贡献 $O_\omega(t)$，被 $t^p$ 吸收。Chernoff 给尾概率上盖，另一侧见 (4)。事实上这些切线的条件密度在复平面整延拓：当 $i\ge K|t|^p$，取固定足够大的 $K$ 即有 $|tu_i|\le1$，这些因子的余弦乘积至多 $\exp[-c t^2 \sum_{i\ge K|t|^p}u_i^2]\le\exp(-c'|t|^p)$，适用于所有充分大的实 $|t|$。Fourier 反演在复平面的每个紧集绝对收敛。这里的条件上界允许开始有效的 $t,x$ 依赖几何；对几何取平均后的磁化上尾仍需控制稀有大簇。

## 原格点的条件磁压强在强场下自平均

对实的格点源 $g_x$ 和可和包络 $h_x\ge|g_x|$，记 $u_C=\sum_{x\in C}h_x$、$m_C=\sum_{x\in C}g_x$，$H=\mathbb E\sum_Cu_C^2$。给定真实 FK 键的磁压强为 $F_\omega(s;g)=\sum_C\log\cosh(sm_C)$。各个实格距、自由诱导域、源和 $s\ne0$ 上有
\[
 \mathbb P_{\rm FK}\{|F_\omega(s;g)-\mathbb E_{\rm FK}F_\omega(s;g)|>y\}
       \le C\exp[-c y/(|s|\sqrt H)] .                                         \tag{6}
\]
令 $s>0$。逐簇写成两个非负超可加权之差，
\[
 w_1=su_C+\log\cosh(sm_C)-s|m_C|,\qquad w_2=s(u_C-|m_C|).
\]
两者都不超过 $su_C$。$w_2$ 的超可加性由三角不等式给出。对 $w_1$，写 $k(z)=\log\cosh z-|z|$。两个同号数相加时 $\log\cosh$ 超可加且绝对值可加。异号数相加时 $|z+z'|\le\max(|z|,|z'|)$，而 $k$ 非正且随绝对值递减，因此 $k(z+z')\ge\min(k(z),k(z'))\ge k(z)+k(z')$。由此 $w_1$ 也超可加。分别使用[自由删簇的中心化指数矩估计](deterministic-fk-dust.md)即证 (6)。对负 $s$ 用偶性。$H=0$ 时观测恒为零。

对原正窗，置 $P_R(s)=\mathbb E_{\rm FK}F_\omega(s;\psi)$，$H=1$。由 (2)，对充分大的 $R,|s|$ 有
\[
 P_R(s)\ge c |s|\min(|s|^{1/5},\sqrt R),\qquad
 \mathbb P_{\rm FK}\{|F_\omega/P_R-1|>\epsilon\}
 \le C\exp[-c\epsilon\min(|s|^{1/5},\sqrt R)].                              \tag{7}
\]
事实上取 $x=\gamma\min(|s|^{1/5},\sqrt R)$，使 $Cx^5\le |s|/2$ 且 $x\le c_0\sqrt R$；在 (2) 的好几何上条件压强至少 $|s|x-Cx^6$，在余下几何上至少为零。平均后用 (6) 即得 (7)。因此原格距和磁源可沿任意共同发散的序列变化，条件压强除以其确定的几何均值都依概率趋一。该均值仍可随格距变化。它是先对颜色求矩母函数再取对数的 FK 均值；对几何和颜色一起求矩母函数的退火压强还计入稀有几何的指数权重。

在一条已提取的联合切线上，另有强源的直接读数。对有限组探针形成向量 $X$，令 $D$ 为[确定的尘协方差矩阵](deterministic-fk-dust.md)。给定保留几何，其确定系数向量 $v_i$ 满足 $\sum_i |v_i|^2<\infty$。对每个实向量 $z$，
\[
 t^{-2}\log\mathbb E_\varepsilon e^{t z\cdot X}
       \longrightarrow z^TDz/2\quad(t\to\infty).
\]
保留簇的每个 $t^{-2}\log\cosh(tz\cdot v_i)$ 趋零并由 $(z\cdot v_i)^2/2$ 支配。相应地，给定几何的 $X/t$ 在速度 $t^2$ 上满足大偏差原理，速率函数在 $\operatorname{Ran}D$ 上为 $x^TD^+x/2$，在其外为无穷，$D^+$ 为广义逆。直接证明是把独立高斯部分与符号和分开：符号部分的上述零极限和逐坐标 Chernoff 界使它在任意固定邻域外的概率按 $e^{-At^2}$ 衰减，对每个 $A$ 均如此。独立高斯部分的有限维密度在其值域中给出所述速率。这个结论先取场切线，再令外场增大；(6)–(7) 则在原格上允许两者同时变化。
