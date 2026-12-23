# 温度阶跃下的四阶 Hermite 热流

2026-11-30，作者推导。取题面的临界最近邻自由态，\(Y=M_R(\varphi)/\sqrt{V_R}=\sum_x a_x\sigma_x\)，\(D_R=3-\mu_cY^4\)，\(\chi_R=\sum_{|x|_\infty\le R}G_c(x)\)。同一个可逆局域热浴在零外场下接受一次无穷小的齐次逆温度阶跃。二阶 Hermite 读数的初始响应速率趋于 \(12\)，四阶读数的速率以相对误差 \(O_\varphi(R^{-2}+\chi_R^{-1})\) 测得 \(-24D_R\)。在无界原尺度和固定倍自由盒，整盒能量与时滞 \(T\) 后四阶磁化的负协方差至少为 \(cR^{4/5}[\log(2+R)]^{-27/10}\)，适用于 (14) 的全部时滞，每个时滞可选一个实际亚临界温度。若改用磁化方差指定两个温度，晚时线性响应在 \(T\le cR^{1/3}/\log^3(2+R)\) 保有正量，非线性与线性响应之比从下检验临界 Binder 缺口。四阶响应的温度积分目前仍可趋零。[题面](../input/problem.md) · [有界局域可逆时钟](local-clock.md)

## 阶跃与能量流

在有限自由盒 \(H\) 先写 \(E=\sum_{\{i,j\}\subset H:i\sim j}\sigma_i\sigma_j\)，每条键只数一次。令 \(h_i=\sum_{j\sim i,\ j\in H}\sigma_j\)。用速率 \(k_{b,i}=\cosh^2(bh_i)\) 按逆温度 \(b\) 的单点热浴重抽 \(\sigma_i\)，记生成元为 \(L_b\)，半群为 \(P^b_s\)。速率只读邻居，在 \(0\le b\le\beta_c\) 上有正的常数双边界。给定初态 \(\mu_{H,b}\)，在时刻零改用 \(L_{b+u}\)。对固定观测 \(F\)，有限图平稳关系对 \(u\) 求导给出

\[
 \left.\partial_u\mu_{H,b}P_s^{b+u}F\right|_{u=0}
   =\operatorname{Cov}_{H,b}(E,F-P_s^bF)
   =\int_0^s j_b(t;F)\,dt,\qquad
 j_b(t;F)=\mathcal E_b(E,P_t^bF).                                     \tag{1}
\]

这里 \(\mathcal E_b\) 是 \(-L_b\) 的 Dirichlet 型。固定 \(b\) 时取 \(v_b=\mu_{H,b}Y^2\)，并置 \(H_{2,b}(y)=y^2-v_b\)、\(H_{3,b}(y)=y^3-3v_by\)、\(H_{4,b}(y)=y^4-6v_by^2+3v_b^2\)。在 (1) 的阶跃期间固定选定的 Hermite 多项式。无穷临界态的初始速率先在固定 \(R\) 的自由盒耗尽下定义。它只含探针支撑及相邻层的有限个读数。

令 \(U_i=Y-a_i\sigma_i\)。正反两态的翻转率按 \(\mu_{H,b}\) 条件平均后恰等于 \(1/2\)，因为速率 \(k_{b,i}\) 抵消了条件方差 \(\operatorname{sech}^2(bh_i)\)。两次实际翻转差分给

\[
 j_b(0;H_{2,b})=2\sum_i a_i\langle h_i U_i\rangle_b,\qquad
 j_b(0;H_{4,b})=4\sum_i a_i
       \langle h_i[H_{3,b}(U_i)+a_i^2U_i]\rangle_b .                  \tag{2}
\]

例如 \(H_{4,b}(U_i+a_i)-H_{4,b}(U_i-a_i)=8a_i[H_{3,b}(U_i)+a_i^2U_i]\)。乘以对应的能量差 \(2h_i\) 后，Dirichlet 型的 \(1/2\) 和上述条件平均各给一个 \(1/2\)。

## 临界瞬时速率的相对精度

以下用精确临界无限态，记 \(A\) 为六邻点邻接矩阵，\(Z=\sum_i a_i h_i=(Aa)\cdot\sigma\)。由 (2) 展开可得

