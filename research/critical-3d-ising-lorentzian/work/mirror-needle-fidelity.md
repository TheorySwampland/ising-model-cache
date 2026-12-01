# 有限切向带中相隔两楔的完整量子互信息

取三维原模型的精确临界温度，原时间为 $t$，截面上法向为 $x$，切向为 $y$。在 $y=1,\ldots,L$ 取真实自由外边界，在 $x$ 取无限带。令 $A,B$ 是任意深的两个有限原空间柱区间，均含全部 $L$ 个切向站，二者之间空出 $n\ge1$ 条完整柱。$\rho=\rho_{AB}$ 是原时间转移真空在 $A\cup B$ 上的全部量子态，$\tau=\rho_A\otimes\rho_B$。写 $q(j)=\langle\sigma_0\sigma_{j e_1}\rangle$ 为全三维原临界轴向二点。用下文的绝对几何常数 $C_0$ 选一个 $r_L\ge2$，使
$$
                    C_0 L r_L q(\lfloor r_L/2\rfloor)\le1/4 .
\tag{1}
$$
存在与 $n,L$ 和两侧深度无关的正 $C,c$，使
$$
 \begin{split}
 \|\rho-\tau\|_1&\le C\exp(C L-c\,n/r_L),\\
 -2\log\|\sqrt{\rho}\sqrt{\tau}\|_1
     &\le I(A:B)\le C\exp(C L-c\,n/r_L).
 \end{split}
\tag{2}
$$
在 $n\ge C_*r_L[L+\log(2+n)]$ 时，两项信息都至多 $C/n$，因而单位割线也至多 $C/n$。取所有有限测量的上确界，左右区间均可任意趋近完整半无限楔。缓冲没有交给测量者；这里保留每个原空间自旋的全部矩阵代数。

(1) 在原临界无条件有解，因为 $r q(r)\to0$。若另有 $q(r)=r^{-p}\ell(r)$、$p>1$、$\ell$ 正慢变，可选 $r_L\le C_\eta(1+L)^{1/(p-1)+\eta}$ 对每个 $\eta>0$ 成立。自由切向边界参与 (1)，(2) 描述针状长带中间的缝。把同样的针状区域放进一张宽的无限平面，会改变原态及横向转移谱；本结果没有给固定宏观形状双锥的互信息上盖。[原临界伸缩对数二点上界](stretched-infrared-bound.md) · [一般形状中有缓冲的条件恢复](mirror-gap-readout.md)

## 两条半圆的 Schmidt 截断控制任意长度的整柱区间

先把 $x$ 闭合为 $2W$ 周。在 $t$ 两侧各放 $N\ge1$ 层，所有外时面的空间键取半耦合。中央真实量子向量是 $v_N=T_{\rm raw}^{\,N}\mathbf1$ 归一化所得。任一 $W$ 柱半圆 $X$ 两端均在镜面上，对两枚交界处的全部割键作正展开，$v_N(a,\vartheta b)$ 为半正定矩阵。半转 $(x,t)\mapsto(\vartheta x,-t)$ 无不动顶点；在时间零的两处镜键都分成可互换的半耦合平行键。删去半转商的零时顶点就使覆盖平凡。因此自由矩形的清除证明原样给
$$
 S_{1/2}(X)\le\sum_{u\in X}G_{2W,L,N}((u,0),(\vartheta u,0))
                  \le B L,\qquad
 B=2\sum_{j\ge1}q(2j-1)<\infty .
