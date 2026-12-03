# 长回返上能给出证书的探针对距离

沿用[同终盒查询](wired-history.md)及[严格回返](arm-scale-return.md)记号。$t<s$ 为相邻严格记录，$L=s-t$，$h_j$ 为原无限自由盒平均自旋方差，$M_s=m^+(\lfloor\rho2^s\rfloor)$，$E_s=\log_2(M_s^2/h_s)$。终盒内窗 $A=Q_u$ 的体积 $v\asymp_\rho 2^{3s}$，外盒 $D=Q_{2u}$，$u=\lfloor\lfloor\rho2^s\rfloor/4\rfloor$。本文的对数均以二为底。以下结论分别限制实际查询顺序、均衡强度的稀疏探针，以及使用自由二点一阶预算的近距离证书。

## 只在遇蓝时才使用蓝列的搜索

在原来的两列各 $n=\lceil v/\bar w\rceil$ 枚均匀探针上，考虑逐个生长红簇的政策。允许依红列、已查边和独立随机数作所有决策，蓝列只用来在首次命中时停止。对任意 $k\ge0$，在真实有线律下有

$$
 P(S_{\rm in},K\le k)\le n(n+k)/v.                                    \tag{1}
$$

不看蓝列运行到 $k$ 次检查或政策自行放弃，所有已访问的根和开簇站点至多 $n+k$ 个。此集独立于蓝列。成功须有蓝探针落于其中，逐点联合界即证。选择格点、边及生长次序时主动查看蓝列的政策不在 (1) 的假设内。

每个充分大的严格记录有 $M_s^2\ge c_\delta h_s$，因为单截止界给 $d_s M_s^2/h_s\ge c_\delta$ 且 $d_s\le2$。记录本身还给 $h_s\ge c_\delta2^{-(3/2-\delta)s}$。因 $n\le2/M_s$ 且 $m^+(\lfloor u/3\rfloor)\ge M_s$，取[实查询数门槛 (6)](wired-history.md)所容许的 $k\le C L/m^+(\lfloor u/3\rfloor)^2$，即有

$$
 P(S_{\rm in},K\le k)\le C_{\rho,\delta}(1+L)2^{-(3/4+3\delta/2)s}. \tag{2}
$$

对 $6/5\le p_*<3/2$ 有 $\kappa_\delta\le3/2-5\delta$，且 $L\le s$。故这类政策在原模型中已满足全高斯所要求的指数小概率，单靠改动其红簇内部的盲搜索次序不能证伪该门槛。

## 每个站点等量贡献触壁探针

记 $m_x=P_{\rm w}(x\leftrightarrow B)$，对每列在各 $x\in A$ 预抽相互独立的 Poisson 探针，均值 $\lambda_x=1/(v m_x)$。两列相互独立，并独立于边图。每站对单列期望触壁数均贡献 $1/v$。给定边图的单列触壁强度 $Y=\sum\lambda_x\mathbf1_{x\leftrightarrow B}$ 满足 $\mathbb EY=1$，$\operatorname{Var}Y\le V/(v^2M_s^2)$。这是有线簇条件均值及正边界截断协方差的比较，使用 $m_x\ge M_s$。于是 $E_s$ 大时 $Y$ 以高概率接近一，两列均有触壁点的概率有正常数下界。自由端全部候选对的期望连接数仍至多 $V/(v^2M_s^2)\lesssim_\rho 2^{-E_s}$。[有线质量的加权条件均值证明](wired-connection.md)

令 $S_{\le k}$ 表示两列有某一对经实开边相连且 $|x-y|_\infty\le 2^k$，允许检查全部边和全部种子。真实有线律满足

$$
 P(S_{\le k})\le C_\rho
 \left[2^{-E_s}\frac{\chi_{2^k}}{\chi_{2^s}}+2^{-3(s-k)}\right],
 \qquad 0\le k\le s .                                                   \tag{3}
$$

确实，实边连接包含在有线商图的连接事件中。后者的概率等于全正边界自旋二点，截断部分至多为有限自由二点 $G_{D,\rm f}(x,y)$，其余部分为 $m_xm_y$。按探针对期望数 $\lambda_x\lambda_y$ 求和，截断部分至多 $\chi_{2^k}/(v M_s^2)$，乘积部分中 $m_xm_y$ 恰好消去，剩下厚 $2^k$ 对角带的体积分数。此处只用 Edwards–Sokal 和无场自由图对非负外场截断协方差的上盖。[原盒的协方差比较 WM5](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/wired-mass.md)