\[
\begin{split}
 j_c(0;H_{4,c})={}&4\kappa_4(Z,Y,Y,Y)
   -12\sum_i a_i^2\operatorname{Cov}_c(Y^2,\sigma_i h_i)\\
 &+16\sum_i a_i^3\langle h_iY\rangle_c
      -8\sum_i a_i^4\langle h_i\sigma_i\rangle_c .                    \tag{3}
\end{split}
\]

有 \(V_R\asymp_\varphi R^3\chi_R\)，\(\sum a_i^2\le C/\chi_R\)，\(\sup_i\langle Y\sigma_i\rangle_c\le C\sqrt{\chi_R/R^3}\)。Lebowitz 给 (3) 第一行的键协方差介于零与 \(C\chi_R/R^3\) 之间，故其带权和为 \(O(R^{-3})\)。第二行第一项至多 \(16\|a\|_\infty^2\langle ZY\rangle_c=O(V_R^{-1})\)，最后一项由 \(|h_i|\le6\) 控制。[二点行和与探针方差](spatial-field-screen.md)

离散二阶差分给 \(|Aa-6a|\le C R^{-2}a_{\rm env}\)，其中 \(a_{\rm env}\) 是固定较大的光滑正包络，仍除以 \(\sqrt{V_R}\)。按原探针的正平台，用有限个平移上盖该包络。四点核的正性、正锥四次根三角不等式及平移不变性给 \(-\kappa_4(a_{\rm env}\cdot\sigma,Y,Y,Y)\le C D_R\)。具体地，四次根先控制包络与原探针的和，再展开其四次累积量，各混合项同号。二点同理有 \(\langle ZY\rangle_c=6+O(R^{-2})\)。[正锥包络证明](slow-force-response.md)

硬自旋下界 \(D_R\ge c\chi_R/R^3\) 已足以支付 (3) 的接触项。确实，记 \(W=\sum_i a_i\)，实场均值 \(m(h)=\mu_c(Ye^{hY})/\mu_c(e^{hY})\) 至多 \(W\)，而 Lee–Yang 展开给 \(h-m(h)\le D_R h^3/6\)。取 \(h=2W\)，再用 \(W^2\asymp R^3/\chi_R\)。代回 (2)、(3) 得所有充分大尺度上的

\[
 \boxed{\quad
 j_c(0;H_{2,c})=12[1+O_\varphi(R^{-2}+\chi_R^{-1})],\qquad
 -j_c(0;H_{4,c})=24D_R[1+O_\varphi(R^{-2}+\chi_R^{-1})].
 \quad}                                                               \tag{4}
\]

温度脉冲的二阶、四阶读数使用同一时钟，故其斜率比 \(-j_4/(2j_2)\) 在同一相对精度上给出题面 Binder 缺口。[真实磁化的 Lee–Yang 估计，式 (3)](path-entropy.md)

## 随温度的泡上界

这里列出晚时估计需要的齐次输入。令 \(X=\chi(b)\)、\(B_b=\sum_xG_b(x)^2\)、\(\ell(x)=\log(2+x)\)，并取全尺度红外稿的 \(\varepsilon>0\)。在半径 \(r=\lceil\sqrt X\,\ell(X)^{\varepsilon/2}\rceil\) 内用 \(G_b\le G_c\le C/[(1+|x|)\ell(|x|)^\varepsilon]\)，内泡至多 \(Cr/\ell(r)^{2\varepsilon}\)。在其外保留一个 \(G_b\) 求和，另一个至多 \(C/[r\ell(r)^\varepsilon]\)。因此 \(B_b\le C\sqrt X/\ell(X)^{3\varepsilon/2}\)。Aizenman–Fernández 附录的原模型微分不等式给 \(dX/db\ge cX^2/(1+B_b)\)，而通常的 Lebowitz 上界给 \(X\ge 1/[6(\beta_c-b)]\)。在 \(X\) 中积分至无穷得到

\[
 \beta_c-b\le C X^{-1/2}\ell(X)^{-3\varepsilon/2},\qquad
 \chi(\beta_c-t)\le C t^{-2}\ell(1/t)^{-3\varepsilon}.               \tag{5}
\]

