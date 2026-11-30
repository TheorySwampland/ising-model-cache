# 保持两互补重叠域正关联的观测

2026-11-30，作者推导。若三维严格二点记录的四阶缺口 \(d_R\to0\)，那么在与磁化探针宏观分离的窗内，每个边长 \(L\asymp(J/\delta)^{1/3}\) 的分离子立方仅抽一枚真实重叠符号，就必须能够预测两个原副本的磁化乘积，已解释方差有统一正下界。这里可取 \(d_R\log(e/d_R)\ll\delta\ll1\)，另令 \(L=o(R)\)。同一资料也必须预测单份原磁化的平方（式 (15)）。关于两副本磁化乘积，全部三次多项式最多解释 \(C\delta\) 的方差，宏观重叠也满足相同结论。整窗独立布朗资料仅需趋零强度 \(t\gg d_R\log(e/d_R)\) 就必须保留同一预测方差，其全部三次读数最多解释 \(Ct\)。逐点布朗观测另给出强度 \(O(d_R)\) 内必须出现的四阶导数补偿。对线性高斯块观测，完整后验保留格条件及宏观一阶响应将迫使全资料相对独立白噪声的熵至少按 \(R\) 增长。

## 两域在同一条资料路径上的正配对

取独立原零场铁磁自旋 \(\sigma,\tau\)，\(O_i=\sigma_i\tau_i\)。对于非负探针 \(Y=a\cdot\sigma,\ \mu Y^2=1\)，写 \(U=(a\cdot\sigma+a\cdot\tau)/\sqrt2\)、\(V=(a\cdot\sigma-a\cdot\tau)/\sqrt2\)，\(d=3-\mu Y^4\)，\(G_{ij}=\mu(\sigma_i\sigma_j),\ F=Ga\)。令

\[
 f(O)=\mathbb E[U^2\mid O]-1,\qquad g(O)=1-\mathbb E[V^2\mid O]=-f(-O).
\]

给定重叠，两个互补域的自旋各自独立，服从 \(2\beta_c\) 的自由 Ising 律。\(f,g\) 同为递增，\(\operatorname{Cov}(f,g)=d/2\)，且 \(\operatorname{Cov}(f,O_i)=\operatorname{Cov}(g,O_i)=F_i^2\)。重叠边际 \(\nu\) 满足格条件 MTP2，意味着对数权重的每一对坐标混合差非负。乘上任意逐点普通场后仍成立。[原重叠核与实际原副本的实现](overlap-relaxation.md)

在一枚有 \(n\asymp R^3\) 个点的固定宏观窗 \(I\) 取 \(X_i=O_i/\sqrt J,\ J=\chi_R^2/R^3\)。选择严格记录的正质量窗使 \(F_i\asymp\sqrt{h_R}\) 于其上，\(h_R=\chi_R/R^3\)。平方泡给 \(\sup_{i\in I}\sum_{j\in I}G_{ij}^2\le C J\)，且 \(n h_R^2\asymp J\)。先抽真实原副本，再用相互独立的标准布朗运动给出 \(dZ_i=X_i\,ds+dW_i\)。由于 \(\|X\|^2=n/J\) 确定，给定路径到 \(s\) 的重叠后验恰为逐格点普通倾斜 \(e^{Z_s\cdot X}\nu\) 的归一化。写 \(\pi_s\) 表示此后验。对属于母体的 \(f,g\) 定义

\[
 L(s)=\operatorname{Cov}(\pi_s f,\pi_s g),\qquad
 c_i^f(s)=\operatorname{Cov}_{\pi_s}(f,X_i),\qquad
 c_i^g(s)=\operatorname{Cov}_{\pi_s}(g,X_i).
\]

真实创新 \(dI_s=dZ_s-\pi_sX\,ds\) 给 \(d\pi_s f=c^f(s)\cdot dI_s\)，对 \(g\) 亦然。每份后验都满足 FKG，于是

\[
       L(0)=0,\qquad L'(s)=\mathbb E[c^f(s)\cdot c^g(s)]\ge0,\qquad
       0\le L(s)\le d/2 .                                                       \tag{1}
\]

