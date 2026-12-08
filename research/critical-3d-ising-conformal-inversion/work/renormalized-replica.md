# 发散方差下的双副本反演检验

采用[双副本比较](replica-inversion.md)的假设、归一球面面积与 Poisson 平滑。实际磁场在球上记为 $\Psi$，$R$ 是 Kelvin 对应的球面反射。二点算符 $G$ 的核为 $A|\xi-\eta|^{-2\Delta}$。取 $0<\Delta<9/8$，覆盖入口目标 $1/2<\Delta<1$。记 $X=P_r\Psi$，其协方差为 $G_r=P_r G P_r$；$Y$ 是 $X$ 的独立同律副本。用实 $L^2(S^3)$ 内积定义 $I_r=\langle X,Y\rangle,\ J_r=\langle X,RY\rangle$。两者有共同方差 $V_r=\operatorname{Tr}G_r^2$。

**固定强度定理。** 对任意一个固定 $0<t<\|G\|_{\rm op}^{-1}$，置
$$
 D_r=e^{-t^2 V_r/2}\{\mathbb E e^{t I_r}-\mathbb E e^{tJ_r}\}.
$$
若磁场律反演不变，则所有 $D_r=0$。若磁场律有反演缺陷，则
$$
 0<\liminf_{r\uparrow1}D_r
 \le\limsup_{r\uparrow1}D_r
 \le \exp\!\left(\frac12\sum_{k\ge2}\frac{t^{2k}}{k}
                                   \operatorname{Tr}G^{2k}\right)<\infty .    \tag{1}
$$
即使 $4\Delta\ge3$ 使 $V_r\to\infty$，固定强度也保留全部阶数的检测能力。证明给出下界所用的单个平滑磁源。这里对 $D_r$ 使用下极限，不要求它已有极限。

## 高斯副本和一个实际平方泛函

$G$ 是正紧算符（截掉近对角奇性由 Schur 界作算符范数逼近）。球面转动不变性使它与所有 $P_r$ 对易。四边环积分 $\operatorname{Tr}G^4$ 有限：四条边去掉任一条得到四棵树，环乘积是树边各取 $4/3$ 次幂的四个树积之几何平均。逐叶积分只需 $8\Delta/3<3$。此估计也可对平滑核应用；在球谐基中取 $r\uparrow1$ 即得相同的迹结论。

定义中心化的非局部二次泛函
$$
 A_r(X)=\langle X,G_r X\rangle-V_r .
$$
在实际磁场的概率空间中它强 $L^2$ 收敛，极限写为 $A(\Psi)$。为证之，把二次型写回 $\Psi$，其双线性核为 $B_r=P_rG_rP_r$。原 Ising 的 GKS 及两项交叉配对上界给
$$
 \mathbb E|A_r-A_s|^2\le
 2\int |B_r-B_s|_{12}|B_r-B_s|_{34}G_{13}G_{24}\,dm^4 .
$$
固定平滑宽度无需定义磁场的点态平方。该式先按平滑测试与原格矩建立，再对正负核差用绝对值上盖。$B_r\to G$ 于 $L^1(dm^2)$，来自 Poisson 近似恒等。右端的各四边环在 $L^{1+\delta}$ 中一致有界：选 $\delta>0$ 使 $8\Delta(1+\delta)/3<3$，沿用四棵树的估计，Jensen 和旋转不变使任一平滑边的行积分界与原核相同。依测度收敛及一致可积性给出所述 Cauchy 性。也可把 $A$ 选为 $\Psi$ 与 $R\Psi$ 两种律下的同一可测函数：取同时几乎处处收敛的子列，在其收敛集上取极限。每个 $A_r$ 的构造都与 $R$ 交换，标量 $A$ 遂在该集上反射不变。

记 $Z$ 为协方差 $G_r$ 的独立高斯球面场。因 $G_r$ 核非负，$\langle X,G_r X\rangle$ 的每个原始矩均受相同高斯矩上盖。这是对正核求积使用 Ising 的 Wick 配对上界。对 $a\ge0,\ 2a\|G\|_{\rm op}^2<1$ 求和并减去同一个中心项得
$$
 \mathbb E e^{aA_r}\le
 \exp\!\left(\frac12\sum_{k\ge2}\frac{(2a)^k}{k}\operatorname{Tr}G_r^{2k}\right).
                                                                    \tag{2}
$$
右端用 Hilbert 空间高斯二次型的有限谱乘积取极限即可。它对 $r$ 一致有界，因为 $G_r$ 的球谐特征值介于零及 $G$ 的对应特征值之间。

## 用位移高斯探针得到正的下界