同一换元还给 \(\int_0^b\chi(s)\,ds\le C\sqrt X\,\ell(X)^{-3\varepsilon/2}\)。用 \(X\le C\xi_b^2/\ell(\xi_b)^\varepsilon\) 及右侧关于 \(X\) 的最终单调性，这个积分至多 \(C\xi_b/\ell(\xi_b)^{2\varepsilon}\)。由 (5) 和泡界，\(B_{\beta_c-t}\le C t^{-1}\ell(1/t)^{-3\varepsilon}\)。对两个格键用 Lebowitz 再对位移求和，归一为单位体积的真实能量方差也至多为 \(C B_b\)。[临界点态和亚临界质量界，式 (9)、(11)](coulomb-rate.md) · [Aizenman–Fernández，附录 A，式 (A.4)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=49)

## 四阶缺口穿过两个温度时的晚时响应

取 \(K=C_0/D_R\)，在含探针的自由盒 \(H=Q_{\lceil KR\rceil}\) 进行实际单点动力学。固定 \(C_0\) 足够大。记 \(d_H(b)=-\kappa_{4,H,b}(Y)\)，沿用无限临界方差归一。已有自由盒方差截取在临界给 \(1-v_{\beta_c}\le C/K\)。因正源的四次原矩随铁磁盒扩大而增，

\[
 d_H(\beta_c)\ge D_R-3(1-v_{\beta_c}^2)\ge 3D_R/4,\qquad
 d_H(0)=2\sum_i a_i^4=o(D_R).
\]

最后一步用上述硬自旋下界。因此由连续性可顺次取两个确定的 \(b_1<b_2<\beta_c\)，使 \(d_H(b_1)=D_R/4,\ d_H(b_2)=D_R/2\)，例如各取首次达到所需值的温度。无需输入标准化缺口的温度单调性。令 \(w=b_2-b_1\)。由 \(d_H(b_1)\le 2v_{b_1}^2\) 及热侧行和 \(v_{b_1}\le C\chi(b_1)/\chi_R\)，有 \(\chi(b_1)\ge c\sqrt{D_R}\chi_R\)。硬自旋下界和 \(\chi_R\ge cR^{4/3}\) 使右侧至少 \(cR^{1/2}\)。两端都趋于 \(\beta_c\)，且 (5) 给实际区间宽度

\[
 w\le C D_R^{-1/4}\chi_R^{-1/2}(\log R)^{-3\varepsilon/2}.           \tag{6}
\]

[原自由盒方差截取，式 (W3)–(W6)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-critical-rate.md) · [临界截断易感率的全尺度下界](spatial-field-screen.md)

