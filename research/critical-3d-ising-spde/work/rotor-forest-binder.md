# 保方差链的磁簇、协同磁化与宏观穿越

2026-11-30，作者推导。给定原有限自由 Ising 图和非负探针 $Y=\sum_i a_i\sigma_i$，按其真实方差归一到一。保方差的两键观测给出一份有限记录 $T$，条件于它后，全部原站构成一条正 Ising 链，且 $E_T Y^2=1$。沿该链以 $\tanh J_e$ 独立开键，只公开所成分簇，原自旋正是在这些簇上独立赋公平符号。在这份特定的无色几何上，簇磁化质量四次和的期望与原 Binder 缺口 $d=3-\mu Y^4$ 双边同阶。由此，即使得到全部几何再自适应读取 $k$ 枚真自旋，也只能解释至多 $C\sqrt{kd}$ 的原磁化方差。若 $d\to0$，链的前缀磁化在其方差时钟上还必须趋于标准布朗运动。[保方差的原热浴报告、链与等长窗](rotor-forest-step.md)

## 树上四枚根的谱比较

先固定任意有限零场铁磁森林 $T$。每条边的传递率为 $\theta_e=\tanh J_e$，同一分量两点的 $G^T_{ij}$ 等于唯一路径的传递率积，跨分量取零。可允许 $\theta_e=0,1$。写 $d_T=3-E_TY^4$，在本节均取 $E_TY^2=1$。对四个标号位置 $i,j,k,l$，分别按三种配对求两条二点的乘积 $p_1,p_2,p_3$。树上最大的那个等于四点矩 $M$，其余两个相等，记为 $b$。确实，枝上自旋乘积变量彼此独立，$M$ 为切下奇数个标号的边上各 $\theta_e$ 的积。最小子树的中间连接段分开两对标号，另两种配对各把该段多走两次。分叉点重合、中段长零及根重合也满足这项计算。不同分量间若有奇数个标号，则各项都为零。故负四阶连通量为 $2b$。

令 $P_{ij}=a_i a_jG^T_{ij}$，这是有序磁端对的概率。记 $S_{ij}=\sqrt{P_{ij}}$。$S$ 是把每条边换为传递率 $\sqrt{\theta_e}$ 后的正半定二点矩阵，再乘以两侧对角权 $\sqrt{a_i}$，且 $\operatorname{tr}S^2=1$。对两种固定但不同的配对，四个端点的概率分别为 $P_{ij}P_{kl}$ 和 $P_{ik}P_{jl}$。其共同质量和 Hellinger 亲和度分别为

$$
  1-\|P_{ij}P_{kl}-P_{ik}P_{jl}\|_{\rm TV}=d_T/2,
  \qquad \sum_{i,j,k,l}\sqrt{P_{ij}P_{kl}P_{ik}P_{jl}}
                         =\operatorname{tr}S^4 .                       \tag{1}
$$

第一式用任意两种配对的最小值都等于 $a_i a_j a_k a_l b$。因而 $d_T\to0$ 等价于 $\|S\|_{\rm op}\to0$。一向由 $d_T/2\le\operatorname{tr}S^4\le\|S\|_{\rm op}^2$，另一向由总变差与亲和度的不等式 $\operatorname{tr}S^4\le\sqrt{1-(1-d_T/2)^2}$ 和 $\|S\|_{\rm op}^4\le\operatorname{tr}S^4$。

给定 $T$，独立以 $\theta_e$ 开各边。在所得分簇 $\mathcal P$ 中记 $m_C=\sum_{i\in C} a_i,\ V=\sum_Cm_C^2,\ L=\sum_Cm_C^4$。用公平独立簇色还原自旋的二点及所有偶矩都正确，也可沿树先抽父点，开边继承父符号，闭边抽新公平符号。四根全连通的概率是在最小子树上各 $\theta_e$ 的积，即 $\sqrt{M b}$。三组不同配对的几何均值分别为 $\sqrt{M b},\sqrt{M b},b$。交换端点标号后其积分相等，于是

$$
 3\operatorname{tr}S^4=2E_T L+d_T/2,\qquad
 \operatorname{tr}S^4=d_T/2+\operatorname{Var}_T V.                    \tag{2}
$$

