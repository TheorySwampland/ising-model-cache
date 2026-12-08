# 原格局部翻转响应的磁化投影与远距抵消

在题设三维最近邻临界零场自由态上，$m_x=\tanh(\beta_c\sum_{y\sim x}\sigma_y)$，取单站翻转分数（对单站自旋的有限差分作分部积分的随机变量）
$$
 S_x=\frac{\sigma_x-m_x}{1-m_x^2}.
$$
它有界，且 $E[S_x F]=E[(F(\sigma^{x,+})-F(\sigma^{x,-}))/2]$。特别地 $E[S_x\sigma_y]=\delta_{xy}$。这条恒等式对 $S_y$ 也适用，所以两个不相邻的不同站满足 $E[S_x S_y]=0$，即使二者的近邻集合有交集。

在原态的 $L^2$ 空间令 $P$ 为投到全部单自旋的闭线性张成的正交投影，置 $T_x=P S_x$，$N_x=S_x-T_x$。对实光滑紧支测试记 $S_R(f)=R^{-3/2}\sum_x f(x/R) S_x$，对 $T,N$ 同记；$X_R(f)=b_R\sum_x f(x/R)\sigma_x$ 仍用入口方差一归一。置 $A_R=(R^3 b_R^2)^{-1}\asymp\chi_R$。固定两个非零非负测试 $f,g$，支撑相距严格正。在每条原场收敛列 $X_R\Rightarrow\mu$ 上，
$$
 \begin{split}
 A_R E[N_R(f)N_R(g)]&=-A_R E[T_R(f)T_R(g)]\longrightarrow \Gamma_\mu(f,g),\\
 \Gamma_\mu(f,g)&\ge0,\qquad
 \Gamma_\mu(f,g)=0\quad\Longleftrightarrow\quad
       \mu\text{ 是入口归一的无质量高斯自由场}.                       \tag{1}
 \end{split}
$$
第一行中的等号在所有充分晚的格距上精确成立。$N_x$ 是对所有线性磁化观测都正交的原自旋函数。式 (1) 分别计算了两个分量的强度；单站响应总量的远距消失源于原格最近邻性。若题设原场沿所有尺度收敛到无质量高斯自由场，两项均趋零。反向，只须对**一对**上述窗口测出左侧全尺度趋零，即可由紧性和 (1) 得到该场律沿全尺度收敛。

## 从原格投影取标度极限

以 $g_0(k)=\widehat G(k)$ 表示原格结构因子，动量积分测度为 $dk/(2\pi)^3$。分数的谱密度 $K(k)$ 是一个常数加最近邻余弦之和。由混合谱恒为一及谱矩阵正定，有 $g_0(k)\ge1/\|K\|_\infty>0$。在单自旋闭线性张成的谱表示 $L^2(g_0(k)dk/(2\pi)^3)$ 中，$T_x$ 的乘子为 $e^{ikx}/g_0(k)$（相位随 Fourier 约定），因此 $T$ 的协方差乘子恰为 $1/g_0$，$N$ 的为 $K-1/g_0$。这一步没有假定自旋律高斯。

原格的正轴谱 $S_0(u)=\int(u+t)^{-1}\rho(dt)$ 及角向比较给 $g_0(k)=S_0(|k|^2)+O(|k|^{-1})$ 于小非零动量。这里继承仓内该角向比较及最近邻滑动增长 $\chi_R/\chi_r\gtrsim(R/r)^s$、某个 $s>1$ 的研究输入。用入口窗平方的 Fourier 权平滑时，误差为 $O(R)$。对 Stieltjes 核，
$$
 \min(1,|q|^{-2})\le S_0(|q|^2/R^2)/S_0(R^{-2})
                   \le\max(1,|q|^{-2}).
$$
由归一化的窗方差公式和 $A_R\gtrsim R^s$ 得 $S_0(R^{-2})\asymp A_R$。特别是 $g_0(k)/S_0(|k|^2)\to1$ 当 $k\to0$，对方向一致。在任一场收敛列上，$g_0(q/R)/A_R$ 在不含零的紧环上一致趋于切线的径向结构因子 $M_\mu(|q|^2)$：Stieltjes 比的导数在各紧环上一致有界，故局部紧，极限由原场的二阶矩识别。$M_\mu$ 为正的 Stieltjes 函数，可容许谱极限的常数项。固定 $0<|q|\le1$ 时滑动增长还给 $M_\mu(|q|^2)\gtrsim |q|^{-s}$。这些界同时排除仅在零动量的额外质量（近零的 $|q|^{-2}$ 上盖在三维可积）。[原轴及角向比较](pointwise-yukawa.md) · [原格滑动增长](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)

