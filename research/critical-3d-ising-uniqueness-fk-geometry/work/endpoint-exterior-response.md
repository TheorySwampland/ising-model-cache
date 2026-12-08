# 轴向衰减端点迫使正比例尺度出现外部预测误差

在三维临界最近邻自由态，令 $G(x)=\langle\sigma_0\sigma_x\rangle$，$p_*=\liminf_{r\to\infty}-\log G(re_1)/\log r$，$r$ 取正整数。若 $p_*=3/2$，则存在一个由**原格两点函数**选定、具有正下密度的二进尺度集合 $\mathcal N$，使下述结论沿其中每一条体场收敛子列成立。

取两个相距固定、互为原点反射的单位球 $A,B$（可固定球心间距为四）。在其中取互为反射的固定非负、非零光滑窗 $f,g$。给定球外所有格点自旋，记录两窗磁化的条件均值 $M_{f,R},M_{g,R}$，磁化按共同体窗方差一归一。实际上 $M_{f,R}$ 只依赖紧贴 $RA$ 外侧的一层格点自旋，$M_{g,R}$ 同理。尺度 $R=2^n$、$n\in\mathcal N$ 上，取两份条件均值与体场的任一联合极限 $M_f,M_g,X$。让 $\mathcal L_E$ 是两球外所有连续磁化读数 $X(h)$ 的**闭线性张成**。存在与所选子列无关的 $c>0$，使
\[
 \inf_{Y\in\mathcal L_E}\mathbb E|M_f-Y|^2\ \ge c,\qquad
 \inf_{Y\in\mathcal L_E}\mathbb E|M_g-Y|^2\ \ge c.                        \tag{1}
\]
若 $X$ 是高斯，两个下界还适用于外部连续场的所有平方可积可测函数。仅设轴向下衰减指数；尺度上的协方差形状可以各不相同。每一球的预测器甚至可以使用它自身之外的全部连续磁化，包括另一球的内部，仍有正的统一下界。

## 由轴向两点选尺度

取 $a_n=\log_2[G(2^n e_1)/G(2^{n+1}e_1)]$，置 $\mathcal N=\{n:a_n\ge5/4\}$。由 $G(re_1)\asymp\chi_r/r^3$ 和 $\chi_{2r}\ge\chi_r$，存在有限 $B>3/2$ 使 $a_n\le B$。望远镜求和与端点假设给
\[
 \liminf_{N\to\infty}N^{-1}\sum_{n=1}^N a_n\ge3/2,\qquad
 \liminf_{N\to\infty}\frac{|\mathcal N\cap[1,N]|}{N}
             \ge\frac{1/4}{B-5/4}>0 .                                      \tag{2}
\]
因此无需事先找到有纯幂渐近的子列。按原格环带核的同列收敛，每枚被选中的协方差切线 $K$ 均有 $K(e_1)/K(2e_1)\ge 2^{5/4}$。[轴向和环带估计](plane-magnetic-trace.md)

## 单一局部传播子与所选核有一致距离

采用本单元的径向两点谱及原格界。每个实际 $K$ 有非零 Stieltjes 乘子 $C(|\xi|^2)$；这由径向 Yukawa 谱对各质量作空间 Fourier 变换得到。原两点没有额外接触项，因为尺度归一两点格胞核在单位球内有统一可积上盖 $C_s(|x|+R^{-1})^{s-3}$，可选 $1<s<p_-$。对 $r\ge1$ 有统一界
\[
                       c r^{-3}\le K(re_1)\le C r^{-1}.                    \tag{3}
\]
下界来自 $\chi_{rR}\ge\chi_R$ 及环带比较，上界来自滑动的至多二次增长。右侧也排除了零频的空间常数模。这些界与同列环带收敛给出正距局部一致及缓增分布意义下的紧性。设 $\mathcal K$ 为全部实际协方差切线中满足上述轴向比值下界者，这是紧集。[径向两点谱](fk-spectral-transition.md) · [原格滑动界](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)

用[精度的谱表示](exterior-jump-spectrum.md)，令 $\psi=1/C$，写成
\[
 \psi(s)=a+bs+\int_{(0,\infty)}\frac{s}{s+t}\nu(dt),\qquad
 j_K(r)=\frac1{4\pi r}\int_{(0,\infty)} t e^{-\sqrt t r}\nu(dt).
\]
若 $\nu=0$，则 $C(s)=1/(a+bs)$。$b=0$ 只给接触项；$a,b>0$ 给指数衰减，与 (3) 矛盾。余下的 $a=0,b>0$ 给 $K(re_1)=c'/r$，其轴向比值恰为二，也不属于 $\mathcal K$。所以每个被选核在所有正距离有 $j_K(r)>0$。

