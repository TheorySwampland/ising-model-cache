# 从原 FK 簇的切断概率下界实时间响应

取有限自由盒 $\Gamma$、两枚非负红磁化源 $A,B$，其支撑相离。记 $C=\sum_{a,b} f_A(a)f_B(b)G_\Gamma(a,b)>0$。带标记 FK 试验按质量 $f_A(a) f_B(b){\bf1}_{a\leftrightarrow b}\,d\phi_\Gamma(\omega)/C$ 抽取 $(a,b,\omega)$。在 $\omega$ 上再均匀抽边界为 $\{a,b\}$ 的模二子图，记其中带源奇边分量为 $S$。下面只删离开两源支撑的顶点，不会直接删掉源。

取独立随机顶点集 $W$，在 $\Gamma\setminus W$ 上保持自由边界、相同剩余边耦合与两枚源，记跨源二点为 $C_{\rm del}(W)$。三个完全在**原图**中测量的量给出

$$
\mathbb P(W\cap P_{ab}(\omega)\ne\varnothing)
\ \le\ \mathbb P(a\not\leftrightarrow b\text{ in }\omega\setminus W)
\ \le\ \mathbb E_W[1-C_{\rm del}(W)/C]
\ \le\ \mathbb P(W\cap S\ne\varnothing). \tag{1}
$$

其中 $P_{ab}(\omega)$ 为单独删掉一枚就能断开两端的内部顶点集。第一项只是全部切断方式中的一部分，最后一项要求所抽的一条原生分量与删点集相交。概率均保留完整的磁化端点权重。

中间第一个不等式可直接由 FK 域 Markov 性得到。给定 $W$ 及所有与它相接的 FK 边，剩余图上的边界接线至少是自由接线，剩余开放边上的增事件由其自由 FK 测度从下支配。因此

$$
\phi_\Gamma(a\leftrightarrow b\text{ using only retained edges})
\ge G_{\Gamma\setminus W}(a,b).
$$

原图中的这次连通自动给原图两端连通。将其从 $\phi_\Gamma(a\leftrightarrow b)$ 中减去，再用端点权重求和并除以 $C$ 即得 (1) 的切断下界。最右侧由完整原生记录的删域比较给出。每条原生分量也包含每个 $ab$ 单点割，因为它确有一条开放路径通向两端。[原记录与删点损失](native-tree-charge.md)

特别地，对[固定两时间层的四个空间圆盘](separated-retarded-bound.md)，取任一原红跨层配对，设蓝色为另一配对。在内区生成树删点，并把它限制在任一与两端分离的中间窗。可用实际轴向二点的树，也可完全用 $u_0=1,\ u_j=(1+2^{2(j-1)})^{-3/4}$ 生成每层概率 $u_{j+1}/u_j$。后一选择对应 $p=3/2$，不需要知道实际 $h_R$。在每个足够大的原 SQ 半径上，两种选择均给出

$$
\mathcal D_R\ \ge\ c\;\mathbb P_{\rm FK}^{AB}
  (a\not\leftrightarrow b\text{ in }\omega\setminus W). \tag{2}
$$

实际核先用[实时间删点下界 (3)](separated-retarded-bound.md)再用 (1)。对替代核，实际 $G/h_R\le C K_{3/2}$，树根 $L\asymp R$ 处的归一化 $K_{3/2}$ 轴向值有常数上下界；故树渗流命中的上界至多是实际临界 $h_R/E_G(T)$ 的常数倍。把 $T$ 取成红记录中位于中间窗的顶点即可（空集容量取零）。两色端点及蓝源势的临界估计与原读数相同。对[四面体的四枚光滑体源](tetrahedron-contact.md)，同样的论证还下界指定配对的原生接触率。$p=1$ 核需另加 $Rh_R\gtrsim1$。

若合并 $k$ 次独立树删点 $W_1,\ldots,W_k$，并集切断的概率仍给 $\mathcal D_R$ 一个下界，系数为 $c/k$。一次联合切断未必由某次单独切断触发；用 (1) 最右端的**原生命中**对并集作并集界，再回到单树的容量即可。反过来，若某条 SQ 子列为高斯，上述实时间读数趋零，[尖锐层四点的高斯传递](sharp-time-trace.md)及 (1)–(2) 迫使任意固定 $k$ 的树并集以趋零概率切断原条件 FK 簇。证明它们在精确临界具有正切断率，仍需对真实源簇的连通几何作下估计。

在固定亚临界温度，用同一原 FK 源条件和独立的 $p$ 次树。由[高温最优能量 (6)](native-tree-charge.md)，(1) 中的删点损失和切断率都至多 $C_\beta/\log R$（$p=1$）或 $C_{\beta,p}R^{1-p}$（$p>1$）。这里已经除去红源原二点的指数小量，故检验的是一个条件概率。
