# 弱磁观测中能够分辨的分量符号及四点补偿

2026-11-30，作者推导。把原零场的一份 FK 键记录与同一构型的布朗磁观测配对，可以计算二者在任意强度的互信息。在严格记录上，即使磁数据的边际与同强度白噪声只差 \(O(t^2)\) 的相对熵，它与原键图之间仍可能有发散的互信息。另一个实验只用真实热浴首次更新的提议时间，分辨对磁化方差有贡献的分量；这给出原四阶缺口的一个有限强度下界，包括其几何方差的扣除。[同一构型上的两类噪声](sign-observation.md) · [单独读磁信号的熵预算](observation-entropy.md)

## 已知几何和未知几何时的布朗信息

写 \(X_i=\sqrt{w_i}\sigma_i\)、\(S=\sum_iw_i\)、\(W_C=\sum_{i\in C}w_i\)、\(A_C=\sum_{i\in C}a_i\)。令 \(Z=\sqrt t X+N\) 为含有原自旋信号的观测，\(\gamma\) 为标准白噪声。定义 \(j(x)=I(\epsilon;\sqrt{x}\epsilon+N_1)\)，其中 \(\epsilon\) 是独立公平自旋。普通加性高斯似然及链式法则给
\[
 I(\omega;Z)
     =\mathbb E_\omega\sum_C \big[tW_C/2-j(tW_C)\big]
                    -{\rm KL}(\mathcal L(Z)\Vert\gamma).               \tag{1}
\]
给定 \(\omega\) 时各分量的独立符号各用一个标量观测，故 \(I(X;Z\mid\omega)=\mathbb E_\omega\sum_C j(tW_C)\)。给定 \(X\) 后 \(Z\) 与 \(\omega\) 独立；同时 \(I(X;Z)=tS/2-{\rm KL}(\mathcal L(Z)\Vert\gamma)\)。两式相减即得 (1)。在严格记录上，innovation 漂移的平方矩由 \(\mathbb E\|\mu_{Z_u}X\|^2=\int_0^u \mathbb E\|\operatorname{Cov}(X\mid Z_v)\|_{\rm HS}^2\,dv\le Cu\) 控制，所以 (1) 中扣除的相对熵至多 \(Ct^2\)。这里只用所有实场的二点比较和 \(\operatorname{tr}K^2\le C\)。

对 \(x\ge0\) 有 \(x/2-j(x)\asymp x^2/(1+x)\)。它是对称双高斯位移混合相对单位高斯的 KL；在零点为 \(x^2/4+O(x^3)\)，可由一维 \(\log\cosh\) 展开及高斯矩得到。对正 \(x\) 严格为正，且 \(j(x)\le\log2\) 给无穷远的首项。严格记录上 \(A_C\asymp\sqrt{h_R}W_C\)，\(h_R=\chi_R/R^3\)，只对 \(W_C>0\) 使用。记 \(Q=\sum A_C^2=\mathbb E[Y^2\mid\omega]\)，则 \(\mathbb E Q=1,\ \mathbb E Q^2\le3\)。因此在一个固定正概率事件上 \(c\le Q\le C\)，从而 \(\sum W_C^2\asymp h_R^{-1}\)、\(\max W_C\le C h_R^{-1/2}\)。由 (1) 得
\[
 I(\omega;Z)\ \ge\
        c\,\frac{t^2/h_R}{1+t/\sqrt{h_R}}-Ct^2 .                     \tag{2}
\]
故固定 \(t>0\) 时，磁数据与键图的互信息至少为 \(c_t/\sqrt{h_R}\)。还可取 \(t_R\to0\)、\(t_R/\sqrt{h_R}\to\infty\)：磁数据的边际此时在 KL 中趋于纯白噪声，其同原键图的互信息却趋于无穷。两个比较的联合律不同。在时间 \(t_R=o(\sqrt{h_R})\)，由 \(x/2-j(x)\le Cx^2\) 及 \(\mathbb E\sum W_C^2\le C/h_R\) 反得 \(I(\omega;Z)\to0\)。因此 \(\sqrt{h_R}\) 也是这两类完整记录开始有固定互信息的尺度，其结论无须知道 \(D_R\)。

## 用真实首次更新测量磁化权重

在同一临界构型上运行速率一的原逐点热浴，这次把每个位置的观察截止设为 \(\lambda a_i\)。若该点在截止前收到过真实提议，保留其第一次更新**之前**的符号。给定同一份图 \(\omega\)，每个已命中分量的磁符号就确定了，未命中时仍为公平比特。未解释的方差精确等于
\[
 M_R(\lambda)=\mathbb E_\omega\sum_C A_C^2e^{-\lambda A_C},
       \qquad M_R(0)=1 .                                              \tag{3}
\]
对固定 \(\lambda>0\)，预期记录数 \(\sum_i(1-e^{-\lambda a_i})\asymp_\lambda h_R^{-1/2}\)。因此这一实验的站点数是只用磁读数达到固定精度所需 \(h_R^{-1}\) 阶的平方根。它能否在已知图时解释固定方差，取决于真实分量的磁化权重。

