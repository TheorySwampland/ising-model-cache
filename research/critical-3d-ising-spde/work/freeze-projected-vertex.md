# 固定全部二点的四次流在五点铁磁星上反号

2026-11-30，作者推导。在一个中心和四个叶子的五点星上，原边全取同一有限铁磁耦合 \(K=\operatorname{atanh}(99/100)\)，磁源在五个点均取正一。沿精确固定这张原 Ising 图全部二点的四次 Langevin 流，充分大有限 \(\lambda\) 时有

\[
 \boxed{\quad
 \big\langle\mathcal R_\lambda(\textstyle\sum_{i=0}^4 x_i)^4,\,
                      \mathcal R_\lambda\sum_{i=0}^4 x_i^4
                \big\rangle_{\nu_\lambda}<0 .
 \quad}                                                              \tag{1}
\]

可取方格中的中心及四个最近邻作这枚自由十字。按原方差归一化只将 (1) 乘一个正数。给原图的每对叶子再添一条足够弱的正边，反号在硬端附近持续，而这时软场本身还严格满足 MTP2。因而逐 \(\lambda\) 的符号不能由原铁磁性、全二点约束或当前软场的 MTP2 保证。这里的显式耦合较强，三维单位边精确临界记录仍可另有估计。[全二点约束的软场及投影微分 (8)–(10)](covariance-freezing.md)

在任意 \(\lambda>0\) 还可直接用二次回归截距检验符号。若 \(A\) 为四次齐次多项式，写 \(\mathcal P_\lambda A=c_\lambda+x^{\mathsf T}S_\lambda x\)，则
\[
  2\lambda\,\langle\mathcal R_\lambda A,\mathcal R_\lambda V_4\rangle
                = E_{\nu_\lambda} A+c_\lambda.                      \tag{1a}
\]
事实上对向量场 \(x\,\mathcal R_\lambda A\) 分部积分，\(\mathcal R_\lambda A\) 与 \(n-x^{\mathsf T}K_\lambda x\) 正交，得到 \(4\lambda\langle\mathcal R_\lambda A,\mathcal R_\lambda V_4\rangle=E[x\cdot\nabla(\mathcal R_\lambda A)]\)。齐次性及 \(E\mathcal P_\lambda A=EA\) 给 (1a)。逐方向同样有 \(4\lambda\langle\mathcal R_\lambda A,\mathcal R_\lambda(x_i^3x_j)\rangle=E[x_j\partial_i(\mathcal R_\lambda A)]\)。这些等式完全位于当时的真实软平衡态。

## 硬端的一阶投影

设 \(\mu\) 是任意有限零场 Ising 律，耦合矩阵 \(J_{ij}\) 有限，记
\[
 L_i(\sigma)=\sum_{j\ne i}J_{ij}\sigma_i\sigma_j,\qquad
 \ell_i=L_i-\mu L_i,\qquad \epsilon=(2\lambda)^{-1}.
\]
对多项式 \(A\)，令 \(P_\mu A\) 是 \(A(\sigma)\) 在 \(L^2(\mu)\) 中到常数及全部非对角 \(\sigma_i\sigma_j\) 的投影，再以同一系数延为常数及 \(x_ix_j\) 的多项式。定义
\[
 \mathcal D A(\sigma)=
  \sum_i\left[\left(\frac{\ell_i(\sigma)}4-\frac18\right)
                   \sigma_i\partial_iA(\sigma)
                        +\frac18\partial_i^2 A(\sigma)\right].
\]
固定原图后有可微的硬端展开
\[
 E_{\nu_\lambda}A= \mu A+\epsilon\,c_A+O_{A,J}(\epsilon^2),
 \qquad c_A=\mu\mathcal D(A-P_\mu A),\qquad
 \langle\mathcal R_\lambda A,\mathcal R_\lambda V_4\rangle
         =\frac{c_A+O_{A,J}(\lambda^{-1})}{2\lambda^2}.             \tag{2}
\]

