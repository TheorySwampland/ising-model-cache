# 预给有号磁窗族的局部可辨识判据

固定开球 $D\subset\mathbb R^3$。在 $C_c^\infty(\mathbb R^3)$ 中预给一列实普通磁窗 $h_1,h_2,\ldots$，均支撑于 $\bar D$，记其代数线性包为 $A$。不要求有公共正帽或任何阶数的统一导数增长率。给定条件为
$$
     h\in A,\quad h|_U=0\text{ 于某个非空开球 }U\Subset D
                  \quad\Longrightarrow\quad h=0.                         \tag{1}
$$
每一非零线性组合均须在整个球内局部可辨。沿[基础原稿](../input/foundation.md)任一已收敛方差归一实格距子列，有同一原临界态的局部对称张量列，使全部固定磁阶、全部普通紧支光滑位移获得真实平移 Ward。各阶的一只磁窗 $g\in C_c^\infty(D)$ 完全任选，其余各自在 $A$ 任取；也允许自由窗支撑于 $\bar D$ 并光滑延零。应变可在全空间取任意紧支光滑对称测试，各这样的混合源给一次插入的分布。允许窗口重叠。一般非 Gaussian 分支使用含条件创新的原格实现，对这一实现，(1) 同时是必要条件，包括变号磁窗。Gaussian 分支直接采用[质量分辨的原格全 Ward](https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/spectral-contact.md)。

## 有限个局部评价与一个自由磁槽

设 $A_j=\operatorname{span}(h_1,\ldots,h_j)$，$V=H_0^4(D)$，用零延拓。$V$ 的单位球在 $C^1$ 中相对紧，且包含上述所有普通自由窗。固定锚邻域 $U\Subset D$。由 (1)，$U$ 内所有点的评价张成 $A_j^*$。选取有限个点、相应的插值基，得到有限秩投影 $P:V\to A_j$，仅用 $U$ 内评价，且 $P|_{A_j}=1$。本档的投影范数可以很大。

置 $\mathcal H=V\widehat\otimes_2 A_j^{\widehat\otimes_2(n-1)}$。其每个元素作全部磁槽对称化后记为 $B(y_1,\ldots,y_n)$，作为 $C^1$ 函数零延拓。对实际非 Gaussian 切线，采用[单磁局部识别](magnetic-observability.md)及[稀疏谱刚性](sparse-spectrum-rigidity.md)。两者给出：若紧支分布 $b$ 及其与真磁协方差 $K$ 的卷积在某开球均为零，则 $b=0$。允许白接触项。由[条件创新的原格计算](quasianalytic-cross-ward.md)，在 $U$ 内用 $n-1$ 个互异创新乘一只局部普通磁探针或另一创新，得到第 $n$ 阶对称连通评价
$$
   f_1(u_1)\cdots f_{n-1}(u_{n-1})\,\ell(f_n)
              \quad\text{的置换平均},\qquad
     \ell(f)=\langle K*\varphi,f\rangle\quad\text{或}\quad f(u_n).     \tag{2}
$$
这里 $n\ge2$ 为偶数，$\varphi$ 或 $u_n$ 可避开前面有限个点。给原格有限站作精确条件求和后，固定阶段的所有低于 $n$ 的连通读数趋零。奇数阶由零场磁翻转消失。

若某个 $\mathcal H$ 元素消去 (2) 的全部读数，固定 $n-1$ 个互异 $u_i\in U$，令 $b(y)=B(u_1,\ldots,u_{n-1},y)$。两种读数使 $b=K*b=0$ 于避开这些站的开球，故 $b=0$ 于全空间。连续性及置换使 $B$ 在任意至少 $n-1$ 个槽取于 $U$ 时均为零。令 $P_i$ 表示上述局部插值在第 $i$ 槽的作用。这一消失给 $\prod_{i\ne k}P_i B=0$，且 $\prod_iP_i B=0$。另一方面有恒等式
$$
                 B=\sum_{k=1}^n\Big(\prod_{i\ne k}P_i\Big)B
                          -(n-1)\Big(\prod_iP_i\Big)B.                   \tag{3}
