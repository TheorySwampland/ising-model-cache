# 端点的一张真实 FK 图能否还原随机场磁化

2026-11-30，作者推导。在共同 \(p=3/2\) 包络的 SQ 记录或共同常数的 \(p_R\downarrow3/2\) 对角记录上，固定任意普通 iid 磁场强度 \(t>0\)。对单次真实 Gibbs 制备，把每个原 FK 簇按本簇磁场和的符号着色，所得磁化和与原热样本的磁化在每个固定有限 \(L^k\) 中趋于相同。两份独立半标签各自也还原同一个热样本。在同一场中独立重抽键图、给全批图共用一张独立新标签，则磁化均值和三阶累积量趋零，方差只读出各簇磁化权重的平方和。两种几何方差在每个固定强度有尺度一致的正差事件。这里允许原单层 Binder 缺口具有任意极限，也允许二点平方迹发散。[端点参考制备](endpoint-retention.md) · [严格记录的簇色时钟](cluster-color-clock.md) · [原几何重抽实验](cluster-response.md)

## 有限三次迹下的单份制备

在固定缩放体窗内取 \(X_i=\sqrt{w_i}\sigma_i\)，\(K=\mu_0XX^{\mathsf T}\)，\(u=\sqrt t\)，普通场为 \(h_i=u\sqrt{w_i}g_i\)，\(g\sim\gamma=N(0,I)\)。首先可取已有端点体窗的常权 \(w_i=q_R=R^3/V_R\)。下文也涵盖 \(0\le w_i\le Cq_R\) 的确定有界格点掩码。被读的正源 \(Y=\sum a_i\sigma_i=b\cdot X\) 支持于有场点，\(\mu_0Y^2=1,\ \|b\|\le C\)。令 \(F_*=\max_{w_i>0} a_i/w_i\)，假设 \(F_*\sum_i a_i\le C,\ F_*^2\sum_iw_i\le C\)，\(w_*\log(2+|\operatorname{supp}w|)\to0\)，探针与截断自由壁的距离趋于无穷。单位方差的固定光滑体源在常权体窗满足这些条件。原二点校准的 \(w_i=a_i/(Ga)_i\) 在同一端点支撑上若 \((Ga)_i\asymp\sqrt{\chi_R/R^3}\)、\(w_i\le Cq_R\)，也满足。以下只对 \(A_C=\sum_{i\in C}a_i>0\) 的簇作解码，\(S_C=\sum_{i\in C}w_i\)，\(v_C(i)=\sqrt{w_i}\mathbf1_{i\in C}/\sqrt{S_C}\)。\(J(\omega)=\sum_C A_C^2\)，零场 Edwards–Sokal 图律记为 \(\nu_0\)。

在真白联合律 \(\mathsf Q\) 下先抽 \(g\)，再抽真实 \(\mu_h\) 自旋及其最近邻成键图。对常权体窗，[既有式 (1)](endpoint-retention.md) 给出一个零场先验的参考 \(\Pi^0\)。先抽原零场自旋与 FK 图，再取

\[
 g=uSX+S^{1/2}n,\qquad B=K(I+2tK)^{-1},\quad S=I-tB,\quad I/2\preceq S\preceq I.
\]

\(n\) 是独立标准高斯。原证明只取了自旋路径，补抽给定自旋后的同一 FK 核保持似然。\(d\mathsf Q/d\Pi^0\) 有一致 \(2+\epsilon_t\) 阶矩。

令 \(\widetilde\Pi\) 保留原自旋和图，把参考标签的条件均值改为 \(uX\)，条件协方差仍为 \(S\)。这次联合换律在两个方向各有某个一致 \(1+\eta_t\) 阶矩。确实高斯平移的 \(r>1\) 阶密度矩为

\[
 \mathbb E_{\mu_0}\exp\!\left[
   \tfrac12r(r-1)u^2t^2\|S^{-1/2}BX\|^2\right].
\]

由 \(\|BX\|\le\|KX\|\)、原 \(K\) 逐项非负和零场 Wick 界，对足够小的固定 \(c>0\) 有

