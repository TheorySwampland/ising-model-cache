# 随机稀疏观测的临界样本数

固定 [本单元的模型和窗归一化](../input/foundation.md)。把每个自旋延拓为半开物理格胞上的常值，记
$$
s_a(u)=\sigma_{\lfloor u/a\rfloor},\quad f_a(u)=f(a\lfloor u/a\rfloor),\quad
M_a=a^{-3}b(a),\qquad X_a(f)=M_a\int f_a(u)s_a(u)\,du .
$$
固定版本的[临界磁化率证明](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md) 给出本文采用的 MMS、点态红外界、固定因子倍增及全尺度窗方差式 (2)。由此，
$c a^{-1/2}\le M_a\le C a^{-5/6}$。以下给出两条完全使用原自由态的比较。一条把完整稀疏观测律与独立公平符号比较；另一条在仍能恢复原场的样本数上，显式计算删去自旋产生的噪声。

## 保存位置与符号

取包含窗支集及其小邻域的固定立方体 $D$，$\nu$ 为其均匀概率。取独立的 $U_i\sim\nu$，$i=1,\ldots,n$，与原自旋独立。令 $P_a^n$ 为位置和标记 $(U_i,s_a(U_i))_{i\le n}$ 的联合律；令 $Q^n$ 把相同位置与独立公平符号配对。定义
$$
K_a(u,v)=\mathbb E[s_a(u)s_a(v)],\qquad d_a=\|K_a\|_{L^2(\nu\otimes\nu)} .
$$
对 $n\ge2$，有绝对常数 $c>0$ 使
$$
 c\frac{(n d_a)^2}{1+n d_a+(n d_a)^2}
 \le d_{\rm TV}(P_a^n,Q^n),\qquad
 d_{\rm TV}(P_a^n,Q^n)
 \le \tfrac12\left[(1-(n d_a)^2)^{-1/2}-1\right]^{1/2}
 \quad(n d_a<1).
$$
因而完整标记律逼近公平符号的充要条件是 $n d_a\to0$。这个结论允许同一格点被重复抽中。

固定位置时，标记密度在公平乘积测度下的 Walsh 系数就是原 Ising 的自旋乘积期望。奇阶系数为零。偶阶 $2j$ 的平方系数对位置的平均至多为 $((2j-1)!!)^2 d_a^{2j}$。事实上，零场铁磁 Ising 的高斯配对上界给出全部完美匹配的二点函数乘积之和，对该和使用 Cauchy–Schwarz，再用不同配对边端点的位置独立性即可。重复格点也适用配对界，或先将重数按奇偶约去，再把等点配成对。Parseval 给出
$$
 \chi^2(P_a^n\mid Q^n)
 \le \sum_{j\ge1}\binom{n}{2j}((2j-1)!!)^2 d_a^{2j}
 \le (1-(nd_a)^2)^{-1/2}-1 .
$$
取总变差界即得上估计。

下估计使用一个可从位置和标记直接算出的统计量
$$
 H=\sum_{i<j}K_a(U_i,U_j)\varepsilon_i\varepsilon_j,\qquad
 m=\binom n2 d_a^2 .
$$
有 $\mathbb E_P H=m,\ \mathbb E_Q H=0,\ \mathbb E_Q H^2=m$。在 $P$ 下展开 $H^2$，同一条边贡献 $m$。两边共一点时对位置的积分为 $\operatorname{Tr} K_a^3\le d_a^3$，这里 $K_a$ 也是 $L^2(\nu)$ 上的协方差算子。四个指标互异时，四点配对上界给出 $d_a^4+2\operatorname{Tr}K_a^4\le3d_a^4$。故
$$
 \mathbb E_P H^2\le C(n^2d_a^2+n^3d_a^3+n^4d_a^4).
$$
将 $H$ 对 $P-Q$ 积分，再对 $|P-Q|$ 用 Cauchy–Schwarz，得到 $m^2\le2d_{\rm TV}(P,Q)(\mathbb E_P H^2+\mathbb E_Q H^2)$。这给出所述下界。

