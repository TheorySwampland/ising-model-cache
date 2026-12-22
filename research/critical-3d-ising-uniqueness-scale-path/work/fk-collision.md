# 用有限个 FK 碰撞记录读取完整原场

固定非负 Schwartz 概率密度 $p>0$，取高斯即可。记 $M_a=a^{-3}b(a)$，把临界自由态自旋延为 $s_a(u)=\sigma_{\lfloor u/a\rfloor}$。固定强度参数 $r>0$。同一组物理观测可用于每个格距和所有紧支光滑实测试，其记录大小在 $a\downarrow0$ 时紧。

## 观测与归一化

使用原自由态的 Edwards–Sokal 耦合。在零场自由 FK 律下，给每个 FK 簇配独立的公平符号得到自旋。以下写 $C$ 兼指簇中各自旋的半开物理格胞之并。
$$
 m_C(h)=M_a\int_C h(u)du,\qquad
 \widetilde X_a(h)=\sum_C\varepsilon_C m_C(h),\qquad Q_h=\sum_C m_C(h)^2 .
$$
固定 Schwartz 的 $h$ 时，$\widetilde X_a(h)=M_a\int h s_a$ 与 $X_a(h)$ 相差至多 $C_h M_a a=o(1)$，由各格胞导数积分和[全尺度窗方差式 (2)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md)即得。对固定非负 Schwartz 窗 $p$，格胞平均由一个共同 Schwartz 包络控制。由已有矩界及 $Q_p=\mathbb E[\widetilde X_a(p)^2\mid\mathrm{FK}]$，Jensen 给出
$$
 \sup_a\mathbb E\exp(\eta Q_p)\le\sup_a\mathbb E\exp(\eta\widetilde X_a(p)^2)<\infty
$$
对某个 $\eta>0$ 成立。后一不等式来自铁磁高斯偶矩上界与统一方差上界。

从独立 Poisson 点过程 $r M_a p(u)du$ 取样，标记每个位置所在 FK 簇。条件于 FK 配置，各簇抽样相互独立，命中数 $N_C$ 服从均值 $r m_C(p)$ 的 Poisson 分布。只记录命中至少两次的簇，每簇保存本簇被命中的位置，去掉簇名及其余记录。记这个有限无序分组为 $\mathcal A_a$。两个起点可使用公共底层 Poisson 过程 $p(u)du\,dz$，按 $z\le r M_a$ 取点。物理位置空间、输出记录空间、$r$ 和下面的读取函数在两个起点完全相同；底层 FK 耦合的选取另行决定。

## 紧性及抽样代价

设 $L_a=\sum_C\binom{N_C}{2}$，记录中的点总数至多 $2L_a$，且
$$
 \mathbb E[L_a\mid\mathrm{FK}]=r^2 Q_p/2,\qquad
 \mathbb E[L_a^2\mid\mathrm{FK}]
 =(r^2 Q_p/2)^2+r^3\sum_C m_C(p)^3+r^2 Q_p/2 .
$$
因此二阶矩一致有界。高重数也受控：
$$
 \mathbb P(\max_C N_C\ge k)
 \le\frac{r^k}{k!}\mathbb E\sum_C m_C(p)^k
 \le\frac{r^k}{k!}\mathbb E Q_p^{k/2}
 \le (C_p r/\sqrt{k})^k,\qquad k\ge2 ,
$$
其中按需放大 $C_p$。对外部区域 $O_R=\{|u|>R\}$，若有记录点落在其内，必有一个有序对从该点出发，在同一簇中命中另一位置。其期望为 $r^2\mathbb E\sum_C m_C(p1_{O_R})m_C(p)$，至多
$$
 r^2(\mathbb E Q_{p1_{O_R}}\,\mathbb E Q_p)^{1/2}=o_R(1)
$$
一致于格距。此处可用覆盖尾部的光滑非负 Schwartz 截断，利用原共同半范数控制其格胞平均（高斯尾甚至可被 $o_R(1)$ 乘以另一固定高斯所支配）。给定点数及分组大小，每个紧位置集上的无序带分组配置空间是有限个紧乘积的有限置换商。容许极限中的重合位置，保留其重数与分组。由此得到 $\mathcal A_a$ 的紧性。

