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