此外 $d_a\ge \int K_a\,d\nu^2\gtrsim M_a^{-2}$，因为 $K_a\ge0$，而 $M_a^2\iint\psi_a(u)\psi_a(v)K_a(u,v)\,du\,dv=1$。三维临界二点上界 $K_a(u,v)\le C\min(1,a/|u-v|)$ 给出 $d_a\le Ca$。两式分别控制不同侧的物理尺度。因此在任意两起始格距上，只要 $n\max(d_a,d_{a'})\to0$，完整观测律通过同一个 $Q^n$ 在总变差中彼此逼近。另一方面，$n\gtrsim M_a^2$ 已足以使原标记律与公平符号保持正距离。

## 原场仍可恢复的密度

取物理空间中独立于自旋的强度 $\lambda$ 的 Poisson 点过程 $\Pi_\lambda$，同一对起点可以共用这批位置。对有界紧支实函数 $h$ 及其指定格胞版本定义
$$
 Y_{a,\lambda}(h)=\frac {M_a}{\lambda}\sum_{u\in\Pi_\lambda}h(u)s_a(u).
$$
对同一个原源 $f$，设 $h=(\lambda/M_a)\arcsin(M_af_a/\lambda)$，其中 $\|M_af_a\|_\infty\le\lambda$。条件 Poisson 指数公式逐点给出精确恒等式
$$
 \mathbb E e^{iY_{a,\lambda}(h)}
 =\exp\!\left\{\lambda\int
  \big[\sqrt{1-(M_af_a/\lambda)^2}-1\big]du\right\}
 \,\mathbb E e^{iX_a(f)} .
$$
相应实 Laplace 公式取 $h=(\lambda/M_a)\operatorname{arsinh}(M_a f_a/\lambda)$，并把根号内改为 $1+(M_a f_a/\lambda)^2$，此时没有源大小限制。两式对单个合成源适用，因而覆盖有限组测试的联合特征函数。多项式矩的最后升级使用原场已有接口。

在 $\lambda\ge c\max(M_a^2,M_{a'}^2)$ 上，固定测试的两个逆因子一致有界。若已控制两份终端律到足够精度，这允许在同一组物理位置恢复原始源响应。两个显式因子随起点分别计算。如果 $\lambda/M_a^2\to0$ 且 $M_a\|f_a\|_\infty\le\lambda$，非零固定测试的逆因子至少按 $\exp[(M_a^2/2\lambda)\int f_a^2]$ 增长，公平符号的无速率收敛无法支付恢复代价。

对通常的线性权重 $h=f_a$，$Y$ 在给定自旋下的均值为 $X_a(f)$，条件误差方差为 $(M_a^2/\lambda)\int f_a^2$。若 $M_a^2/\lambda\to q\in[0,\infty)$，其中心化条件特征函数对自旋一致趋于 $\exp[-q\|f\|_2^2/2]$。指数中三阶余项至多 $C M_a^3\lambda^{-2}\int |f_a|^3=o(1)$。于是沿每条原律收敛子列，在有限组源上稀疏观测趋于原切线加独立的强度 $q$ 高斯白噪声。该噪声来自本节的抽点操作，其方差完全已知，允许任意原切线本身含有接触项。此处只需有限源联合收敛；原紧性与矩确定性再识别场律。

两区间之间保留着实际的临界关联。在完整位置记录已逼近公平符号的区间，$n/M_a^2\to0$；原场字符可定常误差恢复的区间 $n\gtrsim M_a^2$ 排除了同一公平符号终端。要用这条路径证明唯一性，需要在此后一区间比较两个起点的关联标记，或在更稀疏的区间证明足以补偿上述逆因子的相对误差。固定样本数的总变差结论与 Poisson 公式分别采用二项抽样和 Poisson 抽样；给定 $D$ 中 Poisson 点数，位置正是上述独立均匀样本。

## 气泡和决定两个样本尺度何时可比

记 $R=\lfloor a^{-1}\rfloor$，$G(x)=\langle\sigma_0\sigma_x\rangle$，
$$
 \chi(R)=\sum_{|x|_\infty\le R}G(x),\qquad
 B(R)=\sum_{|x|_\infty\le R}G(x)^2,qquad
 J(R)=\frac{\chi(R)^2}{R^3 B(R)}.
$$
对固定立方体 $D$ 有
$$
 d_a^2\asymp_D R^{-3}B(R),\qquad M_a^2\asymp_\psi R^3/\chi(R),\qquad
 (M_a^2 d_a)^2\asymp_{D,\psi} J(R)^{-1}.
$$
为验证其中的固定尺度比较，写 $q(k)=G(ke_1)$。MMS 给出 $q(|x|_1)\le G(x)\le q(|x|_\infty)$，且 $q$ 非增。对 $j=1,2$，用 $\ell^1$ 壳计下界、$\ell^\infty$ 壳计上界，
$$
 \sum_{|x|_\infty\le R}G(x)^j\asymp\sum_{k\le R}(1+k)^2q(k)^j .
$$
外壳 $[R,AR]$ 的和至多 $C_A R^3q(R)^j$，内半径 $R$ 的和至少 $cR^3q(R)^j$，故对固定 $A\ge1$，$B(AR)\le C_A B(R)$，$\chi$ 也如此。相对位移 $|z|_\infty\le c_D R$ 时，$D$ 的内部有 $\gtrsim_D R^3$ 对完整格胞相差 $z$，而所有相对位移仅达 $C_D R$，各自格胞对数 $O_D(R^3)$。每对完整格胞在 $\nu^2$ 下权重为 $a^6/|D|^2$，边界残胞权重更小。这证明第一式；对窗平台和窗支集采用同样的计数与 $j=1$ 即得第二式。

有如下全尺度二择一：
$$
 J(R)\longrightarrow0
 \quad\Longleftrightarrow\quad
 B(2R)/B(R)\longrightarrow1.
$$
由于 $B$ 非减，右式等价于对每个固定 $s>0$，$B(\lfloor sR\rfloor)/B(R)\to1$。一方面，
$$
 B(2R)-B(R)\le CR^3q(R)^2\le C R^{-3}\chi(R)^2.
$$
另一方面，取 $0<\epsilon<1$，把 $\chi$ 在半径 $\epsilon R$ 分开，各自用 Cauchy–Schwarz，可得
$$
 \frac{\chi(R)}{R^{3/2}\sqrt{B(R)}}
 \le C(\epsilon+R^{-1})^{3/2}
 +C\sqrt{1-\frac{B(\lfloor\epsilon R\rfloor)}{B(R)}}.
$$
取 $R\to\infty$ 再取 $\epsilon\downarrow0$ 即证逆向。

因此若 $B$ 缓慢变化，恢复原场所需的定常精度样本数 $M_a^2$ 与公平符号实验的临界样本数 $d_a^{-1}$ 的比值在全尺度发散。若 $B$ 不缓慢变化，则存在无界尺度使 $M_a^2d_a\le C_*$。在这些尺度，取足够小的固定 $\kappa>0$，令 $D$ 中期望样本数为 $\kappa M_a^2$，既能在公平符号参考下统一控制标记密度的二阶矩，又可用前节有界的显式因子恢复支于 $D$ 内部的每个固定源。对 Poisson 样本数，Parseval 上界中的 $\binom n{2j}$ 经平均后等于 $(\kappa M_a^2)^{2j}/(2j)!$，故同一收敛界适用。这里 $\kappa$ 固定，恢复常数依赖于测试与 $\kappa$。

若 $\limsup\log\chi(R)/\log R>3/2$，可显式选上述无界尺度。固定 $p$ 严格处于二者之间，取 $\chi(R)/R^p$ 在二进半径上的新纪录 $R\to\infty$。任意二进 $r\le R$ 均满足 $\chi(r)\le (r/R)^p\chi(R)$。半径 $[r,2r]$ 的气泡质量至多 $Cr^3q(r)^2\le C\chi(r)^2/r^3$。累加壳，利用 $2p-3>0$，得到 $B(R)\le C_p \chi(R)^2/R^3$，原点项也由纪录条件吸收。这是给定增长分支中的原模型尺度选择。临界模型实际落在哪一分支，以及在找到的尺度上两份相关标记律是否彼此靠近，均仍待决定。
