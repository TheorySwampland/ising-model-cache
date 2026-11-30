# 从独立随机外场制备整份自旋和随后轨迹

2026-11-30，作者推导。先独立抽取格点高斯场，随后在这份普通磁场中抽平衡自旋。若原磁化在严格二点记录上高斯化，可以交换制备顺序。先用一个显式的负二次势为原零场自旋加权，再给这份自旋加上具有已知均值、协方差的高斯场。对全部微观自旋和保留的外场，两种实验在总变差下接近。负二次权的归一质量本身还有确定的偏差符号，在一段固定的弱强度内，它测得原格的一项正四点收缩。

## 交换制备顺序

取具有有限探针支撑的原临界无限体积自由态 \(\mu\)。写 \(X_i=\sqrt{w_i}\sigma_i\)、\(K=\mu XX^{\mathsf T}\)、\(Ku=u\)、\(Y=u\cdot X\)、\(d=3-\mu Y^4\)。支撑上 \(|X|^2=S=\sum_iw_i\) 确定。下文的正幂界使用 \(p_*<3/2\) 分支上具有统一二点包络的严格记录，包括 \({\rm tr}\,K^2\le B\)。记 \(\gamma\) 为支撑上的独立标准高斯，\(L,G\) 为 \(\sqrt t X+g\) 与其匹配高斯相对于 \(\gamma\) 的密度。普通随机场实验的联合律是
\[
 P_t(d\sigma,dg)=\mu(d\sigma)\gamma(dg)
                \frac{\exp(\sqrt t\,g\cdot X-tS/2)}{L(g)}.
\]
它的 \(g\) 边际恰为 \(\gamma\)。将分母换成 \(G(g)\) 得到有限正测度 \(\widetilde P_t\)。对每个固定 \(t>0\) 有
\[
 \int|dP_t-d\widetilde P_t|
   =E_\gamma|1-L/G|\le C_t d^{\beta(t)},\qquad
                     \beta(t)>0.                                      \tag{1}
\]
等号只用两个联合密度之比仅依赖 \(g\)。不等号来自真实观测与高斯观测的 \(L^{1+\delta(t)}(\gamma)\) 比较，以及 \(G^{-1}\) 在白噪声下所有固定阶矩的一致上界。[观测的幂次界 (3)、(5)](observation-extrapolation.md)

定义三个仅依赖零场二点函数的量
\[
 B_t=K(I+2tK)^{-1},\qquad S_t=(I+tK)(I+2tK)^{-1},\qquad
 A_t=\frac{\det(I+tK)}{\sqrt{\det(I+2tK)}} .
\]
将 \(G(g)=\det(I+tK)^{-1/2}\exp[t g^{\mathsf T}K(I+tK)^{-1}g/2]\) 代回并完成平方，得到精确分解
\[
 \begin{split}
 \widetilde P_t(d\sigma,dg)
    &=\widetilde\nu_t(d\sigma)\,
                N(\sqrt t\,S_t X,S_t)(dg),\\
 \widetilde\nu_t(d\sigma)
    &=A_t \exp[-t^2 X^{\mathsf T}B_t X/2]\,\mu(d\sigma).
 \end{split}                                                           \tag{2}
\]
它的质量 \(M_t=\widetilde\nu_t(1)\) 满足 \(|1-M_t|\le C_t d^{\beta(t)}\)。另外，\(1\le A_t\le e^{C_tB}\)，\(\mu X^{\mathsf T}B_tX={\rm tr}(B_t K)\le B\)，故无须假设 \(d\) 很小也有 \(e^{-t^2B/2}\le M_t\le e^{C_tB}\)。在真零场样本上估计归一化权时，\(e^{-t^2 X^{\mathsf T}B_t X/2}\) 介于零、一之间，期望至少为 \(e^{-t^2B/2}\)。

记 \(\widehat P_t=\widetilde P_t/M_t\)。由 (1)，\(d_{\rm TV}(P_t,\widehat P_t)\le C_t d^{\beta(t)}\)。因此可以从两种制备启动同一套原格点热浴，随后按预先指定的规则一直保留外场、关闭外场，或根据已经看见的轨迹改场。完整联合记录的总变差仍受同一界控制，因为从 \((\sigma,g)\) 到记录是同一 Markov 核。测试可以读取探针之外的原格点，可以一直观察至给定停止时。若有一个这种有界事件在两种实验的发生率相差 \(b\)，同一记录就有 \(d\ge (b/C_t)^{1/\beta(t)}\)。实质缺口是证明一项 \(b\) 能在无界尺度上保持为正。

## 给定实际自旋后的磁场