对平滑场的律 $\alpha,\beta$ 定义 $Z(\alpha,\beta)=\mathbb E_{\alpha\otimes\beta}\exp(t\langle X,Y\rangle)$。这在下列各律上给出正半定 Gram 矩阵：其次数 $n$ 项正是两个 $n$ 阶矩张量的 Hilbert 内积乘 $t^n/n!$。写 $\mu_r$ 为 $X$ 的律，$\gamma_{r,m}$ 为 $Z+m$ 的律，$m$ 为固定实光滑函数。$\mu_r$ 的自内积在上述整个 $t$ 区间均有限，因为各偶阶平方范数由高斯 Wick 核的平方积分上盖，其和为 $\det(1-t^2G_r^2)^{-1/2}$。固定 $r$ 的 $G_r$ 为迹类。高斯位移后的自内积亦由高斯积分给出。对两个不同的律，级数的绝对收敛由上述自内积控制，实际实指数的可积性可用偶次项控制 $\cosh$。因此可在此 Gram 空间使用 Cauchy–Schwarz。令 $N_r=e^{-t^2V_r/2}$，则
$$
 2D_r\,N_r Z(\gamma_{r,m},\gamma_{r,m})\ \ge\
 \big|N_r Z(\mu_r,\gamma_{r,m})-N_r Z(R\mu_r,\gamma_{r,m})\big|^2.       \tag{3}
$$
同向与反向副本的范数相同，左端的 $2D_r$ 正是归一化的距离平方。由 $Z(\mu_r,R\mu_r)\ge0$ 和上述高斯上盖，(1) 的上界随即成立。

先在 (3) 的交叉项中积掉高斯场，得
$$
 N_r Z(\mu_r,\gamma_{r,m})
 =\mathbb E_\mu \exp\{t\langle X,m\rangle+t^2 A_r/2\}
 \longrightarrow F(m):=\mathbb E_\mu \exp\{t\Psi(m)+t^2A(\Psi)/2\}.
$$
线性读数由 Riesz 方差收敛，二次读数由前节收敛。取稍大的正二次参数应用 (2)，用 Hölder 及固定光滑磁源的全实指数矩给联合指数的一致可积性。反射副本相应给出 $F(Rm)$。同一高斯积分给
$$
 \lim_{r\uparrow1}N_r Z(\gamma_{r,m},\gamma_{r,m})
 =C(t,m):=\exp\!\left[\frac12\sum_{k\ge2}\frac{t^{2k}}k\operatorname{Tr}G^{2k}
              +t\langle m,(1-tG)^{-1}m\rangle\right].
$$
故 (3) 的实际下界为 $\liminf D_r\ge|F(m)-F(Rm)|^2/[2C(t,m)]$。

若每个 $m$ 的右端均消失，带权有限测度 $e^{t^2A/2}\mu$ 的所有有限投影 Laplace 变换都反射不变。它们在所有实参数有限并决定该测度。乘回严格正、反射不变的逆权 $e^{-t^2A/2}$，得到 $\mu=R\mu$。取逆否命题便证明 (1)。两种实际层间耦合在固定 $r$ 均可按前稿以原模型两副本上的非负层间边实现；本稿的高斯层只用于估计这两个实际配分函数的差。

要在原模型闭合反演，现在可在此固定强度上证明 $D_r$ 沿某列趋零。已控制的发散因子完全由实际二点函数确定；除去它之后两种铁磁耦合的剩余差仍要求新的上界。

## 可直接比较的自由能

选一个固定的弱正耦合，使 $C=C(t,0)<2$。这只限制由二点函数决定的数，允许 $t$ 与 $r$ 无关。真正的两层模型还满足
$$
  2-C\le N_r Z(\mu_r,R\mu_r)\le N_r Z(\mu_r,\mu_r)\le C .              \tag{4}
$$
下界使用每阶 Wick 亏量的逐点符号。对偶数 $n$，写原矩为 $H_{n,r}-B_{n,r}$，其中 $H_{n,r}$ 为高斯 Wick 矩，$B_{n,r}\ge0$。反射后 $H_{n,r}$ 不变，故
$$
 Z(\mu_r,R\mu_r)-2 Z(\mu_r,\gamma_{r,0})+Z(\gamma_{r,0},\gamma_{r,0})
   =\sum_{n\ {\rm even}}\frac{t^n}{n!}\langle B_{n,r},R B_{n,r}\rangle\ge0 .
$$
这里同一 $B_{n,r}$ 在两个位置的乘积逐点非负。另一方面 $N_r Z(\mu_r,\gamma_{r,0})=\mathbb E e^{t^2A_r/2}\ge1$。这证明 (4)。于是对无需计算反项的自由能差
$$
 L_r=\log\frac{\mathbb E e^{tI_r}}{\mathbb E e^{tJ_r}}
 \qquad\text{有}\qquad D_r/C\le L_r\le D_r/(2-C).
$$
因此两种原格铁磁耦合在去磨光时只可能留下有界的自由能差，且 $\liminf L_r=0$ 恰好等价于磁场全律反演。若存在缺陷，则所有充分细的分辨率都须付严格正的相对自由能，尽管两个未作差的对数配分函数可同时发散。

