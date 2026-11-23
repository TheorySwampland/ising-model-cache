# 割面上的配对质量与原格偶子图

**结论。** 在原始好环带网格的一批正下密度尺度上，临界 FK 在同一割面两块宏观小片间有 \(R\chi_R\) 量级的配对质量，原格偶分量的少次跳接不能支付它。把类似估计用在内块与一个**外邻层**面片上，实际穿越根的单簇配对平方质量已有涨落平方量级的下界；但按穿越根均匀取两点，还要除以全部穿越根数的平方。这个损失在[独立临界层模型](layer-obstruction.md#同量级割面信号仍不合并穿越根)中确实出现。

## 同一批好尺度上的平面方差

取 [AV9–AV11](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/annular-variance.md#4-a-finite-prefix-density-certificate) 的原网格 \(k=64,K=67\)，用 \(R=R_j\)。令 \(\alpha=7/6\)，在 \(V_{R_{j+1}}/R_{j+1}^{3+\alpha}\) 创下严格新高时保留其前一格 \(j\)。由于 \(V_R\gtrsim R^{13/3}\)，对数记录值增长至少线性（忽略固定前缀）；单步增长由 AV10 一致有界，故这些前一格有正下密度。且该步有 \(V_{R_{j+1}}/V_R>k^{3+\alpha}>28K^3\)，所以 AV9 强制 \(C_R>V_R\)。

对任意 \(1\le r\le R\)，在较早网格从上方取与 \(r\) 相差固定倍数的半径（初始有限半径用固定常数吸收）。由记录不等式以及最后一步 \(V_{R_{j+1}}\le K^6 V_R\)，得到 \(V_r\lesssim (r/R)^{3+\alpha}V_R\)，即 \(\chi_r\lesssim (r/R)^\alpha\chi_R\)。令 \(g(r)=G(re_1)\) 为全空间轴向两点函数。[MMS (5.3)](https://arxiv.org/html/1912.07973v4#S5.SS1) 与 \(\ell^1\) 小盒求和给 \(g(r)\lesssim\chi_r/r^3\)。在坐标平面上以二倍距壳求和，由 \(\alpha>1\) 得任意边长 \(O(R)\) 小片内的单行自旋协方差和 \(\lesssim\chi_R/R\)，故各 \(R\) 量级平面小片的自旋和方差至多 \(C R\chi_R\)。大于 \(R\) 的固定倍数距离只需固定倍数的 \(\chi\) 比较；对角项也被该界吸收。

取割面 \(x_1=\lfloor3R/2\rfloor\) 上两个横向 \(\ell^\infty\) 小片 \(A,B\)，它们的半径为 \(\lfloor R/8\rfloor\)、中心为 \((x_2,x_3)=(\pm\lfloor R/2\rfloor,0)\)。所有跨片位移的 sup 距离 \(\gtrsim R\)，\(\ell^1\) 距离至多 \(2R\)。AV 外环带 \(D_R\) 在 \(B_{3R+1}\) 外，故对于 \(x\in B_R,y\in D_R\)，\(\|x-y\|_\infty\ge2R+2\)，由 MMS 有 \(C_R\le |B_R||D_R|g(2R)\)。好尺度给 \(g(2R)\gtrsim\chi_R/R^3\)，再用 MMS 的另一侧得到所有跨片二点量 \(G(a-b)\asymp\chi_R/R^3\)。坐标置换和反射给其它同样构造的面；这里没有把全空间下界代入带孔自由域。

记 \(X=\sum_{a\in A,b\in B}\mathbf1_{\{a\leftrightarrow b\}}\)，连通在原始完整 FK 簇中判定。Edwards–Sokal 给 \(EX\asymp R\chi_R\)。两个指定配对连通保证每个簇含偶数个标记，故四点 Wick 上界和上述平面方差给 \(EX^2\lesssim (R\chi_R)^2\)。于是 \(\Pr(X\ge c R\chi_R)\ge c'\)。这只计有序点对，不等于某一个簇的质量或只在割外的物理路径中连通。

## 仅靠原格偶子图的有限跳接不够

在有限自由耗尽域，把原始 FK 耦合成原格偶子图 \(\eta\) 加独立 Bernoulli\((\tanh\beta_c)\)，见[偶子图权重计数](cut-contact.md#真实割的路径流下界与桥森林上界)。\(\eta\) 的分布是单条无源流的奇边分布，因为每条边在偶、奇重数上分别求和给 \(\cosh\beta_c,\sinh\beta_c\)。[切换引理](https://arxiv.org/html/2510.23423v2#S6.SS1) 给原格一条无源流的连通概率不超过两条无源流并图的 \(G(u-v)^2\)。揭示一个**完整**偶子图分量后，所有跨分量边已关，外域仍为自由偶子图（偶度约束和权重按两边分解）。因此指定 \(k\) 对点在 \(k\) 个不同原格偶分量中各自连通的概率至多 \(\prod_{i=1}^k G(u_i-v_i)^2\)：逐分量揭示，每一步用剩余域的双流比较再由 GKS 放大到原全空间。无限体积可取联合局部弱极限；\(\eta\subset\omega\)，原临界 FK 无无限簇，因此涉及有限个完整偶分量的事件可用含各分量和闭边界的有限见证传递。

放宽原格上的候选机制：在全部割边端点集合 \(U\) 上，同一个完整 \(\eta\) 分量内允许任意跳接，**所有物理割边直接设为开放**。单独的割边图是星的并，每个外端点只有一个内邻点，每个星最多四个点。故任意连续割边段可压成长度至多二、候选数至多四的段。一个在该图连接 \(a\in A,b\in B\) 的路径可取为不重复经过原格偶分量，按其经过的 \(k\) 个偶分量分别记录入口与出口；同一点进出的分量可省略。若 \(k=o(R)\)，至少有一个偶跳的 sup 距离 \(\gtrsim R/k\)，否则总位移不到跨片距离。

设 \(K(u,v)=G(u-v)^2\)。由于 \(U\) 在固定数目的平面层上，红外界 \(G(z)\lesssim(1+\|z\|_\infty)^{-1}\) 给每个 \(K\) 行和 \(\lesssim\log(2+R)\)。长跳的因子由 MMS 及 \(\chi_r\) 的单调性至多 \(C k^6(\chi_R/R^3)^2\)。对固定 \(a,b,k\)，联合概率的乘积上界可对所有候选路径求和：任选长跳的位置并用其点态上界，其前后链分别用行和（矩阵对称，亦为列和），每段割边星再付至多四个候选。于是该概率至多
\[
C^k k^7(\log(2+R))^{k-1}(\chi_R/R^3)^2.
\]
令 \(X_{\le L}^{\eta}\) 数可经至多 \(L\) 个原格偶分量配对的跨片点对。上述求和与 \(|A||B|\asymp R^4\) 给
\[
\frac{E X_{\le L}^{\eta}}{R\chi_R}
\lesssim \frac{\chi_R}{R^3}L^8(C\log(2+R))^L=o(1),
\qquad L=\left\lfloor\frac{(1-\varepsilon)\log R}{\log\log R}\right\rfloor,\quad 0<\varepsilon<1,
\]
最后用三维红外 \(\chi_R\lesssim R^2\)。与 \(X\) 的正概率下界对照，原格偶分量的一次或少数几次跳接无法支付割面上的宏观二点信号；这甚至已免费给出所有割边。真实 FK 还能经**割外的非偶子图 FK 边**混合许多原格分量，商图中的偶连通也可用这些边。该步骤不排除真正的条件路径流。

## 内块与外邻层的实际穿越根配对

仍取上述尺度，令 \(I_R=\lfloor3R/4\rfloor e_1+B_{\lfloor R/16\rfloor}\subset B_R\)，令 \(F_R\) 是 \(x_1=2R+1\)、\(|x_2|,|x_3|\le\lfloor R/16\rfloor\) 的外邻层面片。跨区位移 sup 距离 \(\asymp R\)、\(\ell^1\) 距离至多 \(2R\)（去掉有限小尺度），故由同一 MMS 夹逼得到 \(G(x-y)\asymp\chi_R/R^3\)。令 \(a_C=|C\cap I_R|,\ b_C=|C\cap F_R|\) 为完整 FK 簇的两个质量，并置 \(T=\sum_C a_Cb_C\)、\(Q_F=\sum_{C:b_C>0}a_C^2\)、\(Q_{FF}=\sum_C b_C^2\)。从四点 Wick 界和面片方差，\(ET\asymp R^2\chi_R\)、\(ET^2\lesssim (R^2\chi_R)^2\)、\(E Q_{FF}\lesssim R\chi_R\)。由 Paley–Zygmund 与 Markov，\(T\ge cR^2\chi_R\) 和 \(Q_{FF}\le C R\chi_R\) 同时发生的概率有固定正下界。逐样本 \(T^2\le Q_F Q_{FF}\)，故
\[
\Pr(Q_F\ge c V_R)\ge c'>0.
\]

凡 \(b_C>0\) 的 \(I_R\) 根都实际穿出 \(B_{2R}\)，因为到 \(F_R\) 的任何开放路必有物理首次抵达外邻层。这不要求它首次抵达的点就在 \(F_R\)。故 \(Q_F\le Q\)（[实际穿越根按完整簇计数](crossing-mass.md#质量与完整簇计数)）。记 \(u_{\mathrm f}=EW/\sqrt{V_R}\)。先抽原始 FK 样本，再在该样本的 \(W\) 个实际穿越根中独立均匀抽两点，则两点均在 \(I_R\) 且属于同一触及 \(F_R\) 的完整簇的概率为
\[
E\!\left[\frac{Q_F}{W^2};W>0\right]\asymp u_{\mathrm f}^{-2} .
\]
下界把 \(Q_F\ge cV_R\) 与 \(W\le L EW\) 以 Markov 相交，取固定大 \(L\)。上界把 \(W<EW/2\) 用自由态低尾界控制为 \(e^{-u_{\mathrm f}^2/8}\)，其余用 \(EQ_F\le V_R\)；好尺度已有 \(u_{\mathrm f}\gtrsim1\)。因此真实面片输入确实支付了一个局域化的穿越根配对量，却不能把随 \(u_{\mathrm f}\) 发散而衰减的成功概率擅自换成常数。尚未支付的是限制全部穿越质量、或使许多有质量的根在同一簇合并的三维信息。

## 根对偏置下一个完整簇的质量

先在 \(I_R\times F_R\) 均匀取根对，再条件其在原始 FK 中相连。所得簇质量分布（期望记 \(E_*\)）按 \(a_Cb_C\) 加权，即 \(E_* f(a,b)=E\sum_C a_Cb_C f(a_C,b_C)/ET\)。这是按截面连接点对而非按实际穿越根均匀取样。记 \(s_I=\sqrt{V_R},\ s_F=\sqrt{R\chi_R}\)，则 \(ET\asymp s_I s_F\)。再在记录好尺度内保留 \(a(\lfloor R/4\rfloor)\lesssim p_R\) 的正下密度子集，其中 \(a(r)\) 是原始中心自由单臂。[固定倍数比值的望远镜论证](local-sprinkling.md#单个均衡平面割上的独立补边为何不够)只需母集有正下密度，可直接用于这里的记录尺度。

对第一种截断，将 \(a_C<c s_I/u_{\mathrm f}\) 的项从 \(T\) 去掉，其期望至多 \((c s_I/u_{\mathrm f})E\sum_{C:a_C>0} b_C\)；后一因子至多 \(|F_R|a(\lfloor R/4\rfloor)\lesssim u_{\mathrm f}s_F\)，因为连接 \(I_R\) 要有宏观单臂。对 \(b_C<c s_F/u_{\mathrm f}\) 同理，用 \(\sum_{C:b_C>0}a_C\le W\)。两种截断总共只损失 \(O(c)ET\)。另一方面，奇数个内点和一个面点若全在同一簇，便会对相应偶自旋矩作正贡献；Wick 中唯一面点必须配一个内点，所以
\[
 E_*a^{2k}\le (2k+1)!!\operatorname{Var}(S_{I_R})^k,\qquad
 E_*b^{2k}\le (2k+1)!!\operatorname{Var}(S_{F_R})^k \quad(k\ge1).
\]
故在根对偏置下，以固定正概率，所选**一个**簇的两端质量分别落在 \([c s_I/u_{\mathrm f},C s_I]\)、\([c s_F/u_{\mathrm f},C s_F]\)。两边只取协方差的总量，并没有给端点质量矩一个常数归一化下界。

一个具体缺口是 \(T\) 本身的相对方差。在有限自由图，把 \(E\sum_{C\ne D}a_Cb_Ca_Db_D\) 的前一因子展开为一个已连通根对，再揭示该完整簇。剩余子图严格是自由 FK；它在余下顶点的配对总质量被原图的 \(T\) 随机支配。于是不同簇项至多 \((ET)^2\)，从而
\[
 \operatorname{Var}(T)\le E\sum_C a_C^2b_C^2=ET\ E_*[ab].
\]
固定尺度可自由耗尽（有限标记的簇等价收敛）。若能在同批尺度证明 \(\operatorname{Var}(T)\gtrsim(ET)^2\)，就有 \(E_*[ab]\gtrsim s_I s_F\)；上述四次矩和 Cauchy–Schwarz 给 \(E_*[(ab)^2]\lesssim s_I^2s_F^2\)。再用 Paley–Zygmund 和边际上尾，即能把一个簇的两端下界同时提高到 \(c s_I,c s_F\)。目前没有这个方差下界：好的均值和 Wick 二阶**上**界不能证明它，独立层模型中配对总质量反而相对集中。即使得到一个涨落量级的簇，它在 \(u_{\mathrm f}\) 大时也未必含固定比例的 \(W\)；也不能不控制簇方差的抵消而直接推出 Binder 下界。