设 \(\nu_t\) 为 \(P_t\) 的自旋边际。给定整份 \(\sigma\) 后，真外场与 (2) 中高斯外场的对数密度比对 \(g\) 的梯度精确为 \(-\nabla\log(L/G)(g)\)。令 \(m_g=\mu_{\sqrt t\,g\cdot X}X\)、\(C_t=K(I+tK)^{-1}\)。真实联合律给出
\[
 \int \nu_t(d\sigma)\,
 I\!\left(P_t(dg\mid\sigma)\,\Vert\, N(\sqrt t S_tX,S_t)\right)
        =t\,E_\gamma\|m_g-\sqrt t C_tg\|^2,                           \tag{3}
\]
其中 \(I\) 取欧氏 Fisher 信息。因 \(0<S_t\preceq I\)，左侧的平均条件相对熵至多为 (3) 右侧的一半。由普通白场中的均值幂率和先验的一致四阶矩，右侧至多为 \(C_t d^{c(t)}\)，某个 \(c(t)>0\)。例如取均值差的 \(L^1\) 界与 \(L^4\) 界插值，可取 \(c(t)=2\beta(2t)/3\)。这控制给定磁样本后的外场概率律及得分，给定的是实际所有自旋。[白场均值界及先验矩](observation-extrapolation.md)

## 负二次权在固定弱强度的质量亏损

令 \(T_{ijkl}=-\kappa(X_i,X_j,X_k,X_l)\ge0\)。在前述严格记录上存在固定 \(t_0>0\) 和与尺度无关的 \(c,C>0\)，使 \(0<t\le t_0\) 时
\[
 \begin{split}
 \Lambda_t&=\sum_{ijkl}(B_t)_{ij}(B_t)_{kl}T_{ijkl},\\
 1-M_t&=\frac{A_t t^4}{8}\Lambda_t[1+O(t^2)],\\
 c d&\le\Lambda_t\le C d^{(3-p)/(3+p)},\qquad p_*<p<3/2 .            \tag{4}
 \end{split}
\]
这里 \(p\) 是所用包络指数，误差相对于 \(\Lambda_t\) 一致。因而在这个固定弱场区间，仅用零场样本和二点函数计算的归一质量有确定方向的偏差。若它低于一的幅度能保持固定，(4) 就给原 Binder 的固定正下界。将质量强制归一后这个单独的读数会消失。

证明中设 \(B=B_t\) 只在本段表示矩阵。严格包络给 \(K_{ij}\ge c u_i u_j\)、\(0\le(K^n)_{ij}\le C u_i u_j\) 对 \(n\ge2\) 成立。对 \(2t<1\) 展开得 \(|B_{ij}-K_{ij}|\le C t u_i u_j\)。缩小 \(t_0\) 后 \(K_{ij}/2\le B_{ij}\le2K_{ij}\)。于是下界由 \(d=\sum u_i u_j u_k u_l T_{ijkl}\) 立即得到。上界由两个 \(K\) 收缩四点量的近、远区估计给出。[严格记录的核界及四点积分 (5)](vertical-gaussian.md)

令 \(Q(x)=x^{\mathsf T}Bx\)、\(X_G\sim N(0,K)\)，并记 \(\Delta_k=E Q(X_G)^k-\mu Q(X)^k\)。有 \(\Delta_0=\Delta_1=0\)、\(\Delta_2=\Lambda_t\)。逐项 Wick 上界给全部 \(\Delta_k\ge0\)。对 \(k\ge2\)，多点 switching 不等式把单个 \(2k\) 点 Wick 误差上盖于任选四腿的 \(T\) 乘剩余腿的所有高斯配对之和，常数为 \(3/2\)。重复指标由带标号叶子的铁磁极限涵盖。[Aizenman–Duminil-Copin，第 6.3 节式 (6.44)](https://arxiv.org/html/1912.07973v4#S6.SS3) · [重复格点及零场自由态](vertical-gaussian.md)

在每项中，\(k\) 条 \(B\) 边和其余 \(k-2\) 条高斯 \(K\) 边交替组成若干个圈和两条端点在四腿上的路。含 \(n\) 条 \(B\) 边的圈给 \({\rm tr}[(BK)^n]\le {\rm tr}\,K^{2n}\le{\rm tr}\,K^2\)，这里 \(B\) 是 \(K\) 的函数。一条含 \(m\) 条 \(B\) 边的路给 \(B(KB)^{m-1}\)。用逐项非负、\(B_{ij}\le2K_{ij}\) 和前述 \(K^n\) 核界，每个路核逐项至多为 \(C^m B_{ij}\)。将四腿按这两条路重新标号后，整项至多为 \(C^k\Lambda_t\)。选择及配对的数目 \(\binom{2k}{4}(2k-5)!!\le k!C_1^k\)，所以
\[
                   0\le\Delta_k\le k!C_2^k\Lambda_t.                  \tag{5}
\]
两输入的 \(Q\) 均为非负，正指数在原点附近有一致矩母函数。高斯情形由 \(\|BK\|\le1\)、\({\rm tr}(BK)\le{\rm tr}K^2\) 得到，原自旋用非负展开的 Wick 上界。置 \(s=t^2/2\)，对 \(e^{-sQ}\) 展开，(5) 将三次以后总误差上盖于 \(Cs^3\Lambda_t\)。最后，\(A_t E e^{-sQ(X_G)}=1\)，因为 \(I+t^2 KB_t=(I+tK)^2(I+2tK)^{-1}\)。二次项为 \(A_t s^2\Lambda_t/2\)，给出 (4)。此符号论证只覆盖指定的弱强度，(1)–(3) 则适用于每个固定强度。