\tag{3}
$$
为得第二步，在固定有限 $L,N$ 时沿 $x$ 反复展开二倍周期。若 $u$ 到第一道切线的柱序为 $1\le d\le W$，二点上界是 $\sum_{a\in\mathbb Z}q(|2d-1+2Wa|)$。展开余项由固定截面的有限正转移指数收敛控制，再由自由直管的 GKS 上盖以全格二点。对 $d$ 求和计遍所有有号奇整数一次。两个镜面的半阶熵因而有同一个与 $W,N$ 无关的预算。[半转及真二覆盖清除](spatial-replica-twist.md#笔直空间镜切的-von-neumann-周长律) · [周期二点的逐次二覆盖展开，式 (6)、(7)](film-pressure-bound.md#在原轴向磁腿上支付降温积分)

取任意长度 $k\le W$ 的整柱区间 $D$。选两枚长 $W$ 的半圆 $X,Y$，使 $X\cup Y$ 的补正好等于 $D$。记 $U=X\cap Y,V=X\setminus Y,Z=Y\setminus X$。各自在 $X=UV$ 及 $Y=UZ$ 上取边际密度矩阵前 $r$ 个本征值的投影 $P,Q$。各自漏重至多 $\epsilon=e^{BL}/r$，因为降序排列的 $\lambda_i$ 满足 $\sum_i\sqrt{\lambda_i}\le e^{BL/2}$ 和 $\sum_{i>r}\lambda_i\le(\sum_i\sqrt{\lambda_i})^2/r$。秩超出原维数时直接取恒等。将两投影延为 $UVZ$ 上的算子，令 $R=PQP$，则 $0\le R\le1$ 且
$$
 \operatorname{Tr}_{UVZ} R
   =\operatorname{Tr}_U[(\operatorname{Tr}_V P)(\operatorname{Tr}_Z Q)]
   \le r^2 .
$$
对归一纯向量 $\psi$，有 $\|(1-Q)P\psi\|\le2\sqrt{\epsilon}$，故 $\langle R\rangle\ge1-5\epsilon$。$R\ge1/2$ 的谱空间维数至多 $2r^2$，而 $\rho_{UVZ}$ 在其外漏重至多 $10\epsilon$。纯性使补集 $D$ 有相同的非零谱。故对任一区间 $D$，任何 $0<\epsilon<1$，均有
$$
   \sum_{i>d_\epsilon}\lambda_i(\rho_D)\le10\epsilon,\qquad
   d_\epsilon=2\lceil e^{BL}/\epsilon\rceil^2 .
\tag{4}
$$
$P,Q$ 在交区可以不交换。上式仅在有限真实纯向量上使用了 Schmidt 对偶。固定 $D$ 后先送 $W\to\infty$ 再送 $N\to\infty$，(4) 保留。各有限矩阵的局部收敛可由下文相邻两时层的精确表示取得。自由带的临界局部态唯一，例如有限域的正负边界影响由加入缺失铁磁键、补全为三维正边界盒后的中心正磁化上盖，后者趋零。沿切向自由外缘不施外场。

写 $D_0=\lceil C e^{2BL}\rceil$，(4) 给在 $2^jD_0$ 名之后漏重 $C2^{-j/2}$。在下一份二幂区间上用凹性求 $\alpha$ 次幂和，至多 $(2^jD_0)^{1-\alpha}(C2^{-j/2})^\alpha$。于是对每个 $2/3<\alpha<1$，
$$
                    S_\alpha(D)\le 2 B L+C_\alpha .
\tag{5}
$$
这也给任意区间的通常 von Neumann 熵周长律，包括长度远超过带宽的情形；无限带逐柱熵密度为零。

## 横向转移在全部微观可观测量上的谱隙

固定有限 $L,N$ 并先取 $x$ 无限。以任一站 $z$ 为心，在 $(x,t)$ 取方半径 $r_L$、在 $y$ 取整宽，遇真实时间外面就截断。可能的出界只在 $(x,t)$ 的四个面，共 $O(L r_L)$ 个站；每个出界站与 $z$ 的自由二点由 GKS 及轴向单调至多 $q(\lfloor r_L/2\rfloor)$。Simon–Lieb 的分离集不等式将通往盒外目标的二点上盖为出口上两段二点的乘积之和。由 (1) 每轮付 $1/4$，法向到目标的最小距离每轮至多缩短 $r_L+1$。迭代给
$$
 G_{L,N}(z,z')\le C\exp[-c|x(z)-x(z')|/r_L] .
