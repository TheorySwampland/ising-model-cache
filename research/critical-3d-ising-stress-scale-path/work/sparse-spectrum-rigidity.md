# 稀疏无界质量谱上的原磁场刚性与平移应力

设一条实际三维临界 Ising 磁矩子列的协方差为
\[
 c_0\delta_0+\sum_{m\in D}c_mY_m,\qquad Y_m(x)=e^{-m|x|}/(4\pi|x|),\qquad
 c_m>0,\quad \sum_{m\in D}\frac{c_m}{1+m^2}<\infty .
\]
允许一个零质量，正质量互异、在每个有界区间只有有限个，且满足
\[
                       \sum_{m\in D,\ m>0}m^{-1}<\infty.                 \tag{1}
\]
在这**同一条**子列上，完整磁场为 Gaussian；原格上有物理支撑收缩的对称张量，在所有固定磁阶和任意紧支测试上给出含重叠接触的平移 Ward，并有各正镜距的应力真空反射配对。谱权可无指数矩，甚至总质量可无穷。这里判定具有这种谱的实际子列，尚未选出这样的临界尺度。

[欧氏磁窗的精确单质量制备](magnetic-observability.md)识别了跨严格单侧切口的一磁向量。本证明在重建的实时间理论使用不同的紧支核，由真空零向量得到所有磁矩阵元的方程，再恢复质量截断场的点局部性。这一步需要多磁局部交换。

## 紧支撑的实时间筛选

由[基础输入](../input/foundation.md)的 Gibbs 接触分裂、完整 Euclidean 协变、反射正性、聚类和 Wick 上界，对**去掉独立白噪声后的正则场**使用[重建条件的核对](spectral-rigidity.md)。具体地，减去独立接触配对后的矩是无部分对角质量的局部可积密度；使用接触正规序得到正则反射内积，Wick 上界给同一 Schwartz 半范数的 \(C^n n!\) 控制。因完整旋转已有原稿，无须长程积分条件。Eckmann–Epstein 重建给真空循环的局部标量 Wightman 场 \(A\)、唯一真空 \(\Omega\) 及正能谱，二点 Källén–Lehmann 测度为 \(\sum c_m\delta_m\)。白噪声留到最后返回。

写 \(s(p)=(p^0)^2-p_1^2-p_2^2\)，\(e_0=\mathbf1_{0\in D}\)。整函数
\[
              P(s)=s^{e_0}\prod_{m\in D,\ m>0}(1-s/m^2)
\]
在紧集上正常收敛，所有根均为单根。给定 \(\epsilon>0\)，可选支撑于实时间坐标的欧氏半径 \(\epsilon\) 球内的偶光滑概率核 \(u_\epsilon\)，使每个下列乘子都是同球内实光滑紧支核的 Fourier 变换：
\[
       P(s(p))\widehat u_\epsilon(p),\qquad
       \frac{P(s(p))}{s(p)-r}\widehat u_\epsilon(p)
                    \quad(r=m^2,\ m\in D).                              \tag{2}
\]
商在分母为零处取其解析值。核 \(u_\epsilon\) 本身可以与所留质量无关。

取非负、偶、径向、单位球内的光滑概率窗 \(u\)，且其协方差正定。可取 \(C\) 使 \((1+|t|^2)|\widehat u(Ct)|\le1\) 对所有实 \(t\) 成立。原点用严格二次下降，离零的紧环上 \(|\widehat u|<1\)，无穷远用快速衰减。以 (1) 选 \(J\)，使尾部半径和 \(C\sum_{j>J}m_j^{-1}<\epsilon/2\)。取半径 \(\epsilon/2\) 内普通光滑概率核，卷上尺度 \(C/m_j\) 的所有尾部概率窗，得 \(u_\epsilon\)。卷积的概率测度极限支撑在所给球内，最初的光滑窗给光滑性。对 (2) 的有限截断，在每个尾部窗上加相应微分算子；每个尾乘子的绝对值由
\[
        |1-s(p)/m_j^2|\,|\widehat u(Cp/m_j)|\le1
\]
控制。保留一个根时只去掉相应的微分因子，留下概率窗和一个有限常数。前 \(J\) 个因子与可选零质量因子都是有限微分，只产生固定的多项式代价。各有限 Fourier 积逐点收敛，并由最初光滑窗的快速衰减乘固定多项式支配，故逆变换及所有导数一致收敛。每个有限卷积均在指定球内，极限亦然。这一做法避免将 Minkowski 二次型误当作正定的欧氏二次型。

## 从真空方程到每个场槽

