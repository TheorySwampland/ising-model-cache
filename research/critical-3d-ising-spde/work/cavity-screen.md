# 独立格点磁场中的响应路径与指数屏蔽

2026-11-30，作者推导。以 \(\exp(\beta\sum_{x\sim y}\sigma_x\sigma_y+\sum h_x\sigma_x)\) 定义场的单位。在三维原最近邻模型中，令 \(h_x=b_x+\epsilon g_x\)，其中 \(b\) 任意确定，\(g_x\) 独立标准高斯。令 \(\mu_{\rm SAW}\) 为立方格最近邻自避游走连接常数，\(Z\) 为一枚标准高斯。若

\[
 k_\beta(\epsilon)=
  \mathbb E\frac{\sinh(2\beta)}
                  {\cosh(2\beta)+\cosh(2\epsilon Z)},\qquad
                 \mu_{\rm SAW} k_\beta(\epsilon)<1,                      \tag{1}
\]

则所有有限自由子域、任意确定共同偏场下的**无序平均热连通二点**按格点距离指数衰减。对同一假设下的共同噪声，热均值之间的无序协方差也指数衰减。在纯模型的精确 \(\beta_c\)，采用 Qiu v1 的两项常数，\(\epsilon\ge0.2735\) 即满足 (1)。只用已发表的 Fröhlich–Simon–Spencer 与 Pönitz–Tittmann 界，\(\epsilon\ge0.4621\) 即可。

## 精确的删点展开

取原有限图 \(V\) 中的点 \(x\)，定义 \(H_V(x)=\tfrac12\log[\Pr_h(\sigma_x=+)/\Pr_h(\sigma_x=-)]\)。把它的邻点按固定顺序编号 \(y_1,\ldots,y_s\)，边耦合为 \(J_j\in[0,\beta]\)。删去 \(x\)，把邻点受到的场从全体 \(-J_j\) 逐个切换为 \(+J_j\)。第 \(j\) 步在删点域的其余邻点加上已切换的正偏向或尚未切换的负偏向，当前 \(y_j\) 不另加这项。记这一删点域内 \(y_j\) 的对数赔率半值为 \(H_j\)。因单点配分函数沿增场 \(s\) 正比于 \(\cosh(H_j+s)\)，逐项相乘给出

\[
 H_V(x)=h_x+\sum_j f_{J_j}(H_j),\qquad
 f_J(u)=\tfrac12\log\frac{\cosh(u+J)}{\cosh(u-J)},\qquad
 f'_J(u)=\frac{\sinh(2J)}{\cosh(2J)+\cosh(2u)} .                       \tag{2}
\]