\tag{6}
$$
该式对有限时间外边界的位置统一。[Lieb 的分离集不等式](https://doi.org/10.1007/978-3-642-55925-9_8)

沿 $x$ 的整列经典转移是有限维可逆 Markov 核 $P_x$，Perron 特征值为一。对任一列内实函数 $f$，取 $h=\sum_i a_i\sigma_i$，系数足够大使 $h\pm f$ 均增。两端的四种 FKG 不等式相加相减，得到
$$
               |\operatorname{Cov}(f_0,f_j)|
                   \le \operatorname{Cov}(h_0,h_j) .
$$
对每个固定 $L,N,f$，右式按 (6) 以 $C_f e^{-cj/r_L}$ 衰减。将 $f$ 取作任一非常数实本征函数，送 $j\to\infty$，得整个均值零谱的模均至多 $e^{-c/r_L}$。这里允许 $C_f$ 随原时间厚度和函数而变；谱隙下界的常数不随它们变。

## 任一侧真量子操作的反射范数

设原零时算子 $O$ 的支撑为 $A$。在均匀长圆周的中央时层 $s$ 及其上层 $s'$ 引入
$$
             f_O(s,s')=(O T_{\rm raw})(s,s')/T_{\rm raw}(s,s').
$$
在宽带上仍是有限支撑测试，只需 $A$、零时的最近邻和上层的 $A$。对有限柱纯向量，这一量的均值恰是 $\langle O\rangle$。两支撑没有共端键时，各项翻转的键权比相乘，于是 $f_{O_1O_2}=f_{O_1}f_{O_2}$。这些恒等式随 $W\to\infty$ 保留。

若 $A$ 截止于 $x=a-1$，设 $\xi_a$ 是横向转移的整个 $(y,t)$ 列，$g_A(\xi_a)=E[f_O\mid \xi_a]$。关于顶点面 $x=a$ 反射为 $\vartheta_a$，左右在给定 $\xi_a$ 后独立，条件律互为镜像。因而
$$
 \|g_A\|_2^2
    =E[\overline{\vartheta_a f_O}\,f_O]
    =\langle(\vartheta_a\overline O)\,O\rangle
    \le\|O\|^2 .
\tag{7}
$$
上横线取真实自旋基逐项共轭。物理支撑同镜像之间留着完整一柱，乘积恒等式因而成立；$\|f_O\|_\infty$ 本身可以随支撑维数增加。在另一侧取同样的 $g_B$。这两道靠近的顶点反射面相距 $n-1$。Markov 性、均值零横向谱界及 (7) 给任意两侧矩阵
$$
   |\operatorname{Tr}[(\rho-\tau)(O_A\otimes O_B)]|
       \le e^{-c(n-1)/r_L}\|O_A\|\|O_B\|.
\tag{8}
$$
(7)–(8) 先对有限原时间证明，常数对 $N$ 一致，故同样适用于无限带真空。

## 量子迹距离、模能与可操作保真度

用 (4) 在 $A$ 取维 $d_\epsilon$ 的投影。两态的 $A$ 边际相同，故各自同压缩态的迹距离至多 $2\sqrt{10\epsilon}$，由其纯化的截断直接得到。对任意算子范数至多一的 $AB$ 联合测试，其压缩在 $A$ 的矩阵单位分解只有 $d_\epsilon^2$ 项，每项在 $B$ 的块算子范数至多一。对每项用 (8) 得
$$
 \|\rho-\tau\|_1
 \le 4\sqrt{10\epsilon}+d_\epsilon^2 e^{-c(n-1)/r_L}.
$$
取 $\epsilon=\exp[-c(n-1)/(8r_L)]$（$n=1$ 用平凡的迹距离上盖），得 (2) 第一式。

通常相对熵在小本征值处还需单独控制。两个局部投影相乘的秩至多 $d_\epsilon^2$，在 $\rho,\tau$ 的各自漏重均至多 $20\epsilon$。因此这两份**联合**谱在秩 $2^jD_1$ 后的剩余质量至多 $C2^{-j/4}$，$D_1=\lceil C e^{4BL}\rceil$。按 (5) 同样的二幂求和，对任意 $4/5<\alpha<1$ 得 $\operatorname{Tr}\rho^\alpha+\operatorname{Tr}\tau^\alpha\le C_\alpha D_1^{1-\alpha}$。将两谱按降序列成 $\lambda_i,\mu_i$，有 $\sum_i|\lambda_i-\mu_i|\le\|\rho-\tau\|_1$。对 $s=(1+\alpha)/2$，$|x\log x-y\log y|\le C_s|x-y|^s$。在 $\alpha$ 次幂和与一次幂和中间用 Hölder，得到
$$
 I(A:B)=S(\tau)-S(\rho)
       \le C_s(\operatorname{Tr}\rho^\alpha+\operatorname{Tr}\tau^\alpha)^{1/2}
                     \|\rho-\tau\|_1^{1/2}.
$$
这给 (2) 第二式的互信息上盖。根保真度的 $-2\log$ 是夹心阶数 $1/2$ 的相对熵，受通常相对熵上盖。若对这两个真实自旋楔分别施任意物理读出或端内译码，数据处理仍保留同一上界。

## 一端只读有限寄存器时的热谱界

对任一局部量子通道把全部 $A$ 译码成 $d$ 维寄存器 $Q$，保留 $B$ 的全部量子态。$n\ge2$ 时有不含 $e^{CL}$ 的上盖
$$
 I(Q:B)\le \widetilde D_2(\rho_{QB}\,\|\,\rho_Q\otimes\rho_B)
        \le \log[1+(d^2-1)e^{-2c(n-2)/r_L}].
 \tag{9}
$$
若 $Q$ 只报告 $d$ 个经典结果，则 $d^2-1$ 可换成 $d-1$，另一端仍可保留量子态。特别对于任意一枚二元实验，$n\ge C r_L\log(2+n)$ 即给费用 $O(1/n)$，常数与切向格长及两楔深度无关。

为保留小本征值的规范，在 (7) 的顶点面向缓冲内再移半格，对应键反射 $\theta$。取 $A$ 截止在 $0$、$B$ 始于 $n+1$。$g_A,g_B$ 分别在第 $1,n$ 列，原平稳经典列核 $P_x$ 半正定，因为横向转移由正对角阵夹一份 $\exp(J\sigma\sigma')$ 的张量积所得。关于 $x=3/2$ 的反射给 $\langle g_A,P_xg_A\rangle=\langle(\theta\overline O)O\rangle$。在有限空间圆周先取与此反射对应的整半圆 $X$；其真实 Schmidt 矩阵 $V=\sqrt{\rho_X}$ 半正定。因此
$$
 \langle(\theta\overline O)O\rangle
    =\operatorname{Tr}[\sqrt{\rho_X}(O\otimes1)\sqrt{\rho_X}(O^\dagger\otimes1)]
    \le \operatorname{Tr}[\sqrt{\rho_A}O\sqrt{\rho_A}O^\dagger]
    =:w_{\rho_A}(O)^2 .
$$
不等式对未读的 $X\setminus A$ 作酉平均，使用 $M\mapsto\operatorname{Tr}(\sqrt M Z\sqrt M Z^\dagger)$ 的凹性。圆周长趋无穷后得到 $\|P_x^{1/2}g_A\|_2\le w_{\rho_A}(O)$，另一端亦然。对任意局部量子通道 $\mathcal C$，还有 $w_\rho(\mathcal C^*(O))\le w_{\mathcal C(\rho)}(O)$：先作 Stinespring 等距，把 $O$ 延为输出乘环境恒等，再作同一酉平均。[Lieb 的迹凹性定理](https://www.sciencedirect.com/science/article/pii/000187087390011X)

去掉两端常数方向后，真实连通期望恰由 $P_x^{1/2}g_A$、$P_x^{1/2}g_B$ 与中间 $P_x^{n-2}$ 配对。故在各自模范数 $w$ 中，整个连通双线性型的最大奇异值至多 $\theta_n=e^{-c(n-2)/r_L}$。具体写 $\tau_Q=\rho_Q\otimes\rho_B$、$K=\tau_Q^{-1/4}(\rho_{QB}-\tau_Q)\tau_Q^{-1/4}$，逆在边际支撑中取。以各物理算子的 $\rho_i^{1/4}O\rho_i^{1/4}$ 为 Hilbert–Schmidt 坐标，$K$ 在两端算子空间之间的全部奇异值都至多 $\theta_n$，在边际常数方向上为零。有限原时间时每个奇异值还逐个至多居中列转移 $P_x^{n-2}$ 的对应奇异值，因为两侧映射都是收缩。最后 $K$ 的非零算子 Schmidt 秩至多 $d^2-1$，经典 $Q$ 仅占对角子空间，故此时至多 $d-1$。由 $\operatorname{Tr}(K\sqrt{\tau_Q})=0$，
$$
 \exp\widetilde D_2(\rho_{QB}\,\|\,\tau_Q)
    =\|\sqrt{\tau_Q}+K\|_{\rm HS}^2
    =1+\|K\|_{\rm HS}^2\le 1+(d^2-1)\theta_n^2 .
$$
此估计适用于原真空极限；也可直接先传每个真实双线性型及其两端模范数，再在极限边际的支撑上白化。固定维译码的谱费用由此不再支付所有微观量子态的有效秩。
