# 固定精度的指数时距报告

令 $B=\Gamma\times C_n$ 为自由横截面、正时间周期的精确临界原 Ising 膜，$C=\Gamma\times C_{2n}$ 为其二覆盖，$D_0=2\log Z_B-\log Z_C$。可以用一份真实底膜样本，在**固定观测时刻 $T=1$** 将剩余两膜压力压至 $|\Gamma|n^{-A}$。每个时空点通过约 $\log n$ 个不同的有效时距得到有方向的线性磁报告。在精确匹配覆盖二点的高斯对照中，每一项反足截断读数对所有报告始终非正。这里增加的是每站的观测时距数。[一道时距的原薄膜反转](film-gradient-sign-reversal.md)

## 底膜试验和提升

固定 $\ell\ge1$，$r=e^{-1/\ell}$。对每个 $x\in\Gamma$、$s\in\{0,\ldots,n-1\}$ 及 $j=1,\ldots,n$，在底膜测
$$
 F_{x,s,j}=\sigma_{x,s+j}-\sigma_{x,s},\qquad
 w_j=\begin{cases}r^j+r^{2n-j}, &j<n,\\ r^n,&j=n.\end{cases}
$$
底膜的时间下标模 $n$。从真实底膜自旋抽样后，按标签 $e=(x,s,j)$ 独立生成报告 $Y_e(t)=t w_j F_e+W_e(t w_j)$。在覆盖中，选择 $s$ 的两提升 $s,s+n$，分别从它们沿时间正向走同样的 $j$ 步，用模 $2n$ 的末点定义 $F_e^+,F_e^-$；两者施加相同报告。即使一枚差在底膜另有反向标记，也按各自指定的正向弧提升。$j=n$ 的底膜报告是一条完整绕行的恒零真差，报告仅含噪声；在覆盖上其两提升互为相反数，权重为 $e^{-n/\ell}$。用这枚很小的权补齐半周处的核值。

在每个图、每次提升上乘单份似然 $\exp(Y_e F_e-t w_jF_e^2/2)$。记由此得到的两图对数配分差为 $D(t,Y)$，$m_{B,e},m_{C,e}$ 为其各自单提升的均值，$K_e(t,Y)=\operatorname{Cov}_{C,t,Y}(F_e^+,F_e^-)$。以底膜真实观测的创新 Brownian 运动对两图对数配分求微分，和单时距相同，
$$
 D_0-E_B D(T,Y(T))
 =\int_0^T\sum_{x,s,j} w_j E_B
       [K_e(t,Y(t))-(m_{B,e}-m_{C,e})^2]\,dt .                     \tag{1}
$$
每个有限 $n,\Gamma$ 都只有有限个标签，重复报告的 Brownian 噪声彼此独立。

## 利用一束同向真差恢复自旋

