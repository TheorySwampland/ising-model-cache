# 穿孔余图中的奇偶测试与近遇盒数

用四枚固定非负磁化源抽两对端点，端点律含两条二点权。再抽原配对的两份独立有源电流。下文先在有限自由图证明逐记录的估计。要推出磁化场的非高斯子列，所用四源还须在同一原尺度上方差有界、磁腿配对有正下界，并保持固定的宏观形状。原交换公式将两份电流的四端接通概率乘以两条磁腿配对及因子二，得到负四阶累积量。[原场规范和四端交换](../../critical-3d-ising-lorentzian/work/magnetic-component-deletion.md)

## 保留实际的穿孔与源权

只观察每色奇边图中连接它自己两个端点的分量，顶点集记为 $S_1,S_2$。令 $D=H\setminus(S_1\cup S_2)$，$U,V$ 分别是 $S_1,S_2$ 在 $D$ 中的邻点。在 $D$ 独立抽两份**无源**电流，记它们的并图从 $U$ 连到 $V$ 的概率为 $q_D$。原四端在给定原生记录后的接通率是 $p(S_1,S_2)$。分量相交时 $p=1$，存在直接邻接键时 $p\ge \tanh^2\beta$。其余情形使用仓内的确定图比较
$$
                      p(S_1,S_2)\ge \tanh^4\!\beta\ q_D.             \tag{1}
$$
若 $U\cap V\ne\varnothing$ 则 $q_D=1$。下文设两者不交。式 (1) 允许所有测试在看过两份原生记录后确定，测试不得预读待抽的余图无源电流。$D$ 中的孔对两组测试相同。[余图单调比较的源条件](../../critical-3d-ising-lorentzian/work/native-exterior-contact.md) · [边界补边常数](../../critical-3d-ising-lorentzian/work/native-boundary-completion.md)

## 在两组邻点上优化测试

