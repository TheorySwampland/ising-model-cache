# 弱键观测留下的临界磁化平方方差

2026-11-30，作者推导。令 \(J=\beta_c\)，\(t=\tanh J\)，每条原格键独立报告真实键积 \(B_e=\sigma_i\sigma_j\)，报告正确的概率为 \((1+r)/2\)。对题给固定非负探针的方差一磁化 \(Y_R\)，存在 \(c_\varphi>0\)，使全部充分大尺度满足
\[
 \inf_{g}\mathbb E[(Y_R^2-g(\mathcal Y))^2]
   =\mathbb E\operatorname{Var}(Y_R^2\mid\mathcal Y)
   \ge c_\varphi,\qquad
        0\le r\le r_*:=\sqrt{\frac{t}{2-t}} .                         \tag{1}
\]
这里 \(\mathcal Y\) 可包括整张无限晶格的全部报告。\(r_*>t\)，故 (1) 包括真后验中已出现负耦合的区间。下界采用原 Ising 磁化矩和滑动尺度二点上界，对原 Binder 缺口的大小没有要求。[题面](../input/problem.md) · [用完整标量模长观测真实格键](scalar-radial-energy.md)

## 给定全部 FK 边仍有的方差

先在有限自由盒抽取 Edwards–Sokal 联合态。给定自旋，各条原键在 \(B_e=+1\) 时独立按 \(p=1-e^{-2J}\) 开启，在 \(B_e=-1\) 时关闭。给定整个无色键图 \(\omega\)，各簇有相互独立的公平符号。固定 \(R\) 后可用自由盒耗尽得到题设无限态。这也是下文中使用的 FK 几何。[Edwards 与 Sokal 的联合表示](https://doi.org/10.1103/PhysRevD.38.2009)

记 \(Y=\sum_i a_i\sigma_i\)，\(a_i\ge0\)，簇质量为 \(w_C=\sum_{i\in C}a_i\)。取任意两个非负子源 \(X,Z\)，要求各自逐站系数至多为 \(a_i\)，相应质量为 \(u_C,v_C\)。给定几何后独立符号的二次单项式彼此正交，因而
\[
 \begin{aligned}
 \mathbb E[XZ\mid\omega]&=\sum_Cu_Cv_C\ge0,\\
 \operatorname{Var}(XZ\mid\omega)&=\sum_{C<D}(u_Cv_D+u_Dv_C)^2
           \le4\sum_{C<D}w_C^2w_D^2
           =\operatorname{Var}(Y^2\mid\omega).
 \end{aligned}                                                         \tag{2}
\]
所以右侧取期望至少为 \(\mathbb E[(XZ)_-^2]\)，其中 \(z_-=\max(-z,0)\)。这个量可以完全在原单层自旋场上估计。

写 \(s_X^2=\mathbb E X^2, s_Z^2=\mathbb E Z^2\)，\(\rho_{XZ}=\mathbb E XZ/(s_Xs_Z)\)。GKS 第二不等式逐个作用于 \(X^2,Z^2\) 中的自旋对，给 \(\mathbb E X^2Z^2\ge s_X^2s_Z^2\)。标准 Ising 配对上界给 \(\mathbb E X^8\le105s_X^8\)，\(Z\) 也同样满足。于是 \(\mathbb E |XZ|^4\le105s_X^4s_Z^4\)。由一、二、四阶矩插值，\(\mathbb E|XZ|\ge s_Xs_Z/\sqrt{105}\)。从 \(2z_-=|z|-z\) 和 Jensen 得
\[
 \mathbb E\operatorname{Var}(Y^2\mid\omega)
   \ge \frac{s_X^2s_Z^2}{4}
             \left(\frac1{\sqrt{105}}-\rho_{XZ}\right)_+^2 .           \tag{3}
\]
所用配对上界也可由原偶点函数按首根递归的 Gaussian 上界直接求和。[原 Ising 的配对估计与二点性质](https://arxiv.org/abs/1912.07973)

在 \(\varphi\ge m>0\) 的开球内取两个同样大小的格盒，边长 \(l=\lfloor\delta R\rfloor\)，中心距离为固定的 \(c_0R\)，其中 \(\delta<c_0/4\)。在两个盒内分别赋给 \(X,Z\) 固定权 \(m/\sqrt{V_R}\)，\(V_R=\mathbb E M_R(\varphi)^2\asymp_\varphi R^3\chi_R\)。在各盒中央的一半起点对距其 \(l/4\) 以内的终点求和，有
\[
 s_X^2=s_Z^2\ge c_\varphi\frac{l^3\chi_{\lfloor l/4\rfloor}}{R^3\chi_R}
          \ge c_\varphi\delta^5,\qquad
 0\le\rho_{XZ}\le C_\varphi\delta.                                    \tag{4}
\]
这里 \(\chi_b=\sum_{|x|_\infty\le b}G(x)\)。滑动红外界给 \(\chi_R\le C(R/b)^2\chi_b\)。跨盒二点由 MMS 和单调性上盖于 \(C_\varphi\chi_R/R^3\)，故跨项至多为 \(C_\varphi\delta^6\)。先固定 \(\delta\) 使 (4) 的相关系数低于 \(1/(2\sqrt{105})\)，再用 (3)，便得对全部大 \(R\) 一致的正下界。原固定探针只需要有一个正平台。[滑动红外界与 MMS](https://arxiv.org/abs/1912.07973) · [本仓库的探针与磁化率归一化](spatial-field-screen.md)

这也给出两个相离体窗中、分别落在两个不同原 FK 簇上的配对质量。确实，\(\sum_{C\ne D}u_C^2v_D^2\ge\tfrac12\operatorname{Var}(XZ\mid\omega)\)，由 \(2ab\le a^2+b^2\) 即得。在上述两盒上此非负量的期望有固定正下界。若在严格记录上还要每一对自身也相距 \(\lambda R\) 以上，短对质量 \(A=\sum_{|i-j|\le\lambda R}a_i^Xa_j^X\mathbf1_{i\leftrightarrow j}\) 满足 \(\mathbb E A\le C\chi_{\lceil\lambda R\rceil}/\chi_R\)，且 \(A\le\mathbb E[X^2\mid\omega]\)。由八矩及插值，舍去这类配对的代价至多为 \(\mathbb E[A\,\mathbb E(Z^2\mid\omega)]\le C(\chi_{\lceil\lambda R\rceil}/\chi_R)^{1/3}\)。另一盒同理。在严格记录上该比值至多为 \(C\lambda^{3-p'}\)，其中 \(p'<3/2\)，故可取小的固定 \(\lambda>0\) 保留正量。[严格记录的二点包络](response-intersection.md)

## 单边观测的精确二阶预算

对一个二元输入 \(B=\pm1\)，仪器输出律分别记为 \(Q_+,Q_-\)。假定 \(Q_-\ll Q_+\)，写 \(L=dQ_-/dQ_+\)，\(M=\int L^2\,dQ_+\)。给定其它实验得到的任意记录，设 \(q=P(B=+1\mid\text{其余记录})\in(0,1)\)。当前仪器只根据 \(B\) 使用新的独立噪声。对任意平方可积目标 \(F\)，本次增加的解释方差是完整揭示 \(B\) 所增解释方差的 \(\lambda(q)\) 倍。原因是 \(E[F\mid B,\text{其余记录}]\) 对二元输入为仿射函数。Bayes 公式给
\[
 1-\lambda(q)=\frac{\mathbb E[\operatorname{Var}(\mathbf1_{B=+1}\mid
             \text{全部记录})\mid\text{其余记录}]}{q(1-q)}
       =\int\frac{1}{q+(1-q)L}\,dQ_-
       \ge \frac1{q+(1-q)M}.                                           \tag{5}
\]
不等式是 Jensen。对 FK 单边仪器，\(L=1/(1-p)\) 在 \(Q_-\) 下恒定，\(M=(1-p)^{-1}=e^{2J}\)，(5) 取等。故对全部先验 \(q\) 及一切目标同时有 \(\lambda(q)\le\lambda_{\rm FK}(q)\) 的充要条件是
\[
                     D_2(Q_-\Vert Q_+)=\log M\le 2J .                 \tag{6}
\]
必要性令 \(q\uparrow1\)，此时 \(\lambda(q)/(1-q)\to M-1\)，可由 (5) 的等式在 \(Q_-\) 上对 \((L-1)/[q+(1-q)L]\) 取极限得到，亦容许 \(M=\infty\)。若 \(Q_-\) 有相对 \(Q_+\) 的非零奇异部分，\(q\uparrow1\) 时仍有固定比例的罕见负输入可被明确认出，故同样通不过比较。\(q=0,1\) 时新仪器没有解释增量。

对于标准二元对称报告，\(M=(1+3r^2)/(1-r^2)\)，故 (6) 精确给 (1) 的 \(r_*\)。当 \(r\le t\)，还有真正的局部随机映射。在 FK 闭边以 \((1-r)/2\) 的概率报告正，开边以 \((1-r)/2+r/p\) 的概率报告正。它产生所需 BSC 的充要条件为 \(r\le p/(2-p)=t\)。较大的 \(r\le r_*\) 使用 (5) 的均方比较。每边多次独立仪器可将各自的 \(D_2\) 相加，针对 \(B\) 的一份完整仪器在 (6) 内亦可直接比较。例如一次 \(\pm a\) 均值的单位高斯报告有 \(D_2=4a^2\)。

在任一有限报告集中，保持其余所有仪器，将一条报告改为标准 FK 边。按其余记录取条件时两份仪器的 \(q\) 和 \(E[F\mid B,\text{其余记录}]\) 相同。故 (5) 给目标的总解释方差递增。逐边替换，再揭示尚未给出的 FK 边，得到
\[
          \mathbb E\big[\mathbb E(F\mid\mathcal Y)^2\big]
                 \le \mathbb E\big[\mathbb E(F\mid\omega)^2\big].
                                                                         \tag{7}
\]
这一步容许环和任意自旋先验相关性。无限晶格先对有限报告做比较，再用条件期望的 \(L^2\) 鞅收敛定理。对 (1) 可在自由盒中先把全部 FK 揭出，只用原自由盒的 \(\mathbb E[(XZ)_-^2]\) 作下界。给定有限报告和固定 \(R\) 后耗尽自由盒即回到无限态，再增加报告至全格。因此即使只用有限盒的簇染色公式也能完成 (1)。任意依现有报告选点或停止的接收器也受此界。

## 真随机键后验的相对自旋

设 \(\sigma^*\) 是实际样本，报告 \(y_e=B_e(\sigma^*)n_e\)，独立误码满足 \(\mathbb E n_e=r\)。写 \(\kappa=\operatorname{atanh}r\)。给定 \(y\) 的真后验为零外场、逐键耦合 \(J+\kappa y_e\) 的 Ising 态；这一写法先对有限自由盒使用。再从真后验独立抽取 \(\sigma\)，置 \(\tau_i=\sigma_i^*\sigma_i\)。相对自旋在给定植入及误码时，耦合为 \(JB_e(\sigma^*)+\kappa n_e\)。对任何有限集合 \(A\)，记 \(\sigma_A=\prod_{i\in A}\sigma_i\)。给定 \(y\) 后两份自旋独立同律，配合 (7) 即得
\[
 (\mathbb E_\mu\sigma_A)^2
       \le\mathbb E\langle\sigma_A\rangle_y^2
       =\mathbb E\tau_A
       \le \mathbb E_\mu\sigma_A .                                    \tag{8}
\]
因为 \(\mathbb E(\sigma_A\mid\omega)\) 是每个簇与 \(A\) 的交数均为偶的指示，平方等于自身。(8) 的下界来自 Jensen。特别地，\(G(i,j)^2\le\mathbb E\langle\sigma_i\sigma_j\rangle_y^2\le G(i,j)\)。在边长 \(R\) 的立方体 \(V\) 上，
\[
 \mathbb E\left[\left(\frac1{|V|}\sum_{i\in V}\tau_i\right)^2\right]
       \le C\frac{\chi_R}{R^3}\longrightarrow0 .                       \tag{9}
\]
这给出了真随机键后验在弱到中等可靠度区间内缺乏宏观相对磁序的结论。全格报告的二元通道随 \(r\) 单调，在较大 \(r\) 的输出上再独立施加二元误码即可得到较小 \(r\)。由 (1) 和 (9)，磁化平方均方恢复阈值以及相对磁序出现的阈值均至少为 \(r_*\)。这两个阈值各自是否等于 \(r_*\)，仍需全格点的新估计。

更强的结论允许另给盒外的全部真实自旋。固定 \(S\subset V\)，令 \(F(\sigma_S)\) 为有界的全局反号奇函数。将 \(\sigma_{V^c}\) 与所有其余仪器同时作为 (5) 的先验信息，再逐键替换，得到
\[
 \mathbb E\!\left|\mathbb E[F\mid\mathcal Y,\sigma_{V^c}]\right|^2
 \le\mathbb E\!\left|\mathbb E[F\mid\omega,\sigma_{V^c}]\right|^2
 \le \|F\|_\infty^2\,P_{\rm FK}(S\longleftrightarrow V^c).
                                                                         \tag{10}
\]
若没有源簇接到盒外，在给定图与盒外自旋后同时反转所有源簇的颜色，条件律保持，奇函数变号。对于 \(F=\sigma_i\)，后一不等式取等。更一般地，给定任意确定的真自旋锚集 \(U\) 后，单个自旋的最优预测平方均值至多是原 FK 中 \(i\leftrightarrow U\) 的概率。无限资料可逐次取有限子集，由条件期望的 \(L^2\) 收敛得到相同结论。

原三维临界 FK 没有无限簇。对每个固定的局部奇函数，\(V\) 增大时 (10) 右侧趋零。对几乎每份报告 \(y\)，在对应的真实后验下对盒外自旋使用逆鞅收敛，再平均 \(y\)，故给定尾事件后的每个局部奇矩也几乎处处为零。对可数个局部奇单项式同时应用，即知真实后验按其自旋尾部所分解出的几乎每个 Gibbs 成分各自都具有反号对称性。这个结论涉及获后验权重的成分。即使把远处所有自旋逐点告知，也不能在大盒极限中预测一个固定位置的自旋。[三维临界自发磁化的连续消失](https://arxiv.org/abs/1311.1937)

(1) 也给单份观测的误差概率。给定报告再独立抽两次后验磁化平方 \(H_1,H_2\)，有 \(\mathbb E(H_1-H_2)^2\ge2c_\varphi\)，同时 \(\mathbb E|H_1-H_2|^4\le16\mathbb E Y_R^8\le1680\)。Paley–Zygmund 与三角不等式给常数 \(b_\varphi>0\)，对任意估计量均有 \(P(|Y_R^2-g(\mathcal Y)|>b_\varphi)\ge b_\varphi\)。同样，真实条件方差以固定正概率超过 \(c_\varphi/2\)。

逐份报告的一致正下界会受稀有环境限制。以 \(0<r\le t\) 为例，令一个充分大的有限盒内的键全报告负，此事件有正概率。盒内条件耦合变为齐次 \(0\le J-\kappa<J\)。给定盒外自旋可产生任意边界条件；由亚临界态唯一性和单调边界夹逼，固定 \(R\) 并扩大盒，可使源区自旋律统一逼近这份亚临界无限态。在该态中 \(\mathbb E Y_R^4\le3(\mathbb E Y_R^2)^2\le C_r/\chi_R^2\)，因为其磁化率有限。通过先为每个 \(R\) 选盒，可使全格报告后该稀有事件上的条件方差也趋零。(1) 控制了没有预选环境时最优接收器的误差。剩余方差来自两个分离正子源反号的真实概率，仍与原四阶缺口趋零相容。[附近亚临界态的有限磁化率](https://arxiv.org/abs/1502.03050)