固定 $r>0$，$j_K(r)$ 对这族核连续。为详证，若 $K_i\to K$，各 Fourier 乘子在不含零的环带上分布收敛。在 $1\le|\xi|\le2$ 上，$C_i(1)/4\le C_i(|\xi|^2)\le C_i(1)$，故 $C_i(1)$ 一致有界且在此收敛列上有正下界。Stieltjes 积分中乘子及其各阶导数在正半轴的紧集上由 $C_i(1)$ 控制，结合上述分布极限便得 $C_i(s)\to C(s)$，于是 $\psi_i(s)\to\psi(s)$。在 $[0,\infty]$ 上把 $(1+t)^{-1}\nu_i$ 加上两端的原子 $a_i\delta_0+b_i\delta_\infty$，得总质量 $\psi_i(1)$ 的有限测度。以连续函数 $s(1+t)/(s+t)$ 测试即得 $\psi_i(s)$；表示唯一性使这些测度弱收敛到对应极限。计算 $j_K(r)$ 的测试函数 $t(1+t)e^{-\sqrt t r}$ 在两端连续取零，遂得所称连续性。紧性给每一固定距离 $r$ 以一致的严格下界。

## 原模型条件均值的预测误差

对任一切线 $X$，一阶线性空间的内积只由 $K$ 决定。记 $P_E$ 为到 $\mathcal L_E$ 的正交投影，所以
\[
  \mathbb E[(X(f)-P_EX(f))(X(g)-P_EX(g))]=\langle f,G_{A\cup B}g\rangle,
\]
其中 $G_U$ 是将精度能量限制到支撑于 $\overline U$ 后的逆。可在具有同一协方差的辅助高斯场中计算这个正交投影，变分证明见[双球域分解](disconnected-domain-response.md)。这个等式对原场的高阶分布没有要求。

在两球间最大距离 $r_0$ 处，$j_K(r_0)$ 有一致正下界；$j_K$ 随距离递减。单球逆保持正性，分块方程给
\[
 \langle f,G_{A\cup B}g\rangle
       \ge j_K(r_0)\langle1,G_A f\rangle\langle1,G_Bg\rangle \ge c>0 .      \tag{4}
\]
最后两个因子也有一致下界。例如取内支撑光滑 $u$ 使 $\int f u>0$，则
$\|f\|_\infty\langle1,G_A f\rangle\ge\langle f,G_A f\rangle\ge
|\langle f,u\rangle|^2/\langle u,\psi(-\Delta)u\rangle$。由表示可知 $\psi(s)\le\psi(1)\max(1,s)$，而 $\psi(1)$ 在紧族上有统一上界。

对每个原格外部配置，两球内 Gibbs 权因最近邻性分解；条件均值成为各自单球的边界响应。于是 $\mathbb E M_{f,R}M_{g,R}=\mathbb E X_R(f)X_R(g)$。对任一固定外部测试 $h$，还有 $\mathbb E M_{f,R}X_R(h)=\mathbb E X_R(f)X_R(h)$。用磁化四阶界、条件 Jensen 和投影闭包传到极限，得 $P_E M_f=P_E X(f)$，且
\[
 \mathbb E[(M_f-P_EM_f)(M_g-P_EM_g)]=\langle f,G_{A\cup B}g\rangle .
\]
两个最优线性误差由反射对称相等，故 Cauchy–Schwarz 与 (4) 证明 (1)。若 $X$ 高斯，以任意有界外部柱函数测试同一条件均值恒等式，得到 $\mathbb E[M_f\mid X|_E]=\mathbb E[X(f)\mid X|_E]=P_E X(f)$，于是允许非线性仍有 (1)。这里先固定外部宏观探针再取极限，最后才取闭包。

进一步，考虑每球**自身整个补集**的最优线性预测 $P_A$、$P_B$，分别作用于 $X(f),X(g)$，用 $e_A=X(f)-P_A X(f)$、$e_B=X(g)-P_B X(g)$ 表示残差。能量空间中它们对应单球解 $G_A f,G_Bg$ 的零延拓。两支撑分离，精度的交叉项给
\[
 \mathbb E e_A e_B=-\langle G_A f,JG_Bg\rangle=-d,\qquad d\ge c>0
\]
其中 $J(x,y)=j_K(|x-y|)$，一致下界与 (4) 相同。又因 $e_A$ 与 $X(g)$ 正交、$e_B$ 与 $X(f)$ 正交，有
$\mathbb E M_fM_g-\mathbb E[(P_A X(f))(P_B X(g))]=d$。原格 $M_{f,R}$ 就是给定自己所在球全部外部时的条件均值，所以 $P_A M_f=P_A X(f)$，另一球同理。对称性使两球相应的最优误差有相同的方差 $V$。在上述交叉差中展开两个条件均值，用 Cauchy–Schwarz 即得
\[
              c\le d\le V+2\sqrt{V\,\mathbb E X(f)^2}.
\]
体磁化的窗方差在整个切线族一致有界，故 $V$ 有统一的正下界。原场高斯时各自全部补集上的最优可测预测仍等于线性预测。这给出了真正单球的误差检验；其物理读数只取一层原边界自旋，连续预测器可用整个球外磁化。

因此，若在除零密度集以外的原二进尺度上，一个固定单球的真实边界响应可以由连续球外磁化作渐近无误的线性预测（即沿该集每个联合切线的相应误差均为零），则 $p_*=3/2$ 不成立。高斯分支可将线性预测换成任意可测预测。原模型是否容许这种近似仍待证明。