记 $F_\mu(u)=1/M_\mu(u)$，定义
$$
 Q_\mu(f,g)=\int \overline{\widehat f(q)}\,\widehat g(q) F_\mu(|q|^2)\frac{dq}{(2\pi)^3}.
$$
于是对任意两测试，$A_R E[T_R(f)T_R(g)]\to Q_\mu(f,g)$。确实，在扩大的 Brillouin 区内 $A_R/g_0(q/R)\le C(1+|q|^2)$；小格动量处用上述 Stieltjes 比，其余用 $g_0\ge c$ 和 $A_R\lesssim R^2$。平滑测试的离散 Fourier 和由 Poisson 求和有任意阶衰减上盖，小、大动量遂可一次用支配收敛处理。类似地 $E[\sqrt{A_R}T_R(f)X_R(h)]\to\int f h$，后者在取极限前就是 Riemann 和。

还可联合实现这个投影。定义 $Y_\mu(f)$ 为在极限磁化空间中、乘子为 $F_\mu(|q|^2)\widehat f(q)$ 的线性随机变量。取光滑紧支测试 $h_j$ 在 $L^2(M_\mu dq)$ 的 Fourier 表示中逼近上述乘子（光滑紧支测试在此空间稠密，由 Fourier 分布唯一性或截断平滑得到）。上述三个协方差极限给
$$
 \lim_{j\to\infty}\limsup_R E\big|\sqrt{A_R}T_R(f)-X_R(h_j)\big|^2=0 .
$$
所以投影场的任意有限组读数与原场联合依分布收敛至 $(Y_\mu,X_\mu)$。这里先在原格投影，再随原场取极限。

## 远距读数的严格符号

非零 Stieltjes 函数的倒数是完全 Bernstein 函数。因此
$$
 F_\mu(u)=b u+\int_{(0,\infty)}\frac{u}{u+t}\,\lambda(dt),
 \quad b\ge0,\quad\int(1+t)^{-1}\lambda(dt)<\infty .
$$
常数项为零，因为 $M_\mu(0+)=\infty$。对于分离的 $f,g$，恒等算子和拉普拉斯的交叉项为零，由三维 Yukawa 核直接得到
$$
 -Q_\mu(f,g)=\iint f(x)g(y)\frac{1}{4\pi|x-y|}
             \int_{(0,\infty)}t e^{-\sqrt t\,|x-y|}\lambda(dt)\,dx\,dy. \tag{2}
$$
在支撑间距下积分绝对有限；只要 $\lambda\ne0$ 就严格为正。$\lambda=0$ 恰给 $M_\mu(u)=1/(bu)$，其中 $b>0$。沿用原模型的无质量自由协方差场律识别，可知整条切线为无质量高斯自由场。结合最近邻分数的远距零协方差和正交分解得到 (1)。[Bernstein Functions，定理 6.2、7.3](https://doi.org/10.1515/9783110269338) · [无质量协方差的场律识别](axial-dilation-ratio.md)

对于二点幂核 $C_\mu(x)\propto |x|^{-p}$、$1<p<3$，$F_\mu(u)=c u^{(3-p)/2}$；(2) 的正核正比于 $|x-y|^{-(6-p)}$，常数由入口方差唯一决定。特别在齐次 $p=3/2$ 分支，正交分量与磁化投影的 $|x-y|^{-9/2}$ 尾在原分数中完全抵消。这是任意高阶场律均满足的二阶结论。作为对照，格点高斯场若以分数阶拉普拉斯作精度算子，其均值平移的分数本身就是线性场，正交分量恒零，精度算子的远距项直接留在总分数里。长程 Ising 的实际翻转公式见[单站与双站翻转分数](spin-flip-score.md)。

## 即使只留出一个远方小盒，局部线性恢复仍有损失

固定远方开盒 $B$，取上文 $g$ 紧支于 $B$，$f$ 固定在 $B$ 外且与它相距正。以任意 $B$ 外全部原自旋的线性组合及 $L^2$ 极限来预测 $Y_R=\sqrt{A_R} T_R(f)$。所有这些预测 $L$ 都与 $\sqrt{A_R}T_R(g)$ 正交，因为原分数与自旋的混合谱在空间是单位矩阵。因此
$$
 \liminf_R\inf_L E|Y_R-L|^2\ \ge\ \frac{\Gamma_\mu(f,g)^2}{Q_\mu(g,g)}. \tag{3}
$$
任何非自由切线下这是正数。反之无质量自由切线上，$Y_R$ 由局部磁化 $X_R(-b\Delta f)$ 以趋零均方误差恢复。即使切线为高斯，分数精度的这项非局域性仍可检验：在该高斯极限中场的可测预测的最优值等于线性预测的最优值，取整个 $B$ 外的连续磁场也有 (3) 的下界。非高斯原格模型的任意非线性预测不由此估计。端点能否与原模型的更高阶局域关系相容仍待判定。