固定 $x,s$，用 $j=1,\ldots,J=\lfloor\ell\rfloor$，先假设 $2\le J<n/2$。给定 $\sigma_{x,s}$ 及已顺次见到的任何几个后来站点，每个新站点的自旋与其相反的条件概率至少为 $b=b(\beta_c)>0$。这由原有限能对其它全部自旋的条件界再取期望得到。设 $N$ 是这些 $J$ 个站点中相反自旋的数目，则 $E[\exp(-N)\mid\sigma_{x,s}]\le(1-b+b/e)^J$。所以 $\Pr(N<cJ)\le e^{-c'J}$，常数与 $x,s,\Gamma,n$ 无关。

当 $N\ge cJ$ 时，各个非零真差均等于 $-2\sigma_{x,s}$，且在上述时距 $w_j\ge e^{-1}$。在 $T=1$ 合计 $Y_{x,s,j}(1)$ 的条件均值具有 $-\sigma_{x,s}$ 的符号和至少 $c''J$ 的绝对值，独立噪声方差至多 $2J$。用该总和负号估计原自旋，错误率至多 $C e^{-c_1J}$。同一组全膜报告可给各个站点各自估计，不需这些估计彼此独立。

长程时间键能够跨过一张切片，因此在这里使用整个底膜配置 $\omega$ 的后验分布 $\pi_Y$。在 $C$ 中只保留两次提升的全部站点都取同一个 $\omega$ 的配置，其每份总权恰为对应底膜总权的平方。故
$$
 D(1,Y)\le-\log\sum_\omega\pi_Y(\omega)^2\le H(\pi_Y).
$$
对全膜后验 Shannon 熵取期望，逐站点条件熵次可加，再以刚才的单比特错误率作 Fano 界。由此对任意固定 $A>0$，可取 $\ell=C_A\log n$，在充分大的 $n$ 上同时有
$$
 E_B D(1,Y(1))\le|\Gamma|n^{-A},\qquad
 \int_0^1\sum_e w_j E_B K_e(t,Y(t))\,dt
                          \ge D_0-|\Gamma|n^{-A}.                   \tag{2}
$$
其中第一界先支付 $|\Gamma|n$ 个真实站点，再选 $C_A$。所有单一标签的终端精度 $w_j$ 均至多二。

## 周期指数核的反射符号

给覆盖膜作同一零场二点 $G_C$ 的中心高斯延拓。其原协方差在任一时间反射上是反射正的。对线性指数函数展开正的跨面交叉 Gram 的指数，就得到高斯测度本身的反射正性。给定任意报告后的高斯协方差与报告值无关，可以只在基础高斯测度上乘 $Y=0$ 的差平方补偿求它。相同的零报告补偿亦可施给真实自旋。

对相同 $x$ 的两个不同时点 $a,b\in C_{2n}$，置 $d=(b-a)\bmod 2n$，取 $1\le d\le2n-1$。覆盖上负差平方中的交叉项在每个无向点对的系数恰为
$$
                       t(r^d+r^{2n-d}).
$$
$d\ne n$ 时只有一项长度小于 $n$ 的正向标记通过该无向点对；$d=n$ 时两次提升各付 $tr^n$。镜面切点或切键时，将一侧的时间下标按离镜面由近到远排为 $i$。它与另一侧 $j$ 的反射点间的模 $2n$ 时距可以选为 $d=i+j+c$，其中整数 $c$ 只依下标起点。这里 $1\le d\le2n-1$，镜面固定站点先留在镜上。跨面核于是为
$$
 r^c r^i r^j+r^{2n-c}r^{-i}r^{-j}.
$$
这是两个正秩一外积的和。其双线性型的指数逐次张量展开仍为正核，各镜内及固定面上的权按反射分到两侧。因此补偿保持各时间反射的正性。此论证直接适用于有界支撑的测试，实高斯自旋可先在两半都截到同样的绝对值，再作耗尽；完整负差平方因子至多一。

对 $j<n$，取反射 $\theta(a)=2s+n+j-a\bmod 2n$，交换两标记弧的端点并给 $\theta F_e^+=-F_e^-$。以 $s$ 和 $s+j$ 同属的一侧为正侧即可，因为两镜点位于两条长度 $j$ 弧之间的余弧上。可等价将 $\theta$ 写成 $2s+n+j-a$ 后按其奇偶选切点或切键镜面。故对线性差的反射平方，零均值高斯后验协方差以及 $Y=0$ 的真实对照都给
$$
 K_e^{\rm G}(t,Y)=K_e^{\rm G}(t,0)\le0,\qquad K_e(t,0)\le0.        \tag{3}
$$
$j=n$ 时两提升本来互为负数，同样成立。这里取高斯的**截断**关联，所以可以在零报告算任一已知报告的协方差。

## 初始量与固定精度的反转

再设 $q(r)=r^{-p}\ell_0(r)$、$1<p<3/2$，其中 $\ell_0$ 慢变。$j\le n/4$ 时原零场热谱的 $\cosh$ 比较给 $0\le-K_e(0,0)\le C(j/n)^2 q(n)$，其余时距用 $|K_e|\le4$。因为 $\sum_{j\le n/4}j^2 w_j\le C\ell^3$，$j>n/4$ 的总权至多 $2n e^{-n/(4\ell)}$，故
$$
  \sum_{x,s,j}w_j|K_e(0,0)|
   \le C|\Gamma|\left[\frac{q(n)\ell^3}{n}
                           +n^2 e^{-n/(4\ell)}\right].              \tag{4}
$$
取 $|\Gamma|\asymp M^2n^2$，固定 $M$、$\ell=C_A\log n$，右端趋零。若原磁化在正则 Riesz 切向上高斯，则 (2) 的固定精度积分下极限至少为 $cM^2\log M$，对所有充分大的固定 $M$ 成立。其全部正读数相对于零报告和匹配高斯的符号在 (3) 中可逐项比较。完整时距权为 $O(\log n)$；每个真实站点观测多个附近站点的差。尚需将有限膜有报告下的正响应定量传回原无限零场的固定磁探针。[零场反足二阶差](film-gradient-sign-reversal.md#在临界原圆柱上需多大的反转) · [真实热迹下界](finite-magnetic-entropy.md)

各个报告的精度还可以一致趋零。固定 $0<a<(p-1)/2$，改取 $T_n=n^{-a}$、$\ell=C_A n^a\log n$。恢复估计中，累计噪声方差至多 $2T_nJ$，好事件上的真信号至少 $cT_nJ$，故错误率至多 $C(e^{-cJ}+e^{-cT_nJ})$。增大 $C_A$，将 (2) 的终点改为 $T_n$ 后两式仍成立。以 $t=T_n u$ 将积分变到 $0\le u\le1$，每一读数的权是 $T_n w_j\le2n^{-a}$。初始全部带权负读数的绝对和由 (4) 乘 $T_n$，其上界为
$$
 C_M n^{1-p+2a+o(1)}+o_M(1)\longrightarrow0.                       \tag{5}
$$
每站的总精度 $T_n\sum_jw_j$ 仍是 $\log n$ 阶。有效时距 $O(n^a\log n)$ 相对于周期趋零。

## 时间常数磁模的三次重建

以下只在普通底膜的**零场、无报告原态**计算。任取横向非负权 $a_x$，在全部时间等权，记
$$
 X=\sum_{x,s}a_x\sigma_{x,s},\qquad
 m_{x,s}=\frac1J\sum_{j=1}^J\sigma_{x,s+j},\qquad
 d_{x,s}=m_{x,s}-\sigma_{x,s},\qquad 1\le J<n .
$$
原时间平移给 $\langle X\sigma_{x,s}\rangle_B=\langle X m_{x,s}\rangle_B$，因此 $X$ 与所有有向时间差的协方差精确为零。在同协方差的单底膜高斯对照中，整个时间常数磁场与全部此类报告联合独立，精度及噪声不影响这一点。

只要求原全格轴向腿可和，尤其适用于 $1<p<3/2$。时间覆盖展开及 GKS 给
$$
 \sup_{\Gamma,n,x}\sum_{t\in C_n}G_B((x,0),(x,t))
 \le\sum_{r\in\mathbb Z}q(|r|)<\infty,\qquad q(0)=1.
$$
其中 $t=0$ 本身也直接有界。对不同 $x,y$ 的同一时间和，是两个归一列和 $n^{-1/2}\sum_s\sigma_{x,s}$、$n^{-1/2}\sum_s\sigma_{y,s}$ 的协方差。由 Cauchy–Schwarz 也一致有界。所有原腿非负，故任何 $x,y,s,t$ 的 $\langle m_{x,s}\sigma_{y,t}\rangle_B$、$\langle m_{x,s}m_{y,t}\rangle_B$ 均在 $[0,C/J]$。[普通时间覆盖的提升比较](film-pressure-bound.md#在原轴向磁腿上支付降温积分)

写 $m=m_{x,s},\ \sigma=\sigma_{x,s},\ d=m-\sigma$。用 $\sigma^3=\sigma$ 展开，再用零场磁矩的 Wick 上界，即得格上四磁读数
$$
 \kappa_4(X,d,d,d)=E_B[Xd^3]
                 =(2+O(J^{-1}))\langle X\sigma\rangle_B .           \tag{6}
$$
确实 $E_B[Xd^3]=2\langle X\sigma\rangle_B-3E_B[Xm^2\sigma]+E_B[Xm^3]$。后两种四点均非负，前一种至多是 $\langle X\sigma\rangle_B(\langle m^2\rangle_B+2\langle m\sigma\rangle_B)$，后一种至多是 $3\langle X\sigma\rangle_B\langle m^2\rangle_B$。这保留了三枚差共有的微观起点。

同一三次统计在普通膜上重建整个静态磁源，均方误差对截面、周期及非负横向权一致：
$$
  \widehat X=\frac12\sum_{x,s}a_x d_{x,s}^3,\qquad
              E_B[(\widehat X-X)^2]\le \frac{C}{J^2}\operatorname{Var}_B X .       \tag{7}
$$
逐列 $\sum_s m_{x,s}=\sum_s\sigma_{x,s}$，所以误差恰为 $\tfrac12\sum_{x,s}a_x(m_{x,s}^3-3m_{x,s}^2\sigma_{x,s})$。平方展开时取系数绝对值，以零场六磁矩的正 Wick 配对和上盖。每组三槽至多一槽是未经时间平均的自旋。有一条跨组腿时，余下两条各在一组内，均含至少一枚平均自旋，各付 $C/J$。有三条跨组腿时，同样至少有两条含平均自旋。保留的跨腿无论端点是 $m$ 或 $\sigma$，对所有时间及横向权求和均恰是 $\operatorname{Var}_B X$。六点配对的数目固定，便得 (7)。

有噪报告中使用 $\widetilde d_{x,s}=J^{-1}\sum_{j=1}^JY_{x,s,j}(T)/(T w_j)$，这是 $d_{x,s}$ 加方差 $v=J^{-2}\sum_{j=1}^J(Tw_j)^{-1}$ 的独立高斯噪声。不同 $(x,s)$ 的噪声也独立。用 $\widetilde d^3-3v\widetilde d$ 替换 (7) 的 $d^3$，得到由真实报告可算的 $\widehat X_Y$，且
$$
 E[(\widehat X_Y-X)^2]\le
 \frac{C}{J^2}\operatorname{Var}_B X
      +C(v+v^2+v^3)n\sum_x a_x^2 .                                 \tag{8}
$$
条件于全部真实自旋，替换后的均值为原 $d^3$，条件方差为 $9d^4v+18d^2v^2+6v^3$，又有 $|d|\le2$。因此两项误差正交。若 $J=\lfloor\ell\rfloor$，则 $v\le C/(TJ)$；在 (2) 或 (5) 的参数下相对均方误差趋零，因 $\operatorname{Var}_B X\ge n\sum_xa_x^2$。式 (8) 也适用于总邻近精度 $TJ$ 更低、而所选磁源的易感率足以支付后项的情况。

这组有限膜式依靠真周期的时间常数模与所有线性时间差精确正交。原全格的固定微距重建可用每条最近邻差的独立报告，在 $t_R^3\chi_R\to\infty$ 时于原磁化规范作均方重建，其时间窗和所测微观三次式与 (7) 不同。两种重建都仍使用微观乘积进入磁方向。[原全格的最近邻差重建](magnetic-gradient-reconstruction.md)
