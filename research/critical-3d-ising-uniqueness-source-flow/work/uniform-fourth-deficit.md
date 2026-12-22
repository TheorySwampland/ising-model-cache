# 严格磁化率增长给出全尺度四点下界

令 $u_R=\sum_{|x|_\infty\le R}G(x)$，$Y_R=X_{1/R}$，$d(R)=3-\mathbb E Y_R(\psi)^4$。在本单元的三维临界自由态上，设
$$
 \exists K=2^b>1,\qquad \liminf_{R\to\infty}u_{KR}/u_R>K^{3/2}.       \tag{G}
$$
采用相邻单元**允许四根在同一小盒合并**的一阶四点体积界，可得
$$
                   \liminf_{R\to\infty}d(R)>0.                         \tag{1}
$$
特别地，这个增长分支的所有切线均非高斯。此处使用的四副本补偿与截肢是仓内研究结果，尚待独立复核；(G) 对精确临界点是否成立也仍开放。此前的[轨道隔离](gaussian-orbit-isolation.md)使用了含四点过去预算的截肢，只能在整条轨道上找到一个正缺口。这里的增量在于可以在缺口下降期间选记录，并把结论传回每个实格距。

## 局部体积界所需的量词

取边长 $2^j$ 的格立方，记块平均自旋方差为 $h_j$，其自方差标准化的负四阶累积量为 $a_j$。有 $h_j\asymp 2^{-3j}u_{2^j}$，$0<a_j\le2$，$a_j\asymp d(2^j)$，相邻两层 $a_j$ 的比值上下有界。缺口的双向比较用正窗覆盖、格平移和四槽 Hölder，在紧倍率区间上统一。严格正性可保留窗内四个标签同一点的原格贡献。[相邻尺度与参考窗比较](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md)

迭代 (G)，存在 $\delta>0,C<\infty$ 使 $u_R/u_r\ge C^{-1}(R/r)^{3/2+\delta}$ 对 $R\ge r\ge1$ 成立。可缩小 $\delta$。MMS 内盒下盖及上壳比较给 $G(x)\le C u_{1+|x|_\infty}/(1+|x|_\infty)^3$。故在**每个**基尺度 $R=2^j$，相对二点核从格距到单位尺度均有
$$
 G(x-y)/h_j \le C[(1+|x-y|_\infty)/R]^{-(3/2-\delta)}
 \qquad (|x-y|_\infty\le R).
$$
在穿孔紧集可取二点极限，严格平方可积的上盖排除接触原子。这就是下述局部输入中的全过去条件，它只涉及二点。

给定任意 $j_i\to\infty$ 使 $a_{j_i}\to0$。对该列提取场律及各固定倍率的联立极限
$$
 H_m=\lim_i h_{j_i+m}/h_{j_i},\qquad s_m=\lim_i a_{j_i+m}/a_{j_i}\quad (m\ge0).
$$
各固定比值为正且有限。相邻稿的**局部推导**给出
$$
                        \sup_{m\ge0}\frac{2^{3m}H_m^2}{s_m}<\infty.  \tag{2}
$$
核对局部性的理由如下。

