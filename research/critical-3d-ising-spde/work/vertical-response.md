# 两层最近邻扩散中可直接测量的重叠响应

2026-11-30，作者推导。取两份独立原临界自旋，按原零场二点函数为同一位置的两个自旋添加一条铁磁竖键。耦合可完全由二点数据确定。如果原磁化的 Binder 缺口 \(d=D_R\) 趋零，调到这组耦合时，所有竖键上的额外 Langevin 二次能量之和至少以 \(d^{-1/2}\) 发散。在耦合系数略低于该值的一个窗口，这个能量有匹配的双边界。它给出一项原来只有单层线性源时无法直接测量的、空间局域的两副本检验。

## 用物理磁化作主模

在原无限自由态取有限支撑 \(a_i=\varphi(i/R)/\sqrt{V_R}\ge0,\ Y=a\cdot\sigma,\ \mu Y^2=1\)。写 \(F_i=(Ga)_i\)，只在 \(a_i>0\) 处设 \(w_i=a_i/F_i\)，其余点无竖键。令 \(W=\operatorname{diag}w_i\)，\(T=W^{1/2}G W^{1/2}\) 限在该支撑。它是非负半定矩阵，且 \(u_i=\sqrt{a_iF_i}\) 是单位 Perron 向量，\(Tu=u\)。记
\[
 O=\sum_i w_i\sigma_i^{1}\sigma_i^{2},\qquad
 Z(\gamma)=\mathbb E_{\mu^{\otimes2}}e^{\gamma O},\qquad 0\le\gamma\le1 .
\]
这正是在两层原格点间添加耦合 \(\gamma w_i\) 的配分函数比，层内最近邻耦合保持 \(\beta_c\)。给定 \(R\) 时也可以先在充分大自由盒实现这些观测，再取热力学极限。下面的矩阵与归一化指原无限态的有限探针；在有限盒使用该盒自己的二点函数得到同样的代数式。

对所有有限非负探针，有
\[
 \mathbb E e^{\gamma Y_1Y_2}\ \le Z(\gamma)\ \le
          \det(I-\gamma^2 T^2)^{-1/2}\qquad(0\le\gamma<1).            \tag{1}
\]
左式在 \(\gamma=1\) 也成立。事实上 \(O=\langle X_1,X_2\rangle\)，其中 \(X=W^{1/2}\sigma,\ u\cdot X=Y\)。两份 \(X\) 独立，故第 \(k\) 阶矩是 \(\|\mathbb E X^{\otimes k}\|^2\)。正交投影至 \(u^{\otimes k}\) 只会减小平方范数，逐项相加得到下界。上界在格点坐标里求同一平方范数。每个自旋偶矩非负且至多为协方差 \(G\) 的高斯 Wick 矩，奇矩为零。因此可把每个格点指标的平方逐项用高斯矩平方上盖。两份独立高斯的内积矩母函数正是右式。在有源电流占据中使用过同一类双层竖键，既有估计适用于特定次临界强度。这里将给定的普通磁化精确地放进竖键的主模。[普通自旋 Wick 上界](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/schwinger-measure.md) · [双层电流表示](../../critical-3d-ising-non-gaussian-tangent/work/native-replica-occupation.md)

