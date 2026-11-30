# 原副本的局部更新与双真空电流上的条件四阶缺口

在原三维最近邻临界自由态上取两个独立副本，令 $Y_j=a\cdot\sigma^j$ 为同一固定非负光滑探针的归一化磁化，$U=(Y_1+Y_2)/\sqrt2$，$V=(Y_1-Y_2)/\sqrt2$，$q_i=\sigma_i^1\sigma_i^2$。令 $A(q)=E(U^2\mid q)$，$A^-(q)=A(-q)=E(V^2\mid q)$，$D=3(EY_1^2)^2-EY_1^4$。给定 $q$，两互补重叠域的符号独立，分别服从 $2\beta_c$ 的自由 Ising 律。$A$ 递增，$A^-$ 递减，$-\operatorname{Cov}(A,A^-)=D/2$；展开两个独立副本还给出 $\operatorname{Cov}(A,q_i)=F_i^2$，其中 $F_i=(Ga)_i$。这些式子也成立于有限自由图。下文凡取尺度极限，每个 $R$ 先耗尽外盒。[重叠律与条件方差](../../critical-3d-ising-lorentzian/work/disagreement-slice-deficit.md) · [无限条件核与边界误差](../../critical-3d-ising-lorentzian/work/infinite-overlap-domain.md) · [逐点揭示的两个响应](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-balance-19.md) · [揭示顺序与同点乘积](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-balance-20.md)

## 用两份原自旋的局部更新实现重叠的单点松弛

先固定有限自由图 $\Lambda$，写 $\beta=\beta_c$，$s_i=\sigma_i^1$，$\sigma_i^2=q_i s_i$。用均匀自旋先验定义归一化配分函数 $Z_{G,J}$。固定外部 $\eta=q_{-i}$ 时令 $D_d=\{j\ne i:q_j=d\}$，$L_d=2\beta\sum_{j\sim i,\,q_j=d}s_j$，以及

$$
 b_d(\eta)=\frac{Z_{D_d\cup\{i\},2\beta}}{Z_{D_d,2\beta}}=E_{D_d,2\beta}\cosh L_d,\qquad d=\pm.
$$

$1\le b_d\le\cosh(12\beta)$。将 $\cosh L_d$ 展开为具有非负系数的偶自旋乘积，再用 GKS，得 $b_d$ 随 $D_d$ 扩大而增大。令 $q_i=d$ 以速率 $1/b_d$ 变号，所得马氏链单调，且在真实重叠律 $\nu$ 下可逆。单边导通量有原格点上的采样公式

$$
 e_i(\eta)=\frac{\nu(\eta,+)}{b_+}=\frac{\nu(\eta,-)}{b_-}
 =\frac12\left(\frac{Z_{\Lambda\setminus i,\beta}}{Z_{\Lambda,\beta}}\right)^2\nu_{\Lambda\setminus i,\beta}(\eta). \tag{1}
$$

这是因为 $\nu(q)=2^{-|\Lambda|}Z_{\{q=+\},2\beta}Z_{\{q=-\},2\beta}/Z_{\Lambda,\beta}^2$。普通重叠热浴在同一边上的导通量为 $e_i b_+b_-/(b_++b_-)$，也在固定常数以内。两种链各自满足下节的正梯度恒等式。