1. 中心缺口趋零保证该列每个极限场均高斯，由窗覆盖、正源 Lee–Yang 和矩传递可知；每个固定移位也是如此。首阶四点则始终除以自己尺度的 $a_{j_i}$，其极限 $U$ 在单位窗上取一。[单窗检测](scale-averaged-fourth-response.md#从一个窗回到场律)
2. 无迹平方的小盒递推在每个原格尺度成立。一对根落在相对距离 $e$ 以内的首阶费用为 $O(e^{3-b'})$，其中 $b'=3/2-\delta$，两不交对取乘积。撤去回接磁边后每壳仍余 $e^{3-2b'}$。四叶补偿稿开头明确只要求所选子列高斯及这个二点历史，不要求过去尺度的 $a_l/a_{j_i}$ 受小幂控制。固定宽度的一阶展开用的是同列的分离点 Wick 极限及高阶余项，逐格配对所需的 Wick 旁观者界见前批的骨架证明。[原格小盒递推 (1)–(2)](../../critical-3d-ising-lorentzian/work/traceless-small-box-recursion.md) · [四叶补偿 (1)–(2)](../../critical-3d-ising-lorentzian/work/four-leaf-trace-compensation.md) · [逐格配对](gaussian-orbit-isolation.md#逐格-wick-配对的旁观者)
3. 对这同一 $(C,U)$，补偿后有正顶点 $L^{\otimes4}(U-\gamma\mathcal T/8)$，$L=C^{-1}$，$\mathcal T$ 为一条裸源与三条磁腿的对称接触。若 $J_m=2^{3m}H_m^2/s_m$ 沿子列趋于无穷，半径 $D=2^m$ 的正顶点质量为 $O(D^3/J_m)$。任何非零平移不变正顶点在扩张四窗上至少有 $cD^3$，故该测度为零。同一列有 $U(F_D^4)\to0$（$F_D$ 为单位质量的宽窗），可撤去零动量而得 $U=c'\mathcal T$。$c'=0$ 违反 $U(F^4)=1$；$c'>0$ 与原外场协方差极大给出的 $U(f,f,g,g)\ge0$ 矛盾，取体积稿的有号 Dirichlet 测试即可。这给 (2)。体积稿开头陈述全高斯反设下的应用，其局部证明及末段记录版本具体区分了所选尺度与其它尺度。[体积界 (1)、(3)–(4)](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md) · [接触项的负测试](../../critical-3d-ising-lorentzian/work/trace-contact-dirichlet-test.md)

## 选在下降时刻

反设 $\liminf_j a_j=0$。取 $n_i\to\infty$ 使 $a_{n_i}\to0$，置 $t_i=\sqrt{a_{n_i}}$。在 $0\le j<n_i$ 中取最后一个 $a_j\ge t_i$ 的 $j_i$。对充分大 $i$ 存在这样的时刻，且 $j_i\to\infty$，因为每个固定尺度的 $a_j$ 严格为正。由有界单步比，$t_i\le a_{j_i}\le C t_i$ 且 $n_i-j_i\to\infty$。从 $j_i+1$ 到 $n_i$ 的所有值均小于 $t_i$，于是每个固定 $m\ge1$ 的 $s_m\le1$。而 (G) 与块方差比较给 $H_m\ge c2^{-(3/2-\delta)m}$，(2) 左侧的第 $m$ 项至少为 $c^2 2^{2\delta m}$。这排除了该原格序列。最后在 $2^j\le R\le2^{j+1}$ 用统一正窗比较即得 (1)。整个选取无需已知正的晚尺度上极限。

## 任意分离的偶数枚磁源

对任何固定 $n\ge2$ 及任意非零非负紧支光滑测试 $f_1,\ldots,f_{2n}$，在上述同一条件下，
$$
 \liminf_{R\to\infty}(-1)^{n-1}
 \kappa_{2n}\big(Y_R(f_1),\ldots,Y_R(f_{2n})\big)>0.              \tag{3}
$$
常数可依赖所有测试和阶数，允许预先指定互相分离的支撑。事实上任意切线在单位方差 $\psi$ 上的 Lee–Yang 表示含因子 $\prod_l(1+t_l z^2)$，其中 $12\sum_l t_l^2=D(\mu)>0$。对 $n\ge2$，同窗的带符号累积量等于 $(2n)!\sum_l t_l^n/n>0$，故对应的连通函数不恒零。

说明它必在任意这些源上给出正数。Shlosman 符号规则传到极限给非负的带符号 Ursell 测度。原模型偶矩的 Wick 配对上盖与无接触的 $C$ 使每一个矩测度在全联合空间绝对连续（各配对的腿使用互不重叠的标签），同样适用于其截断组合。故上一段的非零值发生在离开所有对角线的配置上。连通函数在那里实解析；三维的有序互异点配置空间连通。若在任一个开乘积盒上恒为零，就会在整个配置空间为零。取每个 $f_i>0$ 中的一枚小开球使各球不交，正性与解析性即给其联合积分严格为正。最后以切线紧性和混合矩连续性取一致下界。$n=2$ 时，按任何指定配对、以两条真实磁腿权重抽端，换源给四端接通概率等于负四累积量除以该两腿积的两倍。分母由窗方差统一上盖，故这些原接通概率也有全尺度正下界。[Shlosman 符号定理](https://doi.org/10.1007/BF01221652) · [分离点解析性与矩接口](../input/foundation.md)

## 二点的上指数也有严格余量

写 $S(u)$ 为轴 Stieltjes 函数，$B(t)=S(e^{-2t})\asymp u_{e^t}$，$P_u$ 为按 $(u+y)^{-1}$ 加权的轴谱推到 $z=u/(u+y)$ 后的概率，包括可能的常数项。$\alpha(t)=2\mathbb E_u z=(\log B)'(t)$。若某列 $\alpha(t_i)\to2$，则 $P_{u_i}\Rightarrow\delta_1$，每个固定 $c>0$ 有 $S(cu_i)/S(u_i)\to c^{-1}$。全角比较于是给该列的方差归一协方差为纯库仑核。已有的库仑切线刚性使其全场高斯，与 (1) 矛盾。该刚性中从四阶到全律的一步可直接用修正的正源高斯检测。因此 $\limsup_{t\to\infty}\alpha(t)<2$。积分并与 (G) 合并，有 $\epsilon,\delta>0$ 使
$$
 c (R/r)^{3/2+\delta}
 \le u_R/u_r\le C(R/r)^{2-\epsilon}\qquad (R\ge r\ge1).            \tag{4}
$$
其上界将严格反常幂落实到所有尺度比，即使增长指数自身尚未收敛。在该分支 (4) 和 MMS 也给 $G(x)\le C(1+|x|)^{-1-\epsilon}$。[原轴剖面和切线的对应](relative-momentum-profile.md) · [库仑协方差的高斯刚性](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md)

还可得到 $\liminf_{u\downarrow0}\operatorname{Var}_{P_u}z>0$。否则一条子列上 $P_u\Rightarrow\delta_z$。$z=1$ 已排除；若 $z<1$，对固定 $c\downarrow0$，相继取极限所得 $S(cu)/S(u)=[1+(c-1)z]^{-1}$ 保持有界，违反 (4) 的下增长。因此在这里谱方差也不能沿子列退化为零。原题仍须在这个严格区间内选出同一个径向剖面和同一个非高斯源响应。