后式还用了簇着色的 $E_TV=1$ 及 $d_T=2E_TL-3\operatorname{Var}_TV$。对一般树即有 $d_T/2\le E_T L\le\sqrt{(3-d_T)d_T/2}$，最后对 $\sqrt{M b}$ 的积分用 Schwarz。树上的磁源三阶热响应还可直接按真实边及两个侧磁源写成正和。[树消息及原二点平方的容量 (4a)](overlap-time-curvature.md)

## 开链后的簇质量为原缺口的一次幂

在 Hamilton 链次序上取 $s_{j+1}-s_j=-\log\theta_j$。零传递处另开一个独立链段并重新编号，传递一的两站放在同一位置。令 $b_k=\sum_{s_i\in[k,k+1)}a_i$，有多个段时 $k$ 同时含段标，核只作用于同段。四个同段根按热时排序 $s_1\le s_2\le s_3\le s_4$，其全连概率为 $e^{-(s_4-s_1)}$，$b$ 的值为 $e^{-(s_4-s_1)-(s_3-s_2)}$。两者按四份 $a$ 积分，都与 $\sum_k b_k^4$ 同阶。下界只取同一单位窗，上界用 $C e^{-(k_4-k_1)}$，对有序三个窗口差求和并用 Hölder。这就把 (2) 加强为

$$
  d/2\le E_{T,\mathcal P} L\le C d,\qquad
  \operatorname{Var}_{T,\mathcal P}V
      =\tfrac13(2 E_{T,\mathcal P}L-d)\le C d .                        \tag{3}
$$

这里使用 $E d_T=d$ 和 $E[V\mid T]=1$，无下标 $E$ 包含全部几何和已提及的热变量。全程磁压的停止时估计还给 $P(d_T\le\epsilon d)\le\epsilon^{-1}\exp[-1/(2\epsilon)+\epsilon/2]$，因此极小的条件缺口只发生在受控的少数记录中。原图的 $\mu(\sigma_i\sigma_j)=P(i,j\text{ 在同一簇})$ 也逐点精确成立。这里的簇由原自旋的保方差报告和链上的独立开键获得，其分布随所保磁源及选键规则改变。[全时缺口下尾 (5)](rotor-forest-response.md)

给出 $T,\mathcal P$ 后再让观察者读取至多 $k$ 枚实际自旋，可根据全部过往结果选择位置，也可另加独立随机数。每次首次询问一簇时，磁化条件均值增加该簇的质量乘新公平符号；重复询问无增量。由鞅等距及逐样本的 Cauchy 不等式，

$$
 \operatorname{Var}E[Y\mid T,\mathcal P,\text{这些读数}]
       =E\sum_{C\ \text{被揭示}}m_C^2
       \le E\sqrt{kL}\le C\sqrt{kd}.                                  \tag{4}
$$

因此即便在无色几何已全知时，希望解释固定比例方差仍至少需 $c/d$ 次磁性查询。对于 $|f_i|\le a_i$ 的测试，任何簇的有符号质量的绝对值都不超过 $m_C$，同一查询上界也成立。

同一实验也限制原磁化平方及其热浴未来。记 $\mathcal D_k$ 为全部几何、查询用的独立随机数及这 $k$ 次结果。让原自旋在初始读数后运行原速率一单点热浴，并记 $Y(u)$ 为物理时刻 $u$ 的磁化。对原宏观探针，在足够大的自由盒有

$$
 \operatorname{Var}E[Y(0)^2\mid\mathcal D_k]\le C(k+1)d,\qquad
 \operatorname{Var}E[Y(u)^2\mid\mathcal D_k]
                        \le C\big[(k+1)d+u/\chi_R\big].                \tag{4a}
$$

