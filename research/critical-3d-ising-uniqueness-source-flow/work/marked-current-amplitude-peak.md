# 无须逐环增长假设的二点振幅峰值

固定三维最近邻临界无限自由态。置 $q(r)=G(re_1)$，$\chi_R=\sum_{|x|_\infty\le R}G(x)$，$A_R=R^{-3/2}\chi_R$。存在模型常数 $a>0$，使
$$
 \limsup_{R\to\infty}
  \frac{A_R}{\exp\{a\sqrt{\log\log R\;\log\log\log R}\}}=\infty .       \tag{1}
$$
同一列上可将分子换为 $\inf_{R\le |x|_\infty\le2R} R^{3/2}G(x)$，因为平面分离估计给 $q(r)\asymp\chi_r/r^3$ 及定倍半径比较。这是任意晚尺度上必有如此大的振幅，未给全部宽度同样的下界。允许二点幂指数恰为 $3/2$。证明采用仓内的加权交点方差、定量电流混合与固定窗 Binder 判据，保留各输入的复核状态。对 $B_{r^H}/B_r$ 没有逐环假设。[平面分离](separator-scale-rigidity.md) · [所有宽度的迭代对数下界](all-scale-marginal-amplitude.md) · [逐环增长条件下的既有结论](../../critical-3d-ising-lorentzian/work/bubble-growth-window.md)

## 在相隔的宽环内标记真正的共同点

反设对待选的固定 $0<a\le1$ 有 $A_R\le C_0 e^{a\sqrt{J_R\log J_R}}$ 于全部充分大 $R$，其中 $J_R=\log\log R$。由已得的 $G(x)\ge c |x|^{-3/2}$、$q(r)\asymp A_r/r^{3/2}$ 及逐壳计数，
$$
 s-C\le \log B_{\lfloor\exp(\exp s)\rfloor}
 \le s+2a\sqrt{s\log s}+C(C_0),\qquad
 B_r=\sum_{|x|_\infty\le r}G(x)^2 .                                   \tag{2}