在自由图 $D$ 独立抽两份普通 Ising 自旋 $\sigma,\sigma'$，置 $\tau_x=\sigma_x\sigma'_x$，$G_D(A)=\langle\prod_{x\in A}\sigma_x\rangle_D$。$\tau$ 的联合律可由双无源电流并图的每个分量独立赋一个公平符号来生成。对任意顶点集 $A$，这样着色的乘积期望是 $A$ 在每个分量里都有偶数点的概率。交换引理给此概率为 $G_D(A)^2$，与 $\mathbb E\prod_{x\in A}\tau_x$ 相等。有限符号空间的所有乘积矩确定整个律。[双电流换源引理](https://arxiv.org/html/1912.07973v4#S3)

取 $U\cup V$ 的子集族 $\mathcal F$，每个 $A\in\mathcal F$ 在 $U,V$ 内都含奇数个点。有限格上精确有
$$
 q_D\ \ge\ m^{\mathsf T}M^\dagger m,\qquad
 m_A=G_D(A)^2,\quad M_{AB}=G_D(A\mathbin\triangle B)^2.              \tag{2}
$$
$M^\dagger$ 为 Moore–Penrose 伪逆。事实上令 $X=\sum_A c_A\prod_{x\in A}\tau_x$。给定没有 $U$ 至 $V$ 通路的电流图，翻转所有碰到 $U$ 的分量符号保持条件律，且使 $X$ 变号。因此 $\mathbb EX=\mathbb E[X\mathbf1_{U\leftrightarrow V}]$，Cauchy–Schwarz 给 $q_D\ge(c^{\mathsf T}m)^2/(c^{\mathsf T}Mc)$。取上确界得 (2)，零范数测试的均值为零。给定这两组顶点，还可把所有 $U$ 侧符号整体翻转。翻转前后 $\tau_{U\cup V}$ 两种律的总变差距离至多 $q_D$，因为在没有通路的图上两种条件律相同。

可先取近遇盒内的加权二点乘积，随后加入细格点对、一个盒内三点和另一个端的一点等测试。上述证明对这些乘积的实线性组合仍成立。增加一个测试 $Y$，若 $Y_\perp$ 是从 $Y$ 扣除已有测试张成空间的 $L^2$ 投影，则 (2) 右端精确增加 $(\mathbb EY_\perp)^2/\mathbb E Y_\perp^2$，零范数时增量为零。这是以 $X\mapsto\mathbb EX$ 为线性泛函的正交分解；所有矩都在当前余图同一自旋律里取。它给出逐级可计算的接通下证书。把整个测试族用尽也只得到下界，着色本身会丢失分量标签。

## 以邻接点片代替单枚格点

下述计数用三维临界最近邻铁磁体的红外上界 $G_D(x,y)\le C/(1+|x-y|_\infty)$，它由全格红外界和 GKS 删键比较给出。在原生记录中选 $N$ 个半宽 $s\ge1$ 的立方盒，中心距至少 $8(s+1)$。在第 $i$ 个盒中，于 $U,V$ 的邻接点上分别取非负概率权 $a_i,b_i$。对某个 $0<\gamma\le3$，假设这两类概率权 $w$ 均满足同一上界
$$
 \sup_x w(B_\ell(x))\le C_0[(1+\ell)/(1+s)]^\gamma,
             \qquad 0\le\ell\le s .
$$
这个条件限制质量集中程度，容许任意形状的片。令
$$
 \delta_i=\sum_{u,v}a_i(u)b_i(v)G_D(u,v)^2,\qquad
 g^2=N^{-1}\sum_i\delta_i,\qquad
 e_\gamma(s)=(1+s)^{-\min(\gamma,2)}
       \begin{cases}\log(2+s),&\gamma=2,\\1,&\gamma\ne2.\end{cases}
$$
当 $g>0$ 时，
$$
 q_D\ \ge\
 \frac{1}{3+C\,[e_\gamma(s)^2+(1+s)^{-4}]/(Ng^4)}.                   \tag{3}
$$
常数取决于 $C_0,\gamma$ 和原模型的红外常数；各盒及两片的形状可随原生记录改变。

为证，取 $X_i=(\sum_u a_i(u)\tau_u)(\sum_v b_i(v)\tau_v)$。令 $K(w,z)=\sum_{u,v}w(u)z(v)G_D(u,v)^2$，则 $\mathbb EX_i=\delta_i$。对四个格点用 Lebowitz 上界及三个配对和的平方不等式，得到
$$
 \mathbb EX_i X_j\le
 3\big[\delta_i\delta_j+K(a_i,a_j)K(b_i,b_j)+K(a_i,b_j)K(b_i,a_j)\big].
$$
这对重合指标同样成立。$i=j$ 时，交叉项之一是 $\delta_i^2$，应保留在误差预算中。对任一同盒的 $w,z$，固定第一根，在二幂壳上结合 $G_D^2\lesssim (1+\ell)^{-2}$ 与 $z$ 的球质量上界，得 $K(w,z)\le C e_\gamma(s)$，包括 $w=a_i,z=b_i$。不同盒中心距为 $L$ 时，每个跨盒的 $K\le C L^{-2}$。从任一盒出发，半径 $2^j(s+1)$ 的壳内至多 $C2^{3j}$ 个中心。所有有序跨盒项的和至多 $CN(s+1)^{-4}\sum_{j\ge0}2^{-j}$。代回并使用 (2) 的 $X=\sum_iX_i$ 即得 (3)。整个计数未使用盒之间的随机独立性。[临界红外界](https://arxiv.org/html/1912.07973v4#S5.SS3)

例如每侧都能使用维数参数 $\gamma=2$ 的片，且实际余图的平均值满足 $g\ge c(1+s)^{-p}$，$p>1$。取 $N\gtrsim (1+s)^{4p-4}\log^2(2+s)$ 即给 $q_D$ 正下界。若只在每盒指定一对格点并掌握同等大小的单对磁腿下界，之前逐对连接指标的方法要求 $N\gtrsim (1+s)^{2p}+(1+s)^{4p-4}$。二者的输入不同；片方案的收益来自两侧面上有许多可用格点以及实际余图的平均磁腿。[原单对计数 (3)](../../critical-3d-ising-lorentzian/work/native-boundary-completion.md)

若另有统一的全格 $G(x)\le C(1+|x|)^{-p_0}$，$p_0>1$，$\gamma=2$ 的同片二幂壳和给 $K(w,z)\lesssim (1+s)^{-2}$，交叉误差至多 $CN(1+s)^{-4p_0}$。此时上述盒数门槛可去掉对数平方。也可直接使用仓内作者推导的伸缩对数红外改进，其平方在二维壳和上同样可求和。式 (3) 使用普通红外界，独立于这两个额外输入。[伸缩对数红外稿](../../critical-3d-ising-lorentzian/work/stretched-infrared-bound.md)

## 尚缺的三维供应估计

一条充分的原模型路线是：在同一固定磁源配对的端点律下，沿无限多个物理半径，以至少固定正概率得到一批原生记录，上述 $Ng^4/[e_\gamma(s)^2+(1+s)^{-4}]$ 有统一正下界。计算 $g$ 时可通过 GKS 在 $D$ 内的确定子图建立下界，或按实际穿孔自旋律计算。由 (3)、(1) 及端点交换即可推出非高斯子列。有限盒上的供应界须对足够大的自由外盒成立，或直接在无限态的相同原生记录律下成立。

已有严格记录证明的是完整双有源并图上以正概率出现 $o(R)$ 的近遇，且能数出许多点对。那些分量已读入补边；此处的 $S_1,S_2$ 只读各自原生奇边分量。近遇计数也允许同一小团承担许多点对。尚须在原生律里下盖分开的盒数、双侧片质量与共同余图里的平均 $G_D^2$，并在端点分支另外建立供应。只用距离或用未穿孔二点替换 $G_D$ 均不能得到 (3) 的前提。[已有近遇的实际测度](../../critical-3d-ising-lorentzian/work/source-contact-distance.md) · [单次原生近遇的已知幂次](../../critical-3d-ising-lorentzian/work/critical-near-contact.md)

四维的双电流着色与 Gram 下界也成立；三维特色需要从上述供应证实。作为量纲对照，若在四维按自由标度估计跨片均方根磁腿 $g\asymp s^{-2}$，两侧各只有二维质量分布，普通四维红外上界 $G_D\lesssim (1+|x-y|)^{-2}$ 给同片 $K\lesssim s^{-2}$、每盒跨盒费用 $O(s^{-8})$。同样计算给出盒数的充分量级 $s^4$。这个计数没有断言真实三维或四维原生记录将提供相应的片。