式 (1) 还可由原副本上的有界局部更新得到。以速率 $\kappa$ 固定 $q$，在 $i$ 热浴重抽 $s_i$，其权重为 $e^{s_iL_{q_i}}$。另设一个慢更新，$q_i=d$ 以速率 $1/\cosh L_d$ 变成 $-d$，同时以 $e^{s_i'L_{-d}}/(2\cosh L_{-d})$ 抽取新 $s_i'$。这两步都只读 $i$ 及其近邻。慢更新的平稳边权正比于 $e^{s_iL_d+s_i'L_{-d}}/(\cosh L_d\cosh L_{-d})$，正反相同。给定 $q$，删去 $i$ 后的外部符号相对两个删点自由域的乘积律，以 $\cosh L_d/b_d$ 加权；平均慢速率恰为 $1/b_d$。等价地，慢边的端点对可通过两份原模型在 $\Lambda\setminus i$ 的独立样本生成，再分别按相应 $L_d,L_{-d}$ 热浴填入端点符号。

写 $C,S$ 为快慢部分的非负生成元，$\Pi F=E(F\mid q)$。记 $n=|\Lambda|$，$g_C$ 为所有固定 $q$ 纤维上快热浴的最小谱隙。$\ker C=\mathrm{ran}\,\Pi$，压缩 $\bar H=\Pi S\Pi$ 正是 (1) 的生成元。以完整慢跃迁边的平稳通量定义梯度范数 $\|\nabla_S f\|^2=\mathcal E_S(f)$，每对有向边带 $1/2$。对任何原物理读数 $F$，有全时段的误差界

$$
 \int_0^\infty\!\left\|\nabla_S\left(e^{-t(\kappa C+S)}F-e^{-t\bar H}\Pi F\right)\right\|^2dt
 \le \frac{4n}{\kappa g_C}\|F-EF\|_2^2 . \tag{1a}
$$

确实，令 $v_t=e^{-t(\kappa C+S)}(F-EF)$、$w_t=(I-\Pi)v_t$、$z_t=\Pi v_t-e^{-t\bar H}\Pi(F-EF)$。快谱隙与总能量耗散给 $\int_0^\infty\|w_t\|_2^2dt\le\|F-EF\|_2^2/(2\kappa g_C)$。另有 $z_0=0$、$z'_t=-\bar H z_t-\Pi S w_t$。与 $z_t$ 内积，用 $2|\mathcal E_S(z,w)|\le\mathcal E_S(z)+\mathcal E_S(w)$ 并积分，得 $\int\mathcal E_S(z_t)dt\le\int\mathcal E_S(w_t)dt$。每个状态的总慢速率至多 $n$，故 $\|S\|\le2n$，两式相加得到 (1a)。这个估计无需慢链的谱隙。

固定 $q$ 的条件符号律相对公平超立方的密度介于 $e^{-12\beta n}$ 与 $e^{12\beta n}$，每次热浴变号概率至少 $p_0=(1+e^{24\beta})^{-1}$。比较独立公平坐标翻转的方差和能量，$g_C\ge 2p_0 e^{-24\beta n}$。因此即使外盒与 $R$ 同时增大，选有限 $\kappa\ge n e^{24\beta n}R^2/(2p_0)$ 即可使慢边梯度的全时 $L^2$ 误差为 $O(R^{-1})$。这给出了显式但很大的充分速率。

在慢边两端分别运行真实局部链，以 $F=U^2,V^2$ 的未来条件均值之差加权该边。真实端点记录的梯度平方非负。压缩极限的边权只依赖 $i,\eta,t$；给定此三项，两通道的隐藏端点均按 (1) 后的同一慢边律分布。以 $|x^2-y^2|\le |x-y|(|x|+|y|)$ 处理归一化能量密度，以 $\big||x|-|y|\big|\le|x-y|$ 处理平方根。只要 $\operatorname{Var}A\ge c$，这两份**有限速率原双自旋**记录与相应压缩记录的总变差、Hellinger 距离分别为 $O(R^{-1})$，两个通道相互的亲和度误差也是 $O(R^{-1})$。该误差同时覆盖任意年龄和任意完整慢边端点事件。有限速率 $q$ 轨迹一般仍有隐藏记忆，证明只使用平稳边通量及以上全时能量。

## 临界重叠链的晚时能量与空间分散

以下用任一上述单调链，边权仍记为 $e_i$，$\Delta_i f=f(\eta,+)-f(\eta,-)$。对 $A_+=A,A_-=-A^-$，有

$$
 2\int_0^\infty\sum_{i,\eta}e_i\,\Delta_iP_t A_+\,\Delta_iP_t A_-\,dt=D/2,\qquad
 2\int_0^\infty\sum_{i,\eta}e_i(\Delta_iP_t A_\pm)^2dt=\operatorname{Var}A . \tag{2}
$$

单调性使两梯度非负，所以归一化平方梯度记录的 Hellinger 亲和度为 $D/(2\operatorname{Var}A)$。对称 $q\mapsto-q$ 甚至给出两记录相同的 $(i,t)$ 联合边际。

在严格记录 $p_*<3/2$ 上，取 $p_*<p<3/2$ 且 $p>1$，$u^2=\chi_R/R^3$，$J_R=\chi_R^2/R^3\to\infty$。取最近邻两点记录给出的固定宏观外部方窗 $Q$，其体积 $\asymp R^3$，$F_i\asymp u$ 于 $Q$，所有点 $F_i\le Cu$，$Q$ 内位移满足 $G(z)\le Cu^2[R/(1+|z|_\infty)]^p$。有限自由盒先取充分大使外窗的下界成立，上界由自由单调性保留。对 $B=\chi_R^{-1}\sum_{i\in Q}q_i$，

$$
 \operatorname{Cov}(A,B)=\chi_R^{-1}\sum_{i\in Q}F_i^2\ge c,\qquad
 \operatorname{Var}B=\chi_R^{-2}\sum_{i,j\in Q}G(i,j)^2\le C,\qquad
 \mathcal E(B)\le C/J_R . \tag{3}
$$

$\|(I-P_T)B\|_2^2\le T\mathcal E(B)$，$\|A\|_2\le C$，故在 $T=c_0J_R$ 仍有 $\operatorname{Cov}(P_T A,B)\ge c/2$。于是 $\operatorname{Var}P_T A\ge c'$，两类能量各有固定质量留在 $t\ge c_0J_R$。若 $D\to0$，由 (2) 的正性，限制到这些晚时后重新归一化，两记录的亲和度仍趋零。[严格记录与外窗的两点估计](response-intersection.md)

任意固定更新点集 $H$ 还满足

$$
 \sum_{i\in H}\int_0^\infty\sum_{\eta}e_i(\Delta_iP_t A)^2dt
 \le C\left[M\sum_{i\in H}F_i^2+e^{-cM}\right],\qquad M\ge1 . \tag{4}
$$

确实，$A_M=A\wedge M$ 与 $A-A_M$ 均递增，FKG 给出 $\operatorname{Cov}(A_M,q_i)\le F_i^2$。把 $0\le\Delta_iP_t A_M\le M$ 的一次梯度在边上积分，得 $\operatorname{Cov}(A_M,q_i)/2$，这是 $\int_0^\infty\mathcal E(P_t A_M,q_i)dt$ 的单边表达。余项的全部平方梯度质量由 $\operatorname{Var}(A-A_M)/2\le C e^{-cM}$ 控制，因为原磁化次高斯且 $A=E(U^2\mid q)$。从而任意预设的 $o(u^{-2})$ 个格点在两记录中的概率均趋零。式 (2) 的晚时区分若出现，必须使用空间上随尺度增加的候选边，并读取更新位置、年龄以外的记录。

## 两个确定分离外窗中的晚时分量着色

另取两份原耦合 $\beta$ 的独立无源电流，只保留总和 $N$。给定 $N$，对其每个连通分量 $K$（包括孤点）独立赋公平符号 $\xi_K$，令 $q_i=\xi_{K(i)}$。所得恰为真实重叠律，$\mathbb P_N(i\leftrightarrow j)=G(i,j)^2$。再给定 $q$ 按前述两个域抽取独立符号，即得两个原副本的正确联合律。下文是在这个明确指定的耦合下对 $N$ 条件化。[Hansen–Jiang–Klausen 的双电流与 XOR 耦合](https://doi.org/10.1214/26-EJP1573) · [原格点的公平分量着色](../../critical-3d-ising-lorentzian/work/overlap-vacuum-color.md)

给定 $N$，写 $A_N(\xi)=A(q)$，$\widehat A_N(S)=E_\xi[A_N\prod_{K\in S}\xi_K]$，$z_K=\widehat A_N(\{K\})\ge0$。令 $n_K=|K\cap Q|$，$b_K=n_K/\chi_R$。$B=\sum_K b_K\xi_K$ 恰在线性 Fourier 子空间。由 (3)，

$$
 E_N\sum_K b_Kz_K\ge c,\qquad E_N\sum_K b_K^2\le C,\qquad E_N\sum_K z_K^2\le E A^2\le C. \tag{5}
$$

线性质量可定位在一对分离窗之间。$\sum_{n_K\le\epsilon J_R}b_K^2\le\epsilon J_R |Q|/\chi_R^2\le C\epsilon$。设 $l_K$ 为 $K\cap Q$ 中距离至多 $\delta R$ 的有序点对比例，空集取零。由精确接通概率及严格记录两点上界，

$$
 E_N\sum_K b_K^2 l_K=\chi_R^{-2}\sum_{x,y\in Q:\ |x-y|_\infty\le\delta R}G(x,y)^2\le C(\delta+R^{-1})^{3-2p} .
$$

取小的固定 $\epsilon,\delta$，用 (5) 的 Cauchy 不等式扣去 $n_K\le\epsilon J_R$ 或 $l_K\ge1/2$ 的分量后，$E_N\sum b_Kz_K$ 仍有正下界。将 $Q$ 固定划分为 $M=O_\delta(1)$ 个直径小于 $\delta R/10$ 的子窗。剩余分量中至少一对子窗相距 $\ge\delta R/2$，且每窗含其 $\ge n_K/(2M^2)$ 个点。再次用 Cauchy 及有限抽屉原理，沿子列可固定同一对缩放子窗 $Q_1,Q_2$，使

$$
 \mathcal C(N)=\{K:\ |K\cap Q_1|,\ |K\cap Q_2|\ge c_1 J_R\},\qquad
 E_N\sum_{K\in\mathcal C(N)} z_K^2\ge c_2>0 . \tag{6}
$$

在固定 $N$ 上让各分量以单位速率重抽公平符号，半群 $P_t^N$ 在阶数 $k$ 的 Fourier 子空间上乘 $e^{-kt}$。对 $A_{N,+}=A_N(\xi), A_{N,-}=-A_N(-\xi)$，考虑记录 $(N,K,t,\xi_{-K})$，以 $(\Delta_KP_t^NA_{N,\pm})^2/4$ 对无偏的外部颜色、$N$、计数 $K$ 及 $dt$ 加权。限制 $K\in\mathcal C(N),\ t\ge T$。两个能量的质量相等，其两倍为

$$
 M(T)=E_N\sum_{S\ne\varnothing}\frac{|S\cap\mathcal C(N)|}{|S|}\,e^{-2|S|T}\widehat A_N(S)^2\ \ge c_2 e^{-2T}. \tag{7}
$$

正梯度乘积的两倍具有同一展开，在每项再乘 $(-1)^{|S|+1}$。偶阶的总质量至多 $C e^{-4T}$，故归一化的两分量记录有 $1-\operatorname{Aff}\le C e^{-2T}$，总变差 $\le C e^{-T}$。任取足够大的固定 $T$，两个通道在该类真实电流分量及晚时各有尺度一致的正能量。即使读取整个 $N$、更新分量、精确时刻及其余全部颜色，最优区分成功率也至多 $1/2+C e^{-T}$。固定盒上是普通独立符号 Fourier 展开；固定无限 $N$ 上由可数独立符号的 $L^2$ 逼近给出同式。

## 只观察无色电流后的一份原磁化

令 $\bar A(N)=E_\xi A_N=E_\xi A_N(-\xi)$。所有时刻及分量的交叉能量均非负，(7) 在固定大 $T$ 的部分已给出

$$
 \mathfrak C=E_N[-\operatorname{Cov}_\xi(A_N,A_N(-\xi))]\ge c_*>0,\qquad
 D/2=\mathfrak C-\operatorname{Var}_N\bar A . \tag{8}
$$

给定 $q$，$E(Y_1^2\mid q)=(A+A^-)/2$，因为 $U,V$ 在两个域上独立且中心化。于是 $E(Y_1\mid N)=0$、$E(Y_1^2\mid N)=\bar A(N)$。单个原副本的条件四阶累积量满足

$$
 E_N[-\kappa_4(Y_1\mid N)]=D+3\operatorname{Var}_N\bar A\ \ge 2c_* . \tag{9}
$$

最后一步直接由 (8) 得 $D+3\operatorname{Var}\bar A=2\mathfrak C+\operatorname{Var}\bar A$。条件缺口的二阶矩由 $E Y_1^8\le C$ 控制，故 $\mathbb P_N(-\kappa_4(Y_1\mid N)>c_*)\ge c'>0$。这里始终观察原 $\beta_c$ 的一份物理磁化。若同一尺度上 $D\to0$，只保留无色 $N$ 就能解释原 $Y_1^2$ 至少 $c_*-o(1)$ 的方差。固定同一 $N$，独立着色两次，并分别独立重抽两个域的自旋符号。在两次实验之间任意一对线性 $q$ 读数、任意一对线性单副本磁化均无相关，而两个单副本 $Y_1^2$ 的协方差恰为 $\operatorname{Var}_N\bar A$。

这些结论也可仅读取有限多原电流边。对固定 $R$，用含探针支撑及宽 $\ell$ 边缘的有限立方 $H$，在 $D_+\cap H$ 取自由域核 $A_H(q)$。有 $0\le A_H\le A$。在每个给定 $q$ 的域把正、负边界条件单调耦合，二点乘积的截断误差由两端各自接到边界的概率控制。取 $q$ 平均并用重叠域边界估计，得到 $E(A-A_H)\le C\|a\|_1^2 m_+(\ell)$，其中 $m_+(\ell)$ 是原临界立方的正边界中心磁化。$E A^4\le C$，故 $\|A-A_H\|_2\le C[\|a\|_1^2m_+(\ell)]^{1/3}$。取 $\ell=\ell_R$ 使该误差趋零。$E_\xi A_H$ 只依赖 $N$ 在 $H$ 上诱导的有限等价划分。读取一个更大立方 $B_L$ 内的原电流边，由仅用 $B_L$ 中的路径连通所得划分可逐个有限点对逼近真实划分。每对只要连通必有有限路径，所以在固定无限电流律下，划分误判概率随 $L\to\infty$ 趋零。由 $A_H\le2\|a\|_1^2$ 可为每个 $R$ 确定性选择 $L_R$，使按此划分计算的颜色平均在 $L^2$ 内逼近 $\bar A$ 到 $o(1)$。这一读数只需保留边上有无电流。

记 $\mathcal N_{L_R}$ 为这些有限边布尔读数。在该层级 $E(Y_1\mid\mathcal N_{L_R})=0$，且 $E(Y_1^2\mid\mathcal N_{L_R})=E(\bar A\mid\mathcal N_{L_R})$。正交投影的方差损失为 $o(1)$，所以 (9) 及其正概率结论保留，均值下界误差为 $o(1)$。固定 $R$ 的无限耦合也可从自由盒得到。若需控制先截边再耗尽原盒的误判，任意 $x\in H$ 的电流路径走出 $B_L$ 必接通其中某个距离 $\asymp L$ 的边界点。联合界、$\mathbb P_N(x\leftrightarrow y)=G_\Lambda(x,y)^2$ 和轴向记录的改进红外上界，使总误判概率至多 $C|H| L^2 q_{\rm ax}(\lfloor L/2\rfloor)^2=o_L(1)$，对足够大的自由盒一致。只用于给窗长一个一致的选择时，才需要此附加两点上界。[原临界正边界磁化与域核截断](../../critical-3d-ising-lorentzian/work/infinite-overlap-domain.md) · [对数改进的两点上界](coulomb-rate.md)

## 把无色几何压缩为一个严格公平的比特

用上述有限原电流布尔边和局部自由域配分函数，计算 $X_0(N)=E_\xi A_H(\Pi_{B_{L_R}})$，其中颜色赋给截断连通划分，满足 $\|X_0-\bar A\|_2=o(1)$。独立抽取同律的参考电流 $N'$，以两份 $X_0$ 的大小给比特 $I=\operatorname{sgn}(X_0(N)-X_0(N'))$，平局独立取公平符号。由交换对称 $\mathbb P(I=+)=\mathbb P(I=-)=1/2$。记 $m=EY_1^2$、$s=E[(Y_1^2-m)I]$，有

$$
 s=E[(\bar A-m)I]=\tfrac12 E|X_0(N)-X_0(N')|+o(1),\qquad
 E(Y_1^2\mid I)=m+sI . \tag{9a}
$$

若 $D\le c_*$，(8) 给 $\operatorname{Var}\bar A\ge c_*/2$。两份独立 $\bar A$ 之差的 $L^4$ 范数有一致上界，而 $L^2$ 范数有正下界；在二者之间插值得其 $L^1$ 范数也有正下界。故此时两种读数的条件磁化方差相差 $2s\ge c$。对任意严格记录，无论 $D$ 的大小，$E(Y_1\mid I)=0$ 及四阶展开给出

$$
 E[-\kappa_4(Y_1\mid I)]=D+3s^2\ge c>0 . \tag{9b}
$$

决定比特只需两份有限无色边记录、两次有限自由域计算及平局随机性。所读的一份单副本物理自旋来自第一个电流记录；参考电流独立于这份磁化。式 (9b) 的两种条件律各有精确一半的权重。

## 四个彼此分离的物理磁化读数

取上一节的公平比特 $\mathcal H_R=\sigma(I)$。给定记录后，单个原副本仍中心化，任意二点与四点矩非负，因为给定 $q$ 的两个 $2\beta_c$ 铁磁域各自具有非负偶矩且奇矩为零。因此对非负磁化探针，条件混合四阶累积量的绝对值由条件四次矩与三种条件二点矩乘积的和控制。

取非负光滑单位分割，把 $Y$ 按缩放直径 $O(\delta)$ 的探针写成 $\sum_jY_j$，共有 $O(\delta^{-3})$ 窗，每窗只有 $O(1)$ 个距离 $\le\delta$ 的邻窗。严格记录的上包络给 $v_j=EY_j^2\le C\delta^{6-p}$（先固定 $\delta$ 再取 $R\to\infty$），因为归一化格点系数为 $O((R^3\sqrt{\chi_R/R^3})^{-1})$。若一个四元组含有相邻的两窗 $j,k$，将其余两腿的所有非负权求和，以前述四个正统计量作上界。四次矩项 $E[Y_jY_kY^2]$ 至多 $C\sqrt{v_jv_k}$。对每一种二点乘积，先在给定 $\mathcal H_R$ 的条件律内使用 Cauchy，再取环境平均用 Hölder 与 $E Y_j^4\le C v_j^2$，亦至多 $C\sqrt{v_jv_k}$。例如 $E[E(Y_jY\mid\mathcal H_R)^2]\le (EY_j^4\,EY^4)^{1/2}\le C v_j$。所以所有含任一对邻窗的四元组对平均绝对缺口的贡献总和 $\le C\delta^{3-p}$。

取固定小 $\delta$，由 (9b) 扣去此误差，剩余的四元组中沿进一步子列可固定四个**支撑彼此宏观分离**的光滑探针 $Y_{j_1},\ldots,Y_{j_4}$ 及常数 $c,c'>0$，使

$$
 \mathbb P\!\left[-\kappa(Y_{j_1},Y_{j_2},Y_{j_3},Y_{j_4}\mid\mathcal H_R)>c\right]\ge c'. \tag{10}
$$

这里用固定有限个四元组抽屉。条件读数实际只有两个值，因此还可沿子列固定一个比特符号，其条件混合缺口至少为 $c$，并取 $c'=1/2$。这四个端点都读一份原物理自旋，条件信息只有一个公平比特。四个探针与 (6) 的两外窗各自在原坐标中固定；(10) 与 (7) 分别为其对应实验的概率、能量结论。

## 只用两个分离窗口生成物理标签

公平比特也有直接的原自旋实验，无需数值计算域配分函数。给定同一完整 $N$，独立重着色并重抽域内符号两次，分别保留一份原临界自旋 $\sigma^\alpha,\sigma^\gamma$。两份磁化的任意跨样本线性相关为零，然而 $\operatorname{Cov}((Y^\alpha)^2,(Y^\gamma)^2)=\operatorname{Var}\bar A$。当 $D\le c_*$，这个量有固定正下界。它还可由两份样本中四个互相远离的窗口读出。

对上节的同一光滑分割，记 $T_{lm}=\operatorname{Cov}((Y^\alpha)^2,Y_l^\gamma Y_m^\gamma)$，$G_{lm}$ 为其展开中仅保留 $j,k,l,m$ 两两分离的 $\operatorname{Cov}(Y_j^\alpha Y_k^\alpha,Y_l^\gamma Y_m^\gamma)$ 之和，若 $l,m$ 为邻窗即置零。由两样本给定 $N$ 后独立，四腿读数的混合矩是两个非负条件二点矩乘积的平均。将协方差绝对值用这个正矩与无条件二点乘积之和控制，照上一节合并两条自由腿并用 Hölder，得 $\sum_{l,m}|T_{lm}-G_{lm}|\le C\delta^{3-p}$。因此 $\sum_{l,m}\min(T_{lm},G_{lm})\ge\operatorname{Var}\bar A-C\delta^{3-p}$。沿进一步子列可固定分离的 $l,m$，使 $T_{lm},G_{lm}$ 均有正下界；再固定与二者均分离且彼此分离的一对 $j,k$，使对应的单项混合协方差亦 $\ge c>0$。

仅读辅助样本中的 $W=Y_l^\gamma Y_m^\gamma$，另取一份完全独立同律的 $W'$。令 $W_M=\max(-M,\min(W,M))$ 并同样规定 $W'_M$。独立报出一个正负比特 $I$，给定这些读数时报正的概率取 $1/2+(W_M-W'_M)/(4M)$。它严格公平。由固定阶原磁化矩界，可选一个足够大的、与尺度无关的 $M$，使

$$
 E[(Y^\alpha)^2 I]=\frac{\operatorname{Cov}((Y^\alpha)^2,W_M)}{2M}\ge c,
 \qquad E[Y_j^\alpha Y_k^\alpha I]=\frac{\operatorname{Cov}(Y_j^\alpha Y_k^\alpha,W_M)}{2M}\ge c . \tag{11}
$$

别的两窗 $j,k$ 上，单副本二点读数在两个标签间因此相差固定正量。第一式给 (9b) 的正下界，条件于同一个比特，正偶矩与删近对角仍有效，故四个彼此分离的物理探针也满足 (10)。若 $D$ 本身已有正下界，取独立公平比特即足以保留 (9b) 及 (10)。在该局域实验里，生成同耦合样本所需的无色图可以很大，被读取的辅助自旋只位于两个固定宏观子窗。每个 $R$ 也可先在足够大的有限自由盒直接抽取完整的有限无色图、重新着色和域自旋，再依前述顺序耗尽外盒。

同一实验可连续迭代成平稳原自旋轨迹。给定当前原副本对，只用其 $q$ 在同号边上以 $2\beta_c$ 抽一份无源电流，所得正是 $N\mid q$；随后对其分量独立着色并按两个新域重抽原双自旋。若 $T f=E(f(\sigma^1,\sigma^2)\mid N)$，一步的原双自旋转移算子即 $K=T^*T$，是自伴的正半定 Markov 算子。对任意单份原磁化及任意线性重叠都有 $T f=0$，故跨任意正整数步的线性相关精确为零。由 (11) 中的下界和条件 Cauchy，对只用两个分离窗口的有界中心化读数 $f=W_M-EW_M$，有 $\langle f,Kf\rangle=\operatorname{Var}E(f\mid N)\ge c$。因为 $K$ 的谱落在 $[0,1]$，在 $f$ 的归一化谱测度上使用 Jensen，任意 $r\ge1$ 有

$$
 \operatorname{Cov}(f_0,f_r)\ge \operatorname{Var}(f)\left[\frac{\langle f,Kf\rangle}{\operatorname{Var}(f)}\right]^r\ge c_0 c_1^r . \tag{12}
$$

每个时刻可从该读数及独立参考样本生成上面的公平比特，另用独立均匀随机数，其跨 $r$ 步的相关是 (12) 左边除以 $4M^2$。因此若原 Binder 很小，实际迭代轨迹必须保留这种两窗偶读数的记忆，一步已完全重置所有线性读数。这里每个转移包含一次条件电流与整分量的抽样，与 (1a) 中只改一个格点的动力学分别给出原态上的两项实验。

式 (8) 保留了区分两种动态所需的量。双电流几何固定后，宏观分量着色给出正的交叉能量；放开几何后减去 $\operatorname{Var}\bar A$。式 (9b)–(10) 因此给出由有限无色边生成的一个公平比特即可检测的条件非高斯。无条件的原磁化缺口要求控制式 (8) 中两项的差。
