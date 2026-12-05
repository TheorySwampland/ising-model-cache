# 正同位键怎样重选普通双无源簇

三维最近邻临界无限自由态，设所有磁场子列高斯，沿[体簇短距包络 (1)](marginal-vacuum-loop-occupation.md)的一条非零切核列。令 $N=r^3,\ U=u_r,\ h=U/N$，$f$ 非负、有界、光滑紧支撑且非零。两份原自旋间仅加同位耦合 $t f(x/r)/U$，$t\ge0$。普通双无源分量 $K$ 的实际窗体量为 $a_K=\mu_K(f)=U^{-1}\sum_{z\in K}f(z/r)$。给各分量独立公平号 $\epsilon_K$，原重叠磁化 $O=U^{-1}\sum_x f(x/r)\sigma_x\tau_x$ 的分布就是 $\sum_K\epsilon_K a_K$。记 $T_r$ 为以格胞体积积分、核为 $\sqrt f(G/h)\sqrt f$ 的算子，$T=\sqrt f C\sqrt f$，$\lambda=\|T\|>0$。则 $E_{00}\sum_K a_K^2=\operatorname{Tr}T_r^2$ 可发散。令 $\mathfrak m$ 为以 $C$ 为 Green 核的圈占时强度，$\Pi$ 为相应的强度一 Poisson 系综；对连续圈仍写 $a=\mu(f)$。

## 同一几何中的平方体量涨落

在未加同位键的实际双无源图上，有联合收敛
$$
 \sum_K a_K^2-\operatorname{Tr}T_r^2
   \ \Longrightarrow\ \int a^2\,(\Pi-\mathfrak m)(d\mu),\qquad
 \operatorname{Var}_{00}\sum_K a_K^2\longrightarrow
                     6\operatorname{Tr}T^4.                            \tag{1}
$$
收敛可与任意有限组大簇的占站观测同时使用。右侧是 $L^2$ 补偿积分，$\int a^4 d\mathfrak m=6\operatorname{Tr}T^4<\infty$。

为证，固定四枚格标 $i,j,k,l$，$I_{ij}={\bf1}_{i\leftrightarrow j}$。先揭 $i,j$ 的共同簇，在余域对 $k,l$ 取真正的两站同簇平方核，得
$$
 \operatorname{Cov}_{00}(I_{ij},I_{kl})
 =P_{00}(i,j,k,l\ {\rm 同簇})
    -E_{00}\big[I_{ij}(G_{kl}^2-G_{H-K_i}(k,l)^2)\big].
                                                                         \tag{2}
$$
若 $i,j$ 不同簇，后一项置零。第二项至多 $2G_{ij}G_{kl}[-\kappa_4(i,j,k,l)]$，由标簇删远磁腿式 (3) 及 $G_{H-K_i}\le G$。用另外两种换配中任一种上盖 $-\kappa_4$；第一项则有同簇四访的单圈上盖。故整个协方差的绝对值由固定倍的四槽 Hamilton 圈之和上盖，容许格标重合。归一后，这些圈在四个格胞变量上有一致 $L^{1+\delta}$ 界；在短距指数 $\alpha<2$ 取 $\alpha(1+\delta)<2$ 即可。[真实标簇删除 (3)](../../critical-3d-ising-lorentzian/work/vacuum-loop-occupation.md) · [四槽近对角界 (2)](marginal-vacuum-loop-occupation.md)

把平方体量展开为加权 $I_{ij}$ 之和，在减去各自期望后，所有 $|i-j|<\eta r$ 的贡献的均方由 (2) 及近对角区域的体积压到 $o_{\eta\downarrow0}(1)$，对大 $r$ 一致。远对部分可用有限组分离小窗的乘积逼近。对每一组，先只数 $a_K>\epsilon$ 的分量。已证的大簇点过程给分布极限；余下小簇以两分离标取权时的总均值随 $\epsilon\downarrow0$ 趋零，因为其全部均值由原 $G^2$ 识别，连续双标桥几乎必在被标的开窗留下正占时。可在测试覆盖窗选一枚严格正包络，最后用 $\mu(f)$ 本身作阈值。连续远对和的均方由圈测度的一次四访控制，亦可在分离的四窗中对 (2) 取极限，此时删根项在归一平均中趋于零。缩小 $\eta$ 后连续补偿积分的方差趋于 $\int a^4d\mathfrak m$。同一个可积上盖使原方差也趋此值，证得 (1)。这里补去的是同一真实图的确定均值，近对角未被逐样本丢弃。

## 真实新耦合对几何的似然

给定普通双无源几何、对公平号积分后，新增实耦合的未归一密度是 $\prod_K\cosh(t a_K)$。在每个固定 $t\ge0$，
$$
 \sum_K\log\cosh(t a_K)-\tfrac12t^2\operatorname{Tr}T_r^2
 \ \Longrightarrow\
 L(t)=\tfrac12t^2\int a^2(d\Pi-d\mathfrak m)
             +\int[\log\cosh(t a)-\tfrac12t^2a^2]\,d\Pi.               \tag{3}