令 \(v_\epsilon\) 取 (2) 的第一个乘子。二点壳积分给 \(A(v_\epsilon(\cdot-x))\Omega=0\) 对每个实平移 \(x\) 成立。该算符在共同 Wightman 多项式域上对称而可闭。取其支撑的类空补内一个开球；开球内的场多项式与该算符交换，故它消去这些多项式作用在真空得到的向量。[Reeh–Schlieder 定理](https://www.numdam.org/item/AIHPA_1977__27_3_221_0/)给出这些向量稠密；闭包的核为闭集，故算符消去整个共同域。此处无需定量控制局部多项式的范数。

对共同域的任意 \(\xi,\eta\)，取标量温和分布 \(M(x)=\langle\xi,A(x)\eta\rangle\)。刚才的结论给 \(P(s(p))\widehat u_\epsilon(p)\widehat M(p)=0\)。因 \(u_\epsilon\) 为支撑收缩的概率核，\(\widehat u_\epsilon\to1\) 在每个实紧集上一致，遂有
\[
                         P(s(p))\widehat M(p)=0                          \tag{3}
\]
在局部分布意义成立。此式不要求 \(P\) 是 Schwartz 乘子。它控制任意多磁乘积中的单槽矩阵元，包括在乘积内部的场。

给定实 \(\chi\in C_c^\infty(\mathbb R)\)，定义 \(A_\chi(f)=A(\mathcal F^{-1}[\chi(s(p))\widehat f(p)])\)。这是共同域上的温和、Poincaré 协变的实标量场，因光滑乘子及其各阶导数在实动量上多项式有界。为证明局部性，设
\[
 F_\chi(s)=\sum_{r\in D^2}\chi(r)\frac{P(s)}{(s-r)P'(r)},\qquad
 D^2=\{m^2:m\in D\}.
\]
和只有有限个非零项。令 \(w_{\chi,\epsilon}\) 为 (2) 给出的 \(F_\chi(s(p))\widehat u_\epsilon(p)\) 的紧支核。在每一个实 \(s\) 邻域，\(F_\chi(s)-\chi(s)\) 是 \(P(s)\) 的光滑倍数；根处用一维光滑除法。因此 (3) 给出的共同域算符等式为
\[
             A(w_{\chi,\epsilon}* f)=A_\chi(u_\epsilon*f).              \tag{4}
\]
理由是两边测试之差给 Fourier 矩阵元的乘子在每个紧动量区间均消失于 (3) 的商关系；乘上 \(\widehat u_\epsilon\) 后两边本身都是温和乘子，故可在 Schwartz 空间测试。特别在零质量锥顶也只用单变量 \(s\) 的光滑除法，无须把壳写成坐标图。

若 \(f,g\) 为紧支类空分离测试，两只略增厚的支撑仍类空分离；对它们分别使用 (4) 即得两截断场之间（也与原场之间）的局部交换。严格地说先在任意矩阵元中用 (4) 换掉两槽，再让 \(\epsilon\downarrow0\)；\(u_\epsilon*f\to f\) 在 Schwartz 空间中成立，乘积矩阵元的连续性来自原 Wightman 分布。这一局部性结论不能仅从在真空上选出了有限个质量推出。

## 有限带宽场回到原格

限制到 \(A_\chi\) 的循环真空子空间。谱条件、唯一真空、温和性、局部性和 Poincaré 协变均成立。二点谱为 \(\sum c_m|\chi(m^2)|^2\delta_m\)，只剩有限个质量。于是 [Baumann 定理 1](https://doi.org/10.1063/1.527188) 在三个时空维度直接给 \(A_\chi\) 的全部真空矩为广义自由场的 Wick 配对，含零质量时同样成立；该定理的指数加权温和性条件在有限质量带上自动满足。取同一个在原点附近为一的 \(\chi\)，并令 \(\chi_L(s)=\chi(s/L)\)，\(L\uparrow\infty\)。对固定 Schwartz 测试，\(\chi_L(s(p))\widehat f(p)\to\widehat f(p)\) 在 Schwartz 空间成立：改变乘子的区域有 \(|p|\gtrsim\sqrt L\)，其导数的多项式包络与 \(L\ge1\) 无关。故全部固定阶 Wightman 矩收敛到原矩，Wick 配对也收敛，得到原场的广义自由性。

经重建，这些矩给出磁正则部分在严格时间排序上的 Schwinger 函数；任意互异构形可选一时间方向严格排序。正则矩和 Wick 配对均无碰撞对角质量，所得等式作为完整分布成立。加回独立 Gaussian 白接触，再用磁场矩确定性，得到所述原磁律。

此时[原格分辨质量的构造](https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/spectral-contact.md)的全部条件在原子列成立。取原归一化下的质量槽、秩二中心化梯度积、质量迹项及 \(-c_0\delta_{i\nu}:E^+E^-:/2\) 的 DLR 接触反项，按该稿的慢对角同时处理所有磁阶。两腿测试给 \(-\sum_m c_m(f\partial_\nu Y_m*g+g\partial_\nu Y_m*f)-c_0\partial_\nu(fg)\)，其余腿 Wick 配对，故可含任意重叠。计数函数满足 \(N(M)\le1+M\sum_{m>0}m^{-1}\)，从而对每个 \(d>0\) 及固定 \(k\)，\(\sum_m(1+m)^k e^{-dm}<\infty\)。[同一原格张量的反射平方](mass-resolved-charge.md)因而可与全部一次 Ward 在同一慢阶段实现。

在任意一条**非 Gaussian 实际切线自身**，上面的逆否命题与[单根可观测性](magnetic-observability.md)穷尽了谱支撑的两种情形。其传播谱必有有限聚点，或其正质量局部有限而倒数和发散。因而任意小探针球的磁卷积与 DLR 局部槽在每个紧球、长方体的各固定 \(C^k\) 测试空间中稠密。该结论允许其它尺度有 Gaussian 切线。对这类非 Gaussian 子列，单根稠密性到原态中同一多磁应力的闭合仍是问题。