相邻记录给 $\chi_{2^t}/\chi_{2^s}=2^{-(3/2+\delta)L+O(1)}$。故 $P(S_{\le t})\lesssim 2^{-(3/2+\delta)L}$ 已在原律成立。在全高斯迫出的 $E_s\ge(\kappa_\delta-o(1))L$ 回返上，若取 $k\le s-\kappa_\delta L/6$，则 (3) 至多为 $C_\rho 2^{-(\kappa_\delta/2-o(1))L}$。用二阶似然鞅的门槛 (4) 争取固定指数余量时，即使把近对记录的查询费算成零，这些记录仍不能提供所需成功率。在 $p_*=6/5$，此距离为 $2^{3s/4+t/4+(5\delta/6)L}$，舍入只改常数。使用参数 $\lambda$ 的高阶似然鞅时将 $1/2$ 换成 $\lambda/(1+\lambda)$，对应要排去的距离为 $2^{s-\lambda\kappa_\delta L/[3(1+\lambda)]}$。

## 任意空间权与整段前缀的近对代价

允许两列种子相关、空间权不匀、只预定其中一部分候选对。种子仍独立于边图。记 $b_{xy}\ge0$ 为候选有序点对 $(x,y)$ 的期望重数，$F=\sum b_{xy}G_{D,\rm f}(x,y)$ 为实际有限自由二点给出的总一阶预算。若希望沿用终盒检验，要求 $F\le C_\rho h_s/M_s^2$。取 $c_\delta>0$ 充分小。当 $L$ 充分大且 $x,y\in A$、$|x-y|_\infty\le c_\delta2^t$ 时，有 $G_{D,\rm f}(x,y)\ge c'_\delta h_t$。这里左端记录的内侧增长使 $\chi_{c2^t}\le\chi_{2^t}/2$，用剩余壳质量与 MMS 取得中心近点的全格下界 $c' h_t$。有限自由盒六面镜像在每个像点只需支付 $O_\rho(h_s)$，由右端严格历史对轴相关的上盖，且 $h_t/h_s=2^{(3/2-\delta)L+O(1)}$。[严格历史的近点下界与六面费用](magnetic-flux.md)