原外壁已化入确定现场。每一层只带入由此前所删邻点和确定顺序决定的偏向。这是二自旋系统已有的精确路径树递推，以下使用原格点上的同一份随机场。[二自旋递推和相关衰减](https://doi.org/10.1007/s10955-021-02831-0)

对于 \(x\ne y\)，对 (2) 求 \(h_y\) 导数直到遇上 \(y\)，再以根磁化 \(\tanh H_V(x)\) 的导数闭合。得到精确正和

\[
 C_h(x,y)=\operatorname{sech}^2 H_V(x)
   \sum_{\omega=(x=x_0,\ldots,x_n=y)}
         \prod_{j=1}^n f'_{J_j}\big(h_{x_j}+B_{\omega,j}\big).          \tag{3}
\]

和中每条路径均简单。给定一条确定的路径，第 \(j\) 个腔场修正 \(B_{\omega,j}\) 只读删点域中除 \(x_j\) 以外的场；所有 \(x_0,\ldots,x_{j-1}\) 都已删掉。尤其是从第 \(j+1\) 个因子起，全部因子都不读 \(h_{x_j}\)。不同分支可以重复使用同一个格点的噪声。

去掉根处至多为一的因子，让 \(j\) 从 1 起依次积分。由于 \(f'_J\) 偶、在正半轴递减且随 \(J\) 增大，标准高斯对任意偏移的平均至多为 \(k_\beta(\epsilon)\)。可将核的超水平集写成中心区间，逐层使用中心区间接受的高斯质量最大。由此得

\[
 0\le\mathbb E_g C_h(x,y)\le
       \sum_{\omega:x\to y}k_\beta(\epsilon)^{|\omega|}.                \tag{4}
\]

不均匀独立方差时右端可用沿路的实际 \(k_{J_j}(\epsilon_{x_j})\) 之积。此结论对确定掩码成立。独立高斯分布在推导中只用于每个新点的一维平均，固定共同壁和格域中的孔洞均允许。

以 \(c_n\) 记始于同一点的所有 \(n\) 步自避路数。对任意 \(\lambda>\mu_{\rm SAW}=\lim c_n^{1/n}\)，有 \(c_n\le C_\lambda\lambda^n\)。在 (1) 下取 \(\mu_{\rm SAW}<\lambda<1/k_\beta(\epsilon)\)，先按长度求和，即给出 \(\sum_{|y-x|_1\ge r}\mathbb E C_h(x,y)\le C e^{-ar}\)。沿两份确定边壁的外加场插值，每个不同壁点至多改变六项、每项至多 \(2\beta\)，上述尾和直接控制根到相异外壁的热响应。迭代中允许根旁的确定自由面。全正和全负边界的这项界，经 FKG 夹持给几乎每份高斯场中的无限体积 Gibbs 态唯一。这里共同边界预先指定。将共同边界的最大化放进无序平均，还需要另一项估计。

## 热样本和共同外场的两种长程相关

令 \(m_x(g)=\langle\sigma_x\rangle_h\)。取两份标准噪声 \(g,g_s\) 在对应坐标各自有相关系数 \(s\)。高斯插值给

\[
 \operatorname{Cov}_g(m_x,m_y)=
   \epsilon^2\int_0^1\sum_z
       \mathbb E[C_{h(g)}(x,z)\,C_{h(g_s)}(z,y)]\,ds.                  \tag{5}
\]

所有因子非负且至多为一。先用 Cauchy–Schwarz，再用 (4)，可用两个指数核的卷积上盖 (5)，亦即至多 \(C_{\epsilon}e^{-a'|x-y|_1}\)。故在同一真实外场中抽**两份独立热副本**，它们间的自旋协方差，以及只抽一份时的总自旋协方差，均指数衰减。对完整立方的相反硬壁，根的磁化 TV 差等于正分歧分量接壁的概率。在所有核心点上求和，就对固定 \(\epsilon\) 取得 \(\pi_L\le C L^3e^{-a L}\)。它给出足够大 \(L\) 的双臂门槛，独立实验另外确定了指定小盒的数值。[正分歧的接壁恒等式](https://arxiv.org/abs/1907.06459) · [实际逐点热浴的时间估计](core-mixing.md)

## 确定性数值和弱场界限

核 \(k_\beta(\epsilon)\) 随 \(\beta\) 增、随 \(\epsilon\) 减。Qiu v1 给 \(\beta_c<0.2294,\ \mu_{\rm SAW}\le4.73195\)。取 \(\epsilon=0.2735\)，单调矩形和给 \(4.73195\,k_{0.2294}\le0.999989557853\)。采用已发表的 \(\mu_{\rm SAW}\le4.7387\)，在同一温区用 \(\epsilon=0.277\) 得上界 \(0.999888803393\)。若温度输入也仅用经典的 \(\beta_c\le\mathsf W/6<0.253\)，则 \(4.7387\,k_{0.253}(0.4621)\le0.999966638636\)。\(\mathsf W\) 是三维简单随机游走的 Watson 积分。积分上下界使用 131,072 个矩形、标准高斯尾界和向外舍入，所报数字没有抽样误差。[确定性积分表](../output/cavity-screen.csv) · [复算程序](cavity-screen.py) · [Qiu 定理 1.1 与游走界](https://arxiv.org/html/2611.31872v1) · [Pönitz–Tittmann 表 2](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v7i1r21/pdf/) · [Fröhlich–Simon–Spencer 红外界](https://doi.org/10.1007/BF01608557)

在上述预印本温区，以 \(q=\tanh\beta<0.226,\ v=\epsilon^2,\ A=(1-q^2)v\) 还可手算稍弱的范围。由 \(\cosh(2x)\ge1+2x^2\) 及 \(1/(1+u)\le1-u+u^2\) 可知 \(k_\beta\le q(1-A+3A^2)\)。在 \(v=1/10\)，\(0.0948<A\le0.1\)，故 \(4.7387\,k_\beta<4.7387(0.226)(0.9322)<1\)。单调性将结论传给所有 \(v\ge1/10\)。

强随机场中的指数衰减已有一般结果。本处提供的是三维原格点在纯临界温区的具体连续场强范围。单位为 \(\epsilon^2\) 的每点方差与 SPDE 磁化实验的 \(T/\chi_R\) 不同。后者趋零；逐点核在零场回到 \(\tanh\beta\)，(4) 已舍去了与整条临界路径有关的腔场信息。排除高斯切线还需在无界尺度上保留这种信息，或取得跨壳热响应的另一项严格损失。[已有强场定理](https://arxiv.org/abs/1804.01428) · [原磁化高斯化所要求的屏蔽下界](screening-floor.md)