为验证带导数的展开，置 \(y_i=x_i^2-1\)。软权在符号及 \(y_i>-1\) 中写为
\[
  \prod_i(1+y_i)^{-1/2}
   \exp\!\left[-\sum_i y_i^2/(2\epsilon)-\sum_i b_i y_i+
          \sum_{i<j}B_{ij}\sigma_i\sigma_j\sqrt{1+y_i}\sqrt{1+y_j}\right].
\]
先让 \(b,B\) 在一个固定紧邻域中变化。在 \(|y_i|<1/2\) 取光滑截断，令 \(y_i=\sqrt{\epsilon}\,z_i\) 作 Taylor 展开。高斯奇次项消失，每一固定阶积分余项可再多展若干阶，保留所需的参数及 \(\epsilon\) 导数。截断外直接在原 \(y\) 坐标求导，端点 \((1+y_i)^{-1/2}\) 可积，紧参数下高斯尾在每个固定阶仍为 \(O(e^{-c/\epsilon})\)。在给定符号时
\[
 \epsilon^{-1}E(y_i\mid\sigma)\longrightarrow
           -b_i-\tfrac12+\tfrac12 L_i(B,\sigma),\qquad
 \epsilon^{-1}E(y_i y_j\mid\sigma)\longrightarrow\delta_{ij}.
\]
对约束取 \((\epsilon^{-1}E y_i,\ E x_ix_j-G_{ij})\)。在 \(\epsilon=0\) 的解是 \(B_{ij}=J_{ij},\ b_i=-1/2+\mu L_i/2\)。对 \((b,B)\) 的雅可比为块上三角，对角块为 \(-I\) 与 \(\operatorname{Cov}_\mu((\sigma_i\sigma_j)_{i<j})\)。后者正定，因为每个符号配置都有正质量、不同无序对的 Walsh 单项式线性独立。单侧隐函数定理给在 \(\epsilon=0\) 可微到任一指定有限阶的解，其在 \(\epsilon>0\) 处由约束对偶的唯一性恰是原流。于是 \(E(y_i\mid\sigma)=\epsilon\ell_i/2+O(\epsilon^2)\)，按 \(x_i=\sigma_i\sqrt{1+y_i}\) 展开 \(A\)，得到其条件一阶项 \(\mathcal D A\)。