$$
在至多一个槽不属于 $A_j$ 的纯张量上，将自由槽分成 $P$ 和 $1-P$ 两项即得；其余各槽的 $P$ 都是恒等。由线性与连续性对 $B$ 成立，故 $B$ 全局为零。这个一步插值不需对自由窗取任何不稳定的解析延拓。Hilbert 正交补定理遂使局部探针在消去对称化零空间的对偶中范数稠密。

## 连通目标及实际格点

在各固定磁阶，使用[球内应力公式](quasianalytic-cross-ward.md)的连通目标。选 $p\in D$，对一般对称测试 $H$ 和 $z=y-p$ 置
$$
 L_b(H;y)=z_iH_{ib}(p)+\int_0^1(1-t)z_i z_l
   (\partial_i H_{lb}+\partial_l H_{ib}-\partial_b H_{il})(p+tz)\,dt .
$$
对于 $H=e(v)$，$L$ 为 $v$ 减去其在 $p$ 的共同刚性部分，后者由原磁律的 Euclidean 不变性消失。若 $C_n$ 为真磁连通有号测度，则目标为
$$
          -\sum_i\big\langle C_n,\operatorname{div}_{y_i}
                                     [L(H;y_i)B(Y)]\big\rangle .
$$
它在 $\|H\|_{C^2(\bar D)}\|B\|_{C^1}$ 下连续；含所有磁碰撞。由二阶 Taylor 网和单位分解在 $C^2$ 中逼近 $H$，误差 $O(\ell\|H\|_{C^3})$。每个网心的测试分量及导数只需逼近一个磁泛函。每个网心附近选趋零的球 $U\Subset D$，边缘网心向内借一小球；由 (3) 可在 $\mathcal H^*$ 内任意精确拟合。依偶阶由低至高修正本档已有探针的高阶连通余项；它们由局部点值及原磁矩构成，也是对称化后的连续泛函。新加高阶探针的低阶连通极限为零。最后乘回普通源的固定阶磁矩，恢复全部原矩的 Ward。

第 $j$ 档处理前 $j$ 阶及 $A_j$。可在每档以独立于 $j$ 的 $V$ 范数度量磁测试，并给有限维 $A_j$ 沿用 $V$ 的子空间范数。故每个固定伙伴在所有后档的范数恒定。固定档的有限份创新、格点差分转置、普通磁读数按[交叉窗原稿的原格返回](quasianalytic-cross-ward.md)办理，所需有限网由 $V\hookrightarrow C^1$ 的紧嵌入与其余槽的有限维性给出。先按全部有限系数支付误差，再升档，保留完整原磁子列。对于一般 $H$ 极限仍是上述球内公式的原矩组合，对所有位移应变取得题面符号和单位系数。

例如对任意光滑、实、支撑为 $\bar D$ 的窗 $h$ 和任意光滑微分同胚 $\Phi$，可预给伙伴族 $h\,p(\Phi)$，其中 $p$ 遍历实多项式。任一非零多项式不能在开球像上恒零，且 $h$ 的非零集稠密，故 (1) 成立。$h$ 可变号，$\Phi$ 无解析要求。一般的 (1) 只需检验有限维线性关系。

## 有号伙伴的必要性

若 $0\ne h\in A$ 在某个 $U\Subset D$ 恒零，则在非 Gaussian 分支 $\nabla(K*h)$ 不可能在 $U$ 恒零。否则对每个 $i$，紧支分布 $b=\partial_i h$ 及 $K*b$ 在 $U$ 同时为零；单磁识别给出 $\partial_i h=0$ 于全空间，与 $h$ 非零紧支矛盾。卷积在 $U$ 光滑。选小闭球 $Q\subset U$、常向量 $c$ 及正普通自由窗 $g$ 支撑在 $Q$，使
$$
                        \int g(y)c\cdot\nabla(K*h)(y)\,dy\ne0 .
$$
取位移在 $Q$ 近旁为 $c$、紧支于 $U$。其应变与两个磁窗均有正距，真实两窗 Ward 即为上式。上述构造中每一项至少有一枚创新，细原格上没有外磁命中该站，给定其余自旋后读数严格为零。这把局部可辨条件的失效检出到整个相对荷，即便 $h$ 的正负贡献可能互消。其适用范围为带局部创新的这条原格路线；一般应力的源外传播仍需独立构造。