\[
 \mathbb E_{\mu_0}e^{c\|KX\|^2}
 \le\det(I-2cK^3)^{-1/2}\le C.
\]

第一步将每个非负系数的偶次磁矩用协方差 \(K\) 的高斯矩上盖，第二步用 \(\sup\operatorname{tr}K^3<\infty\)。取 \(r\) 足够接近一即可。后续允许再附加独立标准标签 \(z\)，普通场换律仍保持不变。

## 单簇误符号与全磁化

在 \(\widetilde\Pi\) 中给定原零场图，真实簇色 \(\varepsilon_C\) 各自独立公平。\(N_C=v_C\cdot S^{1/2}n\) 与全部颜色独立。因 \(v_C\) 正交，这个高斯向量的协方差介于 \(I/2\) 和 \(I\) 之间。对 \(0<\rho\le1\)，以 \(z_\rho=\rho g+\sqrt{1-\rho^2}\,z\) 作标签，写 \(D_\rho=\sum_C A_C\operatorname{sgn}(v_C\cdot z_\rho)\)。此时噪声 \(N_C^\rho\) 的协方差也在同一范围，均值部分为 \(b_C\varepsilon_C\)，\(b_C=u\rho\sqrt{S_C}\)。逐簇有精确分解

\[
 D_\rho-Y=\sum_C A_C\mathbf1_{\{|N_C^\rho|>b_C\}}
                  (\operatorname{sgn}N_C^\rho-\varepsilon_C).                   \tag{1}
\]

令 \(r_C=\mathbb P(|N_C^\rho|>b_C\mid\omega)\)。给定噪声后含公平颜色的部分均值为零，且其二阶矩再平均就是 \(\sum_C A_C^2 r_C\)。另一部分是相关高斯上的中心单变量函数之和。把每个坐标标准化后，相关矩阵 \(H\) 的算子范数至多为 2。按归一 Hermite 级数分阶，第 \(k\ge1\) 阶的方差为系数向量对 \(H^{\circ k}\) 的二次型。Schur 乘以相关矩阵是保单位元的正算子，故 \(\|H^{\circ k}\|\le\|H\|\le2\)。由此得

\[
 \sum_C A_C^2r_C\ \le
 \mathbb E_{\widetilde\Pi}[(D_\rho-Y)^2\mid\omega]
                 \ \le\ 3\sum_C A_C^2 r_C .                                      \tag{2}
\]

按 \(\nu_0(d\omega)\sum_C A_C^2\delta_C\) 抽取图及其中一簇，记概率为 \(\mathbb P_*\)，其总质量由零场方差归一给一。在此律下 \(S_C\to\infty\) 依概率。事实上，\(A_C\le F_* S_C\)，故

\[
 \mathbb P_*(S_C\le M)
  \le F_*\sum_i a_i\,\mathbb E_0[S_{C(i)}\mathbf1_{S_{C(i)}\le M}]
  \le C\,\mathbb E_{\nu_0}\min\{w_*|C(0)|,M\}\longrightarrow0.
\]

