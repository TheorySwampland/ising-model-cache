# 自由盒内的 FK 簇记录与远处边的影响

记 \(R=1/a\)，\(b_R=V(1/R)^{-1/2}\)。以下估计对所有充分大的实 \(R\) 成立。给定有限个紧支光滑源，将其绝对值及所需平移统一控制在非负光滑紧支函数 \(h\) 下。平移格点中心无须改变常数。记 \(w_x=b_Rh(x/R)\)。对源支集上的连通分划 \(\pi\) 定义
\[
 Q_w(\pi)=\sum_{C\in\pi}\left(\sum_{x\in C} w_x\right)^2 .
\]
这里分划只区分支集中的点是否属于同一个全簇。

## 一次合并的代价

若 \(\pi\preceq\pi'\)（后一分划较粗），定义
\[
 D_w(\pi,\pi')=Q_w(\pi')-Q_w(\pi)
 =\sum_{x,y}w_xw_y\,\mathbf1_{\{x\sim_{\pi'}y,\,x\not\sim_\pi y\}} .
 \tag{1}
\]
两个质量为 \(u,v\) 的块合并时，该量增加 \(2uv\)。给定任意实源系数 \(|s_x|\le B w_x\)，将颜色积分后得到
\[
 F_s(\pi)=\prod_{C\in\pi}\cos\!\left(\sum_{x\in C}s_x\right).
\]
由 \(\cos(\alpha+\beta)-\cos\alpha\cos\beta=-\sin\alpha\sin\beta\)，
\[
 |F_s(\pi')-F_s(\pi)|\le (B^2/2)D_w(\pi,\pi').
 \tag{2}
\]
对固定 \(C^2\) 光滑的有限源向量观测，若 Hessian 有界且每个点的向量范数至多 \(Bw_x\)，也有同阶估计。给一次合并的两个向量 \(p,q\) 和其它颜色和 \(z\)，合并前后条件均值的差为
\([H(z+p+q)+H(z-p-q)-H(z+p-q)-H(z-p+q)]/4\)；二重积分至多 \(\|D^2H\|_\infty |p||q|\)。另一类满足 (1) 控制的几何观测是
\[
 U_k(\pi)=\sum_{x,y} w_xw_y k(x,y)\mathbf1_{\{x\sim_\pi y\}},\qquad |k|\le1 .
 \tag{3}
\]
其误差至多 \(D_w\)。以下论证也适用于这些观测的有界 Lipschitz 函数。

## 在原临界态中支付这个代价

取以源窗为中心、边长约为 \(LR\) 的自由盒 \(D\)，\(L\) 大于由源支集规定的常数。令 \(\pi^-\) 为独立于盒外边信息的自由盒 FK 分划，\(\pi^0\) 为原配置只用盒内边形成的分划，\(\pi^\infty\) 为原配置的全空间分划。对给定的盒外边信息 \(\mathcal E_D\)（所有非盒内边），内部临界 FK 边律具有外部诱导的边界连通。由域 Markov 性和 FK 边界单调性，可将自由盒边与这些边单调耦合，使
\[
  \pi^-\preceq \pi^0\preceq \pi^\infty .
\]
条件下 \(\pi^-\) 的边际始终为自由盒原律。也可先在更大自由盒中做此构造，再穷尽；临界无限自由态无无限 FK 簇。

对 \(x,y\in\operatorname{supp}(w)\)，已有的立方体反射像估计把 \(0\le G(x-y)-G_D(x,y)\) 控制在每个坐标有限个距离 \(\gtrsim LR\) 的像及距离 \(\gtrsim2^k LR\) 的可求和像上。在 \(|z|_\infty\ge R\) 上，MMS 与滑动红外界给出 \(G(z)\le C\chi_R/(R^2 |z|_\infty)\)，其中 \(\chi_R=\sum_{|z|_\infty\le R}G(z)\)。于是
\[
 0\le G(x-y)-G_D(x,y)\le C\frac{\chi_R}{L R^3},\qquad
 \mathbb E D_w(\pi^-,\pi^\infty)\le C_h/L .
 \tag{4}
\]
第二式用 \(\sum_xw_x\le C_h b_RR^3\) 和 \(b_R^2R^3\chi_R\asymp1\)。把盒面取在整格点平面、把 \(R\) 取整于 \(\chi_R\) 只影响常数。输入见[反射像估计 (11)、(13)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/white-tangent-domain-transfer.md) 与[任意切线协方差 (40)–(43)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md)。

若 \(F\) 在有序分划间的差至多 \(K D_w\)，记 \(F^-,F^0,F^\infty\) 为这三个分划上的取值。条件期望缩短 \(L^1\) 距离，给出两种不同的控制：
\[
 \mathbb E|F^\infty-F^0|\le C_hK/L,\qquad
 \mathbb E\big|\mathbb E[F^\infty\mid\mathcal E_D]-\mathbb EF^-\big|\le C_hK/L.
 \tag{5}
\]
前一式把原样本的几何观测换成只读内部边的量；后一式量化外部边对几何响应的预测。两式都使用共同的全空间窗归一化。如果在自由盒内改由自身的 \(\psi\) 方差归一化，(4) 给出相对因子 \(1+O(1/L)\)，固定源特征变换另付 \(O(1/L)\)。单样本边的分布和同一样本上的所有簇无需匹配。

## 有限几何的全尺度检验

固定一族探针及其特征参数，记 \(z_{R,L}=\mathbb E F_s^-\)，其中 \(s_x=b_R\sum_i t_i f_i(x/R)\)。由 (2)、(4)，
\[
 \left|\mathbb E e^{i\sum_i t_i X_{1/R}(f_i)}-z_{R,L}\right|\le C_{\mathbf f,\mathbf t}/L .
 \tag{6}
\]
因此，在任意两个实网格序列上比较同一有限宏观盒的自由 FK 输出，外部产生的振幅差最多为 \(2C/L\)。证明 \(\lim_{L\to\infty}\limsup_{R,S\to\infty}|z_{R,L}-z_{S,L}|=0\) 对一个决定律的测试族成立，即由基础紧性得到唯一性。这个表述的新增估计是对所有尺度都成立的外边界误差 (4)–(5)。固定 \(L\) 时，细化网格引起的盒内分划变化仍需要估计。原临界盒的内部分布在 (6) 中始终保留。