## 弱耦合时四点信号的保留量

上述下界还可以保留去磨光前的四阶系数。令 $U=H_4-S_4$ 为球面 Wick 缺口，有
$$
 \liminf_{t\downarrow0}t^{-4}\liminf_{r\uparrow1}D_r(t)
       \ \ge\ \frac1{48}\|U-RU\|_{L^2(dm^4)}^2 .                      \tag{5}
$$
右边按[四阶四边环估计](replica-inversion.md)有限。此处先取去磨光极限，普通固定 $r$ 的 Taylor 展开不能直接交换这两个极限。

对任意实光滑 $h$，在 Gram 空间取位移高斯向量关于 $s$ 的四阶导数 $\partial_s^4\gamma_{r,sh}|_{s=0}$ 作为探针。可用四阶实差商定义，存在性由下述解析 Gram 核对两组差商求内积可知。对有限个方向取任意实线性组合，对应四阶对称测试张量 $H=\sum_j a_j h_j^{\otimes4}$。同一高斯积分给两个位移 $s h,u k$ 的归一化 Gram 核为
$$
 C_r(t,0)\exp\!\left(
 tsu\langle h,P k\rangle+
 \frac{t^2}{2}[s^2\langle h,G_rP h\rangle+u^2\langle k,G_rP k\rangle]
 \right),\qquad P=(1-t^2G_r^2)^{-1},
$$
其中 $C_r(t,0)=N_r Z(\gamma_{r,0},\gamma_{r,0})$。先取两方向各四阶导数，再令 $r\uparrow1$。最后让 $t\downarrow0$ 时，所得探针的归一 Gram 范数平方为 $4!t^4\|H\|_2^2+O_H(t^6)$；首项取自四个 $su$ 因子，所有使用 $s^2$ 的项也必须使用 $u^2$。与两个实际场律之差的归一 Gram 内积则为 $t^4$ 乘上带权四次磁矩之差。按 (2) 及磁源矩界先去磨光，再令 $t\downarrow0$，后者趋于 $\langle S_4-RS_4,H\rangle$。将这个探针代入 (3) 的 Cauchy–Schwarz 步骤，除以 $t^4$ 得 $\langle S_4-RS_4,H\rangle^2/(2\cdot4!\|H\|_2^2)$ 的下界。由极化及有限秩光滑张量的稠密性，对 $H$ 取上确界即得 (5)。由 (4) 中 $C(t,0)\to1$，同一下界对未加反项的自由能差 $L_r$ 亦成立。

在目标范围 $1/2<\Delta<1$，(4) 的严格正下界还可扩展到**整个** $0<t<\|G\|_{\rm op}^{-1}$，常数允许依赖 $t$。把球面分成有限个小直径 Lipschitz 区块 $B$，在 $J_r$ 的空间积分中逐块打开耦合。每块均在两个实际副本间添加非负边，故 GKS 对增加的两组边积分给 $Z_J\ge\prod_B Z_{J,B}$。此式先在原格正求积上使用，再取场极限。

写 $G_{r,B}=1_B G_r1_B$，$V_{r,B}=\operatorname{Tr}G_{r,B}^2$。块内两个单层分布都以同一个 $G_{r,B}$ 为协方差，且各自的偶阶矩都受其 Wick 核控制。上述亏量乘积非负的证明仍成立，只须在中间两项分别配上各自的高斯副本，两项归一化后都由 Jensen 下界 1。因此 $e^{-t^2V_{r,B}/2}Z_{J,B}\ge 2-C_{r,B}$，其中 $\log C_{r,B}\le t^4\operatorname{Tr}G_{r,B}^4/[2(1-t^2\|G\|^2)]$。可令所有 $C_{r,B}\le3/2$：块内四边环积分随块直径减小一致趋零，由前述树积的 $L^{1+\delta}$ 一致界即得。

剩下的成本为 $V_r-\sum_B V_{r,B}$，即所有跨块的 $G_r^2$ 积分。对不同块，其并集边界的一侧距离层厚 $a$ 的体积为 $O(a)$。又 $G_r(\xi,\eta)\le C|\xi-\eta|^{-2\Delta}$ 对 $r$ 一致：$G_r=P_{r^2}G$，设 $d=|\xi-\eta|$，在距 $\eta$ 大于 $d/2$ 的积分域直接用 $C d^{-2\Delta}$，其余区域 Poisson 核至多 $C d^{-3}$，而 Riesz 核在该球积分至多 $C d^{3-2\Delta}$。对跨块点对作距离的二进分解，距小于 $a$ 的点对体积是 $O(a^4)$。故该成本对 $r$ 一致有限，所用条件恰为 $4\Delta<4$。将各块下界相乘，并补上 $\exp[-t^2(V_r-\sum_B V_{r,B})/2]$，得到严格正的统一下界。于是整个上述强度区间中的任一固定耦合，都可直接用有界自由能差 $L_r$ 判定反演。