末项由全协方差及每份后验的 \(\operatorname{Cov}_{\pi_s}(f,g)\ge0\) 得到。\(s\) 调节对同一对热自旋读取重叠的强度。它的时间单位与原热浴不同。

## 零时三阶与短时的必要补偿

在 \(I\) 定义真实零场阵列

\[
 \begin{aligned}
 b_i&=F_i^2/\sqrt J,\qquad H_{ij}=G_{ij}^2/J,\\
 B_{ij}&=G_{ij}\operatorname{Cov}_{\mu}(Y^2,\sigma_i\sigma_j)/J,\\
 C_{ijk}&=J^{-3/2}\left[
       \mu(Y\sigma_i\sigma_j\sigma_k)^2
      -F_i^2G_{jk}^2-F_j^2G_{ik}^2-F_k^2G_{ij}^2\right].
 \end{aligned}
\]

展开两个独立副本给 \(b=\nu[fX]\)、\(H=\nu[XX^{\mathsf T}]\)、\(B=\nu[fX^{\otimes2}]\)、\(C=\kappa_\nu(f,X,X,X)\)。偶重叠标记时用一份副本读 \(Y^2\)，奇重叠标记时用两份副本各读一枚 \(Y\)。因此 \(g\) 的相应三个有源张量依次为 \(b,-B,C\)。在每个有限图及每个固定 \(R\) 的有限窗边际上有

\[
 \begin{aligned}
 L'(0)&=\|b\|^2,\\
 L''(0)&=-2 b^{\mathsf T}H b-\|B\|_{\rm HS}^2,\\
 L'''(0)&=6 b^{\mathsf T}H^2 b+6\operatorname{tr}(H B^2)+\|C\|^2 .
 \end{aligned}                                                                 \tag{2}
\]

给出三阶计算。对标量观测 \(a=f,g,1\) 令 \(N_a=\nu[a\exp(\sqrt s\,y\cdot X-s\|X\|^2/2)]\)，\(y\) 的参照律为标准高斯 \(\gamma\)。由于 \(\nu f=\nu g=0\)，\(L=\int N_fN_g/N_1\,d\gamma\)。按未归一化 Wick 张量展开 \(N_f\)，其头三项的系数分别为 \(\sqrt{s}b,sB/2,s^{3/2}M/6\)，\(M=\nu[fX^{\otimes3}]\)。分母首个非常数系数为 \(sH/2\)。零场反演决定 \(N_g\) 的符号。二阶系数由高斯正交性得到。三阶系数为

\[
 \tfrac16\|M\|^2-\langle M,\operatorname{Sym}(b\otimes H)\rangle
 +\operatorname{tr}(HB^2)
 +\tfrac12\|b\|^2\|H\|_{\rm HS}^2+2 b^{\mathsf T}H^2b .
\]

这里 \(\operatorname{Sym}\) 取三个排列的平均。因 \(C=M-3\operatorname{Sym}(b\otimes H)\)，配方后得到 (2)。分母的四次 Wick 张量与两个一次读数乘积正交。有限格点的 \(X\) 有界，固定图上对实参数 \(\sqrt{s}\) 的有限阶微分和高斯积分可交换。该计算只用零点的有限阶导数。

严格记录给 \(c\le\|b\|^2\le C\) 及 \(\|H\|_{\rm op}\le C\)。零场 GKS 与 Lebowitz 给 \(0\le\operatorname{Cov}(Y^2,\sigma_i\sigma_j)\le2F_iF_j\)，故 \(\|B\|_{\rm HS}^2\le C\)。对三阶有源张量，\(\mu(Y\sigma_i\sigma_j\sigma_k)\) 在 \(F_iG_{jk},F_jG_{ik},F_kG_{ij}\) 的最大值与三项之和之间。将该量平方、减去三项各自的平方，绝对值至多为三个两两乘积之和的两倍。于是

\[
   \|C\|^2\le C_0 J^{-3}\sum_{k\in I}
              \Big(\sum_{i\in I}F_i^2G_{ik}^2\Big)^2
           \le C_1 J^{-3} n(h_RJ)^2\le C_2 .                                    \tag{3}
\]

由 (2) 得 \(-C\le L''(0)\le0\)、\(0\le L'''(0)\le C\)。特别地，若 \(d\downarrow0\)，则一定存在 \(0<s_R<Kd\) 满足