归一化窗 $\psi$ 紧支而 $p$ 在其支集严格为正。逐簇比较 $m_C(p)\ge c m_C(\psi)$，结合 $\widetilde X_a(\psi)-X_a(\psi)=o(1)$ 及 $\mathbb E X_a(\psi)^2=1$，给出 $\inf_{a\ \mathrm{small}}\mathbb E Q_p>0$。固定 $r>0$ 时，上述二阶矩与 Paley–Zygmund 使非空记录的概率一致离零。若允许 $r=r_a\to0$，则 $\mathbb P(\mathcal A_a\ne\varnothing)\le r_a^2\mathbb E Q_p/2\to0$。因此就出现实际 FK 碰撞而言，期望取样点数的量级为 $M_a$。在此量级，若只保存抽点自旋的公平符号标记，则在固定有界立方体均匀抽样时 $M_a d_a\lesssim_D M_a a\to0$，参见[稀疏标记律证明](sparse-sampling.md)。两种观测保存的信息不同。

## 一个与源无关的终端

对任意 $f\in C_c^\infty(\mathbb R^3;\mathbb R)$，令 $g=f/p$。给定记录 $\mathcal A$，定义
$$
 T_{t,f}(\mathcal A)=\prod_{A\in\mathcal A}\operatorname{Re}
        \prod_{u\in A}(1+i t g(u)/r).
$$
空组和单点组的实因子都等于一，故计算只需上述记录。条件于 FK，在单簇 Poisson 过程中对内积取期望，可得 $\exp(i t m_C(f))$；对各簇独立相乘并对颜色积分，得到精确公式
$$
 \mathbb E T_{t,f}(\mathcal A_a)=\mathbb E e^{it\widetilde X_a(f)}.
$$
同样直接计算条件二阶矩。对 $Z_C=\prod_{u\in C\cap\Pi}(1+i t g(u)/r)$ 使用 $(\operatorname{Re} Z_C)^2=(|Z_C|^2+\operatorname{Re} Z_C^2)/2$，得到
$$
 \mathbb E[(\operatorname{Re} Z_C)^2\mid\mathrm{FK}]
 =\tfrac12\left(e^{v_C}+e^{-v_C}\cos(2t m_C(f))\right),\qquad
 v_C=(t^2/r)m_C(f^2/p).
$$
这至多为 $\cosh v_C\le e^{v_C^2/2}$。由于 $m_C(f^2/p)\le\|g\|_\infty^2 m_C(p)$，
$$
 \sup_a\mathbb E |T_{t,f}(\mathcal A_a)|^2
 \le \sup_a\mathbb E\exp\left[\frac{t^4\|g\|_\infty^4}{2r^2}Q_p\right]<\infty
$$
对所有充分小的固定 $|t|$ 成立。固定格距上 $M_a$ 有限、抽点总数有限且具备全部指数矩，可先在有限簇上计算再取极限。

于是，若两个格距序列的记录律趋于同一极限，则原场的一切紧支测试在原点邻域具有相同的极限特征函数。读取函数在固定分组上连续，包括位置重合时；用上式可统一截断。共同指数矩使每个投影由这个邻域确定，再用测试的实线性组合及既有紧性和矩接口识别整场。更弱而且充要的判据是：对每个此类 $f$ 与足够小的每个固定 $t$，两条记录律对这个指定 $T_{t,f}$ 的期望差趋零。确切的读取公式说明两个方向。

记录律本身的唯一性是一个充分条件。对一般随机分组，完整着色律不能反推分组律。举例，四个标号中仅随机均匀选一对成组，其余各自成组；另一种律以 $1/3$ 概率选一个均匀三元组成组、以 $2/3$ 概率全为单点。独立公平着色后，两者各对相关均为 $1/6$，四点矩皆为零，奇阶皆零，因而四符号联合律相同。这个例子只说明一般投影的辨识范围。在指定三维原态，是否有额外定理能反向确定 FK 记录仍待研究。

这里得到所需取样量从直接 Poisson 抽样自旋并以有界逆因子恢复时的 $M_a^2$ 降至 $M_a$ 的实际原模型接口；每个起点只留下紧的有限碰撞分组。证明目标还须在这些分组上控制不同起点的读取期望，或建立足够的跨起点记录律稳定性。

## 小质量簇在终端可统一替换成 Poisson 点对