$$
上界用每层 $O(r^{-1})$ 乘上该层振幅上盖的平方。特别 $q(r)=r^{-3/2+o(1)}$。因此临界加号一臂 $m_n^+\le Cn^{-1/2}$，且[一般远端的定量换源](../../critical-3d-ising-lorentzian/work/bubble-growth-window.md#消除不规则远端对换源的影响)适用。具体地，在根到两个外端的源加真空电流组中，对半径 $n$ 内的事件与 $n^{D_0}$ 外的事件，端点在 $n^{D_0}$ 外时，混合的绝对误差至多 $C/\sqrt{\log n}$，$D_0$ 固定。该证明只需 $p_*=3/2$ 与某个固定对数幂的二点包络，反设已给；所用原一臂与换源源于[临界磁化的幂界](../../critical-3d-ising-lorentzian/work/critical-field-alternative.md)和[Panis 定理 5.3、引理 5.4](https://arxiv.org/html/2406.15243v2#S5)。

取四外端的最短距离 $d$，在四源切换的任一根 $u$ 平移到零。每个配对都有一个端点距根至少 $d/2$，记这两个远端为 $x,z$。用 $0x+\varnothing$、$0z+\varnothing$ 两组独立原电流，记两根簇交集为 $T$。令 $J=\log\log d$、$D=8a\sqrt{J\log J}$，先固定 $a$ 再令 $d\to\infty$。在区间 $[J/2,3J/4]$ 的双对数半径坐标上，放入 $k\ge cJ/D$ 个长度 $D$ 的不交闭区间，各相邻区间之间留一个固定长度 $L_0$。每段左右端取回整格半径 $m,M$。由 (2)，对每段都有
$$
 \Theta=\sum_{m<r\le M}\frac{B_r-B_{r-1}}{B_r}
           \ge c\log(B_M/B_m)\ge c'D .                                 \tag{3}
$$
第一步用 $B_r/B_{r-1}$ 的共同常数上界。乘法常数与 $0<a\le1$ 无关，开始尺度可依 $a,C_0$。

在本段以 $X=\sum_{v\in T,\,m<|v|\le M}1/B_{|v|}$ 数共同访问点。已得 $EX=(1+O(\xi))\Theta$ 及 $\operatorname{Var}X\le C(1+\Theta+\xi\Theta^2)$，其中远端相对位移误差 $\xi\le Cd^{-c}$，因全部 $M$ 至多 $\exp(\exp(3J/4))\ll d^{1/10}$。据此，以至少 $1-C/D$ 的概率，中间环有至少 $cD B_m$ 个两根簇的共同顶点。$B_m\ge c\log m\ge c\exp(J/2)$。[共同访问的加权方差，式 (3)–(4)](../../critical-3d-ising-lorentzian/work/bubble-weighted-intersection.md)

对每个站以同一概率 $1-e^{-\lambda}$ 独立作标记，$\lambda=e^{-J/4}$。在中间环的内外各留确定保护环，以便只读该段原电流的局部边。可具体取 $m=n^h$、$n=r^h$ 和 $N=M^h$、$R'=N^h$（作整数取整），$h$ 为同一充分大常数。两份电流组出现骨架外出返回，或剥离余图穿保护层的总坏概率至多 $C r^{-c}$。事实上每一次从半径 $v$ 返回或向外穿到 $w=v^h$ 的费用至多 $C v^2w^2q(\lfloor w/2\rfloor)^2$，且 $q(w)\le C w^{-5/4}$；末端距离 $d/2$ 留足了比率比较余量。无坏事时各组在 $[r,R']$ 恰有一份局部内外穿越分量，中间环内被根簇访问的点在该分量中。这是[原骨架与剥离余图的四个保护层](../../critical-3d-ising-lorentzian/work/marginal-current-tree.md#有固定相交概率的稀疏环带)中的逐配置结论。令 $I_j$ 为两组各有唯一局部穿越、且两穿越的中间环交集含一个标记的局部事件。两个外端的真实源路保证 $I_j$ 发生时该标记属于 $T$。充分晚时
$$
 \Pr(I_j^c)\le C/D+Cr^{-c}+\exp[-c\lambda D B_m]\le C'/D.             \tag{4}
$$

增大固定的 $L_0$，使第 $j+1$ 环的内护半径大于前一外护半径的 $D_0$ 次幂。这只需在双对数半径留 $4\log h+\log D_0+O(1)$ 的距离。全部外源相对于最后的护半径也满足同样条件。先固定此前各环与本环的独立标记，应用上述混合不等式，再平均标记；两边事件只读彼此不交的标记，所以联合与边际乘积的误差仍至多 $C e^{-cJ}$。对「此前全错过」与「本环错过」递推，得到
$$
 \Pr(\text{全部 } I_j^c)\le (C'/D)^k+Ck e^{-cJ}
 \le C\exp[-(c_1/a)\sqrt{J\log J}] .                                  \tag{5}
$$
最后一步用 $\log(D/C')\ge (\log J)/3$ 于充分大 $J$，并再次允许起始半径依 $a$。无须每一枚固定幂厚度的薄环均有正的 bubble 增量。

## 四源根律与 Binder 缺口

记 $T_4$ 为两组各有两条真实带源电流的根分量之交。两条补入的外源可以在任意位置。对固定标记集，两组各自移去一份外源的确定集合命中比较，给 $T_4$ 错过全标记的概率不超过 $T$ 的相应概率。对只在选中间环内布置的有限标记使用此式，平均后有
$$
 E_4 e^{-\lambda |T_4|}\le \Pr(\text{$T$ 未在这些环遇到标记})
                           \le \Pr(\text{全部 } I_j^c).
$$
这里单调比较的是确定集合的命中，局部穿越及多次访问的事件只用于两源加真空律。原始切换的根 $u$ 属于 $T_4$，故 $|T_4|\ge1$，并有
$$
 E_4[|T_4|^{-1}]\le \lambda+e\, E_4 e^{-\lambda |T_4|} .
$$
在 $|T_4|\le1/\lambda$ 与其补集分开即可。逐根切换 $\mathbf1_{T\ne\varnothing}=\sum_{u\in T}|T|^{-1}$ 后，相同上界给出原四点树图的系数。这正是[标记集移源、逆交点数与完整两电流](../../critical-3d-ising-lorentzian/work/bubble-weighted-intersection.md#四条带源腿的负-laplace-泛函)所用的归一。由 (5)，对最短距离至少 $d$ 的所有四元组，
$$
 -U_4(x_1,x_2,x_3,x_4)\le C e^{-(c_2/a)\sqrt{J\log J}}
                                  \sum_y\prod_i G(y-x_i).              \tag{6}
$$
取磁窗宽度为 $R$、分离截断 $d=\lfloor\sqrt R\rfloor$，则 $J=J_R+O(1)$。近碰用不含该对的交叉配对，远处分离树图的四腿求和后至多付 $C A_R^2$。以 $d_R=3-E X_{1/R}(\psi)^4$ 表示固定单位方差参考窗的四阶缺口，得
$$
 d_R\le C R^{-1}+ C A_R^2
         \exp[-(c_3/a)\sqrt{J_R\log J_R}].                             \tag{7}
$$
四腿估计及方差规范可见[全尺度振幅的原格求和](all-scale-marginal-amplitude.md)。令 $N$ 为[固定正窗的 Binder 判据](binder-amplitude-rigidity.md)所给的常数，选择同一 $a>0$ 使 $(N+2)a<c_3/a$。反设和 (7) 给 $(2+A_R)^N d_R\to0$，所以原场在全部趋晚整数宽上趋于归一化无质量 GFF。

写 $V_R=E(\sum_x\psi(x/R)\sigma_x)^2$，则 $V_{2R}/V_R=E X_{1/R}(\psi(\cdot/2))^2\to2^5$。沿二幂相乘，得 $V_R=R^{5+o(1)}$。但 $V_R\asymp R^3\chi_R$，振幅反设和 $\chi_R\ge cR^{3/2}$ 使同一方差为 $R^{9/2+o(1)}$，矛盾。这证明 (1)。目前仍需控制这些强振幅尺度与其它晚宽之间的归一化源响应差。

相邻单元也用标记宽环建立了全前缀的峰值界，并给出当前平方和与历史最大值的联合不等式。本文从固定窗 Binder 判据另行得到 (1)；本单元进一步确定峰值所在的晚宽区间，见[有限窗口](magnetic-amplitude-window.md)。[相邻单元的标记环证明](../../critical-3d-ising-lorentzian/work/marked-bubble-annulus.md)