设 $Z_j$ 是读完第 $j$ 次后已知的磁化和，$A_j$ 为已揭簇的平方质量和，$A_k\le\sqrt{kL}$。终点的磁化平方条件均值是 $V+Z_k^2-A_k$。给定几何，$Z_j^2-A_j$ 是中心鞅，其非零增量在首次揭出质量 $m$、颜色 $\xi$ 的簇时恰为 $2Z_{j-1}m\xi$。鞅等距给其末时方差至多 $4\sqrt{kL}\,E[\max_j Z_j^2\mid\mathcal P,T]$。Doob 与 (4) 的条件计算给后一个期望至多 $4\sqrt{kL}$，故此方差至多 $16kL$。再用 (3)。对于原热浴，$Y^2$ 的 Dirichlet 能量至多 $C\sum_i a_i^2\le C/\chi_R$，因为第 $i$ 点实际变号时增量是 $-4a_i\sigma_i(Y-a_i\sigma_i)$。用平稳谱界 $E|Y(u)^2-Y(0)^2|^2\le 2u\mathcal E(Y^2,Y^2)$ 及条件期望的收缩性即得第二式。[原方差归一与格点权](spatial-field-screen.md)

几何给定后的标量磁化本身也有定量的高斯逼近。由 (3) 对 $V<1/2$ 用 Chebyshev，对其余几何向独立簇色应用 Berry–Esseen 不等式，得到

$$
 E\sup_z\left|P(Y\le z\mid T,\mathcal P)-\Phi(z)\right|\le C\sqrt d .
 \tag{4b}
$$

事实上，给定几何后与 $N(0,V)$ 比较的误差至多 $C\sum m_C^3/V^{3/2}\le C\sqrt{L}/V$，变更高斯方差的期望误差以 $E|V-1|$ 控制。

另一种接收器可以遍历全部真自旋，但每次只在一窗内计算，再将各窗的输出相加。给定几何后任意选定一族簇子集 $S$，允许各子集任意重叠；用 $\mathcal H$ 记由任意几何函数、以及任意单个 $S$ 内簇色函数（可依赖几何）生成的闭线性空间。令 $\Gamma$ 是能同时出现在某个 $S$ 内的不同簇的无向边集。此时平方磁化在 $\mathcal H$ 中的最优解释方差精确为