在满足以下两个已知空间估计的记录上，右式其余所有特征值只花固定因子。取 \(h_R=\chi_R/R^3\)，在探针支撑的差集有 \(G(i,j)\ge c h_R\)，并有 \(\sum_{|z|_\infty\le C_\varphi R}G(0,z)^2\le C R^3 h_R^2\)。这些估计在 \(p_*<3/2\) 的严格记录上成立，必要时以固定比例缩放记录半径使它覆盖整枚固定探针。定倍比较及内区包络给 \(c\sqrt{h_R}\le F_i\le C\sqrt{h_R}\)，因此 \(w_i\le C/\chi_R\)，\(\operatorname{Tr}(T^2)\le C\)。相似的随机矩阵为
\[
 P_{ij}=G(i,j)a_j/F_i,\qquad \pi_i=a_iF_i,\qquad P_{ij}\ge c'\pi_j .
\]
减去 \(c'\mathbf1\pi^\mathsf T\) 后除以 \(1-c'\) 是可逆随机矩阵，故非主特征值至多 \(1-c'\)。于是
\[
                 Z(\gamma)\le C(1-\gamma^2)^{-1/2},\quad \gamma<1.   \tag{2}
\]
常数在这些尺度上一致。以上只使用二点空间估计。[严格记录与平方泡界](response-intersection.md)

## 逼近临界耦合时的一阶响应

对任一 \(1/2\le\gamma\le1\) 记 \(b=(1-\gamma+\sqrt d)^{-1/2}\)。在 \(d\to0\) 的序列上有绝对双边界
\[
                       c b\le\mathbb E e^{\gamma Y_1Y_2}\le C b.     \tag{3}
\]
为证明它，记 \(\Delta(h)=h^2/2-\log\mu e^{hY}\)、\(Z_\gamma^Y=\mu e^{\gamma Y^2/2}\)。由单源 Lee–Yang 乘积，\(\psi(\sqrt{d/3}\,h^2/2)\le\Delta(h)\le d h^4/24\)，\(\psi(x)=x-\log(1+x)\)。高斯变换把 \(Z_\gamma^Y\) 写成 \((2\pi\gamma)^{-1/2}\int e^{-(\gamma^{-1}-1)h^2/2-\Delta(h)}dh\)。在 \(|h|\le b\) 积分给 \(cb\)，上界用 \(\gamma^{-1}-1\) 和 \(\Delta\) 两种衰减中较强的一种给 \(Cb\)。同样的二阶矩积分给该辅助变量的方差至多 \(Cb^2\)。给定自旋时它服从 \(N(\gamma Y,\gamma)\)，故在 \(\nu_\gamma\propto e^{\gamma Y^2/2}\mu\) 中，\(\mathbb E_{\nu_\gamma}Y^2\le Cb^2\)。两个独立 \(\nu_\gamma\) 样本落在 \([-C'b,C'b]\) 内同一个单位区间的概率至少 \(c/b\)，由区间总质量和 Cauchy–Schwarz 得到。代入
\[
 \mathbb E e^{\gamma Y_1Y_2}
       =(Z_\gamma^Y)^2\mathbb E_{\nu_\gamma^{\otimes2}}
                          e^{-\gamma(Y_1-Y_2)^2/2}
\]
即得下界。上界直接以 \(\mu e^{hY}\le e^{h^2/2}\) 在 \(h=\gamma Y_1\) 处使用，得至多 \(Z^Y_{\gamma^2}\le Z_\gamma^Y\)。[临界二次倾斜与实场压力](sparse-tilt.md)

先看不需要任何几何记录的结论。由 (1)–(3) 的投影下界及 \(\log Z\) 的凸性，所有尺度都有
\[
       \langle O\rangle_1\ge \log Z(1)
                       \ge \tfrac14\log(1/d)-C.                       \tag{3a}
\]
所以在任何无界尺度序列上，只要能对按二点函数设定的竖键给出统一的总响应上界，便有 \(d\) 的严格正下界。以下平方根级的放大另用 (2)。

现在固定 \(\lambda>0\)，取 \(\gamma_\lambda=1-\lambda\sqrt d\)。在上述二点记录及高斯化假设上，(1)–(3) 给出
\[
 Z(\gamma_\lambda)\asymp_\lambda d^{-1/4},\qquad
 \boxed{\ \langle O\rangle_{\gamma_\lambda}\asymp_\lambda d^{-1/2},
           \qquad \langle O\rangle_1\ge c\,d^{-1/2}. \ }              \tag{4}
\]
证明第二式用 \((\log Z)'=\langle O\rangle_\gamma\) 及凸性。在 \(\gamma_{\lambda/2}\) 用 (2)、在 \(\gamma_\lambda\) 用 (3)，两个对数的差有固定上界，故 \((\log Z)'(\gamma_\lambda)\le C_\lambda/\sqrt d\)。反向在 \(\gamma_L\) 用 (2)、在 \(\gamma_\lambda\) 用 (3)；选择充分大的固定 \(L>\lambda\)，两配分函数之比至少为二，得到 \(c_\lambda/\sqrt d\)。单调性给 \(\gamma=1\) 的结论。还可要求典型读数正且确有这个量级。向右移动 \(\lambda\sqrt d/2\)，Markov 不等式给 \(\sqrt d\,O\) 的正尾有指数上界。向左移动 \((L-\lambda)\sqrt d\)，其负向指数矩至多 \(C_\lambda/\sqrt L\)。先选 \(L\) 大，再取固定 \(\delta_\lambda>0\) 小，便有
\[
        \mathbb P_{\gamma_\lambda}
           \{\delta_\lambda\le\sqrt d\,O\le C_\lambda'\}\ge 1/2
\]
对所有充分大的入选尺度成立。即使 \(\gamma_\lambda\) 的位置要知道 \(d\)，式 (4) 最后一项在完全由二点数据指定的 \(\gamma=1\) 上可直接检验。

## 响应必须由远侧边界预测

在上述严格记录上选定足够小、与 \(R\) 无关的 \(\delta>0\)。对每个 \(i\) 令 \(B_i\) 为半径 \(\lfloor\delta R\rfloor\) 的格盒，\(\mathcal B_i\) 是其外邻层上两份自旋的读数。写 \(m_{i,k}=\mathbb E_\gamma[\sigma_i^k\mid\mathcal B_i]\)，\(k=1,2\)。对于全部 \(0\le\gamma\le1\) 有一致估计
\[
 0\le \langle O\rangle_\gamma-\sum_i w_i\mathbb E_\gamma[m_{i,1}m_{i,2}]
                           \le C_\varphi.                              \tag{5}
\]
对每个给定边层，两层盒内是在原耦合上另加边层决定的外场的 Ising 态。其跨层截断二点由 FKG 非负，且不超过该双层盒在零场自由边界下的截断二点。后一比较适用于带任意符号的边层场。[Ding–Song–Sun 的外场相关不等式](https://arxiv.org/abs/2107.09243)

记 \(G_B\) 为单层自由盒的原二点矩阵，\(W_B\) 为该盒的竖场权。在严格记录上 \(G_B(x,y)\le C h_R[R/(1+|x-y|_\infty)]^{p'}\)，可取固定 \(p'<3/2\)。故 \(\sup_x\sum_{y\in B_i}G_B(x,y)w_y\le C\delta^{3-p'}<1/2\)。两层的零场二点有正的矩阵级数上界，可把第一个到第二个副本的项按所跨竖边的奇数计。在同一个格点 \(i\)，该级数至多为
\[
 \left[G_BW_B^{1/2}(I-(W_B^{1/2}G_BW_B^{1/2})^2)^{-1}
                         W_B^{1/2}G_B\right]_{ii}
          \le C\sum_{x\in B_i}w_x G(i,x)^2\le C_\varphi h_R .
\]
第一式以 \(\gamma=1\) 上盖，零场二点关于耦合单调；逆算子范数有统一上界由上述行和得到。末项用严格记录的平方泡界。由于 \(\sum_i w_i\le C/h_R\)，逐边层条件协方差求和便得 (5)。因此在 \(\gamma_\lambda\) 处，或在完全由二点确定的 \(\gamma=1\) 处，若 \(d\to0\)，两层各自从宏观距离以外边层预测的磁化，其乘积承担整个发散竖边响应，误差至多为常数。这将缺口定位到可在受扰物理系统中测量的远区预测。此前单层有线外部实验关注各自的均值或断连率。[双层零场矩阵式 PCX6–PCX8](../../critical-3d-ising-non-gaussian-tangent/work/native-replica-occupation.md) · [单层外部读数](tilted-spatial-fluctuation.md)

## 共同磁化与两个副本的差

同一组真实竖键直接锁住了给定的普通磁化。设 \(L=Y_1Y_2\)。仍在上述严格记录上，若 \(d\to0\)，则
\[
 \langle L\rangle_{\gamma_\lambda}\asymp_\lambda d^{-1/2},\qquad
 \langle L\rangle_1\ge c d^{-1/2},\qquad
 \langle(Y_1-Y_2)^2\rangle_\gamma\le2 \quad(0\le\gamma\le1).        \tag{6}
\]
先令 \(P(\gamma)=\mathbb E e^{\gamma L}\)。用 (3) 对 \(\log P\) 作与 (4) 相同的向左割线，得 \(P'(\gamma_\lambda)\ge c_\lambda d^{-3/4}\)。插入一枚磁化时，张量投影不等式仍成立，
\[
 \mathbb E[L\,O^k]=\|\mathbb E[Y X^{\otimes k}]\|^2
                        \ge (\mathbb E Y^{k+1})^2=\mathbb E L^{k+1}.
\]
对 \(k\) 求级数，除以 \(Z(\gamma_\lambda)\) 得所需下界。在 \(\gamma=1\) 使用两层铁磁图的 GKS 单调性。为得上界，取 \(b=\lambda\sqrt d/2\)，在原图添加非负的跨层矩阵 \(b\,aa^\mathsf T\)。对 \(\mathbb E e^{\gamma O+bL}\) 逐格点展开，仍可将两份自旋偶矩各自用 Wick 上界替换。高斯配分函数的主特征值从 \(\gamma\) 变为 \(\gamma+b\)，其余保持不动，因为在 \(X=W^{1/2}\sigma\) 坐标中新增的双线性矩阵是 \(bu u^\mathsf T\)，而 \(Tu=u\)。取 \(\gamma=\gamma_\lambda\)，由 (1)–(3) 得 \(\langle e^{bL}\rangle_\gamma\le C_\lambda\)，给出上界和 \(\sqrt d\,L_+\) 各固定阶矩的统一上界。

最后一式来自真实重叠 \(q_i=\sigma_i^1\sigma_i^2\)。其零场律满足 FKG 格条件，\(\gamma\) 的加入等于对 \(q\) 加正场 \(\gamma w\)。给定 \(q\)，异号域 \(D_-=\{q=-1\}\) 中的符号是耦合 \(2\beta_c\) 的零场自由 Ising，故 \(\mathbb E[(Y_1-Y_2)^2\mid q]=4\sum_{i,j\in D_-}a_i a_j G_{D_-,2\beta_c}(i,j)\) 随 \(q\) 递减。其均值至多为两层独立时的二。有限盒推导先于穷竭。[重叠域的条件律与 FKG](../../critical-3d-ising-lorentzian/work/disagreement-slice-deficit.md) · [无限体积的区域条件化](../../critical-3d-ising-lorentzian/work/infinite-overlap-domain.md)

因此在 \(\gamma_\lambda\) 处两层各自的磁化方差均为 \(\asymp_\lambda d^{-1/2}\)，相关系数为 \(1-O_\lambda(\sqrt d)\)。在不需预知 \(d\) 的 \(\gamma=1\) 处，同一方差下界与相关系数下界仍成立。在 \(\gamma_\lambda\) 的平衡态，\(\sqrt d\,L_+\) 的正均值有固定下界，二阶矩有固定上界。由 Paley–Zygmund 及尾界，具有固定正概率，\(\sqrt d\,Y_1Y_2\) 落在一个固定紧正区间。用 (6) 去掉 \(|Y_1-Y_2|>K\) 的小概率，可同时要求两层同号、差至多为固定 \(K\)，且各自的幅度都为 \(d^{-1/4}\) 量级。

## 原格点 Langevin 的竖边读数

对这张双层有限图作[格点 Langevin 提升](lattice-langevin.md)。每条竖边添加一行，两端系数同为 \(\sqrt{\gamma w_i}\)，层内边和格点行照旧。给定全部物理自旋后，这条边的平衡坐标 \(z_i^\mathrm v\) 服从 \(N(\sqrt{\gamma w_i}(\sigma_i^1+\sigma_i^2),1)\)。直接平方求均值得
\[
   \frac1{2\gamma}\sum_{i:a_i>0}
          \mathbb E_{\rho_\gamma}
                [(z_i^\mathrm v)^2-1-2\gamma w_i]
                        =\langle O\rangle_\gamma .                    \tag{7}
\]
其平衡扩散始终只连接空间近邻与同一地点的两层。每个固定 \(R\) 取自由盒极限时，有限支持的竖场按有界似然传递，(7) 中的求和及高斯矩也通过同一极限。只要在无界的严格记录上能给 \(\gamma=1\) 时 (7) 或者普通单层磁化方差 \(\langle Y_1^2\rangle_1\) 一个统一上界，就能推出相应的方差归一化非高斯子列。该上界尚待从原两层的临界空间结构证明。

这种同步在真实扩散时间中也是慢读数。取每一层单格点行上的磁化提升 \(C_1,C_2\)，固定辅助系数 \(s>0\)。两个提升的独立条件高斯噪声使 \(\mathbb E_\rho C_1C_2=\langle Y_1Y_2\rangle_\gamma\)。每枚提升的平衡 Dirichlet 能量严格等于 \(\sum_i a_i^2/s^2=O_\varphi(1/\chi_R)\)。对平稳扩散的半群用 \(1-e^{-t\lambda}\le t\lambda\) 及能量 Cauchy–Schwarz，得
\[
 |\mathbb E_\rho[C_1(0)C_2(t)]-\langle Y_1Y_2\rangle_\gamma|
                         \le C_\varphi t/\chi_R .                     \tag{8}
\]
在 \(\gamma=1\) 或 \(\gamma_\lambda\)，取小常数 \(c\)，两时刻的跨层协方差至少为 \(c'd^{-1/2}\)，一致于 \(0\le t\le c\chi_R/\sqrt d\)。这些有限盒的能量上界一致，每个 \(R\) 先取充分大自由盒即可保留 (6) 的固定比例；(8) 对应的下极限亦如此。真实两层逐点热浴以 \(Y_1,Y_2\) 为读数有相同量级的能量界。

## 用相同布朗噪声打开局域耦合

竖键还可在每一对物理自旋上精确求和，使开、关竖键的梯度扩散使用完全相同的连续坐标。保留两层各自的原行矩阵，写 \(m_i^k(z)=\tanh(\ell_i\cdot z_k)\) 及 \(v_i=\tanh(\gamma w_i)\)。连续边际相对于独立两层的密度为
\[
          \frac{\rho_\gamma^{\rm loc}}{\rho_0}
              =\text{常数}\cdot\prod_i[1+v_i m_i^1 m_i^2].
\]
因独立参考中给定 \(z\) 的自旋彼此独立，这个公式直接将原竖键的 Boltzmann 因子条件平均。反过来，给定全部物理自旋时的高斯坐标仍是两层原提升，与 (6) 的转移相容。生成元取该新势的普通过阻尼 Langevin 生成元，扩散系数仍为 \(\sqrt2 I\)。其第一层漂移改变量为
\[
       \sum_i\ell_i\,\frac{v_i(1-(m_i^1)^2)m_i^2}{1+v_i m_i^1m_i^2},
\]
第二层交换指标。因 \(0\le w_i\le1\)，各分母一致远离零，且原行矩阵在 \(\ell^2\) 上有盒大小一致的算子界。这给两套真实局域梯度扩散在任意共同初态、时长 \(T\) 上的路径相对熵
\[
  {\rm KL}(\mathbb P^{[0,T]}_{\gamma,\nu}\Vert
                 \mathbb P^{[0,T]}_{0,\nu})
              \le C_s T\sum_i w_i^2
              \le C_{s,\varphi}T\,R^3/\chi_R^2 .                      \tag{9}
\]
第一步是扩散噪声系数为 \(\sqrt2\) 的 Girsanov 公式，漂移差在整个连续空间有界。相同平方费用也适用于逐点物理热浴，由有界翻转率的似然及逐点场改变量 \(\gamma w_i\) 得到。

从无竖键的平衡态 \(\nu=\rho_0\) 打开 \(\gamma_\lambda\)。未扰动参考在每个时刻都有 \(\mathbb P_0\{|C_1|\ge c_\lambda d^{-1/4}\}\le 2\exp(-c'_\lambda/\sqrt d)\)，因为它是原自旋磁化加方差 \(O(1/\chi_R)\) 的独立高斯。耦合平衡态由 (6) 在同一阈值以上有固定正概率，选择阈值稍小即可支付提升噪声。因此若从未耦合平衡态出发，在指定时刻 \(T\) 已达到该事件平衡概率的一半，数据处理与二元相对熵下界迫使
\[
                    T\ge c_{\lambda,s,\varphi}
                              \frac{\chi_R^2}{R^3\sqrt d}.             \tag{10}
\]
这是打开局域相互作用后，从指定物理初态建立共同大磁化所需的时间下界。式 (8) 则是已处于耦合平衡态的两时刻读数。二者都在原模型的严格记录上由高斯化假设推出。

在四点自由方环上可穷举两层全部 \(16^2\) 组自旋作有限图校准。取 \(\beta=0.221654626\)、等权探针，以本图方差归一；各点 \(w_i\) 都等于单行二点和的倒数。取 \(\gamma=0.7\)，式 (1) 三项依次为 \(1.2896486049,1.5438043168,1.7554070025\)，真实 \(\langle O\rangle_\gamma=1.1897086275\)。这项校准只涉及有限图恒等式。