$$
后一被积量的绝对值至多 $C_t a^4$。大簇上连续通过；小簇的第四矩均值随阈值趋零，由真实四标矩收敛并与截去小簇后的连续四标矩相比即可。大端可用更高偶矩作截尾。故 (3) 同样与所有大簇观测联合成立。

若 $0\le t<1/\lambda$，真实配分除以 $\exp(\tfrac12t^2\operatorname{Tr}T_r^2)$ 趋于
$$
  E e^{L(t)}
   =\exp\int[\cosh(t a)-1-t^2a^2/2]\,d\mathfrak m
   =\exp\sum_{j\ge2}\frac{t^{2j}}{2j}\operatorname{Tr}T^{2j}.          \tag{4}
$$
这也由旧双层压强的精细余项给出。利用 (3) 有一个直接夹逼：对非负原矩用 Wick 上盖使真配分至多 $\det(I-t^2T_r^2)^{-1/2}$。短距包络的一次行和及穿孔收敛给算子范数收敛，四圈及更高偶圈收敛且固定谱隙内级数一致可和，故扣掉二圈后的该上盖趋于 (4)。Fatou 及正测度的 Poisson 指数公式给反向界。可先只积分 $a>\epsilon$；小端补偿指数的二阶代价由 $\int_{a\le\epsilon}a^4 d\mathfrak m$ 控制。超过任意固定阈值的 Poisson 点数有限，$(4)$ 的大端积分由谱隙保证。[同一原格的带源与真空压强误差 (1)–(6)](marginal-replica-normalization.md)

因此 (3) 的正密度在严格亚极点处一致可积。加上真实正同位键后，完整的潜在无源簇占时点过程在离零区域成为 **Poisson 过程，强度为 $\cosh(t\mu(f))\,d\mathfrak m$**。这是在原几何上按实际配分重新加权所得的结论。给定这批簇，它们的乘积自旋号仍分别独立，正号率为 $e^{t a}/(2\cosh(t a))$。在真实联合抽样中可再由同号域内的 $2\beta_c$ 自旋恢复两层；这些簇是该表示的潜在簇，不是把新增层间键也放入支撑后再取的分量。[两份原自旋及同号域中的真实取样 (1)](magnetic-cluster-domain.md)

## 谱极点附近由哪些分量承担磁量

对 $a>0$，原圈测度的 $a$ 边际为 $\sum_j e^{-a/\lambda_j}da/a$，$\lambda_j$ 为 $T$ 的正特征值。由其四标强度矩的确定性可得，此处 $\sum_j\lambda_j^4<\infty$。$T$ 在 $f>0$ 的支撑内有严格正核，故 $\lambda_1=\lambda$ 简单，余谱严格低于 $\lambda$。先固定 $t<1/\lambda$ 令 $r$ 增长，再令 $\delta=1/\lambda-t\downarrow0$。在同位键所改的真实耦合中，$\{\delta a_K\}$ 在正半轴的离零区间趋于强度
$$
                         \frac{e^{-v}}{2v}\,dv                        \tag{5}
$$
的 Poisson 点过程；这些大簇的乘积自旋号以趋一概率为正。确实每个特征值对应两份指数尾，衰减率为 $1/\lambda_j-t$ 和 $1/\lambda_j+t$，各带因子 $1/2$。只有 $j=1$ 的前一项能在 $a\asymp1/\delta$ 保持质量；其余项用固定谱隙及 $\sum_j\lambda_j^4$ 对大端一致求和。对任何固定 $a_0>0$，所有 $a_K>a_0$ 的分量所承的 $\delta\sum a_K$ 同时趋于 $\mathrm{Gamma}(1/2,1)$。首支积分在 $0<v<\epsilon$ 的一阶矩至多 $\epsilon/2$，其余谱在 $a>a_0$ 的一阶矩为 $O_{a_0}(1)$。该 Gamma 律的 Laplace 变换是 $(1+s)^{-1/2}$。在原格方取极限时，可先对体量作有界截断，由点过程在 $a>a_0$ 上的紧性及最大值紧性（原律下高矩、有界阈值处似然一致可积）恢复所需统计。

还可读不同宏观子区。令 $\phi$ 为首谱的正归一特征函数。条件于连续点的 $a$ 很大，$a^{-1}\mu(f{\bf1}_B)$ 集中于 $\int_B\phi^2$。按 $f(1+\theta{\bf1}_B)$ 的首特征值微分，源质量 $a$ 上的偏差有 $e^{-c_\epsilon a}$ 的相对尾，见[单窗算子的大足迹 (4)](largest-plane-vacuum-cluster.md)。乘 $\cosh(ta)$ 只改变 $a$ 的边际；也可按单位长度的 $a$ 带切分以保住该指数尾。故在 (5) 任一离零的有限体量带内，所有被保留的真簇都按同一首谱剖面向 $B$ 分配窗站。它们各自真实占站，无须先把不同分量合并。此结论允许先选足够慢的 $\delta_r\downarrow0$，目前没有给定任意随格距逼近极点的速度。

三维原四点若趋零，真实层间耦合在上述尺度产生这种大簇与涨落。反向可从同一真实耦合的簇数、每簇分配或条件磁功获得独立界。要由放大的磁量直接得到零耦合的四点，还须支付恢复两份独立原层的权重。
