# 两套重叠观测共用一份物理自旋的信息

2026-11-30，作者推导。令 \(X,A,B\) 为三份独立的原三维零场临界 Ising 自旋。在一套阵列中逐格观察 \(Y_i=\sqrt{s}X_i A_i+g_i\)，另一套观察 \(Z_j=\sqrt{s}X_jB_j+g'_j\)，两份高斯噪声独立。阵列可各取不同格点集。严格记录上，在固定宏观支撑中记 \(N\asymp R^3,\ J=\chi_R^2/R^3\to\infty,\ s=t_R/J\)，其中 \(t_R\to0\)。设 \(G_{ij}=E X_iX_j\)，\(u^2=\chi_R/R^3\)。使用的原二点输入是

\[
 \sup_i\sum_jG_{ij}^2\le C J,\qquad \sup_i\sum_jG_{ij}\le C\chi_R,
 \qquad G_{ij}\le C_\delta u^2\quad (|i-j|\ge\delta R).              \tag{1}
\]

各和限于观测窗的固定宏观包围盒。完整阵列相对于两边际乘积的总变差，在重合窗、\(Ns^4\to\infty\) 时趋一。与此同时，一边任意方差一的二次读数，与另一边任意方差一的读数之间的相关均至多为 \(Ct_R\)。这两种结论分别涉及联合检验和两个单独接收器。完整阵列与任意预定的 \(o(t_R^{-1/2})\) 枚共享自旋在总变差中渐近独立。无界阶的两个单独接收器能否预测同一个宏观量，仍是待证步骤。[严格记录的二点估计及重叠归一化](overlap-relaxation.md)

## 只保留一个待预测的单层量

对实非负有界宏观探针写 \(\Psi_{12}=\chi_R^{-1}\sum_i\psi_iX_i A_i\)，\(\Psi_{13}\) 同理。给定 \(X\) 后两套系统独立，且

\[
 S_\psi(X)=E[\Psi_{12}^2\mid X]
  =\chi_R^{-2}\sum_{ij}\psi_i\psi_jG_{ij}X_iX_j,\qquad
 \operatorname{Cov}(\Psi_{12}^2,\Psi_{13}^2)=\operatorname{Var}S_\psi.
                                                                        \tag{2}
\]

若单层切线高斯，规范二点算子与乘以 \(\psi\) 所得的正紧算子记为 \(K_\psi\)。具体地，格点矩阵是 \(\chi_R^{-1}\operatorname{diag}(\sqrt\psi)G\operatorname{diag}(\sqrt\psi)\)。在严格记录取 Hilbert–Schmidt 收敛子列。两份高斯的宏观乘积为 \(\sum_k\lambda_k Z_k Z'_k\)，其中 \(\lambda_k\) 为 \(K_\psi\) 的特征值。因而 (2) 的极限为 \(2\sum_k\lambda_k^4\)，只要探针有正信号便严格为正。格点上也可直接展开 (2)，用原四点与 Wick 四点之差定位唯一的非高斯项。有限秩平滑后先取极限，再用 (1) 的近对角平方可积与固定阶 Wick 界移去平滑。[重叠矩与有限秩逼近](layer-refresh.md)

在严格记录且 \(D_R\to0\) 的假设下，已推得 \(D_R^{1/2}/t_R\to0\) 时一套阵列有 \(\Psi_{12}\) 的均方重构。此时先截断后平方该估计，就与 \(S_\psi(X)\) 有固定正协方差。事实上，令 \(v_M(x)=\min(x^2,M)\)，它有界且 Lipschitz。在反设的高斯切线上，先取大而固定的 \(M\)，由 (2)、条件 Jensen 及重叠的一致高阶矩可使 \(\operatorname{Cov}(v_M(\Psi_{12}),S_\psi)\) 接近 \(\operatorname{Var}S_\psi\)，再以重构替换 \(\Psi_{12}\)。于是只需证明 \(\operatorname{Var} E[S_\psi(X)\mid Y]\to0\)，便足以检验这一路反设。亦可改用更简单的奇读数。若 \(L(X)=\sum_i a_iX_i\) 是一个正源的归一磁化，则

\[
 E[\Psi_{12}L(X)L(A)]=\chi_R^{-1}\sum_i\psi_i(Ga)_i^2 .
\]

在 \((Ga)_i\asymp u\) 的固定窗该式有固定正下界。均方重构也迫使同一阵列能预测这个两层磁化乘积。[宏观重叠的均方重构](overlap-reconstruction.md)

## 共窗完整资料的可区分检验

把每格观测取符号，单信道可靠度为 \(r=2\Phi(\sqrt{s})-1\asymp\sqrt{s}\)。取 \(W_i=\operatorname{sgn}(Y_i)\operatorname{sgn}(Z_i)\)。共用 \(X\) 时，其潜在符号精确为 \(A_iB_i\)。若两阵列独立，潜在符号是四个独立临界自旋的乘积。两种模型中，\(W_i\) 在给定潜在符号后都是独立、可靠度为 \(r^2\) 的读数。在两窗的公共内区取 \(m\asymp N\) 条互不共顶点的原邻边。两种模型给 \(T=\sum_{e=ij}W_iW_j\) 的均值差为

\[
             r^4\sum_e (G_{ij}^2-G_{ij}^4)\ge c N s^2.                \tag{3}
\]

邻边二点在统一正的耦合下有正下界，有限能量给离一的统一余量。在无限平移不变态亦可直接取同方向的邻边。对不交边 \(ij,kl\)，由 Lebowitz 四点界，

\[
 0\le E X_iX_jX_kX_l-G_{ij}G_{kl}
        \le G_{ik}G_{jl}+G_{il}G_{jk}.
\]

两层或四层潜在边积的协方差上界至多多一个因子四，因为 \(0\le E X_iX_jX_kX_l,G_{ij}G_{kl}\le1\)。各格独立观测噪声再给 \(r^8\)。以 Cauchy–Schwarz 在边匹配上求和并用 (1)，两种方差因而都至多为 \(CN(1+s^4J)\)。以两种均值的中点作阈值，Chebyshev 给出

\[
 \|P_{YZ}-P_Y\otimes P_Z\|_{\rm TV}
       \ge 1-C\big[(Ns^4)^{-1}+J/N\big].                               \tag{4}
\]

当 \(\chi_R=R^{3-p+o(1)}\) 且 \(p>9/8\)，可以取充分慢的 \(t_R\to0\) 使 \(Ns^4\to\infty\)。任何已成立的均方重构都在加大观测强度后保留。式 (4) 使用的是许多边上两个局部读数的乘积之和，每条边的两项来自不同阵列。对于宏观分离的两套窗，(3) 所用的共同边不存在。

## 二次接收器与任意另一份资料

令 \(\nu_s\) 是等权混合 \(N(\pm\sqrt{s},1)\)，\(z(y)=\tanh(\sqrt{s}\,y)/\sqrt\rho\)，\(\rho=E_{\nu_s}\tanh^2(\sqrt{s}\,y)\asymp s\)。给定潜在输入 \(q=\pm1\) 后，\(E[z\mid q]=\sqrt\rho\,q\)，\(\operatorname{Var}(z\mid q)=1-\rho\)。对任意系数写 \(Q(Y)=\sum_{i<j}b_{ij}z(Y_i)z(Y_j)\)，则

\[
 \operatorname{Var}Q\ge(1-\rho)^2\sum_{i<j}b_{ij}^2,\qquad
 \operatorname{Var} E[Q\mid X]\le C(\rho J)^2\sum_{i<j}b_{ij}^2.
                                                                        \tag{5}
\]

第一式在给定 \(X,A\) 后将各读数减去其条件均值，二次中心化噪声彼此正交，且与常数及一次噪声正交。第二式用 \(E[Q\mid X]=\rho\sum b_{ij}G_{ij}X_iX_j\)。去掉公因子 \(\rho^2\) 后，其协方差矩阵逐项非负；Lebowitz 上盖其第 \((ij,kl)\) 项为 \(G_{ij}G_{kl}(G_{ik}G_{jl}+G_{il}G_{jk})\)，也允许重复格点。用 Schur 检验的权 \(G_{ij}\) 时，每行比值至多为

\[
 2[G(G\circ G)G]_{ij}
       \le 2\|(G\circ G)\|_{\rm op}\,\|G_{i\cdot}\|_2\|G_{j\cdot}\|_2
       \le C J^2 .                                                     \tag{6}
\]

这里 \(\circ\) 表示逐项乘积，零权对直接去掉。可将标量和或一次读数加进 \(Q\)，它们的共享方差为零，条件的纯二次噪声下界保留。给定 \(X\) 后两阵列独立，故 (5) 与 Cauchy–Schwarz 给出，对于另一阵列的任意物理方差一函数 \(H\)，

\[
        |\operatorname{Cov}(Q(Y),H(Z))|
               \le C t_R\sqrt{\operatorname{Var}Q}.
\]

同一上界允许 \(H\) 是 \(X\) 的任意方差一函数。对两个方差一的二次接收器再得 \(Ct_R^2\)。单点消息是二元输入在单格高斯观测中的条件均值。对直接使用高斯原读数 \(y/\sqrt{1+s}\) 的二次多项式，上述证明也成立，只需将 \(\rho\) 改为 \(s/(1+s)\)。

任一固定偶数 \(k\) 也有无接触版本。取 \(Q_k=\sum_I b_I\prod_{i\in I}z(Y_i)\)，其中每个 \(k\) 点集自身的点距至少 \(\delta R\)。条件噪声的最高阶给出 \(\operatorname{Var}Q_k\ge(1-\rho)^k\sum b_I^2\)。则

\[
             \operatorname{Var}E[Q_k\mid X]
                      \le C_{k,\delta}(\rho J)^k\sum b_I^2 .           \tag{7}
\]

写 \(m_I=E\prod_{i\in I}X_i\)。藏起侧副本给系数 \(\rho^{k/2}m_I\)，(1) 与 Wick 配对上界给 \(m_I\le C_{k,\delta}u^k\)。固定 \(I\)，在 \(\sum_H E X_I X_H\) 的每个 Wick 配对中，若有 \(b\) 条跨边，各自求和至多为 \(C\chi_R\)。每一条 \(I\) 内边至多为 \(C_\delta u^2\)，每一条 \(H\) 内边对其两个坐标求和至多为 \(CN\chi_R\)，两种内边各有 \((k-b)/2\) 条。放宽求和时允许重复坐标。因此加上 \(m_I m_H\) 后，每行和至多为 \(C_{k,\delta}N^ku^{4k}=C_{k,\delta}J^k\)。GKS 和 Schur 检验给出 (7)。奇数 \(k\) 时，共享条件均值恰为零。两个阵列彼此分离，仍允许单个阵列的每一项内部出现微观近对，(7) 对这些项未给上界。

## 整个单侧信道的规范翻转

对固定 \(X=x\)，记 \(P_x\) 为整套 \(Y\) 的条件分布。乘回已知的逐点符号 \(x\)，它成为一份普通原 Ising 的植入高斯观测。任取确定的站点集 \(D\)，令 \(x^D\) 在此集翻号。用 \(D^c\) 表示同一观测窗内其余站点。全体阶数的条件律满足

\[
 \|P_x-P_{x^D}\|_{\rm TV}^2
       \le C s^2\sum_{i\in D,j\in D^c}G_{ij}^2 .                       \tag{8}
\]

为证，在两区分别给单层 \(A\) 施加强度 \(v,w\) 的观测，以 \(I(v,w)\) 记两组资料的互信息。独立给定 \(A\)，故 \(I(v,w)\) 等于两组单独对 \(A\) 的互信息之和减去合并观测对 \(A\) 的互信息。高斯观测的导数和后验均方误差的导数给

\[
 \partial_v\partial_w I(v,w)=
 \tfrac12\sum_{i\in D,j\in D^c}
   E[\operatorname{Cov}(A_i,A_j\mid\text{两区资料})^2]
 \le \tfrac12\sum_{i\in D,j\in D^c}G_{ij}^2 .
\]

此处后验恰为在任意实场中的原单层，最后一步是 Ding–Song–Sun 的实场二点比较。零坐标轴上互信息为零，积分给 \(I(s,s)\) 的界。把两个边际独立化后，任一边际整体翻号都保持其分布。对这份边际乘积前后各用一次 Pinsker，即得 (8)。特别地，只翻转一格的总变差平方至多 \(Cs^2J\)。顺次将每枚现场和先前现场之间的互信息相加，还得

\[
 D_{\rm KL}\!\left(P_x\,\middle\|\,\bigotimes_{i\in S}\nu_s\right)
       \le\tfrac{s^2}{2}\sum_{i<j\in S}G_{ij}^2 .
\]

后一式适用于观测集 \(S\) 的完整资料，并对所有共享自旋构形一致。固定两侧宏观窗时，(8) 只支付一份原单层的二点平方。将其直接对整窗求和，通常达不到 (2) 所需的 \(o(1)\)。[单层任意场关联比较](https://arxiv.org/abs/2107.09243) · [高斯信道的互信息导数](https://arxiv.org/abs/cs/0412108) · [均方误差的导数](https://arxiv.org/abs/1004.3332)

单格翻号还允许直接取相对熵。先看全部其余格的资料，再令 \(m_i\) 是仅去掉第 \(i\) 枚报告的单层后验均值。相对于 \(\nu_s\)，剩余格的两种条件密度为 \(1\pm x_i m_i\tanh(\sqrt{s}y_i)\)。因第 \(i\) 格没有自己的场，\(|m_i|\le\tanh(6\beta_c)<1\)。相对熵由这两密度的卡方差上盖，故 \(D_{\rm KL}(P_x\|P_{x^{\{i\}}})\le C_\beta\rho E m_i^2\)。从未观测状态沿其它格的强度积分，DSS 给 \(E m_i^2\le s\sum_{j\ne i}G_{ij}^2\)。

## 三层互信息的第一个非零系数

两观测窗分别记 \(H,K\)。以 \(v,w\) 为它们的强度，在原三层联合先验上重复互信息求导，得精确恒等式

\[
 I(Y;Z)=\frac12\int_0^s\!\int_0^s\!
   \sum_{i\in H,j\in K}E\big[\operatorname{Cov}
       (X_i A_i,X_j B_j\mid Y^{(v)},Z^{(w)})^2\big]\,dv\,dw.           \tag{9}
\]

若任一观测窗的读数归零，未观测的侧副本反演使交叉协方差恒为零。在固定有限图对后验对数配分函数按两组观测场作 Taylor 展开，第一项来自四阶混合累积量

\[
 T_{ik,jl}=G_{ik}G_{jl}\operatorname{Cov}(X_iX_k,X_jX_l),\qquad
 i,k\in H,\quad j,l\in K .
\]

给定独立高斯底噪，协方差的首项为 \(\sqrt{vw}\sum_{kl}T_{ik,jl} g_k g_l'\)。其余各项至少在一侧多一个场因子，植入平移在这一阶也消失。固定图上的误差可用自旋有界及高斯矩支配。因此 (9) 在零强度的首项为 \(s^4\sum_{ikjl}T_{ik,jl}^2/8\)。三个层的真正后验包括带符号的层间键，式 (8) 使用的单层 DSS 估计没有直接上盖 (9) 在正强度的被积函数。

若两完整观测窗相距至少 \(\delta R\)，Lebowitz 界中每项有两条跨窗边，即 \(0\le T_{ik,jl}\le C_\delta u^4 G_{ik}G_{jl}\)，故 \(\sum T^2\le C_\delta u^8(NJ)^2=C_\delta J^4\)。同一窗内部的格点可相邻。对于重合窗，直接上盖为 \(4\operatorname{tr}[(G\circ G)^4]\)。在有包络指数 \(p<9/8\) 的记录上，取有限距离核 \(L(z)=C u^4 [R/(1+|z|)]^{2p}\mathbf1_{|z|\le CR}\)。Young 卷积界给 \(\operatorname{tr}[(G\circ G)^4]\le C N\|L*L\|_2^2\le C N\|L\|_{4/3}^4\le C J^4\)，因为 \(8p/3<3\)。这两种几何下，首项在宏观单位中均至多 \(Ct_R^4\)。要把系数界提升为真实阵列的独立性，还需对 (9) 的正强度积分取得尺度一致的控制。


## 完整阵列对少数共享自旋的预测

两格 \(k,l\) 取在原单层的任意位置，甚至可以是在观测窗外的相邻点。对给定整个重叠场 \(q=XA\) 的条件态，令
\[
 F^\pm(q)=\tfrac14E[(X_k\pm A_k)(X_l\pm A_l)\mid q],\qquad
 F=F^++F^-,\quad B=F^+-F^- .
\]
第一项是两格均在正域时其 \(2\beta_c\) 自由两点，第二项是两格均在负域时相同的读数，域外取零。它们分别递增、递减，且 \(E[X_kX_l\mid q]=F\)，\(B\pm F\) 递增。后验真重叠律在给定任意一份植入资料时仍满足 FKG，于是
\[
 |\operatorname{Cov}(F,q_i\mid Y)|^2
      \le |\operatorname{Cov}(F,q_i\mid Y)|
      \le \operatorname{Cov}(B,q_i\mid Y) .
\]
先取未观测的原态，\(\operatorname{Cov}(B,q_i)=G_{ik}G_{il}\)。在任意观测强度，\(E[B\mid Y]\) 和 \(E[q_i\mid Y]\) 都随资料递增，而资料是关联的，因为它由 FKG 的 \(q\) 加独立高斯噪声单调生成。因此平均后的条件协方差至多为原协方差。沿强度从零积分后验条件均值的方差导数，得到
\[
   \operatorname{Var} E[X_kX_l\mid Y]
        \le s\sum_{i\text{ 被观测}}G_{ik}G_{il}\le C t_R .             \tag{10}
\]
最后一界要求两根在 (1) 的范围内，求和形式允许任意根。此处接收器可以处理整张阵列的所有连续读数。若 \(k=l\)，左端恰为零。

对一整个预定站点集 \(S\)，可以同时控制全部阶数及全部检测函数。给定 \(q\)，在两互补域各按自由 \(2\beta_c\) 的 FK 律采边，给每个簇独立公平着色，便得到真实 \(X\)。记 \(F^\pm_{ab}\) 为上式的两点函数，令
\[
 B_S(q)=\sum_{a<b,\ a,b\in S}(F^+_{ab}(q)-F^-_{ab}(q)).
\]
当一格重叠由负变正，在扩大的正域和缩小的负域各取自由 FK 的单调耦合，把未含的格点视作孤点。正域已有连接保持，负域原本不连的新点对仍不连。可在两对耦合间独立抽样。若标记点在原、末 FK 分区中有同样的等价关系，就能用相同公平颜色使两份 \(X|_S\) 完全一致。一对标记等价关系变化的概率至多为其正域接通概率的增加与负域接通概率的减少之和，即 \(\Delta(F^+_{ab}-F^-_{ab})\)。联合界遂给任意实有界 \(f\)
\[
  \big|\Delta E[f(X_S)\mid q]\big|
      \le (\sup f-\inf f)\,\Delta B_S(q).
\]
因此 \((\sup f-\inf f)B_S\pm E[f(X_S)\mid q]\) 递增。该伴随函数统一于所有事件及所有阶数。

在任一正强度的观测后，设 \(p_x=P(X_S=x\mid Y)\)，\(a_{xi}=\operatorname{Cov}({\bf1}_{X_S=x},q_i\mid Y)\)。对每个固定资料，用 \(f(x)=\operatorname{sgn}a_{xi}\) 在上述以确定函数为参数的 FKG 不等式中取上确界，得到
\[
  \sum_x a_{xi}^2/p_x\le2\sum_x|a_{xi}|
       \le4\operatorname{Cov}(B_S,q_i\mid Y).
\]
首个不等式使用 \(|a_{xi}|\le2p_x\)。左端是给定 \(Y\) 后再看 \(X_S\) 对 \(q_i\) 的额外解释方差。互信息的高斯信道导数恰为其期望之和的一半。与 (10) 相同，\(E\operatorname{Cov}(B_S,q_i\mid Y)\le\operatorname{Cov}(B_S,q_i)\)。于是对任何有限 \(S\) 有
\[
 I(X_S;Y)\le 2s\sum_{a<b,\ a,b\in S}
                    \sum_{i\text{ 被观测}}G_{ia}G_{ib}.                 \tag{11}
\]
特别是 \(k=|S|\) 时，
\[
 \big\|\mathcal L(X_S,Y)-\mathcal L(X_S)\otimes\mathcal L(Y)
      \big\|_{\rm TV}\le C k\sqrt{t_R}.                               \tag{12}
\]
一枚共享自旋与整套阵列恰好独立。任意预定的 \(o(t_R^{-1/2})\) 枚共同原自旋则与整套资料渐近独立，可以含相邻点。这是对整个离散构形和全阵列在实际概率律下的总变差界。(2) 的单层二次型涉及远多于这些点的集体信息。[互补域与植入后验的 FKG](overlap-reconstruction.md)

## 让共同自旋运行真实热浴

以原单层的平稳、速率一逐点热浴 \(X_\tau\) 为共享源，给第一阵列 \(X_0 A\)，给第二阵列 \(X_\tau B\)。侧副本 \(A,B\) 和仪器噪声仍彼此独立。两阵列各自有与前面完全相同的单时边际。写 \(D_\psi=\operatorname{diag}(\psi)\)、\(H=\chi_R^{-2}D_\psi G D_\psi\)，则 \(S_\psi(X)=X^{\mathsf T}HX\)。一次更新第 \(i\) 点，平方变化至多为 \(16(\sum_{j\ne i}H_{ij}X_j)^2\)。用正系数比较、(1) 的算子范数及平方和，得

\[
 \mathcal E_{\rm HB}(S_\psi)\le C\chi_R^{-4}\operatorname{tr}G^3
 \le C\chi_R^{-4}(\chi_R)(NJ)\le C/\chi_R .
\]

非负可逆生成元的谱定理和侧副本条件独立于是给

\[
 \operatorname{Cov}\big(\Psi_{12}(0)^2,\Psi_{13}(\tau)^2\big)
 =\operatorname{Cov}\big(S_\psi(X_0),S_\psi(X_\tau)\big)
 \ge \operatorname{Var} S_\psi-C\tau/\chi_R .                          \tag{13}
\]

因此在假设高斯化的严格记录上，共同自旋可先演化任意 \(\tau_R=o(\chi_R)\)，两套重构平方的相关仍有固定正下界。此处平方根与截断误差按 (2) 处理。在 (9) 的系数里，静态 \(\operatorname{Cov}(X_iX_k,X_jX_l)\) 变为真正热浴在时差 \(\tau_R\) 的边积协方差。式 (4) 的同格相乘消去 \(X\) 只发生在零时差。要利用这一额外时间间隔取得完整资料上界，仍须定量估计较高阶接收器。

还可将两份核运行在具有相同少数硬钉的原 Gibbs 条件态。以密度 \(d_R=a_R/\chi_R\) 抽独立格点，再揭示一份原 \(X\) 在这些点的真实自旋。给定这份资料 \(W\)，独立抽两份条件自旋 \(X,X'\)。每一份的无条件律都保持为原零场态。若 \(a_R\to\infty\) 充分慢，对任何固定光滑归一磁化 \(L=\sum_i c_iX_i\)，逆抽样率加权估计的均方误差恰为 \((d_R^{-1}-1)\sum c_i^2=O(1/a_R)\)。对 (2) 的单层二次型先作有限秩平滑，用有界截断的有限个归一磁化乘积近似，再使用该抽样估计。高斯切线上的二点平方紧性和 Wick 矩控制给 \(E\operatorname{Var}(S_\psi\mid W)\to0\)。于是 \(\operatorname{Cov}(S_\psi(X),S_\psi(X'))=\operatorname{Var} E[S_\psi\mid W]=\operatorname{Var}S_\psi-o(1)\)。两套装置只共用平均 \(O(a_RN/\chi_R)\) 枚原自旋便已保留 (2) 的宏观检验。