最后一步用原临界零场根簇几乎处处有限，有限自由盒可由无限态原 FK 从上支配。对任何固定 \(\rho>0\)，(2) 就给 \(D_\rho-Y\to0\) 于参考的 \(L^2\)。[临界连续性与根簇有限性](https://arxiv.org/abs/1311.1937)

这里还有不依赖簇数的全部固定阶矩。把条件协方差在 \(I/2\) 以上的部分另记作相关高斯 \(H_C'\)，并把其余噪声写为逐簇独立的 \(\xi_C/\sqrt2\)。给定图及 \(H'\)，每个误色 \(\operatorname{sgn}(b_C\varepsilon_C+H_C'+\xi_C/\sqrt2)-\varepsilon_C\) 独立且有界。减去条件均值后，Hoeffding 给加权和的次高斯参数 \(C\sqrt J\)。每一簇的条件均值是 \(H_C'\) 的奇函数，独立高斯平滑使其 Lipschitz 常数一致有界。因此这部分加权和在相关高斯上仍以 \(C\sqrt J\) 次高斯，且均值为零。由 \(J^m\le\mathbb E_0[Y^{2m}\mid\omega]\) 及零场 Wick 界可积掉图。经插值，再用上节联合密度的矩界，得到 \(D_\rho-Y\to0\) 于 \(\mathsf Q\) 的每个固定有限 \(L^p\)。负的固定 \(\rho\) 对应恢复 \(-Y\)。当 \(\rho=1\) 时 \(\operatorname{sgn}(v_C\cdot g)\) 正是实际 \(\operatorname{sgn}(\sum_{i\in C}h_i)\)。

取 \(g^1=(g+z)/\sqrt2,\ g^2=(g-z)/\sqrt2\)，在 \(\mathsf Q\) 下两份标签独立且都是白高斯。每份标签与 \(g\) 相关 \(1/\sqrt2\)，二者在同一键图上分别恢复真正的 \(Y\)。此论证仅使用单份联合换律，完全保留两份半标签在原制备中的独立性。

## 独立新标签与可变化的相关强度

条件于同一 \(g,z\)，独立重抽真实场中的无色图 \(\omega\sim\nu_g\)。若 \(\rho=0\)，几何均值、方差、三阶累积量在每个固定有限 \(L^p(g,z)\) 中分别为 \(o(1),\ J_g+o(1),\ o(1)\)，其中 \(J_g=\nu_g J\)。正相关标签的三种读数分别是原热均值 \(m_h\)、热方差 \(V_h\)、三阶累积量 \(T_h\)，误差同样趋零。

新标签结论不要求两份独立几何的端点似然受控。单份真实图的 \(J\) 有全部固定矩，因为 \(\Pi^0\) 的图边际为纯 FK。给定 \(g\)，旧稿的单根界对每个 \(N\) 给出两张图共用新标签时任一 1-Lipschitz 读数的场内标签方差上界

\[
 2 F_*^2\Big(\sum_iw_i\Big)w_*N
                     +2J_g\sup_{i\in I}\nu_g(|C(i)|>N).
\]

\(w_*\log(2+|I|)\to0\) 使普通场的最大值依概率趋零。对每个固定 \(N\)，任何支撑内根点附近的局部自旋与成键律一致回到临界零场律，由最近邻 DLR、墙距趋于无穷和临界态唯一性得到。先取尺度极限再令 \(N\to\infty\)，根簇尾系数趋零。已得 \(J_g\) 各阶矩，故可去掉截断并处理前三阶磁化矩。[共用新标签的高斯反正弦界与单根式 (3b)](cluster-response.md)

端点还可以从普通场读回一个误差趋零的**必要条件**。对任意正的 \(\rho_R\le1\)，

\[
  \|D_{\rho_R}-Y\|_{L^2(\mathsf Q)}\to0
           \quad\Longleftrightarrow\quad t\rho_R^2 S_C\to\infty
                                       \quad\text{依 }\mathbb P_*\text{ 概率}.    \tag{3}
\]

正反向需双向换律。下节的局部补偿给出与 \(\widetilde\Pi\) 同形式、协方差仍在 \([I/2,I]\) 的参考，使它与 \(\mathsf Q\) 双向均有一致 \(1+\eta\) 阶矩。此时 (2) 上下界中的高斯方差均在 \([1/2,1]\)，故二阶误差趋零等价于 (3) 的右侧。全部固定阶矩容许来回换律。

同样，对 \(\rho_R\to0\)，\(\|D_{\rho_R}-D_0\|_{L^2(\mathsf Q)}\to0\) 当且仅当 \(t\rho_R^2 S_C\to0\) 依 \(\mathbb P_*\) 概率。为证，在无漂移参考中将 \(\rho_R N_C+\sqrt{1-\rho_R^2}Z_C+b_C\varepsilon_C\) 暂换为 \(Z_C+b_C\varepsilon_C\)，\(Z_C=v_C\cdot z\) 逐簇独立。给定 \((N_C)_C\)，两者的逐簇符号差独立，其条件均值是 \(N_C\) 的奇函数，Lipschitz 常数至多 \(C|\rho_R|\)。相关高斯集中给均值加权和方差至多 \(C\rho_R^2J\)。单簇符号不一致的概率至多 \(C|\rho_R|\)，且一致于阈值 \(b_C\)，因为标准化后的两个噪声相关系数为 \(1-O(\rho_R^2)\)，任一相同阈值处的跨越概率由零阈值的角度公式上盖，阈值因方差变化作 \(1+O(\rho_R^2)\) 倍缩放的费用至多 \(C\rho_R^2\)。故这次替换的总均方误差至多 \(C|\rho_R|\mathbb E_0 J\)。换后的符号与 \(Z_C\) 单独的符号相比，总均方误差恰为 \(4\mathbb E_*[\Phi_{\rm N}(|\rho_R|u\sqrt{S_C})-1/2]\)，即得所述判据。对具有 \(A_C\asymp F_*S_C\) 的探针，\(|\rho_R|=o(\sqrt{F_*})\) 总落入新标签分支。取 \(\rho_R=\lambda\sqrt{F_*}\)，固定 \(\lambda>0\)，该均方差趋零与 \(\mathbb E_0\sum_C A_C^4\to0\) 等价，由 \(\mathbb E_*A_C^4\le\mu_0Y^6\le15\) 即可去尾。[严格记录的相同簇质量读法](cluster-response.md)

## 用格内补偿反向换律

以下给出 (3) 的反向换律，并把常权证明扩展到上述有界掩码。按边长 \(\delta\) 的固定缩放小格划分整个受场体窗，令 \(A_{ij}=K_{ij}\mathbf1_{\{i,j\text{ 在同格}\}}\)，\(S_\delta=I-tA\)。对充分小而固定的 \(\delta\)，有

\[
 I/2\preceq S_\delta\preceq I,\quad
 \|K-A\|_{\rm HS}\le C_\delta,\quad
 \lim_{\delta\downarrow0}\limsup_R
      \big[\|A\|+\operatorname{tr}(AKAK)\big]=0 .                              \tag{4}
\]

前两项来自端点空间分格。四环积一致具有 \(1+\epsilon\) 阶空间可积性，其中每条 \(A\) 边迫使两点相距至多 \(C\delta\)，故末项趋零。对掩码 \(X=M X^{\rm vol}\)，\(M_{ii}=\sqrt{w_i/q_R}\le C\)，有 \(K=MK^{\rm vol}M,\ A=MA^{\rm vol}M\)，以上界分别由算子理想性质及逐项非负的四环上盖继承。已有强资料相对匹配高斯的 \(L^{1+\epsilon_T}\) 界也由原常权体窗强资料以同一有界高斯通道降级继承，提高原强度固定倍数即可。[端点的格内与跨格界、四环可积性及强资料正矩](continuum-endpoint.md)

用原零场先验、标签 \(g\mid X\sim N(uS_\delta X,S_\delta)\) 定义 \(\Pi_\delta^0\)。给先验乘归一化权

\[
 W_\delta=
 \frac{\exp[-t^2(X^{\mathsf T}AX-\operatorname{tr}(AK))/2]}
      {\mu_0\exp[-t^2(X^{\mathsf T}AX-\operatorname{tr}(AK))/2]}
\]

得到 \(\Pi_\delta^*\)。\(\|X\|^2\) 确定，所以此时给定 \(g\) 的自旋和键图严格取原 \(\mu_h\) 的制备，因而 \(d\Pi_\delta^*/d\mathsf Q=z_\delta(g)\)。固定 \(t\) 后，取细格可令 \(\limsup_R\|W_\delta-1\|_{L^2(\mu_0)}\) 任意小，同时保证 \(W_\delta\) 和其倒数在所需的固定阶数内有界。具体地，令 \(H=K^{1/2}A K^{1/2}\)，对固定实 \(s\) 的中心二次型指数矩由 \(\det(I-4s^2H^2)^{-1/2}\) 上盖。用 (4) 得 \(\operatorname{tr}H^2\to0\)，故这个界可任意接近一。Jensen 给下界一。[原自旋中心二次型的双侧指数矩](endpoint-white.md)

每个这样固定的 \(\delta\) 都有某个 \(e>0\) 使

\[
             \mathbb E_\gamma(z_\delta^{1+e}+z_\delta^{-e})\le C_{t,\delta}.     \tag{5}
\]

为说明 (5) 不需格点平方迹有界，先给倾斜先验附加强资料 \(y=\sqrt T X+n\)，\(T\) 充分大而固定。未倾斜强资料相对匹配高斯 \(N(0,I+TK)\) 有一致 \(1+\epsilon_T\) 阶矩，乘 \(\mathbb E(W_\delta\mid y)\) 后 Hölder 仍给某个一致正余量。以线性映射 \(\sqrt{t/T}S_\delta\) 降级，再补独立噪声 \(D=S_\delta-(t/T)S_\delta^2\succeq I/3\)。输出即为上述补偿标签。匹配高斯输出协方差为 \(\Sigma=S_\delta+tS_\delta K S_\delta\)，在两个正常数倍的 \(I\) 之间。匹配标准坐标的 Mehler 收缩平方范数至多 \(1-1/(3\|\Sigma\|)<1\)。高斯反向超收缩给输出相对匹配高斯密度的某个一致负矩，其正余量矩由 Markov 压缩。反向超收缩可选 \(0<p<1\) 及充分小的 \(e'>0\)，使收缩平方范数小于 \((1-p)/(1+e')\)。输入密度的 \(p\) 阶范数下界由质量一及正余量矩插值得到。最后 \(\Sigma-I=t(K-A)-t^2(AK+KA)+t^3AKA\) 的 Hilbert–Schmidt 范数由 (4) 和三次迹界控制，所以 \(N(0,\Sigma)\) 与 \(\gamma\) 的双向小正余量矩一致。Hölder 给出 (5)。[补偿资料的反向超收缩推导](endpoint-retention.md)

由于 \(d\mathsf Q/d\Pi_\delta^0=W_\delta/z_\delta\)，\(d\Pi_\delta^0/d\mathsf Q=z_\delta/W_\delta\)，在 \(\Pi_\delta^*\) 下使用 Hölder、(5) 和先验权双侧矩，两方向均有一致 \(1+\eta\) 阶矩。例如反方向的 \(1+\eta\) 阶矩等于 \(\mathbb E_{\Pi_\delta^*}[z_\delta^\eta W_\delta^{-1-\eta}]\)。正方向的对应量为 \(\mathbb E_{\Pi_\delta^*}[W_\delta^\eta z_\delta^{-1-\eta}]\)，可在 \(z_\delta\) 因子取接近一的 Hölder 指数，再取足够小的 \(\eta\)。去掉标签均值的 \(-utAX\) 修正也有双向正余量矩。这里 \(A\) 逐项非负，Wick 上盖的高斯平方型 \(\|AX\|^2\) 有协方差迹 \(\operatorname{tr}(AKA)\le\operatorname{tr}K^3\)，故与首节相同的小指数矩论证适用。所有这些换律在先固定 \(t,\delta\) 后对尺度一致。

## 所有固定强度的方差差

令 \(s_b=\|b\|^2\)，对给定记录 \(s_b\) 有正的上下界，因为 \(1=b^{\mathsf T}Kb\)、\(\|K\|\le C\)。对任何固定 \(t>0\)，存在 \(c_t>0\) 使充分大尺度有

\[
   \gamma\!\left(J_g-V_h>\frac{t}{2(s_b+t)}\right)\ge c_t .                     \tag{6}
\]

在 \(\Pi_\delta^*\) 中，给定标签的自旋和图本来就服从真实热制备，而且自旋的全局翻转对称。因此

\[
 \mathbb E_{\Pi_\delta^*}(J_g-V_h)
   =\mathbb E_{\mu_0,\nu_0}[W_\delta(J-Y^2)]
                          +\mathbb E_{\Pi_\delta^*}m_h^2 .
\]

这里右侧首项在纯 ES 联合律中积分。零场时 \(\mathbb E_0(J-Y^2)=0\)，固定 \(t\) 先令小格充分细，由 (4) 及纯四矩界可使带权后的首项绝对值任意小。再以 \(Z=b\cdot g\) 作一维线性回归。\(\mathbb E_{\Pi_\delta^*}(YZ)=u\mathbb E_{\mu_0}[W_\delta Y(b\cdot S_\delta X)]\) 与 \(u\) 的差可任意小，\(\mathbb E_{\Pi_\delta^*} Z^2=b^{\mathsf T}S_\delta b+t\mathbb E_{\mu_0}[W_\delta(b\cdot S_\delta X)^2]\) 与 \(s_b+t\) 的差也可任意小。这两步分别用 \(\|W_\delta-1\|_2\) 小、\(\|S_\delta-I\|\) 小及各方向固定阶矩界，带符号方向可用系数绝对值和 \(\|K\|\le C\) 作零场 Wick 上盖。从而 \(\mathbb E_{\Pi_\delta^*}m_h^2\ge(\mathbb E YZ)^2/\mathbb E Z^2\ge t/(s_b+t)-o_\delta(1)\)，这里 \(o_\delta(1)\) 先取尺度上极限。选定充分细的固定格后，\((J_g-V_h)_+\le J_g\) 在 \(\Pi_\delta^*\) 有一致二阶矩，故 (6) 内的事件在该参考下有正的概率下界。由 (5) 换回 \(\gamma\) 即得 (6)。这给真正独立标签与匹配标签的几何方差差一个正概率门限。式中的 \(t/(s_b+t)\) 已由线性磁化的观测解释，因而仍须另行控制超过线性预测的部分。

## 单步簇更新的时钟

记 \(D_h=\mathbb E_{\nu_g}\sum_C A_C^2\operatorname{sech}^2(\sum_{i\in C}h_i)\)。这是给定整张真实图后的平均颜色方差。条件均值在均方误差上优于 \(D_1\)，所以 \(\mathbb E_\gamma D_h\to0\)。在给定 \(h\) 的平稳 Swendsen–Wang 逐簇重着色中，\(\langle Y,(I-P_h^{\rm SW})Y\rangle_h=D_h\)。实际热方差还满足某个只依赖固定强度与记录常数的负矩界

\[
                     \sup_R\mathbb E_\gamma V_h^{-\eta_t}<\infty
                                \qquad\text{对某个 }\eta_t>0 .                   \tag{7}
\]

先用纯磁化方差一、四矩至多三，得到 \(\mu_0(|Y|>c)\ge c\)。单份联合反向换律给 \(\mathsf Q(|Y|>c)\ge c_t\)。对全套场梯度有 \(\nabla_g m_h=u H_h b\)，其中 \(H_h=\operatorname{Cov}_h(X)\) 的算子范数至多 \(\|K\|\)，由 FKG 与任意实场的逐项二点上盖得到。高斯 Poincaré 于是给 \(\mathbb E_\gamma m_h^2\le t\|K\|\mathbb E_\gamma V_h\)。故 \(\mathbb E_\gamma V_h\ge c'_t\)。由于 \(V_h\le C\)，存在 \(b_t>0\) 使 \(\gamma(V_h\ge b_t)\ge b_t\)。[任意实场二点比较](https://arxiv.org/abs/2107.09243)

若两份普通标签相距 \(L\)，相应 Gibbs 律之间的密度有 \(L^2\) 范数上界 \(e^{C_t L^2}\)，因为每个场下的中心磁源具有由 \(\|K\|\) 控制的次高斯矩。以 \(Y-m_h\) 的中心六阶矩和 \(V_h\) 插值，\(\mu_h(Y-m_h)^4\le C V_h^{1/2}\)。据此另一份标签的热方差 \(V_{h'}\le C e^{C_tL^2} V_h^{1/4}\)。当 \(\epsilon\) 足够小时，\(\{V_h\le\epsilon\}\) 与 \(\{V_h\ge b_t\}\) 的欧氏距离至少为 \(c_t\sqrt{\log(1/\epsilon)}\)。标准高斯等周不等式给 \(\gamma(V_h\le\epsilon)\le C_t\epsilon^{c'_t}\)，减小指数即可积分得 (7)。

因此 \(D_h/V_h\to0\) 依概率，并在每个固定有限 \(L^p\) 中成立，因为该比值在 \([0,1]\)。簇转移是条件期望与其伴随的乘积，谱在 \([0,1]\)，故任一固定 \(k\ge1\) 有

\[
 0\le1-\frac{\operatorname{Cov}_h(Y_0,Y_k)}{V_h}\le kD_h/V_h\longrightarrow0 .
\]

所用步长以一次完整成键及真实偏色重抽计算。原最近邻逐点热浴保持其自身的物理时间单位。

## 均匀体窗的图信息

在受场立方窗取 \(w_i=q_R\)，记 \(S_0=\sum_iw_i\to\infty\)。与严格记录相同，真白场和无色 FK 图的互信息满足

\[
                  I_{\mathsf Q}(\omega;g)\to\infty,\qquad
                  I_{\mathsf Q}(\omega;g)=o(S_0).                                 \tag{8}
\]

下界将体窗等分为 \(k^3\) 个子块。先固定 \(k\)，每块将自己的零场磁化方差归一为一，分别只用块内两份独立半标签解码，所读的仍是全图在该块上诱导的连通关系。每块的根簇截断常数可随固定 \(k\) 改变。所需 \(F_*\sum a_i\) 由 \(C/[q_R\chi_{\lfloor R/k\rfloor}]\le C_k\) 上盖，故两份读数之差趋零。在乘积律 \(\mathsf Q_\omega\otimes\gamma_{g^1,g^2}\) 下，这两套独立公平颜色的磁化差条件方差为 \(2J_B\)，条件四阶矩至多 \(C J_B^2\)。对每块，纯态 \(J_B\ge1/2\) 有统一正概率，因为 \(\mathbb E_0J_B=1,\ \mathbb E_0J_B^2\le3\)。单份联合反向换律对所有图事件使用同一范数，故在 \(\mathsf Q_\omega\) 中保留只依 \(t\) 的正概率下界。Pinsker 及独立块标签的互信息链式法则遂给 \(\liminf_R I(\omega;g)\ge c_t k^3\)。让 \(k\to\infty\) 即得。[逐块判别与磁化率比较](cluster-color-clock.md)

给上界时使用原植入 \(P\) 的标签公式 \(L_\omega(g)=e^{-tS_0/2}\prod_C\cosh(u\sqrt{S_C}v_C\cdot g)\)。在无漂移的 \(\widetilde\Pi\) 中，给定图及颜色后，每个 \(v_C\cdot g\) 噪声的方差至多为一。由 \(\log\cosh\) 的凸性，其期望至多为相应独立单位噪声的值，且与真实公平色的取值无关。令 \(j(s)\) 为一枚公平二元信号的信噪比 \(s\) 的资料相对单位高斯的熵，则 \(j(s)\le\min(s/2,Cs^2)\)。因此 \(\mathbb E[\log L_\omega\mid\omega,\varepsilon]\le\sum_C j(tS_C)\)，右侧除以 \(S_0\) 确定有界，零场平均至多 \(C_t\mathbb E\min\{1,q_R|C(0)|\}\to0\)。对同一条件下的相关高斯，全和的 Lipschitz 常数至多 \(u\sqrt{S_0}\)，故 \((\log L_\omega)_+/S_0\to0\) 在参考的任意固定有限矩中成立。单份换律给 \(\mathbb E_\mathsf Q(\log L_\omega)_+=o(S_0)\)。

最后以 \(L_t(g)=dP_g/d\gamma\) 记未补偿植入的场似然。已有 \(-\mathbb E_\gamma\log L_t=O_t(1+\operatorname{tr}K^2)=o(S_0)\)，末步用 \(\operatorname{tr}K^2\le\sqrt{S_0\operatorname{tr}K^3}\)。真实 \((\omega,g)\) 的联合密度相对 \(\nu_0\otimes\gamma\) 为 \(L_\omega/L_t\)。两边际的互信息至多为相对这个乘积的熵，代入即得 (8)。这里未将未补偿植入的全场密度矩假设为有限常数。[原植入与真白场的相对熵式 (2)](endpoint-retention.md)
