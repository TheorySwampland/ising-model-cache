# 带源奇边分量的横向删盒

**结论。** 出尖端后，第二个子盒的命中下界可用实际未揭示图上的二点函数降幅验收。降幅按第二盒的割迹分成非负项；若保有面积阶的跨割小方格，全部两接触项的总贡献指数小。未证典型历史下的正降幅。

## 尖端之后的实际模型

在有限图作可预测的尖端优先查询：每次查询尖端的一条未读边，奇回答使尖端跨过去，偶回答保持尖端，均删除该边。到消源之前，已读奇边有一条从原根到当前尖端 \(u\) 的奇边路；在完整记录条件下，未读图 \(H\) 上的奇边子图是真正的 \(\{u,b\}\) 源律。这是 [TIP4–7](https://github.com/ACACIA0047/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/tip-priority-current-transverse-budget.md) 的单色情形，也可直接把路径揭示的固定边权从高温展开约掉。

设尖端已访问第一盒，\(A\) 是与之分开的第二个子盒，不含 \(u,b\)，\(O=H\setminus A\)。[完整奇边分量比较 (3)](https://github.com/ACACIA0047/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/native-current-geometry.md) 给
\[
 \mathbb P(\text{原根奇边簇访问 }A\mid\text{记录})
 \ \ge\ \mathbb P_H^{ub}(\text{剩余根簇访问 }A)
 \ \ge\ 1-G_O(u,b)/G_H(u,b).
\]
这是下界，不是命中概率等式；它只用实际未揭示图。只把 \(A\) 放在另一个方向上并不迫使降幅；已读零边可以阻断它与其余未读图的连接。

## 割迹分解排除两接触截断

设 \(E_\times\) 是残余图 \(H\) 中从 \(A\) 到 \(O\) 的割边，\(\Gamma\subset E_\times\) 为奇边割迹，\(t=\tanh\beta_c\)。记 \(Y_J\) 为无源偶子图配分和，\(r=G_O(u,b)/G_H(u,b)\)。以 \(\partial_A\Gamma,\partial_O\Gamma\) 记录各侧端点奇偶，同[割迹公式](cut-trace.md#两种揭示顺序)，
\[
 p_{\{u,b\}}(\Gamma)-r p_\varnothing(\Gamma)
 =\frac{Y_OY_A}{Y_H\,G_H(u,b)}t^{|\Gamma|}
 \langle\sigma_{\partial_A\Gamma}\rangle_A
 \operatorname{Cov}_O(\sigma_u\sigma_b,\sigma_{\partial_O\Gamma})\ \ge 0.
\]
重复端点按奇偶消去，\(\sigma_\varnothing=1\)。非负用 GKS，无须除以任何可能为零的侧相关函数。逐项求和恰为 \(1-r\)。

取轴对齐的整格立方盒 \(A\)。每个外顶点至多接一条割边，所以 \(|\partial_O\Gamma|=|\Gamma|\)，「两个外源」恰对应两条割边。若 \(H\) 在该割保有 \(m\) 个两两边不交、各有两条割边的完整单位方格，[方格翻转的二项支配](cut-trace.md#微观割迹必稠密)对这张 \(H\) 仍逐记录成立。因此对充分大 \(m\)，
\[
 0\le\sum_{|\partial_O\Gamma|\le 2}
        [p_{\{u,b\}}(\Gamma)-r p_\varnothing(\Gamma)]
 \le p_{\{u,b\}}(|\Gamma|\le 2)\le e^{-c m}.
\]
特别地，\(m\gtrsim R^2\) 时，不能靠在**完整模型的割迹展开**里把所有位置各异的两接触项加起来支付固定降幅；局部方格造成的稠密迹必须先正确求和。这个结论不排除完成该求和后出现有效的低维响应，也不排除其它记录上的机制。

另一个不同操作是恢复 \(A\) 里的一个区域、仅留下两条真实附着边 \((i,s),(j,t')\)。积分区域确切生成有效长键，\(\tanh J_*=t^2G_A(s,t')\)（若只恢复子域，用该域的 \(G\)）。它对 \(G_O(u,b)\) 的提升恰为
\[
 \frac{\tanh J_*}{1+\tanh J_*G_O(i,j)}
     \operatorname{Cov}_O(\sigma_u\sigma_b,\sigma_i\sigma_j).
\]
这是单独的下比较，不能把多个这样的改图提升自动加总。下一步需要在实际停下的记录上，定量控制稠密源的多自旋协方差，或另找不依赖逐个删盒的空间扩展估计。

## 真正经过与外域重加权

记 \(D_H=\{u\leftrightarrow b\text{ in }H\}\)，\(D_O=\{u\leftrightarrow b\text{ using only }O\}\)。在原全图 FK 律下 \(D_O\subset D_H\)，且未切开的外域边缘支配完全自由的 \(O\) 图，故严格拆分为两个非负量：
\[
 1-r=\underbrace{\phi_H(D_O^c\mid D_H)}_{\text{每条路径都走过 }A}
       +\underbrace{[\phi_H(D_O)-\phi_O(D_O)]/G_H(u,b)}_{\text{只走外域的概率也提高}} .
\]
这个拆分也能在前一节逐个迹读出。给定外侧标记 \(U=\partial_O\Gamma\)，令 \(E_U\) 为每个外域簇含偶数个 \(U\) 标记，\(J_U\) 为两根在不同簇、这两个簇各含奇数个 \(U\) 标记而其余簇均偶。Edwards–Sokal 给 \(E_{U\triangle\{u,b\}}=(D_O\cap E_U)\sqcup J_U\)，故迹中的自旋协方差等于 \(\phi_O(J_U)+\operatorname{Cov}_{\phi_O}(\mathbf1_{D_O},\mathbf1_{E_U})\)。两项非负（\(E_U\) 对开边递增），在完整割迹权重下求和恰对应上式两项。它们分别测量「不可绕过」和「外域边缘律改变」，不能把「根簇碰过盒」当成前者。

## 保连通的有限手术

在一张实际剩余图 \(H\) 中，若有从 \(u\) 到 \(z\in A\) 的直轴链 \(\gamma\)（长度 \(d\)）、\(b\notin\gamma\)，以及链外一圈完整的一格厚格点边（对每段含截面 \(3\times3\) 去中心的八点圈，并在两端闭合），则可使 \(A\) 成为必经盒，且不额外付 \(G_H(u,b)\) 的小概率。

选确定的 \(O(d+1)\) 条手术边：开链内部键；让 \(z\) 向外圈保留一条开边，关掉链的所有其它出边；沿完整外圈开一棵连接**所有**链外邻点的树。实际缺失的出边不用关，链、选定出口和外圈树所需边须完整。从任何此前 \(u\) 到 \(b\) 的路径取最后一次离链，其尾段完全不触链，且只可能碰到手术新增的开边，未被切断。新链经 \(z\) 和外圈能接回该尾段。另一方面从 \(u\) 走到链外的唯一出口在 \(z\)，故任何新 \(u\) 到 \(b\) 的路径都访问 \(A\)。

固定其余边；任何允许原根对相连的外部配置，在手术后也相连且必经 \(A\)。FK 的单键条件开、关概率都有固定正下界，故整个指定边模式的条件概率至少 \(e^{-C(d+1)}\)。对其余边积分，原根对相连概率不大于允许连接的外部配置总概率，得
\[
 \phi_H(D_O^c\mid D_H)\ge e^{-C(d+1)}.
\]
所有要求都是未揭示图上的，不是对任意历史的下界。这支付了近尖端固定距离，但宏观横移 \(d\asymp R\) 时只给指数弱的估计。关键仍是实际记录是否已经生成可复用的宏观通路，并能以少量边阻止绕行；逐键强制不能代替该输入。