写 $U_s=m^+(\lfloor\rho2^s/8\rfloor)$，则 $M_s\le m_x\le U_s$，令 $\Gamma_s=U_s/M_s$。上述点对的总期望重数至多 $F/(c'_\delta h_t)$。因此无论怎样查边，要用一枚这种近对出具实连接证书，其成功概率均满足

$$
 P_{\rm near}\le F(1+C_\delta U_s^2/h_t)
 \le C_{\rho,\delta}\left[2^{-E_s}
           +\Gamma_s^2\,2^{-(3/2-\delta)L}\right].                     \tag{4}
$$

第一步仍是逐对的 $G_{D,\rm f}+m_xm_y$。该估计也解释了把全部候选集中到一个左端尺度小块的成本。若保留原数量的候选对，其自由一阶质量每对至少 $c' h_t$；若要维持同一自由预算，则须相应减少近对数量。这里约束的是用一阶自由二点支付的检验。若能直接压低许多高度重叠候选对的自由**并事件**，可另行计数。

最后考虑 $\Gamma_s$ 的波动。给整数 $K\ge1$，使用 $\rho_i=16^{-i}\rho$，$1\le i\le K$，每一项都是预先固定、适合单截止的比例。各自的 $M_{s,i},U_{s,i}$ 按上式定义。在长段右端 $s$ 选择 $\Gamma_{s,i}$ 最小的 $i=i(s)$。这些选择只用确定的热力学均值，同一选定盒的两列种子和查询仍来自该盒本身。固定 $K$，长度大于 $m\gg K$ 的各相邻记录右端相隔超过 $m$。同一右端的 $K$ 个半径区间 $[\lfloor\rho_i2^s/8\rfloor,\lfloor\rho_i2^s\rfloor]$ 两两分离，不同长段的整组区间也分离。由单臂单调性及临界多项式下界 $m^+(r)\ge c/r$，

$$
 \sum_{\substack{[t,s]\text{ 长记录}\\s\le N}}\log_2\Gamma_{s,i(s)}
 \le K^{-1}\!\sum_{s,i}\log_2\Gamma_{s,i}
 \le (N+O_{K,\rho}(1))/K .                                             \tag{5}
$$

有限小半径另作 $O_{K,\rho}(1)$ 项。原始最外截止的 $M_s$ 不超过任何 $M_{s,i}$；每一所选终盒只须满足自身的一阶预算。记 $x_j=3j/2+\log_2 h_j$。对 (4) 取负对数并在完整长段相加，得到

$$
 \sum_{[t,s]}-\log_2 P_{{\rm near},s,i(s)}
 \ge \sum_{[t,s]}\min\{E_s,\tfrac32L-(x_s-x_t)\}
           -2N/K-O_{K,\rho,\delta}(1+N/m).                           \tag{6}
$$

先固定 $K$ 取前缀极限，再增大 $m$，最后可取任意大的固定 $K$。这样，长段右端即使有局部单臂陡降，在合适的有限组真实截断中也只需摊付任意小的前缀平均误差。全高斯时右边的主和正是先前前缀预算必须支出的量；$p_*=6/5$ 时 $3/2-\delta$ 比单段的 $\kappa_\delta$ 大 $4\delta$。即使近对的查询费用为零、成功负对数仅记一次，这一方案也没有从整个前缀省下固定正比例。实际剩余问题是主动选择相隔更远的点、控制它们的真实同簇及查询代价，或找到比自由一阶候选对和更小的并事件上界。[前缀的长段支出式 (4)](arm-scale-return.md) · [临界单臂的多项式下界与环带](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/annular-screening.md)

## 同块对称探针的自由并事件有双向界

考虑任意有限组编号 $j$ 的探针，各组具有任意确定强度 $\lambda_{j,x}\ge0$。每组的红、蓝列采用相同空间强度，所有组、列及站点的计数为独立 Poisson 变量，独立于 FK 图。候选只取同一组内的全部红蓝有序对。各组支撑可以重叠，同一对物理位置在不同组中的探针各有独立标号。令 $X$ 为有限自由图中实连的候选对总数，$F=\mathbb E_{\rm f}X=\sum_{j,x,y}\lambda_{j,x}\lambda_{j,y}G_{D,\rm f}(x,y)$。则

$$
       \frac{F}{(1+\sqrt{3F})^2}\le Q(X>0)\le\min(1,F).               \tag{7}
$$

给定 FK 图，各组、颜色在簇 $C$ 上的探针数独立，均值 $a_{j,C}=\sum_{x\in C}\lambda_{j,x}$。写 $D_j=\sum_C a_{j,C}^2$、$F_j=\mathbb E D_j$、$D_*=\sum_j D_j$。因 $X$ 是每组每簇的红、蓝探针数乘积之和，

$$
 \mathbb E(X^2\mid\omega)=D_*^2+D_*+2\sum_{j,C}a_{j,C}^3.
$$

在同一个自由盒给每簇抛公平符号，令 $S_j=\sum_x\lambda_{j,x}\sigma_x$。则 $\mathbb E(S_j^2\mid\omega)=D_j$，条件 Jensen 及零场铁磁 Lebowitz 四点不等式给 $\mathbb E D_j^2\le\mathbb E S_j^4\le3F_j^2$。由 $L^2$ 三角不等式，$\|D_*\|_2\le\sqrt3 F$；另有 $\sum_{j,C}a_{j,C}^3\le D_*^{3/2}$，从而其期望至多 $\sqrt3 F^{3/2}$。对 $X$ 作二阶矩下界即证 (7)。若每组两列均取同样的确定枚数，各列内部按同一分布独立有放回抽样，结论也保持。相应的跨站阶乘矩不超过同强度 Poisson 的，展开 $X^2$ 的非负项只会减少。[自由 Ising 的四点 Lebowitz 界与格点模型](https://arxiv.org/html/1912.07973v4#S2)

特别地，若 $Q(X>0)\le1/12$，则 $F\le4Q(X>0)$。把两列探针成批放在相同的各个左端尺度小窗内、允许同窗所有配对时，即使直接以自由并事件而非自由一阶和定预算，前缀障碍 (4)–(6) 仍成立。只认证其中一个由边图挑出的严格子事件、或使用两种磁方差极不相称的组内强度时，(7) 的下界尚不能照搬。

组内异形的红蓝强度也有量化版本。记各自的自由磁方差为 $v_j,w_j$，交叉磁协方差的和仍为 $F$，置 $B_*=\sum_j\sqrt{v_jw_j}$。相同的条件计算给

$$
 Q(X>0)\ge
 \frac{F^2}{F+3B_*^2+\sqrt3\sum_j(v_j\sqrt{w_j}+w_j\sqrt{v_j})}.     \tag{8}
$$

确实，对每组 $\sum_C a_C b_C$ 的 $L^2$ 范数用两次 Cauchy–Schwarz，上盖为 $\sqrt{3v_jw_j}$。混合三次项满足 $\mathbb E\sum_C a_C^2b_C\le\mathbb E[(\sum a_C^2)\sqrt{\sum b_C^2}]\le\sqrt3 v_j\sqrt{w_j}$，交换颜色同理。特别地，若两列强度调到每组 $v_j=w_j$，则分母至多 $F+3B_*^2+2\sqrt3 B_*^{3/2}$。这允许各组的空间形状不同。例如 $B_*\le1$ 且实际 $Q(X>0)=o(F)$ 时，必须有 $B_*\gtrsim(F^2/Q(X>0))^{2/3}$。因此希望让自由并事件比一阶和小很多时，可以直接用两列自身磁方差与交叉磁协方差检验所需的失配。