符号边际的一阶变形在 \(1,\sigma_i\sigma_j\) 的线性张成中。确实，固定 \(B,b\) 的一次高斯积分给对数修正
\(\tfrac12\sum_i[\,1/2-L_i/4+(-b_i-1/2+L_i/2)^2\,]\)，而 \(B'(0)\) 只另加二次项。每个 \(L_i^2\) 里的共同自旋平方恒为一，也只剩常数和两点。把符号密度的一阶中心化得分记作 \(H\)。约束要求 \(\operatorname{Cov}_\mu(H,\sigma_i\sigma_j)=-\mu\mathcal D(x_i x_j)\)。因此 \(\operatorname{Cov}_\mu(H,A)=\operatorname{Cov}_\mu(H,P_\mu A)=-\mu\mathcal D(P_\mu A)\)，证明 (2) 第一式。对 \(\epsilon\) 求导再使用有限图投影微分恒等式即给最后一式。

## 五点同耦合十字的精确系数

以 \(0\) 为中心、\(1,\ldots,4\) 为叶，令 \(t=\tanh K,\ b=K(1-t^2)\)。原零场中 \(\sigma_0\) 公平，\(\xi_i=\sigma_0\sigma_i\) 是相互独立、均值 \(t\) 的边符号。中心和一叶的二点是 \(\xi_i\)，两叶的二点是 \(\xi_i\xi_j\)。所以硬端的二点投影可在四个独立边变量上精确计算。

对中心叶对及叶叶对，分别从 (2) 得
\[
             D_1=\mu\mathcal D(x_0x_i)=b/2-t/4,\qquad
             D_2=\mu\mathcal D(x_ix_j)=t D_1\quad(i\ne j>0).
\]
因此符号边际的一阶变形使 \(E\xi_i\) 改变 \(-\epsilon D_1\)，使 \(E\xi_i\xi_j\) 改变 \(-\epsilon tD_1\)。因为其得分完全位于二次张成中，含 \(k\) 枚互异边符号的乘积受到的符号一阶修正恰为
\[
      H_k=\big[\tbinom k2-k\big]t^{\,k-1}D_1,\qquad H_0=0 .
 \tag{3}
\]
展开 \(\prod_{i\in S}[(\xi_i-t)+t]\)，三个以上中心化因子同所有一次及二次单项式正交，即得这个系数。

给出全部 \(5^4\) 个有序项的求和规则。对四次单项式 \(x^m=\prod_{i=0}^4x_i^{m_i}\)，令 \(S=\{i>0:m_i\text{ 为奇数}\}\)、\(k=|S|\)。它在硬自旋上就是 \(\prod_{i\in S}\xi_i\)。径向一阶项加 (3) 给
\[
 c_{x^m}=
 \frac{t^k}{8}\sum_{i=0}^4 m_i(m_i-2)
     +\frac{b t^{k-1}}4\left(m_0 k+\sum_{i\in S}m_i\right)+H_k ,
 \tag{4}
\]
其中 \(k=0\) 时中项取零。所用等式是 \(\mu[\ell_i\prod_{j\in S}\xi_j]=bt^{k-1}\mathbf1_{i\in S}\) 对叶成立，中心给 \(kbt^{k-1}\)。将 (4) 按 \(4!/\prod m_i!\) 相加得到
\[
 \begin{split}
 c_{(\sum x_i)^4}
   &=-24t^4-48t^3+24t^2+16t+5\\
   &\hspace{1em}+K(1-t^2)(48t^3+144t^2+96t+16).
 \end{split}                                                        \tag{5}
\]
取 \(t=99/100,\ K=\tfrac12\log199<3\)。第一行精确为 \(-315828203/12500000\)，第二行的括号为 \(18671797/62500\)。即使用 \(3(1-t^2)\) 上盖其前因子，(5) 仍小于 \(-7.43\)。由 (2) 得到 (1) 对所有充分大有限 \(\lambda\) 成立。若作原方差归一化，将 (5) 除以 \((5+8t+12t^2)^2\)，符号严格保留。

在随后取的 \(K\to\infty\) 极限，四次重复同点的系数为一，三重加一外点的系数为 \(1/2\)，两双重以及双重加两个相异点的系数均为零。四个互异点若含中心给 \(-1/2\)，全在叶上给 \(-1\)，这由 (4) 分别取 \(k=3,4\) 得到。总系数为 \(5+40-48-24=-27\)。该极限只解释五点反号的来源，(5) 已在有限耦合下严格认证。

## 软场的 MTP2 与符号结论的范围

给原图的每一对叶子加入同一个正耦合 \(K'\)。由于硬图有限且对所有符号赋正质量，(2) 的投影系数和 \(c_A\) 在 \(K'=0\) 附近连续。故存在 \(K'>0\)，在这张每一对均有严格正边的原图上 \(c_A<0\)。硬端隐函数又给每一软二次交叉耦合 \(B_{ij}(\epsilon)=J_{ij}+O(\epsilon)>0\)。\(\nu_\lambda\) 的对数密度对 \(x_i,x_j\) 的混合偏导恰为 \(B_{ij}(\epsilon)\)，所以这些发生负响应的软态亦为严格 MTP2。这说明对一般铁磁目标，部分协方差的符号需要强于实场正关联的输入。

还有可以逐 \(\lambda\) 保证的情形。单站时 \(\mathcal R(a x)^4=a^4\mathcal R x^4\)，内积是正平方。若原各站独立，全二点约束流由独立的单位方差单站软律组成。每个 \(\mathcal R x_i^4\) 与其它站的中心化函数及本点的 \(1,x_i^2\) 正交，故响应恰为 \(\sum_i a_i^4\|\mathcal R x_i^4\|^2>0\)。在站点传递的目标及约束上，单一站点的四次读数也因对称等于 \(\|\mathcal R V_4\|^2/n\)。这适用于真实两点铁磁边。

对于任意有限铁磁图和任意非负磁源，(2) 中每个含重复格点的四次单项式都有非负系数。逐类为
\[
 \begin{array}{c|c}
 A & c_A\\ \hline
 x_i^4&1\\
 x_i^3x_j&[G_{ij}+\operatorname{Cov}_\mu(L_i,\sigma_i\sigma_j)]/2\\
 x_i^2x_j^2&0\\
 x_i^2x_jx_k&\operatorname{Cov}_\mu(L_i,\sigma_j\sigma_k)/2 .
 \end{array}                                                       \tag{6}
\]
各行的不同字母表示互异格点。硬端分别等于常数或原两点，直接以 \((x_i^2-1)\) 展开即给 (6)，符号用 GKS。因此支持至多三点的任意非零正磁源在所有充分大 \(\lambda\) 有严格正响应，即便原图还有任意多个其它站点。高斯起点的 \(24\sum_i (Ga)_i^4>0\) 给所有这些源及五点反例各自的一个正初始区间。五点十字确定了逐点单调的反例。四点源的一般整条路径、以及三维单位耦合在精确临界的符号，没有由此判定。

## 硬端反号的最小图

所有至多四点的原有限零场铁磁图和所有非零正源均有 \(c_{(a\cdot x)^4}>0\)。因此五点是发生**硬端反号**所需的最少点数。

先将任意多项式 \(A\) 在硬符号上的值按 Walsh 单项式延为平方自由多项式 \(A^\flat\)。记 \(\bar L_i=\mu L_i\)，给出如下零均值的原符号函数
\[
 H_{\rm inv}(\sigma)=\frac18\sum_i
       \big[(-L_i-\bar L_i-\tfrac12)e^{-2L_i}
                                -L_i+\bar L_i+\tfrac12\big].
 \tag{7}
\]
对每个平方自由 \(A^\flat\) 有 \(\mu\mathcal D A^\flat+\mu(H_{\rm inv} A^\flat)=0\)。因为 \(\sigma_i\partial_i A^\flat=[A^\flat(\sigma)-A^\flat(\sigma^i)]/2\)，\(\partial_i^2 A^\flat=0\)，交换 \(\sigma,\sigma^i\) 时密度比为 \(e^{-2L_i}\)。有限图的全部二点约束使真实符号得分恰为 \(P_\mu H_{\rm inv}\)。于是
\[
 c_A=\mu\mathcal D(A-A^\flat)
  -\big\langle(1-P_\mu)H_{\rm inv},(1-P_\mu)A^\flat\big\rangle_\mu .
 \tag{8}
\]
这也证明了任意长度的路径和圈上的硬端结论。最大度至多二时，(7) 中每一项只依赖至多三个自旋且为翻转偶函数，因而本身已在二次张成中。式 (8) 只余 (6) 的非负重复根项，对非零正源至少为 \(\sum_i a_i^4\)。

现在取恰好四点，记 \(S=\sigma_1\sigma_2\sigma_3\sigma_4\)，\(W=\sum_{i<j}J_{ij}\sigma_i\sigma_j\)，\(Z_\pm=\mathbb E_U e^{\pm W}\)，\(U\) 为公平乘积律。偶 Walsh 空间中只有 \(S\) 超过二次。因此
\[
       (1-P_\mu)S=\frac{S e^{-W}}{Z_-},
       \qquad \|(1-P_\mu)S\|_\mu^2=\frac1{Z_+Z_-}.
\]
右边与所有二次及常数正交，且 \(S\) 的公平 Walsh 系数恰为一。展开 (7)，第 \(i\) 个点贡献的 \(S\) 系数是
\[
  h_i=\frac{\prod_{j\ne i}\sinh(2J_{ij})}{8}
     \left(\bar L_i+\tfrac12-\sum_{j\ne i}J_{ij}\coth(2J_{ij})\right).
 \tag{9}
\]
缺边处取连续极限，此点贡献为零。由 \(\bar L_i\le\sum_j J_{ij}\)，括号至多为 \(1/2\)。式 (8) 给 \(c_{x_1x_2x_3x_4}=-\sum_i h_i/(Z_+Z_-)\)。

令 \(T=\max_i\prod_{j\ne i}\tanh(2J_{ij})\)。把 \(Z_+Z_-\) 写成两个公平构形 \(\sigma,\tau\) 上的 \(\mathbb E e^{W(\sigma)-W(\tau)}\)。条件于 \(q=\sigma\tau\)，剩余配分函数是割边 \(\{uv:q_u\ne q_v\}\) 上的 \(2J\) 铁磁配分函数。四种把单点与另外三点分开的无向割各有概率 \(1/8\)，其配分函数恰为 \(\prod_{j\ne i}\cosh(2J_{ij})\)，故
\[
       Z_+Z_-\ge\frac18\sum_i\prod_{j\ne i}\cosh(2J_{ij}),\qquad
       c_{x_1x_2x_3x_4}\ge -T/2.                                    \tag{10}
\]
若各 \(a_i>0\)，记 \(A_*=\prod_i a_i\)。同点四次项至少为 \(4A_*\)。在一组匹配 \(ij,kl\) 中，把 \(i^3j,ij^3,k^3l,kl^3\) 这四项用 (6) 下盖，四项 AM–GM 给至少 \(8A_*\sqrt{G_{ij}G_{kl}}\)。取使 \(T\) 达到最大的中心点。在每个匹配中一条边与中心相邻，另一条边的相关可经中心用 GKS 下盖。又有 \(G_{ij}\ge\tanh J_{ij}\ge\tfrac12\tanh(2J_{ij})\)，从而每个匹配均有 \(G_{ij}G_{kl}\ge T/8\)。加上三组匹配、(10) 和其它非负项，得到
\[
 c_{(a\cdot x)^4}\ge A_*\,[4+24\sqrt{T/8}-12T]>0 .
\]
括号作为 \(T\in[0,1]\) 的凹函数，在两个端点都为正。若有零系数，(6) 已足。这只将反号最小性定在可微硬端。至多四点模型的整个中间 \(\lambda\) 区域仍有待判断。

## 强耦合树上四条磁腿的几何

五点十字里的负项也可定位在任意有限树上。令原各边取共同 \(K\)，先固定 \(K\) 作 (2)，随后才令 \(K\to\infty\)。对四个互异的根 \(i,j,k,l\)，以 \(D\) 为树上这些奇源确定的唯一边集，则
\[
 \lim_{K\to\infty}c_{x_ix_jx_kx_l}
   =\frac14\left[\,|D|-\sum_{v}\binom{\deg_D(v)}2-2\,\right].         \tag{11}
\]
因此两条不交路径贡献零，三臂在一枚标记处分枝时贡献 \(-1/2\)，四臂在同一非根分枝点会合时贡献 \(-1\)。

为证 (11)，以独立边符号 \(\xi_e\) 作坐标，翻边率为 \(\delta=(1-\tanh K)/2\)。真实符号一阶得分 \(H=P_\mu H_{\rm inv}\) 位于各简单路径积的张成中，且由全部二点约束决定。其带符号一阶测度 \(H\mu\) 的总质量为零。在固定树上，当 \(\delta\downarrow0\) 时，这份测度在含有至少三条负边的构形上的总绝对质量趋零。具体地，路径字符在零、一、两条负边构形上的方阵满秩。一个总质量为零的测度若在这些构形上且与所有路径字符正交，单边测试先给所有翻边边际为零。于是每条路径内部各翻边对边际之和也为零。对两边间最短路径从两端各缩去一边作容斥，得到每个相异边对的同时翻转边际为零，故测度为零。字符数和构形数都是 \(1+|E|+\binom{|E|}2\)。这里已将常数列入。每个这样的构形的概率至少 \(c\delta^2\)，故含常数的路径矩阵的原 Gram 矩阵最小特征值至少 \(c'\delta^2\)。一阶约束右端一致有界，因为在无翻边构形中 \(L_i-\mu L_i=O(K\delta)\)，其余构形概率为 \(O(\delta)\)，且 \(|L_i|\le C K\)。所以 \(H\) 的系数和上确界均为 \(O(\delta^{-2})\)，乘上三次以上翻边的 \(O(\delta^3)\) 概率即得所称消失。

任一非空路径的径向二点修正趋 \(-1/4\)，故其符号一阶增量趋 \(1/4\)。对单边得到翻边边际导数 \(-1/8\)。对一条边数 \(m\) 的路径，至多两翻的展开给路径中所有边对的同时翻转导数之和为 \(-(m-1)/16\)。仍按两端容斥，每个相邻边对的该导数为 \(-1/16\)，其余边对为零。四根积在原树恰为 \(D\) 上边符号乘积，故其符号修正趋 \([|D|-\sum_v\binom{\deg_D(v)}2]/4\)。四个相异幅度另付 \(-4/8\)，给 (11)。该计算只用原树与全二点匹配，并未采用任何近似符号先验。

也可直接按真实分枝点计算任意正体源。删去顶点 \(v\) 后各分支的源总权记为 \(A_{v,1},\ldots,A_{v,k_v}\)，写 \(e_j(A_v)\) 为其第 \(j\) 个基本对称多项式。式 (6)、(11) 给
\[
 \lim_{K\to\infty}c_{(a\cdot x)^4}
  =\sum_i a_i^4+2\sum_{i\ne j}a_i^3a_j
      -12\sum_v a_v e_3(A_v)-24\sum_v e_4(A_v).                    \tag{12}
\]
例如两枚相邻的三度点各接两个叶，总共六点，各权均为一，则 (12) 为 \(66-12(3+3)=-6\)。这给最大度三、没有回路的另一个严格硬尾反例，同样只需取某个充分大且有限的共同原边耦合。
