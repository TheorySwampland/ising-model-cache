# 以格室边界的信息量控制原平移接触力的方差

在未经改动的临界三维最近邻 Ising 自由态中取一个坐标方向 $\nu$。用已知的[原单站接触力][force]
$$
 D_\nu\sigma_x=(\sigma_{x+e_\nu}-\sigma_{x-e_\nu})/2,\qquad
 J_x=D_\nu\sigma_x\frac{\sigma_x-m_x}{1-m_x^2},\qquad
 m_x=\tanh\!\big(\beta_c\sum_{z\sim x}\sigma_z\big).
$$
设 $S(h)=\sum_x h_xJ_x$，$|h_x|\le1$，支撑在直径 $O(R)$ 的盒中。该原力有体积阶方差。下面在**同一份原自旋**中给出另一个对 $h$ 可加的局部力 $S_L(h)$，每站的读出半径为 $O(L)$，且
$$
 \operatorname{Var} S_L(h)\le C R^3/L,\qquad 4\le L\le R .             \tag{1}
$$
当每格室至多遇到一枚普通磁窗时，两种力的全部相应混合矩逐格相等。因此对所有固定的两两分离光滑体磁窗可以统一取 $L=\lfloor R/\log(2+R)\rfloor$，方差至多 $C R^2\log(2+R)$，物理读出半径仍趋零。若容许磁源重叠，下文给实际 Ward 单位的误差率。构造将非线性系数置于同一张稀疏墙，在室内只再读取一次中心化线性磁场。

## 有限格室的原概率投影

保留任一相位的格墙 $W=\{x:\exists i,\ x_i=0\pmod L\}$。给墙后各开格室 $B$ 独立。记 $m^W_y=\mathbb E[\sigma_y\mid W]$，在墙上取 $m^W_y=\sigma_y$。$C_B(\eta)$ 为给定墙时室内自旋的协方差矩阵，仅依赖直接外界 $\partial B$ 的构形 $\eta$。对每个 $B$ 置
$$
 d_y=h_y\,\mathbb E[D_\nu\sigma_y\mid W],\qquad
 S_{B,L}(h)=\sum_{y\in B}(C_B^{-1}d)_y(\sigma_y-m^W_y),\qquad
 S_L(h)=\sum_{x\in W}h_xJ_x+\sum_B S_{B,L}(h).                        \tag{2}
$$
矩阵严格可逆且其最小本征值至少为 $v/2$，$v=\operatorname{sech}^2(6\beta_c)>0$。给定 $B$ 的白点后，黑点相互独立且各条件方差至少为 $v$。对线性组合 $\sum a_y\sigma_y$，用黑、白中 $\sum a_y^2$ 较大的一类作保留的独立点即得。

设 $S_B=\sum_{x\in B}h_xJ_x$。因为 $J_x$ 对除 $x$ 外全部自旋条件均值为零，而 $\mathbb E[J_x\sigma_x\mid\sigma_{x^c}]=D_\nu\sigma_x$，有
$$
 \mathbb E[S_B\mid W]=0,\qquad
 \mathbb E[S_B(\sigma_y-m^W_y)\mid W]=d_y \quad (y\in B).
$$
因此 (2) 正是 $S_B$ 在给墙的全部中心化一次磁函数上的正交投影。其余室内自旋可同时条件化，结果不变。这提供任意局部权，包括区域或面片权的逐格可加定义，不需用外磁测试选择系数。

## 给任意边界构形的面积估计

在偶周期体积，反射正性给 $Z(g)\le Z(0)$，其中指数的梯度平方写作 $-(\beta_c/2)\sum_{\langle xy\rangle}(\sigma_x-\sigma_y+g_x-g_y)^2$。展开该平方，对均值零的源 $b$ 选择格拉普拉斯的逆，可得 $\log\mathbb E e^{(b,\sigma)}\le (2\beta_c)^{-1}(b,(-\Delta)^{-1}b)$。令 $b=D_\nu^*p$，乘子的绝对值平方 $\sin^2k_\nu$ 至多 $2\sum_i(1-\cos k_i)$。取唯一临界态的周期体积极限，对任意有限实向量 $p$ 得
$$
 \log\mathbb E\exp\big(\sum_xp_xD_\nu\sigma_x\big)
                  \le (2\beta_c)^{-1}\sum_xp_x^2.                       \tag{3}