\[
                             L^{(4)}(s_R)\le -c d^{-3}.                          \tag{4}
\]

取 \(K\) 固定且充分大，使 \(K L'(0)\ge2\)。三阶 Taylor 多项式在 \(s=Kd\) 时至少为 \(2d-C K^2d^2\)。实际量由 (1) 至多为 \(d/2\)。四阶 Taylor 余项的中值形式即得 (4)。因此观测强度为 \(O(d)\) 的真实双副本实验中，若能证明 \(\inf_{0<s<Kd} L^{(4)}(s)=-o(d^{-3})\) 的单侧界，即可排除这样的记录。三阶 Taylor 系数的有限性本身不能将其传至这个实区间。

## 保持后验格条件的块读数

对同一窗的未缩放 \(O=(O_i)\)，任取线性读数 \(y=MO+n'\)，\(n'\) 是独立单位高斯，\(Q=M^{\mathsf T}M\)。其重叠后验增加普通线性场和二次项 \(-O^{\mathsf T}QO/2\)。若要求每份资料下**完整重叠场**仍为 MTP2，则必要地

\[
                       Q_{ij}\le0\quad\text{当 } d_{\rm graph}(i,j)>2.             \tag{5}
\]

固定除 \(i,j\) 外的重叠为棋盘。在原三维最近邻图上，两个同号诱导域原先均只含孤点。加入 \(i,j\) 时，若它们既不相邻也无共同邻点，新增的两个星相互独立，两个域的配分和都逐星因子化。四个局部选项的原条件对数交比因此正好为零。任意资料的线性外场在该交比中相消，而二次项贡献 \(-4Q_{ij}\)，给出 (5)。每个有限图中的棋盘外部均有正概率，所以对几乎处处资料也同样必要。对于无限态直接选择圆球远端之外的全局棋盘并不需要，先固定两星及其邻点的外围棋盘屏蔽层，使这些星在两个同号诱导域中与其它节点隔开，再作同一局部计算即可。

记 \(z_i=F_i^2\)、\(K_{ij}=G_{ij}^2\)、\(n=|I|\)。在小强度 \(\sqrt s\,M O+n'\) 下，两读数交叉预测能量的初始斜率为 \(z^{\mathsf T}Qz\)。对于任何保留 \(z^{\mathsf T}Qz\ge c_0>0\) 的完整 MTP2 线性观测，

\[
 \operatorname{tr} Q\ge c h_R^{-2},\qquad
 D\big(\mathcal L(MO+n')\Vert\mathcal L(n')\big)
             \ge c'\frac{n}{J^2}
             \asymp \frac{R^9}{\chi_R^4}\ge c''R .                              \tag{6}
\]

确实 (5) 及半正定性 \(2|Q_{ij}|\le Q_{ii}+Q_{jj}\) 表明 \(z^{\mathsf T}Qz\le C\|z\|_\infty^2\operatorname{tr}Q\)，因为每点的两步邻域大小一致有界。原自由态有 \(K\succeq c_\beta I\)。给定两份原自旋在一个奇偶子格上的所有值，另一子格的各重叠坐标条件独立，条件方差至少为 \(1-\tanh^4(6\beta_c)\)。两种子格各用一次全方差公式即可。令 \(\lambda_j\) 为 \(MKM^{\mathsf T}\) 的特征值，非零个数至多 \(n\)，且 \(\sum\lambda_j\ge c_\beta\operatorname{tr}Q\)。具有相同协方差的高斯熵最大，故所示相对熵至少为 \(\frac12\sum_j[\lambda_j-\log(1+\lambda_j)]\)。补零到 \(n\) 项并用凸性，得到 \(\frac n2[x-\log(1+x)]\)，\(x\ge c/(n h_R^2)\asymp1/J\)。在严格记录 \(J\to\infty\) 上即得 (6)。最后一步使用三维红外界 \(\chi_R\le C R^2\)。例如 \(Q\) 是单个正的宏观块平均的 Gram 矩阵时，已经直接违反 (5)。[三维红外界，式 (1.6)](https://arxiv.org/html/2404.05700v2)

独立稀疏硬揭示也遇到实际两点能量。每点以率 \(p=\lambda/J\) 独立报出 \(O_i\)，并一起保留掩码，\(\lambda>0\) 固定。与同一掩码中的独立公平签相比，这份资料的相对熵至少为 \(c_\beta n p^2\)。在窗中选 \(cn\) 条互不共端点的最近邻键。两端均被选中的每一对具有公平边际及相关 \(G_{ij}^2\ge\tanh^2\beta_c\)，因而其相对两枚独立签的熵有统一正下界。条件于掩码，对互不重叠的已中选键先求各自熵再加，由熵次可加性得下界，最后平均掩码即可。这排除了在这一揭示率用体积一致的全资料熵与独立签进行比较。原热资料下的正配对 (1) 则保持完整。

## 少量原重叠符号必须重建宏观重叠

令 \(D\subset I\) 是任一确定性揭示集合，对 \(i\notin T\) 定义
\[
 \phi_i(T)=\mathbb E\operatorname{Cov}(f,O_i\mid O_T),\qquad
 A(d)=d\log(e/d)\quad(0<d\le1/2).
\]
所有这些数非负。加入一个新坐标时，全协方差公式减去两个递增条件均值的条件协方差，故 \(\phi_i(T)\) 随 \(T\) 扩大而减小。对于每一个 \(D\) 都有
\[
             \sum_{i\in D}\phi_i(D\setminus\{i\})^2\le C A(d).                   \tag{7}
\]
这里平方的是在真正已揭示重叠值上平均后的响应。

任取 \(D\) 的确定顺序。以独立均匀数 \(U_i\) 逐个生成原边际，记 \(r=\nu(O_i=+\mid\text{先前的值})\)，规定 \(O_i=+\) 当 \(U_i>1-r\)。格条件保证整个映射逐坐标递增，整体反演 \(U\mapsto1-U\) 则严格翻转生成的符号，零测边界忽略。令 \(F=\mathbb E(f\mid O_D)\)、\(G=\mathbb E(g\mid O_D)\)，再拉回这些独立均匀数。它们递增，\(G(U)=-F(1-U)\)，而全协方差与条件 FKG 给 \(\operatorname{Cov}(F,G)\le d/2\)。若 \(b_i=\operatorname{sgn}(U_i-1/2)\)，则
\[
 \mathbb E[Fb_i]
 =\mathbb E\!\left[\min(r,1-r)
   \{\mathbb E(f\mid\text{先前的值},O_i=+)-\mathbb E(f\mid\text{先前的值},O_i=-)\}\right]
 \ge\tfrac12\phi_i(\text{先前的点}).
\]
这是因为条件协方差中的相应系数为 \(2r(1-r)\)。将各 \(U_i\) 写成公平二进位，每个 \(b_i\) 都是独立乘积立方上的某个第一阶 Walsh 签。\(G\) 与 \(F\) 的全部一阶系数相等。

写 \(W_1(F)\) 为所有一阶系数的平方和，对 \(F,G\) 同时作奇的单调截断到 \([-M,M]\)，记为 \(F_M,G_M\)。乘积正关联及截断余项的单调性给 \(\operatorname{Cov}(F_M,G_M)\le d/2\)。离散 Talagrand 函数不等式于是给
\[
 W_1(F_M)\le C d\log(e+C M^2/d).
\]
先对有限位的条件均值应用不等式，再用鞅收敛和一阶投影即可用于无限位。由原归一化磁化的次高斯界以及两次条件 Jensen，有 \(\mathbb E|F-F_M|^2\le C e^{-cM}\)。选 \(M=C_0\log(e/d)\) 使一阶投影余项平方至多 \(d\)，得到 \(W_1(F)\le C A(d)\)。以所有 \(b_i\) 的贡献作下界，再以 \(D\setminus\{i\}\) 补齐先前的点，即得 (7)。[Talagrand 原定理](https://doi.org/10.1007/BF01844850) · [Keller、Mossel、Sen 的实值函数版本，定理 2.4](https://arxiv.org/pdf/1206.1210#page=6)

令 \(B=\chi_R^{-1}\sum_{i\in I}O_i\)，每点独立以 \(p=\delta/J\) 被选入 \(S\)，\(0<\delta\le1\)。将 (7) 对 \(S\) 平均，利用中选事件独立于其它点，并用 Cauchy，得到
\[
 \mathbb E\operatorname{Cov}(f,B\mid S,O_S)
 =\frac{1-p}{\chi_R}\sum_{i\in I}\mathbb E\phi_i(S\setminus\{i\})
 \le C\sqrt{\frac{A(d)}{\delta}}.                                               \tag{8}
\]
原有 \(\operatorname{Cov}(f,B)=\chi_R^{-1}\sum F_i^2\ge c\)，\(\operatorname{Var}f,\operatorname{Var}B\le C\)。由全协方差及 Cauchy，只要 \(A(d)/\delta\) 充分小，便有
\[
                 \mathbb E_S\operatorname{Var}(\mathbb E[B\mid S,O_S]\mid S)
                           \ge c_1>0.                                             \tag{9}
\]
每份固定掩码中的最佳线性预测则至多解释 \(r_S^{\mathsf T}K_S^{-1}r_S\le C\sum_{i\in S}r_i^2\)，其中 \(r_i=\operatorname{Cov}(B,O_i)\le CJ/\chi_R=Ch_R\)，\(K_S=(G_{ij}^2)_{i,j\in S}\succeq c_\beta I\) 已在 (6) 证明。平均掩码后此量至多 \(C\delta\)。取 \(A(d)\ll\delta\ll1\)，(9) 要求低于线性预测尺度的真实资料保有固定预测方差。

双无源流着色也给出 (9) 的几何必要条件。令 \(n_C=|C\cap I|\) 为真实电流分量在窗中的点数。给观察者额外提供整张无色图 \(N\)，每个被命中的分量颜色完全确定，其余公平独立。加入资料只能增加预测方差，故
\[
 c_1\le\mathbb E_N\sum_C\frac{n_C^2}{\chi_R^2}\{1-(1-p)^{n_C}\},\qquad
 \mathbb E_N\sum_{C:\,n_C\ge c_2 J/\delta}\frac{n_C^2}{\chi_R^2}\ge c_3.        \tag{10}
\]
第二式在 \(pn_C<c_2\) 上用 \(1-(1-p)^{n_C}\le c_2\)，再用 \(\mathbb E\sum_C n_C^2/\chi_R^2=\operatorname{Var}B\le C\)。在 (9) 的实际预测中观察者只取得 \(S,O_S\)。[双电流与独立分量颜色](https://doi.org/10.1214/26-EJP1573) · [Galicza–Pete 关于分量命中与磁化预测的命题 6.2](https://arxiv.org/html/2406.09232v2#S6.SS3)

## 分离格点上三次读数的统一上界

还可将 (9) 安排在每对采样点都相距至少 \(L\) 的真实实验上。取整数 \(L\asymp(J/\delta)^{1/3}\)，并要求 \(L=o(R)\)。这可通过 \(\delta\gg J/R^3\) 保证，与 \(A(d)\ll\delta\ll1\) 相容。把原窗切成边长 \(2L\) 的整格，取每格同一角的边长 \(L\) 子立方 \(D_a\)，忽略边缘余数。令 \(I'=\bigcup_a D_a\)、\(B'=\chi_R^{-1}\sum_{i\in I'}O_i\)，仍有 \(|I'|\asymp R^3\)、\(\operatorname{Cov}(f,B')\ge c\)、\(\operatorname{Var}B'\le C\)。每个 \(D_a\) 独立均匀抽一个代表，组成 \(S\)。以 \(S_{-a}=S\setminus D_a\) 记其余格的样本，将 (7) 对代表平均得到
\[
 \sum_a L^{-3}\sum_{i\in D_a}\mathbb E\phi_i(S_{-a})^2\le C A(d).
\]
给定其它格后再加入本格的资料只会降低 \(\phi_i\)，已揭示点的残余协方差为零。因此同一 Cauchy 估计给出 (8)、(9)，其中 \(B\) 换为 \(B'\)。

对于这个实验的**每一个位置集合**，有
\[
 \sup_{i\in S}\sum_{j\in S}G_{ij}^2\le 1+C\delta=:K_0,\qquad
 \sup_{\substack{P=P(O_S),\ \deg P\le3\\\operatorname{Var}P>0}}
       \frac{\operatorname{Cov}(B',P)^2}{\operatorname{Var}P}\le C\delta.          \tag{11}
\]
第一式把严格记录包络 \(G_{ij}\le C h_R[R/(1+|i-j|_\infty)]^{p_0}\) 在分离采样点上按二进环求和，\(p_0<3/2\) 保证远端和至多 \(C J/L^3\)。第二式包括可任意依所抽位置选择系数的全部实值三次多项式。

以下给出 (11) 的证明。记 \(H_{ij}^0=G_{ij}^2\)，\(T_{xijk}=\kappa(O_x,O_i,O_j,O_k)\)。独立副本与零场 GKS、Lebowitz 直接给
\[
 |T_{xijk}|\le 2\sum_{\text{三条四边回路}}G_{xi}G_{ij}G_{jk}G_{kx}.
\]
写在求和中的下标按各回路排列，因为 \(\mu(\sigma_x\sigma_i\sigma_j\sigma_k)\) 介于三个配对乘积的最大值与总和之间，平方并减各配对的平方即得。允许重复坐标。令 \(t_{ijk}=\kappa(B',O_i,O_j,O_k)\)，\(i,j,k\in S\)。泡图在整窗内给 \(\chi_R^{-1}\sum_{x\in I'}G_{xi}G_{xk}\le Ch_R\)。从而
\[
 \sum_{i,j,k\in S}t_{ijk}^2\le C h_R^2 |S| K_0^2\le C\delta,\qquad
 \sum_{i,j,k\in S}\Big|\sum_{x\in S}w_x T_{xijk}\Big|^2\le C K_0^4\|w\|_2^2. \tag{12}
\]
为证第二式，对一个四边回路先对 \(x\) 用加权 Cauchy，将平方上界为
\(K_0\sum_x w_x^2G_{xi}G_{xk}G_{ij}^2G_{jk}^2\)。
其余三点求和，对于每个 \(x\) 得 \(\|H_S^0 G_{x,\cdot}\|_2^2\le K_0^3\)。三个回路相加即得。

取 \(w=(H_S^0)^{-1}\operatorname{Cov}(O_S,B')\)，\(B_0=B'-w\cdot O_S\)。由 (6) 的有限能下界与 \(\sup_{i\in S}|\operatorname{Cov}(O_i,B')|\le Ch_R\)，有 \(\|w\|_2^2+\operatorname{Var}(w\cdot O_S)\le C\delta\)。\(B_0\) 对所有线性读数正交，故其与 \(O_iO_jO_k\) 的协方差恰为 \(t_{ijk}-\sum_xw_xT_{xijk}\)，其平方总和由 (12) 至多为 \(C\delta\)。按整体反演只须考虑 \(P\) 的奇部，写成线性项与 \(\sum_{i<j<k}c_{ijk}O_iO_jO_k\)。给定两副本在 \(S\) 外的全部自旋，\(S\) 的点互不相邻，所以 \(O_i\) 条件独立、条件方差至少 \(c_\beta\)。在该条件乘积律中按中心坐标展开 \(P\)，三阶系数仍为 \(c_{ijk}\)，正交性给 \(\operatorname{Var}P\ge c_\beta^3\sum c_{ijk}^2\)。对 \(B_0\) 与原线性投影分别用 Cauchy，即得 (11)。

若 \(d\to0\)，选择上述 \(\delta\to0\)，原资料的最优预测保持 (9) 的固定方差，所有三次预测的解释方差却趋零。由于 \(\mathbb E[B'\mid O_S,S]\) 随所有符号反演而变号，在其 \(L^2\) 向三次多项式作最佳投影后，剩余部分必须有固定正的平方范数。要据此排除 \(d\to0\)，仍需控制原重叠在这些分离采样点上的五次及更高奇读数，或直接控制完整非线性预测。现有严格记录的二点泡与原四点不等式已经处理到三次。

同一信号可直接在与资料窗宏观分离的原磁化上读取。选择最初的 \(I\) 为探针支撑外的严格记录窗，令 \(W=(a\cdot\sigma)(a\cdot\tau)\)。因为 \(\mathbb E(W\mid O)=(f+g)/2\)，且 \(B'\) 为奇，整体反演使 \(\mathbb E(f\mid S,O_S)\) 与 \(\mathbb E(g\mid S,O_S)\) 各自同 \(\mathbb E(B'\mid S,O_S)\) 的协方差完全相等。(8) 因而给
\[
 \mathbb E_S\operatorname{Var}(\mathbb E[W\mid S,O_S]\mid S)\ge c_4,qquad
 \sup_{\substack{P=P(O_S),\ \deg P\le3\\\operatorname{Var}P>0}}
       \frac{\operatorname{Cov}(W,P)^2}{\operatorname{Var}P}\le C\delta.           \tag{13}
\]
第二式逐掩码成立。一次矩为 \(F_i^2\le Ch_R\)，而 \(\kappa(W,O_i,O_j,O_k)=J^{3/2}C_{ijk}\)，其中 \(C\) 见 (2) 前。与 (3) 相同的配对界直接给 \(|J^{3/2}C_{ijk}|\le Ch_R(G_{ij}G_{jk}+G_{ij}G_{ik}+G_{ik}G_{jk})\)。在 \(S^3\) 上的平方和至多 \(C\delta\)，其余线性正交化照 (12) 即得。于是散点重叠仅取自远窗，保留的固定非线性信号却预测两个真实副本的磁化乘积。

## 远窗白噪声通道在零强度处的必要行为

同一物理乘积 \(W\) 也可用整窗的独立连续噪声测试。取标准独立布朗运动 \(N_i(t)\)，观察
\[
                  Z_i(t)=N_i(t)+tO_i/\sqrt J,\qquad i\in I.
\]
给定 \(O\) 的漂移恒定，整个路径和终点给出同一后验。对 \(H=B,W\) 分别写 \(V_H(t)=\operatorname{Var}\mathbb E(H\mid Z(t))\)。在严格记录上，一旦 \(A(d)\ll t\ll1\)，有
\[
 V_B(t),V_W(t)\ge c_5,qquad
 \sup_{\substack{P=P(Z(t)),\ \deg P\le3\\\operatorname{Var}P>0}}
    \frac{\operatorname{Cov}(H,P)^2}{\operatorname{Var}P}\le C t .                  \tag{14}
\]
因而若 \(d_R\to0\)，任一趋零且满足该条件的布朗观察时长都保留固定的远窗预测方差。每个有限尺度在零时的预测方差则严格为零。

为证下界，只读 \(D_i=\operatorname{sgn}Z_i(t)\)。它们给定 \(O\) 条件独立，\(\mathbb E[D_i\mid O]=\lambda O_i\)，\(\lambda=2\Phi(\sqrt{t/J})-1\asymp\sqrt{t/J}\)，\(\Phi\) 为标准正态分布函数。原重叠与全部 \(D_i\) 的联合律是原 MTP2 格点律附加铁磁叶，叶边耦合为 \(\operatorname{arctanh}\lambda\)。对这些叶的边际及 \(\mathbb E(f\mid D)\)、\(\mathbb E(g\mid D)\) 应用 (7) 的同一证明，得到
\[
 \sum_{i\in I}\!\left[\mathbb E\operatorname{Cov}(f,D_i\mid D_{-i})\right]^2
 =\lambda^2\sum_{i\in I}\!\left[\mathbb E\operatorname{Cov}(f,O_i\mid D_{-i})\right]^2
 \le C A(d).
\]
加入本叶后，原符号 \(O_i\) 的平均残余协方差进一步减小，因为联合后验仍正关联。因此用真实宏观 \(B\) 求和得 \(\mathbb E\operatorname{Cov}(f,B\mid D)\le C\sqrt{A(d)/(J\lambda^2)}\le C\sqrt{A(d)/t}\)。全协方差和整体反演同 (8)、(13)。连只有符号的一份资料就给两个下界，增加连续幅度保留它们。

为证三次上界，标准化连续资料为 \(Q_i=Z_i(t)/\sqrt t=\theta O_i+N_i(1)\) 的同分布副本，\(\theta=\sqrt{t/J}\)。其协方差是 \(I+\theta^2(G_{ij}^2)\succeq I\)。对两个靶均有 \(\sum_i\operatorname{Cov}(H,Q_i)^2\le Ct\)。三条资料腿的有源累积张量满足 \(\sum_{ijk}\kappa(H,Q_i,Q_j,Q_k)^2\le Ct^3\)，源自 (3) 或 (12) 的整窗估计，以及每条资料腿的一份 \(\theta\)。全资料四累积张量作为从单腿到三腿的算子，范数至多 \(C\theta^4 J^2=Ct^2\)，见 (12) 的加权 Cauchy 证明，在整窗取 \(K_0=CJ\)。扣去最佳线性预测后的靶，对三次单项式的协方差平方总和于 \(t\le1\) 至多 \(Ct^3\)。给定 \(O\) 后，各 \(Q_i\) 是独立单位方差高斯。按给定均值作三阶 Hermite 展开，任何三次多项式的方差至少为其最高次对称系数张量的 Hilbert–Schmidt 平方范数乘 \(3!\)。这也处理同点的二次与三次幂。反演删去偶部后，用 Cauchy 便得 (14)。此外，线性投影的正交补中，三次预测新增的解释方差至多为 \(Ct^3\)。

原创新公式也给 \(V'_H(t)=J^{-1}\sum_i\mathbb E\operatorname{Cov}(H,O_i\mid Z(t))^2\)。取 \(t=K A(d)\)，只要固定 \(K\) 足够大，(14) 的下界仍成立。由 \(V_H(0)=0\)，存在 \(0<s_H\le K A(d)\) 使这份实际后验的平均平方响应至少为 \(c/A(d)\)。在零时同一量有尺度一致上界。若能在趋零时窗证明两个靶中任一个预测方差趋零，即可排除相应的 \(d_R\to0\) 记录。

同一资料也能检验一份原磁化本身。记 \(M=(a\cdot\sigma)^2-1\)，\(\mathcal D\) 为上述硬揭示、布朗终点或其符号，包括选点掩码。用副本交换与整体反演，逐资料有
\[
 \mathbb E(M\mid\mathcal D)=\tfrac12(\mathbb E[f\mid\mathcal D]-\mathbb E[g\mid\mathcal D]),\qquad
 \operatorname{Var}\mathbb E(W\mid\mathcal D)-\operatorname{Var}\mathbb E(M\mid\mathcal D)
 =\operatorname{Cov}(\mathbb E[f\mid\mathcal D],\mathbb E[g\mid\mathcal D])\in[0,d/2].
\]
下界用资料的正关联及两个条件均值递增，上界用原后验的条件正关联。随机掩码可逐掩码求协方差后平均，两条件均值的掩码边际均为零。因此 (13)、(14) 的固定预测下界都传给单份 \(M\)。同时，\(\operatorname{Cov}(M,O_i O_j)=G_{ij}\operatorname{Cov}_{\mu}(Y^2,\sigma_i\sigma_j)\le2F_iF_jG_{ij}\)，对 \(i=j\) 恰为零。在分离采样上，非对角的 \(G_{ij}^2\) 行和至多 \(C\delta\)，两腿协方差平方和至多 \(C h_R^2|S|\delta\le C\delta^2\)。在白噪声资料上，同一平方和至多 \(C\theta^4 h_R^2 |I|J\le Ct^2\)。该靶为偶，至多三次多项式只留下二次及常数。沿用条件独立坐标的二阶方差下界，所有三次预测对该靶最多分别解释 \(C\delta^2,Ct^2\)。

两个原副本一起翻转时重叠资料不变，所以 \(\mathbb E(a\cdot\sigma\mid\mathcal D)=0\)。对同一资料求单份原磁化的条件四阶累积量，进而有
\[
 \mathbb E[-\kappa_4(a\cdot\sigma\mid\mathcal D)]
   =d+3\operatorname{Var}\mathbb E(M\mid\mathcal D)\ge c_6                       \tag{15}
\]
于上述 \(d\to0\) 且资料强度趋零的时窗。此式检验的是与探针相隔宏观距离的一份随机资料。式 (15) 的平均条件缺口保留了资料引起的方差波动项，原零场无条件缺口仍为 \(d\)。