$$
 \operatorname{Var}(\operatorname{Proj}_{\mathcal H}Y^2)
     =\operatorname{Var}V+4E\sum_{\{C,C'\}\in\Gamma}m_C^2m_{C'}^2
     \le C_0(1+\Delta)d,\qquad \max_C\deg_\Gamma C\le\Delta .           \tag{4c}
$$

给定几何，$Y^2-V=2\sum_{C<C'}m_Cm_{C'}\xi_C\xi_{C'}$。不同的颜色单项式彼此正交。一个二阶单项式能进入 $\mathcal H$ 当且仅当其两簇同在一窗，此时可把该项单独输出。最后对 $m_C^2m_{C'}^2$ 用 $(m_C^4+m_{C'}^4)/2$ 并应用 (3)。例如读取每一个连续 $l$ 簇的窗口、允许所有窗分别使用任意有界非线性函数再作加法，也只有 $\Delta\le 2(l-1)$。对原热浴的 $Y(u)^2$，同一正交投影利用 (4a) 的物理时间能量估计，解释方差至多 $C[(1+\Delta)d+u/\chi_R]$。

## 同一真实分簇上的多份磁化

在这份 $\mathcal P$ 上给每个复制顶点独立设置簇色 $\xi_C^a$，可设一个参照顶点色恒为一。定义 $B_{ab}=\sum_C m_C\xi_C^a\xi_C^b$。每条不同顶点之间的边都具有完整的原自旋边际。不同边的条件协方差为零，每条边的条件方差为 $V$。三个不同顶点的三角以及四个不同顶点的环给

$$
 T_3=E[B_{12}B_{23}B_{31}]=E\sum_C m_C^3\le C\sqrt d,\qquad
 T_4=E[B_{12}B_{23}B_{34}B_{41}]=EL\asymp d .                         \tag{5}
$$

在一个简单环上，只有所有边都取同一簇，或会使某个独立簇色出现奇数次的项。后者的平均为零。三角上界用 $\sum m_C^3\le\sqrt{VL}$、$EV=1$ 与 (3)。这个测量协议使四边环与原单层缺口双向同阶。一般匹配键仪器有一份额外的后验四阶张量及方差补偿。[一般匹配仪器的四阶等式 (3)](radial-replica-tensor.md)

定量地，固定有限条不同边，写 $B$ 为其磁化向量，$Z$ 为对应的独立标准高斯向量。对各阶导数有界的光滑 $f$ 有

$$
 |Ef(B)-Ef(Z)|\le C_f(\sqrt d+d).
 \qquad\text{若选取的边图没有三角，则上界为 }C_f d .                  \tag{6}
$$

给定分簇，不同簇贡献独立，同簇的边乘积向量中心化、协方差为单位矩阵。将各簇逐一换成独立的同条件协方差高斯，以三阶 Taylor 余项支付 $C_f\sum m_C^3$。边图无三角时，其任意三条带重复标号的边的乘积至少含一枚奇数次的顶点，故三阶联合矩全为零，可以用四阶余项 $C_f L$。换完后的向量为 $\sqrt V Z$。函数 $v\mapsto E f(\sqrt v Z)$ 的二阶导数由四阶空间导数一致控制至 $v=0$，在 $v=1$ 展开，用 $EV=1$ 及 (3) 的方差界即得结论。故在这份保方差链所生成的副本协议中，$d\to0$ 迫使全部固定复制边共同高斯化。

复制边可以在不同位置接受自适应的查询。给观察者整份几何，每次在任选的物理站读取一对复制顶点的符号乘积。对每个簇 $C$，在复制顶点上以已经询问的边作图 $\Gamma_C$。给定全部查询记录，两个复制顶点 $a,b$ 在 $\Gamma_C$ 接通时，目标簇色 $\xi_C^a\xi_C^b$ 由路径上的真实报告确定。未接通时它仍为公平符号。确实，对任何给定的完整查询历史和公开随机数，剩下的条件只是各个簇上报出的相对符号。每个未与参照顶点相连的图分量保留一枚独立的整体翻色。因此 $B_{ab}$ 的条件均值是所有已接通簇的带符号质量之和。首次使 $a,b$ 接通时，该簇的目标符号对已有历史公平。若所有允许的复制边使 $a,b$ 在复制图上的距离为 $g$，至多 $k$ 次查询给

$$
 \operatorname{Var} E[B_{ab}\mid\text{几何与报告}]
     =E\sum_{C:\,a\leftrightarrow b\text{ 于 }\Gamma_C}m_C^2
     \le C\sqrt{\lfloor k/g\rfloor d}.                                 \tag{6a}
$$

若两端在允许图上不能接通，左边精确为零。接通一个簇至少需 $g$ 枚报告，故 (4a) 的鞅证明对 $B_{ab}^2$ 同样适用，其上界为 $C(1+\lfloor k/g\rfloor)d$。这里允许不同簇及不同复制边的查询顺序彼此依赖。

对只依赖已知几何及独立随机数的预定查询表，给定几何后，每个簇上的复制符号独立公平。由 Abbe–Boix 定理 3.6，若第 $j$ 枚二元对称报告的可靠度是 $r_j$，两端解释量由每次查询独立以 $r_j^2$ 开通的连接概率 $p_C$ 上盖，重复报告视作平行边。乘回本题的簇磁质量平方并对几何平均，(6a) 左边至多为 $E\sum_Cm_C^2p_C$。若每个几何中的总平方可靠度至多 $B$，由此得到下式。[Abbe–Boix，定理 3.6](https://arxiv.org/pdf/1806.03227#page=6) · [旧稿的对称信道与揭示比较](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/overlap-path-information.md#symmetric-observation-is-dominated-by-perfect-reveal)

$$
 \operatorname{Var} E[B_{ab}\mid\text{几何与全部带噪报告}]
                           \le C\sqrt{Bd/g}.                            \tag{6b}
$$

这是因为给定几何的平均接通簇数至多 $B/g$，对这些簇的质量用 (4) 的 Schwarz 界即可。若报告为 $Z=\lambda X+N(0,1)$，其模长在两个真符号下同律。先给模长，剩下的符号通道可靠度为 $\tanh(\lambda|Z|)$，可用每次的 $E\tanh^2(\lambda|Z|)$ 计入预定总预算。式 (6b) 覆盖使用整份报告的任意非线性接收器。

## 两个空间磁窗之间的短热时穿越

令 $0\le u_i,v_i\le a_i$ 是两个分离的空间磁窗。设原交叉协方差 $c_0=\sum_{ij}u_i v_jG_{ij}$ 有固定正下界，$C_T=\sum_{ij}u_i v_jG^T_{ij}$。例如在严格二点记录中，原探针正平台里两枚体积为原窗固定比例、相距 $\delta R$ 的正子窗满足此条件。原分支二点的方差比较与极化给 $\operatorname{Var}C_T\le Cd$。具体地对 $u,v,u+v$ 分别用 $3\operatorname{Var}[E_TY(w)^2]=E d_T(w)-d_\mu(w)$，并以 $(2a)^{\otimes4}$ 控制四点正核。[保方差报告式 (3)](rotor-forest-step.md)

取充分大的固定整数 $l$。在每个独立链段数出第 $k$ 窗含正的 $u$ 质量且 $[k-l,k+l+1)$ 内出现正的 $v$ 质量的单位格，将总数记为 $M_T(l)$。则有绝对常数 $C$ 和只依 $l$ 的 $C_l$ 使

$$
 C_T\le C e^{-l/2}+C_l\sqrt{M_T(l)\,d_T},\qquad
 d\ge\frac{c(c_0)}{E M_T(l)} .                                         \tag{7}
$$

确实，时间窗距离大于 $l$ 的交叉配对以 $Ce^{-|k-k'|}$ 上盖，卷积和 Schwarz 用 $\sum b_k^2\le C$ 给第一项。近的配对至多为 $\sum_{k\text{ 被计数}} b_k\sum_{|j-k|\le l} b_j$。这些窗口贡献的平方和至多 $C_l\sum b_k^4\le C_l d_T$，再对计数的窗用 Schwarz。选 $l$ 使尾小于 $c_0/4$，用 $EC_T=c_0$、$E d_T=d$ 便得下界。若 $d\to0$，由 $\operatorname{Var} C_T\le Cd$，以概率 $1-O(d)$ 有 $M_T(l)\ge c_l/d_T$。从其 $k$ 中取每 $2l+2$ 个余数类中最多的一类，仍有至少固定比例的**互不相交**长度 $2l+1$ 的热窗，同时接触两枚相距宏观距离的原磁源。式 (7) 对预设起点及每种合法的选键规则均成立。控制某一规则的 $EM_T(l)$ 就能给原 Binder 一个下界，目前还没有使它沿无界尺度保持有界的规则。

## 两个磁端共同提供的记录信息

先抽取保方差报告 $T$，再按 (1) 的概率 $a_i a_j G^T_{ij}$ 抽根对 $(I,J)$。去掉 $T$ 后其分布精确为原二点权 $a_i a_j G_{ij}$。也可先独立按 $a/\sum a_i$ 抽两个端点并要求它们在上述无色分簇中接通，给定 $T$ 的接通概率恒为 $(\sum a_i)^{-2}$，所以该操作保留真实报告的边际。

在有限自由盒中，以自然对数计算互信息 $\mathsf I$，有

$$
 \mathsf I(I;J\mid T)\ge\log(1/d)-C .
 \tag{7a}
$$

确实，给定 $T$，用 $K,K'$ 分别记两端所在的单位热窗，指标包含独立链段编号。两根必在同段，窗口差的尾满足 $P(|K-K'|=l\mid T)\le C e^{-l}$。在窗上求和时只用 $\sum_k b_k b_{k+l}\le\sum_k b_k^2\le C$。给定 $K'$ 后，段号及带符号的窗差决定 $K$，故 $H(K\mid K',T)\le C$。可由窗差的统一一阶矩，和离散双侧指数分布作相对熵比较得到。再记 $\pi_k=P(K=k\mid T)$，则 $\pi_k\le C b_k\sum_j e^{-|k-j|}b_j$。Schwarz 和在 $\ell^4$ 上的卷积界给 $\sum\pi_k^2\le C\sum b_k^4\le C d_T$。固定 $T$ 后，$K$ 的 Shannon 熵至少为 $-\log\sum\pi_k^2$。对两端分别压成热窗用数据处理，然后对报告取期望和 Jensen，即得 (7a)。

在 $p_*<3/2$ 的严格记录上，令 $F=Ga$、$W=\operatorname{diag}(a_i/F_i)$ 限在正支撑。真实磁端的单点边际是 $a_i F_i$，所以相对于两个边际乘积的似然二阶矩为 $\operatorname{tr}(W^{1/2}GW^{1/2})^2$，这里指矩阵平方后取迹。此迹在这些记录上有统一上界。因此 $\mathsf I(I;J)\le C$，由互信息链式法则和两端对称性有

$$
 \mathsf I(T;(I,J))-2\mathsf I(T;I)
      =\mathsf I(I;J\mid T)-\mathsf I(I;J)
      \ge\log(1/d)-C .                                                  \tag{7b}
$$

还可给出这些信息的常数精度分解。固定一份叶，在指定的两窗 $K=k,K'=l$ 内，端点联合条件密度相对于各自按 $a_i/b_k,a_j/b_l$ 独立抽根的密度介于 $e^{-2}$ 与 $e^2$，因为两点在各自窗内移动只会使距离改变至多二。用实际 $(K,K')$ 边际再接两份独立窗内抽根，所得联合律与真实叶端点的正向相对熵至多二。故按 KL 链式法则及数据处理，叶内两实际端点的互信息介于两热窗的互信息及其加二之间。结合 $H(K\mid K',T)\le C$，有

$$
 \mathsf I(I;J\mid T)=E H(\pi_T)+O(1),\qquad
 2\mathsf I(T;I)=\log(R^3/\chi_R)-E H(\pi_T)+O(1) .                  \tag{7c}
$$

第二式在严格记录上使用实际两根联合报告的已知信息 $\mathsf I(T;(I,J))=\log(R^3/\chi_R)+O(1)$，其中 $\pi_T$ 是叶内热窗边际。由 (7b)，即使原来两个端点之间的信息有统一上界，当 $d\to0$ 时，联合报告两个物理格点仍须比两次单端报告额外揭示发散的链记录信息。若可选一种消元次序，在无界严格记录上给 (7b) 左端一个统一上界，便推出原缺口正下界。[原探针的平方迹界](vertical-response.md) · [联合两根的微观信息 (6)](rotor-forest-source.md)

## 按方差计时的实际前缀磁化

固定一份实现的 Hamilton 次序，令 $A_j=\sum_{k\ge j}a_kG^T_{jk}$，在断开的链段之间的 $G^T$ 为零。依次揭示真实自旋，令 $M_j=E_T[Y\mid\sigma_1,\ldots,\sigma_j]$，$M_0=0$。以 $\theta_0=0$ 约定首站，得到

$$
 M_j=\sum_{k<j}a_k\sigma_k+A_j\sigma_j,\qquad
 M_j-M_{j-1}=A_j(\sigma_j-\theta_{j-1}\sigma_{j-1}),\qquad
 v_j=E_T[(M_j-M_{j-1})^2\mid\sigma_1,\ldots,\sigma_{j-1}]
       =(1-\theta_{j-1}^2)A_j^2 .                                      \tag{8}
$$

各 $v_j$ 只由记录决定，和精确为一。$A_j\le C\max b_k\le C d_T^{1/4}$，因为向右的二点在各单位窗上指数下降。记 $s_j^V=\sum_{k\le j}v_k$，在这个时间上将实际前缀磁化 $H_j=\sum_{k\le j}a_k\sigma_k$ 作阶梯插值。遇到相同时间可取最后一个站，首点之前还可放 $H_0=0$。在任何 $d_T\to0$ 的一列确定分支上，

$$
                 (H^T(t))_{0\le t\le1}\Longrightarrow (W_t)_{0\le t\le1},
                     \qquad W\text{ 为标准布朗运动}.                    \tag{9}
$$

实际鞅跳幅至多 $2\max A_j$，可预报二次变差在上述时钟中与 $t$ 的误差至多 $\max v_j\to0$。故鞅泛函中心极限定理适用，且 $\sup_j|M_j-H_j|\le\max A_j$，给出 (9)。若原 $d\to0$，则 $d_T\to0$ 于记录概率，故条件路径律与布朗律的弱收敛距离也依记录概率趋零，允许再和记录的任意一致有界函数同时测试。这条时钟数的是随机链上已公开的磁化方差，空间路径及序列均由真实报告决定。[具有确定极限括号的鞅泛函极限定理](https://doi.org/10.1214/07-PS122)

式 (3)–(9) 约束了一个真实三维磁场在条件链、无色分簇和磁性揭示三个阶段的共同分布。尚待从可选的局部报告或原空间几何中得到足够强的穿越数上界，或直接证明某个短热窗以固定概率承载固定磁源质量。