令 $\nu_C(du)=M_a p(u)1_C(u)du$，按 $m_C=\nu_C(\mathbb R^3)$ 递减排列，平手任取可测次序。给定 FK，保留前 $K$ 个簇原有的观测方式。余下各簇的所有非空记录由一个条件独立的无序点对 Poisson 过程取代，强度为
$$
 \frac{r^2}{2}\sum_{j>K}\nu_j\otimes\nu_j
$$
推到无序点对空间后的测度。只需保留上述一份正测度和前 $K$ 个空间质量测度，就能产生这个比较终端。

这个替换对完整记录律的总变差代价至多 $C_p r^3/\sqrt{K+1}$，一致于原格距。对单簇设 $x=r m_j$。原记录产生三个及以上点的概率至多 $x^3/6$，恰好两个点的概率为 $e^{-x}x^2/2$。近似记录有均值 $x^2/2$ 的 Poisson 个点对，每对的位置分布就是该簇原有的条件二命中位置分布。当 $x\le1$，两者不同的总变差至多 $C x^3$，理由是二命中概率与 $x^2/2$ 之差至多 $C x^3$，近似记录出现多个点对的概率至多 $C x^4$。对 $x>1$ 使用上界一。条件独立乘积后叠合各簇，代价至多
$$
 C r^3\sum_{j>K}m_j^3\le C r^3 Q_p^{3/2}/\sqrt{K+1}.
$$
最后一步使用 $m_{K+1}^2\le Q_p/(K+1)$，再用统一矩界取原态期望。

比较终端的点对部分，给定 FK 后按上节同一函数读取，其条件期望恰给出
$$
 \exp\left(-\frac{t^2}{2}\sum_{j>K}m_j(f)^2\right).
$$
事实上每对的读取因子为 $1-t^2g(u)g(v)/r^2$，使用 Poisson 指数公式即得。对完整特征函数另有更直接的误差界。给定 FK，前 $K$ 个簇的因子均为 $\cos(t m_j(f))$，绝对值至多一。利用 $|\cos y-e^{-y^2/2}|\le C y^4$，两份读取期望差至多
$$
 Ct^4\mathbb E\sum_{j>K}|m_j(f)|^4\le
 \frac{Ct^4\|f/p\|_\infty^4}{K+1}\,\mathbb E Q_p^2 .
$$
因此在不同起点比较同一有限精度的场观测时，任意小质量簇的高阶记录可按上述速率全部支付。仍需比较有限个大簇的空间质量，以及小簇留下的随机点对强度。这一强度保留全部不同位置的二点信息，并可与大簇相关。

## 在原归一化窗上检验共同终点

可在同一抽样方案中再向原窗作一次独立稀释。等价地，直接以强度 $r M_a\psi_a(u)du$ 抽点，$\psi_a(u)=\psi(a\lfloor u/a\rfloor)$；若由高斯方案稀释，先乘一个固定包络常数。以 $\Gamma_a$ 表示下列对称概率测度在无序点对空间的像：
$$
 M_a^2\,\psi_a(u)\psi_a(v)\,
 G(\lfloor u/a\rfloor-\lfloor v/a\rfloor)\,du\,dv .
$$
它的总质量对每一格距都**恰好等于一**，由 $\operatorname{Var} X_a(\psi)=1$ 得到。取 $0<r\le1$。作一个至多含一对的比较记录，以概率 $r^2/2$ 按 $\Gamma_a$ 抽一对，其余概率为空。真实记录到它的总变差至多 $C_\psi r^3$，一致于格距。

证明时令 $L$ 为真实的连通位置对总数。其一阶位置强度恰为 $(r^2/2)\Gamma_a$。在 $L=1$ 上整份记录就是这一对。在 $L\ge2$ 上，概率及遗失的一阶强度总量均由 $\mathbb E[L(L-1)]$ 控制。前面的二阶公式和 $Q_{\psi_a}$ 的一致矩界给出 $\mathbb E[L(L-1)]\le C(r^3+r^4)$。空记录的概率差也由同一量控制。这实际支付了稀释后的首项和余项：在窗固定了归一化之后，首次连通发生在什么位置仍由真实二点测度 $\Gamma_a$ 决定。忽略位置会丢掉这项跨格距的必要比较；在固定采样强度上，完整读取还使用更大的分组。
