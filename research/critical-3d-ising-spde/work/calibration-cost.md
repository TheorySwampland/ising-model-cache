# 在同一份独立外场中改变格点校准

2026-11-30，作者推导。在同一零场 Ising 模型和同一套高斯种子上，改变普通磁场逐点振幅。真实平衡自旋的重加权代价由物理外场改变量的平方和决定。在严格记录上，若每点的相对振幅改变量趋零，改变校准的对数似然还满足高斯极限。原磁化本身无须高斯化。这给出了移远自由壁的计算中保留旧外场权重的误差控制。

## 同种子 Gibbs 权的相对熵

取 \(X_i=\sqrt{w_i}\sigma_i,\ K=\mu XX^{\mathsf T},\ K_{ii}=w_i,\ 0\preceq K\preceq I\)。对角矩阵 \(B={\rm diag}(b_i)\)、\(D={\rm diag}(d_i)\) 作用在自旋的共轭坐标上。两种真实场为 \(\sqrt{w_i}b_i g_i\) 和 \(\sqrt{w_i}(b_i+d_i)g_i\)，其中 \(g_i\) 独立标准高斯。以 \(\mu_{Bg}\) 记给定这份场后的实际自旋律。设
\[
     a=\sum_i w_i d_i^2,\qquad
     \eta^2=\max_{i:w_i>0}(K^2)_{ii}/w_i\le1,\qquad d_*=\max_i|d_i|.
\]
仅此稿中 \(d_i\) 表示振幅差。特别，若从新权 \(w\) 换回同支撑旧权 \(w'\)，则 \(B=I,\ d_i=\sqrt{w'_i/w_i}-1\)，且 \(a=\sum_i(\sqrt{w'_i}-\sqrt{w_i})^2\)。记 \(M=\sup_{0\le s\le2}\|B+sD\|\)。以下估计不要求 \({\rm tr}K^2\) 有界。

在同一真实自旋图上比较两个支撑不同、均已归一的权 \(w^0,w^1\) 时，可取参考权 \(w_i=\max(w_i^0,w_i^1)/2\)，只保留其正支撑。两个物理系数分别为 \(\sqrt{w_i^0/w_i},\sqrt{w_i^1/w_i}\)，并且 \(\|K\|\le1\)。事实上 \(W\preceq(W^0+W^1)/2\)，两侧 \(G^{1/2} W^k G^{1/2}\) 的算子范数都是一；这些正矩阵与各自的 \(W^{k\,1/2}G W^{k\,1/2}\) 具有相同非零谱。若各自的平方迹一致有界，参考权的平方迹亦由 Schatten 三角不等式控制。因此 (1)–(2) 的费用直接在支撑并集上求和。

令 \(S(g,X)=(Dg)\cdot X\)。对于 \(\|\widetilde B\|\le M\) 的任意对角矩阵，
\[
 \begin{split}
 E_\gamma{\rm Var}_{\mu_{\widetilde B g}}S
      &\le (1+4M^4\eta^2)a,\\
 \big|E_\gamma{\rm Var}_{\mu_{\widetilde B g}}S-a\big|
      &\le (3M^2+4M^4)\eta^2 a .                                    \tag{1}
 \end{split}
\]
写 \(m=\mu_{\widetilde B g}X,\ H={\rm Cov}_{\mu_{\widetilde B g}}X\)，\(\tilde b_i\) 为 \(\widetilde B\) 的对角。二值自旋给 \(H_{ii}=w_i-m_i^2\)，而在共轭场坐标中
\(\partial_i\partial_j H_{ij}=4m_i m_jH_{ij}-2H_{ij}^2\)。后者由 \(\partial_i H_{ij}=-2m_i H_{ij}\) 两次微分得到，重合指标也成立。对白高斯作两次分部积分，令 \(c_i=d_i\tilde b_i\)，恰有
\[
 E_\gamma S_{\rm var}=\sum_i d_i^2(w_i-E m_i^2)
       +4E\langle(c_i m_i)_i,H(c_i m_i)_i\rangle
       -2E\sum_{ij}c_i c_jH_{ij}^2,\qquad
       S_{\rm var}={\rm Var}_{\mu_{\widetilde B g}}S .
\]
最后一个和非负，因为 \(H\circ H\) 正半定。DSS 给 \(\|H\|\le1,\ 0\le H_{ij}\le K_{ij}\)，偶对称及 Gaussian Poincaré 给 \(E m_i^2\le M^2(K^2)_{ii}\)。又有 \(\sum_{ij}|c_i c_j|K_{ij}^2\le\sum_i c_i^2(K^2)_{ii}\)，从而得到 (1)。在严格记录上 \(\eta^2\le C\chi_R/R^3\to0\)。这个相对误差也适用于端点上具有 \(\eta\to0\) 的记录。[真实局部场的硬自旋微分](discrete-disorder.md) · [端点的局部平方和](endpoint-field-switch.md)

令 \(\ell_g=d\mu_{(B+D)g}/d\mu_{Bg}\)，给定 \(g\) 后的理论有效样本份额为 \(e_g=(\mu_{Bg}\ell_g^2)^{-1}\)。对 \(\log Z((B+sD)g)\) 两次微分得到 \(S_{\rm var}\)。在 \([0,1]\) 积分权 \(1-s\) 得到正向 KL，在 \([0,2]\) 积分三角权 \(1-|s-1|\) 得到 \(-\log e_g\)。因此
\[
 \begin{split}
 E_\gamma{\rm KL}(\mu_{Bg}\Vert\mu_{(B+D)g})
       &=\tfrac12 a[1+O_M(\eta^2)],\\
 E_\gamma[-\log e_g]&=a[1+O_M(\eta^2)]\le (1+4M^4\eta^2)a,\qquad
 E_\gamma e_g\ge \exp[-(1+4M^4\eta^2)a].                            \tag{2}
 \end{split}
\]
交换两种预备场也得相应的反向熵。同一 FK 图上将 \(\ell_g\) 条件平均到簇几何，再作热重加权，只会减小其条件二阶矩。式 (2) 控制平衡分布的权重浓缩，链内自相关和有限预热另行计量。

## 完整微观读数的辨别门槛

先只用 (1)。两种联合实验均先独立抽 \(g\)，再取相应的平衡自旋。它们的 \(S\) 均值之差为 \(\int_0^1 E_\gamma S_{\rm var}\,ds=a[1+O_M(\eta^2)]\)。任一实验的 \({\rm Var}(S)\le C_M a\)。事实上，热方差用 (1)，条件均值 \(m\cdot Dg\) 的高斯梯度为 \(Dm+\widetilde B H Dg\)，平方均值受 \(E\|Dm\|^2+M^2E S_{\rm var}\) 的固定倍数控制，因为 \(H^2\preceq H\)。Gaussian Poincaré 给所需的场间方差。当 \(\eta\to0\) 且 \(M\) 有界，\(a\to\infty\) 时依两均值的中点检验即可令误判率趋零；\(a\to0\) 时由 (2) 和 Pinsker 得联合律总变差趋零。

严格记录上还可给临界窗口的精确极限。令 \({\rm tr}K^2\le B_0\)，取一串校准 \(d_*\to0,\ M=O(1),\ a\to a_\infty<\infty\)。以同一原态配分函数 \(Z(h)=\mu e^{h\cdot X}\) 记普通倾斜。实际可读统计
\[
       U(g,X)= (Dg)\cdot X-\sum_i b_i d_i w_i
\]
在基准场 \(\mu_{Bg}\) 中给定 \(g\) 的分布以白场概率趋于 \(N(0,a_\infty)\)。\(\log\ell_g=U-a/2+o_{\mathbb P}(1)\) 在基准联合律下成立。特别地，两种包含 \(g\) 及所有原自旋的完整实验满足
\[
 d_{\rm TV}\big(\gamma(dg)\mu_{Bg},
                 \gamma(dg)\mu_{(B+D)g}\big)
             \longrightarrow 2\Phi(\sqrt{a_\infty}/2)-1,\qquad
                       -\log e_g\longrightarrow a_\infty              \tag{3}
\]
后式在 \(L^2(\gamma)\) 中成立。极限中的 \(\Phi\) 是标准正态分布函数。

证明允许另加任意确定的有界普通源 \(v\cdot X\)。在真实场 \(h=v+\widetilde B g\) 中，完整三阶热累积张量 \(T_3\) 的 Hilbert–Schmidt 范数对每份 \(h\) 一致有界。具体令 \(X^1,X^2\) 独立服从该 Gibbs 律，则 \(T_3\) 的平方范数等于 \(E\{[(X^1-m)\cdot(X^2-m)]^3\}\)，由中心副本重叠的一致小指数矩上盖。该估计只要求 \(B_0<\infty\)。同样 \(E_\gamma\|m\|^2\le C_{B_0,M,v}\)：在 \(v=0\) 用向量高斯 Poincaré，加 \(v\) 的代价由 \(H\preceq I\) 支付。[任意真实背景中的中心重叠 (2)](quenched-replica.md)

对矩阵 \(H D\) 的每一行 \(f=(d_j H_{ij})_j\)，高斯分部积分两次给
\[
 E\left(\sum_j[g_j f_j-\partial_{g_j} f_j]\right)^2
     = E\|f\|^2+\sum_{jk}E[\partial_{g_j}f_k\,\partial_{g_k}f_j]
     \le E(\|f\|^2+\|\nabla f\|_{\rm HS}^2).
\]
对全部 \(i\) 求和，右边至多为 \(d_*^2[B_0+M^2\sup_h\|T_3\|_{\rm HS}^2]\)。左边的导数和由硬自旋公式精确为 \(-2(H D\widetilde B m)_i\)。因此
\[
 \|H_{v+\widetilde B g}Dg\|_{L^2(\gamma;\ell^2)}\le C d_*,
 \qquad
 \|m_{v+(B+zD)g}-m_{v+Bg}\|_{L^2(\gamma;\ell^2)}
                                      \le C_z d_* .
\]
第二式沿 \(z\) 积分，对任何固定有界 \(z\) 区间一致。它已说明，即使微观实验可以分辨，校准的逐点相对改变很小时，完整磁化均值向量仍稳定。

令 \(T_z=\log Z(v+(B+zD)g)-\log Z(v+Bg)\)。它的高斯梯度是 \((B+zD)m_{v+(B+zD)g}-B m_{v+Bg}\)，所以 \({\rm Var}_\gamma T_z\le C_z d_*^2\)。对白场分部积分一次则有
\[
 \frac{d}{dz}E_\gamma T_z
       =\sum_i d_i(b_i+z d_i)\,[w_i-E_\gamma m_i^2].
\]
用 \(E\|m\|^2\le C\) 对最后的误差积分，得到
\[
 \left\|T_z-z\sum_i d_i b_i w_i-z^2 a/2\right\|_{L^2(\gamma)}
                                     \le C_{z,M,v,B_0} d_* .          \tag{4}
\]
于是 \(U\) 的真实条件对数矩母函数对每个固定实 \(z\) 趋于 \(z^2a_\infty/2\)。对可数稠密的实数作子列，再以凸性及矩母函数唯一性得到条件弱收敛依概率。取 \(z=1,2\) 得到对数似然极限及有效样本份额。最后总变差在基准律下等于 \(E(1-\ell_g)_+\)，被积函数是 \(\log\ell_g\) 的有界连续函数，故得 (3)。给定固定有限组有界能量磁源，还可把其任意实线性组合作为 \(v\) 代入 (4)；相应联合条件矩母函数在 \(U\) 方向渐近乘以这一正态因子。这一步不要求这些宏观磁化本身正态。

在 \(57^3\) 盒的固定源实验里，斟酌两种校准应以 (2) 的 \(a\) 计费。由本批零场校准估计 \(a=0.03767\)、\(M\le1.178\)，即使取保守 \(\eta^2\le1\)，也有 \(E[-\log e_g]\) 上界的估计约 \(0.33\)。这是同一份真实外场种子下对热样本改权的读数。[移远外壁的实验设计](lobe-volume-plan.md)