$$
式 (3) 用到的是完整指数的高斯支配，单独的红外二矩界不足以从这里直接对任意给定边界取条件。[Duminil-Copin，§6.2，式 (6.7)](https://www.mathunion.org/fileadmin/IMU/Prizes/Fields/2022/hdc.pdf#page=23)

记 $p_\eta=\mathbb P(\sigma_{\partial B}=\eta)$，$b_y^\eta=\mathbb E[D_\nu\sigma_y\mid\eta]$，$y\in B$。对 (3) 的指数在此事件上用 Jensen，得到
$$
 (u,b^\eta)\le (2\beta_c)^{-1}\|u\|_2^2+\log(1/p_\eta),\qquad
 \|b^\eta\|_2^2\le (2/\beta_c)\log(1/p_\eta)\le C|\partial B|.
 \tag{4}
$$
末步用逐点有限能量；平均版本也可直接用边界 Shannon 熵 $\le|\partial B|\log2$。Gibbs 马氏性保证给全部墙的 $D_\nu\sigma_B$ 条件均值只依赖这个有限边界，包括中心差的一端位于墙上的情况。由 (4) 和协方差的下界，$\mathbb E[S_{B,L}^2\mid W]=d^*C_B^{-1}d\le C L^2$ 对每个边界一致。各室这类变量条件中心化且条件独立。原墙上各 $J_x$ 均有固定界，且 $J_x,J_y$ 在非近邻的不同锚处严格正交，因为 $J_y$ 不读 $x$。墙锚数至多 $C R^3/L$，参与的室数至多 $C(R/L)^3$。将室项与墙项的两个标准差相加即得 (1)。

## 普通磁窗上的返回

令 $P=\prod_{k=1}^n X_R(f_k)$，$A_R^2=R^3\chi_R$。对某室 $B$，若至多一个 $f_k$ 的格支撑碰到它，则给定室外时 $P$ 是室内自旋的仿射函数；因而 $\mathbb E[(S_B-S_{B,L})P]=0$。此结论实际上允许其余任何有界室外读数。特别，把预定的有限个互离支撑放入直径 $O(R)$ 的盒，并选固定充分小的 $L/R>0$，原读数相同而总方差至多 $C R^2$；使物理支撑收缩则可任取 $L=o(R)$。

一般重叠时，对每条腿拆成 $B$ 内、外两部分。零或一次命中严格消去。$\|X_R(f_k1_B)\|_\infty\le C L^3/A_R$，室外磁窗有一致的任意固定阶矩，由原铁磁配对及有界紧支正包络得到。在给定室外的律中，$J_x,J_y$ 对室内非邻的不同锚仍正交，故 $\|S_B-S_{B,L}\|_{2\mid B^c}\le\|S_B\|_{2\mid B^c}\le C L^{3/2}$。先在每室条件积分再对室外磁积用 Hölder。当 $L^3\le A_R$ 时，对任意上述 $h$ 与所有墙相位一致有
$$
 R\,|\mathbb E[(S-S_L)P]|\le C_{n,\mathbf f}\,R L^{9/2}/\chi_R .       \tag{5}
$$
确切地，每室至少两条命中腿支付 $(L^3/A_R)^2$，余下的命中只另付固定常数，再乘 $C L^{3/2}$ 和 $O((R/L)^3)$ 个室。原模型 $\chi_R\ge cR^{4/3}$，故取 $L=\lfloor R^{1/18}\rfloor$ 时 (5) 为 $O(R^{-1/12})$，(1) 为 $O(R^{3-1/18})$。结合原接触式，此同一局部原力保留任意固定磁阶的全部平移接触。应变与原磁窗严格分开时，各室的零命中仍给零；力按位移 $h$ 插入，尚未将力改为只按 $\operatorname{sym}\nabla h$ 插入的源外通量。

## 原力中的体积方差及其磁读数

已有[单站计算][force]给 $J_x$ 的二、四、六自旋展开。取六点星 $T_x=\{x,x+e_\nu,x\pm e_i,x\pm e_j\}$，$i,j\ne\nu$ 互异。该星仅在 $J_x$ 的正朝向出现，系数 $b_\beta=\cosh^4(2\beta_c)\tanh^4(2\beta_c)/4>0$。确实当纵向差非零时，两纵向邻自旋之和为零，$1/(1-m_x^2)=\cosh^2(\beta_c\sum_{z=x\pm e_i,x\pm e_j}\sigma_z)$；取四个横向自旋的最高项即得。星中唯一度五的格点是 $x$，负朝向与其不同。

令 $p_x(\zeta\mid T_x^c)$ 为原 Gibbs 条件概率，定义有界局部读数
$$
 Y_x=\frac{2^{-6}\prod_{u\in T_x}\sigma_u}
               {p_x(\sigma_{T_x}\mid T_x^c)}.
$$
此函数只依赖该星及其外部邻居。对任意自旋字符，给定 $T_x^c$ 后插入 $Y_x$ 即在均匀六点律下提取包含全部六站的系数。因此
$$
 \mathbb E[Y_x\mid T_x^c]=0,\qquad \mathbb E[Y_x S(h)]=b_\beta h_x .
 \tag{6}
$$
隔开固定格距的 $Y_x$ 两两正交；有限能量给 $\sup_x\mathbb E Y_x^2\le C$。若 $|h_x|$ 在一个正体积宏观区中有统一正下界，从区内稀疏选取 $cR^3$ 个星，用 Bessel 不等式得到 $\operatorname{Var} S(h)\ge c_h R^3$。同一论证说明任何只读该区域外自旋的软硬墙函数 $A$ 都满足 $\mathbb E[(S(h)-A)^2]\ge c_hR^3$。原态这里有严格体积阶的内部噪声。

对于普通外磁积，(6) 的同一个证人却须由至少六条磁腿各击中星中的一个不同格点才产生读数。因此 $n<6$ 时 $\mathbb E[Y_xP]=0$；一般 $n$ 时用 $6$ 次点权 $O(A_R^{-1})$ 和其余室外磁腿的固定矩即得 $|\mathbb E[Y_xP]|\le C_{n,\mathbf f}A_R^{-6}$。每个 $Y_x$ 有界直接允许同星多次命中。式 (1) 与 (5) 将这里可见的体积噪声在同一原临界律内一并降到次体积阶，同时保留真实普通磁读数。要继续提取源外的可加局部张量，尚须把保留的室内一次磁函数与不同格室的面通量联系起来。

[force]: https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md

## 一枚内磁窗为何还需要室内一次通道

在一边长为偶数 $L$ 的单室 $B=\{1,\ldots,L\}^3$ 中取 $h=1$，仍在同一原律测量。取非负内窗 $f$，支撑距各面有缓冲，关于中面 $x_\nu=(L+1)/2$ 对称；例如在格室中心取光滑径向球窗。外邻边界取定构形 $\eta_z=+1$ 当 $z_\nu>L/2$，其余取 $-1$。反射与整体翻转的合成置换保持此边界，因而 $\mathbb E[X_R(f)\mid\eta]=0$，在 $-\eta$ 下亦同。写 $p=\mathbb P(\eta)=\mathbb P(-\eta)>0$，以实际的有号外门 $G=(1_{\eta}-1_{-\eta})/(2p)$ 读这两种边界。对**任意**边界函数 $A$，有 $\mathbb E[A X_R(f)G]=0$，但
$$
 \mathbb E[S_B X_R(f)G]=\mathbb E[S_{B,L} X_R(f)G]
 =A_R^{-1}\sum_y f(y/R)\,\mathbb E[D_\nu\sigma_y\mid\eta]
 \ \ge\ A_R^{-1}e^{-C_\beta L}\sum_y f(y/R)>0 .                       \tag{7}
$$
第一式由给界后一次投影的精确性，第二式用 $G$ 的反号及 $J_x$ 的翻转偶性。

为证下界，比较 $m(y)=\mathbb E[\sigma_y\mid\eta]$ 与 $m(y+e_\nu)$。在 $B\cap(B-e_\nu)$ 上比较原室和朝负 $\nu$ 移一格的室。条件于重合区域之外各自所余的那一层：下端原室边界固定负，移动室任意；上端移动室边界固定正，原室任意。侧壁的阶梯向下移了一格，故移动室的侧壁值也逐点较大。两套边界始终有序，在任一切向侧壁的第 $L/2$ 层还有一处确定的严格差值。对每对给定边界取 FKG 单调耦合。从这个严格差的外邻沿重合区域内一条至多 $3L+O(1)$ 步的简单格路，依次用同一个均匀随机数对两个系统热浴更新。每一步均保持各自 Gibbs 边缘与两构形的次序；上一步有差时本步的单站正号概率差至少为一个只依赖 $\beta$ 的严格正常数（两个有序邻居和差至少为 $2$）。故路径末点的均值差至少 $e^{-C_\beta L}$，远层的任意给定值不会改变此界。应用于内窗内的相邻点，得 (7)。这个检验的一腿是通常内磁窗，外门是读整张边界的铁磁原律事件，归一代价可达 $e^{C L^2}$；它没有把两个固定阶的远磁窗相对任一边界乘子也判为不匹配。