对 \(d_H(b)\) 求导恰得 \(d_H'(b)=-\operatorname{Cov}_b(E,H_{4,b}(Y))\)。对每个温度分别先用有限图时间积分，再用这个导数，得到有符号的精确面积

\[
 -\int_{b_1}^{b_2}\!db\int_0^\infty j_b(t;H_{4,b})\,dt=D_R/4 .
                                                                         \tag{7}
\]

对 \(T\ge0\)，把下限换为 \(T\) 后所得积分记作 \(A_R(T)\)，包括 (7) 的负号。它也等于 \(-\int_{b_1}^{b_2}\operatorname{Cov}_b(E,P_T^b H_{4,b}(Y))\,db\)。真实能量每次翻转的差至多 \(12\)。四阶多项式的每次差分至多 \(C a_i(1+|Y|^3)\)，且 \(v_b\le1\)，六阶矩由正探针的 Gaussian 矩上界控制。于是有 \(\mathcal E_b(E,E)\le C(KR)^3\)，\(\mathcal E_b(H_{4,b},H_{4,b})\le C/\chi_R\)。半群的 Dirichlet 收缩性给

\[
 |A_R(T)-D_R/4|
  \le CwT(KR)^{3/2}/\sqrt{\chi_R}.
                                                                    \tag{8}
\]

还可保留两端真实热信息。写 \(J_H=w[\langle E\rangle_{b_2}-\langle E\rangle_{b_1}]\)，即这两个有限盒 Gibbs 态的双向相对熵之和。谱定理给 \(\|(I-P_T^b)H_{4,b}\|_2^2\le T\mathcal E_b(H_{4,b},H_{4,b})\)。再用 \(\int_{b_1}^{b_2}\operatorname{Var}_b(E)\,db=\langle E\rangle_{b_2}-\langle E\rangle_{b_1}\) 及 Cauchy–Schwarz，得 (8) 左端也至多 \(C\sqrt{TJ_H/\chi_R}\)。从而

\[
 \boxed{\quad A_R(T)\ge D_R/8\quad\text{只要}\quad
 0\le T\le c\max\left\{
  \frac{D_R^{5/2}\sqrt{\chi_R}}{wR^{3/2}},
  \frac{D_R^2\chi_R}{J_H}\right\}. \quad}                             \tag{9}
\]

利用 (6)，第一个时间界至少为 \(cD_R^{11/4}\chi_R R^{-3/2}(\log R)^{3\varepsilon/2}\)。在已有的 \(p_*=1\) 弱 Coulomb 尺度，\(\chi_R=R^{2-o(1)}\)、\(D_R\ge R^{-o(1)}\)，故 (9) 对所有 \(T\le R^{1/2-\eta}\) 成立。每个这样的 \(T\) 至少有一个实际亚临界 \(b\in[b_1,b_2]\)，使

\[
 -\operatorname{Cov}_{H,b}(E,P_T^b H_{4,b}(Y))
       \ge D_R/(8w)\ge R^{1-o(1)} .
                                                                    \tag{10}
\]

这里的时长、温区宽度及归一化均使用同一个原格探针。式 (10) 的能量是整盒键和，其读数可随盒长增长。在 (9) 第一个时间范围内取足够小的常数，(8) 给出 \(D_R/8\le A_R(T)\le 3D_R/8\)。因此从此面积恢复题面的下界，还缺未除以温区宽度时的尺度一致正量。[同列方差及四点下界](coulomb-screen.md)

## 仅用方差调温的晚时判据

另一个实验只从易测的二点量选温度。现在固定 \(K_0\) 使自由盒 \(H=Q_{\lceil K_0R\rceil}\) 有 \(v_{\beta_c}\ge3/4\)。令原盒两温度 \(\tilde b_1<\tilde b_2\) 满足 \(v_{\tilde b_1}=1/4,\ v_{\tilde b_2}=1/2\)，记 \(\tilde w=\tilde b_2-\tilde b_1\)。高温独立态的方差为 \(O(\chi_R^{-1})\)，两端存在。定义

\[
 S_j(T)=\int_{\tilde b_1}^{\tilde b_2}
       \operatorname{Cov}_{H,b}(E,P_T^bH_{j,b}(Y))\,db,\qquad j=2,4 .
\]

由温度导数，\(S_2(0)=1/4\)，而 \(|S_4(0)|=|d_H(\tilde b_2)-d_H(\tilde b_1)|\le D_R\)。后一界用原始非负四点缺口随铁磁耦合增加的定理对有限图和自由耗尽的比较，各温度始终采用一个分母 \(V_R^2\)。对两个多项式均有 (8) 的 Dirichlet 证明，现 \(K_0\) 固定，给

\[
  |S_j(T)-S_j(0)|\le C\tilde w T R^{3/2}/\sqrt{\chi_R}.                 \tag{11}
\]

[四点耦合单调性](https://arxiv.org/abs/2207.12247) · [Camia、Jiang 与 Newman 的勘误](https://arxiv.org/abs/2611.09151)

原本尺度另给 \(\tilde w\le C B_R^c/\chi_R\)，其中 \(B_R^c=\sum_{|x|_\infty\le R}G_c(x)^2\)。推导时令 \(z_R=\chi_R/R^2\)。滑动红外与 MMS 在 \(r\ge R\) 给 \(G_c(x)\le Cz_R/r\)。将 \(B_b\) 于 \(R\) 以外再按 \(L=\max\{R,\sqrt{\chi(b)/z_R}\}\) 分开，\(R<r\le L\) 部分至多 \(Cz_R^2L\)，空环取零，\(r>L\) 部分至多 \(Cz_R\chi(b)/L\)。两种 \(L\) 一起给 \(B_b\le C[B_R^c+z_R^{3/2}\sqrt{\chi(b)}]\)。将 (5) 的同温微分不等式用这个上界再积分，即得

\[
 \beta_c-b\le C\left[\frac{B_R^c}{\chi(b)}
                    +\frac{z_R^{3/2}}{\sqrt{\chi(b)}}\right].
\]

在 \(\tilde b_1\) 有 \(\chi(\tilde b_1)\ge c\chi_R\)，且 \(\chi_R^2\le C R^3 B_R^c\)，故得到所需宽度。这是已有同尺度热泡估计的截断盒版本。[单尺度热积分，式 (NMT13)–(NMT17)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-mass-lower-tail-and-short-range-energy.md)

在已有的一列无界原电流尺度令 \(a_R=\chi_R/R^{3/2}\)、\(l_R=\log(2+R)\)。同一列有 \(B_{C_1R}^c\le C a_R^2 l_R\)、\(D_R\ge c a_R R^{-1/2}l_R^{-1}\)，其中 \(C_1>2K_0+2\) 固定。第一项来自该尺度的 \(3/2\) 次过去半径包络，延伸到所需固定倍半径用轴向单调性。第二项只取同一组宏观端点窗中的单壳下界。有限盒在全部 \(b\le\beta_c\) 有 \(\operatorname{Var}_{H,b}E\le C R^3 B^c_{C_1R}\)，由对每一对键使用 Lebowitz、随后以临界二点上盖所有磁腿得到。故 (11) 的误差还至多 \(C\tilde w\sqrt{TR^3 B^c_{C_1R}/\chi_R}\)，正是 (9) 的热信息估计用于此固定盒。

为把两种误差上界的较小值压到 \(D_R/16\)，能使用的时长至少是下列两项的较大者的固定正倍数，

\[
 \frac{D_R\sqrt{\chi_R}}{\tilde w R^{3/2}}
     \ge c\sqrt{a_R}\,R^{1/4}l_R^{-2},\qquad
 \frac{D_R^2\chi_R}{\tilde w^2 R^3 B^c_{C_1R}}
     \ge c a_R^{-1}R^{1/2}l_R^{-5}.
\]

此处代入 \(\tilde w\le C a_R R^{-3/2}l_R\) 以及上述单壳的 \(D_R\) 下界即可。对两项取权 \(2/3,1/3\) 的几何平均消去 \(a_R\)。取足够小的固定 \(c_\varphi>0\)，得到同一次晚时热扰动的直接比较

\[
 \boxed{\quad
 S_2(T)\ge 1/8,\qquad
 \frac{|S_4(T)|}{S_2(T)}\le C_\varphi D_R,\qquad
 0\le T\le c_\varphi R^{1/3}[\log(2+R)]^{-3}.
 \quad}                                                                \tag{12}
\]

最后用 \(D_R\le2\) 得分母界。此无界尺度结论没有对 \(p_*\) 选分支。式 (12) 的两个温度、实际能量与有限盒尺寸都无需输入四点数据。若能在这些时间窗的无界子列上独立证明两种响应之比有固定正下界，便得到原题。目前由原时钟直接确定的是分母保持正量与分子受 \(D_R\) 控制。[原探针转移](spatial-field-screen.md) · [同一原电流尺度的单壳下界，式 (60)](../../critical-3d-ising-non-gaussian-tangent/work/ope-current.md#a-fixed-ratio-path-payoff-on-actual-sq-scales)

## 固定倍自由盒的严格正四阶热响应

保持上一节的一列 \(R\)、固定倍自由盒 \(H\) 及归一化，写 \(d=d_H(\beta_c)\)。可以在盒内同时保留

\[
 d\ \ge\ c\max\{a_R R^{-1/2}l_R^{-1},\;a_R^{-4}l_R^{-3}\}.
                                                                         \tag{13}
\]

第一项需要说明盒内单壳的常数。四个原端点窗选在固定探针的正平台内。宏观跨腿的临界全格二点在该尺度上下同阶于 \(h_R=\chi_R/R^3\)。六面镜像比较把全格到自由盒二点的损失上界为六个镜像二点之和，每个至多 \(Cz_R/(K_0R)=C h_R/K_0\)。选固定 \(K_0\) 足够大，壳上所需的一访下界及端点分母的上下界均保留。两访上界只需用 \(G_{H,c}\le G_c\)。具体地，在第一条盒内原奇路径的 \(cR\) 个径向层各取一点，均匀概率权的 \(G_{H,c}\) 能量至多 \(Cl_R/R\)。独立增广的第二条腿在各点的一访概率至少 \(c h_R\)，两访概率至多 \(C h_R G_{H,c}(x,y)\)。二阶矩与有限图的单侧比较给原两电流相遇率至少 \(cR h_R/l_R\)。四个体窗求和所得两条跨腿总权与 \(V_R^2\) 同阶，给出 (13) 第一项。[自由盒镜像比较的原证明，式 (39)–(54)](https://arxiv.org/html/2011.02814#S3) · [有限图相遇比较与单壳能量，式 (3)、(60)](../../critical-3d-ising-non-gaussian-tangent/work/ope-current.md)

第二项由真实盒内的热斜率给出。在方差调温的 \([\tilde b_1,\tilde b_2]\)，有限图的磁源–键能估计给

\[
 0\le v_b'=\operatorname{Cov}_{H,b}(Y^2,E)
 \le C\sqrt{d_H(b)}\left[\sum_{x,y\in H}G_{H,b}(x,y)^2\right]^{1/2}
 \le C\sqrt{d R^3 B^c_{C_1 R}} .
\]

这里用的是该估计耗尽前的形式，有限图实际方差与其自归一四点缺口恰合为 \(\sqrt{d_H(b)}\)，并用 \(d_H(b)\le d\)。常数对 \(\tilde b_1\ge\beta_c/2\) 一致，这一条件由 \(\chi(\tilde b_1)\ge c\chi_R\) 保证。积分左端是 \(1/4\)，再代入 \(\tilde w\le C B_R^c/\chi_R\)，就有 \(d\ge c\chi_R^2/[R^3(B^c_{C_1R})^3]\)，即 (13) 第二项。[有限图热斜率，式 (U7) 前的推导](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-energy-spectrum.md)

现按同一盒子的四阶读数选 \(b'_1,b'_2\)，使 \(d_H(b'_1)=d/4,d_H(b'_2)=d/2\)。高温初值 \(2\sum a_i^4\) 相对 (13) 趋零，故两端严格亚临界。置 \(w'=b'_2-b'_1\)。由 \(\chi(b'_1)\ge c\sqrt d\,\chi_R\) 及 (11) 后的单尺度热积分，

\[
 w'\le C\frac{a_R l_R}{\sqrt d\,R^{3/2}} .
\]

将 (7)–(8) 用于这两个温度和固定 \(K_0\)，有符号尾面积至少 \(d/8\)，只要 \(T\le c d\sqrt{\chi_R}/[w'R^{3/2}]\)。这个时间上界至少为 \(c d^{3/2}R^{3/4}/(\sqrt{a_R}\,l_R)\)。代入 (13) 的两项，分别得到 \(c a_R l_R^{-5/2}\)、\(c R^{3/4}a_R^{-13/2}l_R^{-11/2}\)，取权 \(13/15,2/15\) 的几何平均即可消去 \(a_R\)。同样 \(d/w'\ge c d^{3/2}R^{3/2}/(a_R l_R)\)，代入 (13) 后的两个下界为 \(c\sqrt{a_R} R^{3/4}l_R^{-5/2}\)、\(cR^{3/2}a_R^{-7}l_R^{-11/2}\)，此时权取 \(14/15,1/15\)。结论是在这列原自由盒，对每个指定时滞均有一个真实温度 \(b\in[b'_1,b'_2]\) 满足

\[
 \boxed{\quad
 -\operatorname{Cov}_{H,b}(E,P_T^bH_{4,b}(Y))
     \ge cR^{4/5}[\log(2+R)]^{-27/10},\qquad
 0\le T\le c R^{1/10}[\log(2+R)]^{-29/10}.
 \quad}                                                                 \tag{14}
\]

两端趋于 \(\beta_c\)，例如 (13) 第二项给 \(\sqrt d\,\chi_R\ge cR^{3/2}/(a_R l_R^{3/2})\)，而 \(a_R\le C R^{1/2}\)。该温区内的积分下界为 \(d/8\ge cR^{-2/5}l_R^{-7/5}\)，在 (13) 中分别取权 \(4/5,1/5\) 即得。式 (14) 的增长利用了温区缩小，仍缺一条能把积分本身从下控制为固定正量的原动力学估计。