具体而言，在任何尺度序列上，以下两者同时趋零：
\[
     1-M_R(\lambda),\qquad
                    P_R=\mathbb E_\omega\sum_C A_C^4 .                \tag{4}
\]
一侧由 \(1-e^{-\lambda A}\le\lambda A\) 及 Cauchy–Schwarz 得
\(1-M_R(\lambda)\le\lambda \sqrt{P_R}\)。另一侧先把 \(A_C\) 截到固定大常数 \(L\)，在余下的区间有 \(A^4\le C_{\lambda,L}A^2(1-e^{-\lambda A})\)。尾部一致小，因为 \(A_C^2\le Q\)、\(\sum A_C^4\le Q^2\)，而 \(Q\) 的所有固定矩由 \(Y\) 的零场矩上盖。这样，固定强度下的方差增益等价地检测 \(P_R\) 是否在无穷多尺度非退化。

原四阶量还有第二项。给定图后对独立符号直接求四次矩，结合 (3) 得
\[
 D_R=2M_R''(0)-3\operatorname{Var}_\omega Q,\qquad
 D_R\ge
    \frac{2}{\lambda^2}
       [1-2M_R(\lambda)+M_R(2\lambda)]
             -3\operatorname{Var}_\omega Q .                          \tag{5}
\]
有限强度界来自逐项的 \((1-e^{-\lambda A})^2\le\lambda^2 A^2\)。方括号还等于同一份图上，两组独立真实更新时钟**均**命中同一分量所支付的磁化方差。两组可从同一原初态分别运行，各自只读真实首次更新。因此至少在这个已知图的实验中，将两次短时命中从时间零的导数推广到有限强度无需额外闭合假设。需要决定的是 (5) 的命中项能否超过同一几何的方差补偿；单独观测到两种记录有发散互信息不回答这个问题。

## 观察两次真实磁化快照之间的运动

另作一个两脉冲实验，固定源端的真正热浴时间 \(T>0\)。在时刻零和 \(T\) 分别通过独立 Brownian 噪声测量 \(\sqrt{t}X(0)\)、\(\sqrt{t}X(T)\)，对照在两次都测初态。可由在[真实格点 Langevin 接收器](moving-observation.md)中依次输入两枚快照实现。没有图时，把该文 (1) 的时间权换为两点等权、总强度换为 \(2t\)，两条完整数据律的 KL 至多 \(C_Tt^2\sum w_i^2\)。

现在还可读取同一初态的 \(\omega\)。对每个 \(W_C>0\) 的分量，把两快照的观测差除以 \(\sqrt2\)，再沿该分量上的单位方向 \((\sqrt{w_i}/\sqrt{W_C})_{i\in C}\) 投影，得到
\[
   V_C=N_C+\sqrt{2tW_C}\,\sigma_C(0)r_C,\qquad
   r_C=W_C^{-1}\sum_{i\in C}w_i{\bf1}_{\{\sigma_i(T)\ne\sigma_i(0)\}} .
\]
各 \(N_C\) 给定初图后是独立标准高斯，且与源运动独立。冻结对照中 \(r_C=0\)。同一初始分量里的所有变化相对初始符号具有同一正负方向，后来更新的相互作用不妨碍这条恒等式。

取可观测的初图事件 \(c\le Q\le C\)，它有统一正概率。在此事件令 \(L_\omega=(\sum W_C^2)^{1/2}\asymp h_R^{-1/2}\)。真实 \(T\) 时间内，每个站点都有概率 \(b_T>0\) 在其最后一次更新中被均匀标记强制取与初态相反的符号。可只取恰有一次更新并在指定小区间发生的事件。相应指标在给定全部初始自旋及 \(\omega\) 后跨点独立，且只会增加 \(r_C\)。权 \(w_iW_{C(i)}\) 的总和为 \(L_\omega^2\)，最大值至多 \((\max w_i)L_\omega\)，故在上述初图事件上其强制翻转份额以趋一概率至少为 \(b_T/2\)。由加权 Cauchy–Schwarz 得 \(\sum W_C^2r_C^2\ge(b_T/2)^2L_\omega^2\)。

读取 \(D_\omega=(\sqrt2 L_\omega)^{-1}\sum_C W_C(V_C^2-1)\)。冻结对照条件均值为零、方差为一。真实运动在相同初图、给定源路径后，以趋一概率有均值至少 \(c_TtL_\omega\)，条件方差至多 \(1+C tL_\omega\)。因此若
\[
                     \sqrt{h_R}\ll t_R\ll(\sum w_i^2)^{-1/2},
\]
则在该固定正概率的初图事件上，可以用趋零误判率识别真实运动，单独使用两次完整磁数据却无渐近优势。这里甚至可令 \(t_R\to0\)。若原磁化的子列极限在零点没有原子，对应初图总变差在该子列上趋于一：由 \(\mathbb E[Y^2\mid\omega]=Q\) 可得 \(\mathbb P(Q\le b)\le2\mathbb P(|Y|\le\sqrt{2b})\)，故 \(L_\omega t_R\to\infty\) 依概率成立，检验可直接使用读到的 \(L_\omega\) 设置门限。这个结论区分的是带初图的真实动态实验；相同弱强度下的单层等时 Binder 符号仍由 (5) 中的净量决定。
