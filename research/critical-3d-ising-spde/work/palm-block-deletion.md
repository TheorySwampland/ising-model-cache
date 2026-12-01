# 整根自由删除的格块重接

2026-11-30，作者推导。将整份源根按均匀随机相位的 \(L\) 方格切开，保留各块与物理余域间的全部原键。这样重建原 Binder 半缺口的误差至多为 \(C J_R/L\)，其中 \(J_R=\chi_R^2/R^3\)。已知 \(J_R=o(R)\)，故在全部尺度可取 \(L=o(R)\) 并使误差趋零。在 \(5-\sqrt{13}<p_*<3/2\) 的严格记录上，即使 Binder 本身趋零，也可做到相对误差趋零。各块的全部外部偶热响应在同一个非负和中计费。用满强度的分离端口还得到增长规模的逐项界。这里一个端口是一条由块内连到自由余域的原最近邻键。

## 在同一次删除中接回不交块

有限自由图 \(\Lambda\) 上置 \(Y=a\cdot\sigma,\ a\ge0,\ \langle Y^2\rangle=1\)。写 \(G=G_\Lambda\)、\(F=Ga\)、\(d=-\kappa_4(Y)\)。按 \(a_i a_jG_{ij}\) 抽两根，取 \(i\triangle j,\varnothing\) 两份电流之并中含第一根的整个顶点分量 \(C\)，记 \(D=\Lambda\setminus C,\ Y_D=a|_D\cdot\sigma,\ F^D_u=\langle Y_D\sigma_u\rangle_D\)。整根自由删除的费用为

\[
 \ell(C)=1-\langle Y_D^2\rangle_D,\qquad E_C\ell(C)=d/2.                \tag{1}
\]

零端口邻域给该费用一个标量平衡扩散测量。在平滑模型中把所有 \(i\in C\) 的模长置于全体边端口均为零的区间，外部符号律就是自由 \(D\)。锐游程模型的模长独立于符号，在同样条件下外部仍服从完整格点的边际。在锐模型用 \(Y\) 读全源，或在两模型都用 \(Y_D\) 并补上源端点的费用，即得 (1) 的比较。这里先选独立电流根，再对每个给定 \(C\) 做平衡条件测量。各条件事件的自然发生概率不进入根的平均。[源根删除恒等式 (3)](source-geometry.md) · [平滑端口](scalar-spin-diffusion.md) · [游程钟](scalar-excursion-clock.md)

逐个固定 \(C\)。从 \(C\) 内取不交非空顶点集 \(B_1,\ldots,B_m\)，可以取 \(C\) 与不同格盒的交。对每个 \(B=B_j\) 取真实端口族 \(P_j=\{e=(x_e,u_e): x_e\in B,\ u_e\in D\}\) 的任一子集。在 \(B\) 内保留所有诱导边和原耦合。置 \(H_0=D\)，依次把自由 \(B_j\) 用所选端口接到 \(H_{j-1}\)，得到 \(H_j\)。端口的高温参数任取 \(0\le t_e\le\tanh J_e\)，源始终是 \(Y_D\)。令 \(\sigma_{u_A}=\prod_{e\in A}\sigma_{u_e}\)，以及 \(G_B(x_A)=\langle\prod_{e\in A}\sigma_{x_e}\rangle_B\)，重合标记按自旋乘法处理。每一步精确满足

\[
 \begin{aligned}
 Z_j&=\sum_{A\subset P_j}t_A\,G_{B_j}(x_A)\,G_{H_{j-1}}(u_A),
       \qquad t_A=\prod_{e\in A}t_e,\\
 \langle Y_D^2\rangle_{H_j}-\langle Y_D^2\rangle_{H_{j-1}}
 &=Z_j^{-1}\sum_{\substack{A\subset P_j\\|A|\ge2\ {\rm even}}}
       t_A G_{B_j}(x_A)\operatorname{Cov}_{H_{j-1}}
                         (Y_D^2,\sigma_{u_A}).                          \tag{2}
 \end{aligned}
\]

这来自在两侧独立自由自旋上展开 \(\prod_e(1+t_e\sigma_{x_e}\sigma_{u_e})\)。GKS 使分子各项非负。若所有块均有 \(Z_j\le M\)，则把 (2) 中**全部分子**跨块相加，结果至多为 \(M\ell(C)\)。因为 \(H_m\) 的边和源均受完整图支配。块之间遗漏的边可在最后接回，仍只会增加源方差。可按根形选端口、分块及顺序，或取不同边长的两两不交盒。

写 \(K_{uv}=-\kappa_\Lambda(Y,Y,\sigma_u,\sigma_v)\)，有无需知道中间图的二端口下界

\[
 \ell(C)\ \ge\ {1\over M}
 \sum_j\sum_{\{e,f\}\subset P_j}
 t_e t_f\,G_{B_j}(x_e,x_f)
     [2F^D_{u_e}F^D_{u_f}-K_{u_eu_f}]_+.                              \tag{3}
\]

这是因为 \(T^H_{uv}=\operatorname{Cov}_H(Y_D^2,\sigma_u\sigma_v)
=2F^H_uF^H_v+\kappa_H(Y_D,Y_D,\sigma_u,\sigma_v)\)。GKS 给 \(F^H\ge F^D\) 及 \(T^H\ge0\)。零场负四点截断逐键非减，再用 \(0\le a|_D\le a\)，给 \(-\kappa_H(Y_D,Y_D,\sigma_u,\sigma_v)\le K_{uv}\)。端口外端相同也适用，此时方括号为零。[Camia–Jiang–Newman 的逐键定理](https://arxiv.org/abs/2207.12247) · [原作者勘误及修复的证明](https://arxiv.org/abs/2611.09151)

## 所有满强度界面边的有限块重建

在三维临界最近邻图上，另抽 \(U\) 在 \(\{0,\ldots,L-1\}^3\) 中均匀，与 \(C\) 独立。用相位 \(U\) 的整格 \(L\) 方盒取出全部 \(B_j=C\cap Q_j\) 并恢复它们到 \(D\) 的**所有原始界面边**。所得 \(H_{L,U}(C)\) 与完整图只相差两端都在 \(C\)、却横跨不同盒的一格键。给定共同外部自旋，各个内块条件独立。用同一组原源系数定义实测量

\[
 \mathcal B_L(C,U)=\langle Y^2\rangle_{H_{L,U}(C)}-
                          \langle Y_D^2\rangle_D .
\]

其源端点部分 \(\langle Y^2-Y_D^2\rangle_{H_{L,U}(C)}\ge0\) 可另保留，余下就是 (2) 在全部真正界面键上的精确正和，含各自实际的 \(Z_j^{-1}\)。写 \(h=\chi_R/R^3,\ J_R=R^3h^2,\ S_R=\chi_R/R^2\)。对任何相位边长整数 \(L\ge1\)，固定原探针形状，足够大的自由盒上一致有

\[
 0\le {d\over2}-E_{C,U}\mathcal B_L(C,U)
 \le {C\over L}\sum_x F_x^4\le C_\varphi {J_R\over L}.                \tag{3a}
\]

直接恢复遗漏边 \(e=xy\) 时，其方差导数是 \(\operatorname{Cov}(Y^2,\sigma_x\sigma_y)\)，介于零与 \(2F_xF_y\) 之间。这只用当前图的 Lebowitz 不等式及两条腿的 GKS 单调性。每条最近邻边横跨方格缝的相位概率恰为 \(1/L\)，与同一边两端在原 \(C\) 中的事件独立。实际两访界给 \(\Pr(x,y\in C)\le 2G(x,y)F_xF_y\)。将导数在长度 \(\beta_c\) 的边耦合上积分，加总，再用有界度即得第一上界。[源根的一访、两访 (3)](deletion-capacity.md)

为处理所有远离磁源的边，有限盒二点从上受到无限自由态支配。先取盒足够大，使其原方差与无限体积归一可比。固定形状的近区源腿有 \(\sup_x F_x\le C_\varphi\sqrt h\) 且 \(\sum a_x\le C_\varphi/\sqrt h\)。对 \(r\ge R\)，滑动红外与 MMS 给 \(G(z)\le C S_R/r\) 于 \(|z|_\infty=r\)。所以在探针中心外的大半径处 \(F_x\le C\sqrt h\,R/|x|_\infty\)。这个上盖的四次方在三维可和，其全格和至多为 \(C R^3h^2\)，得 (3a) 最后一项。各 \(R\) 可以先取自由盒穷竭。[全尺度滑动红外与二点尺度 (3)](coulomb-rate.md) · [原探针腿的一致上盖](sequential-bond.md)

由于 \(J_R=R S_R^2\) 且 \(S_R\to0\)，取 \(L=\lceil\sqrt{R(1+J_R)}\rceil\) 对全部大尺度都有 \(L/R\to0\) 及 (3a) 的 \(o(1)\) 误差。若 \(S_R^2=o(d)\)，取 \(L=\lceil\sqrt{R(1+J_R/d)}\rceil\) 还给 \(o(d)\) 误差。已有严格记录的稀格匹配下界 \(d\log(e/d)\ge c_p h^{\gamma(p)}\)，其中 \(\gamma(p)=3p/(6+p)\)。由 \(p_*\) 的定义，逐个固定 \(a<p_*\)，充分远处轴向二点至多 \(r^{-a}\)，MMS 求和给 \(h\le C_aR^{-a}\) 于这里的 \(1<p_*<3/2\) 分支。稀格下界蕴含 \(d\ge c_p h^{\gamma(p)}/\log(e/h)\)。因此 \(S_R^2/d\le C R^2 h^{2-\gamma(p)}\log(e/h)\to0\)，只须可选 \(a<p_*<p<3/2\) 且 \(a(2-\gamma(p))>2\)。这在 \(p_*>5-\sqrt{13}\) 时成立，由 \(x(2-3x/(6+x))>2\) 解出。遂在这些严格记录上获得真正 Binder 的相对重建。这一结论仍把实际穿孔余域作为各块共有的外部。[去配对背景的硬格资料及原 Binder 下界](overlap-sparse-matching.md)

## 同块不同端口的归一费用

有两种可直接计算的 \(M\)。先给端口任意权重 \(w_e\ge0\)，至少一枚非零，置

\[
 I_B=\sum_{e,f}w_e w_fG_B(x_e,x_f)G_\Lambda(u_e,u_f),\qquad
 t_e=\delta w_e/\sqrt{I_B}.                                             \tag{4}
\]

在均匀物理键上固定 \(0<\delta<1\) 且 \(\delta\le\tanh\beta_c\)，就有 \(t_e\le\tanh\beta_c\)，并且 \(Z_j\le \exp[\delta^2/(2(1-\delta^2))]\)。确实零场 Ising 偶矩受同协方差的 Wick 配对支配。展开 \(Z_j\) 后用两侧独立高斯的 \(\exp(\sum_e t_e X_e U_e)\) 矩作上盖，其系数非负。将两端重复标记作为协方差矩阵中重复的行列，令 \(A_{ef}=G_B(x_e,x_f)\)、\(B_{ef}=G_{H_{j-1}}(u_e,u_f)\)、\(T=\operatorname{diag}(t_e)\)。高斯期望为 \(\det(I-LL^\mathsf{T})^{-1/2}\)，其中 \(L=A^{1/2}TB^{1/2}\)，\(\|L\|_{\rm HS}^2\le\delta^2\) 给出所称常数。因此 (3) 可对每个块分别优化非负 \(w\) 的二次商，且不需稀薄整根。[原双层高斯行列式比较](vertical-gaussian.md)

满强度重接的改善要保留同一边在乘积中只出现一次。令 \(A^0,B^0\) 为零对角对称矩阵，异项分别是
\(\sqrt{t_et_f}\,G_B(x_e,x_f)\) 和 \(\sqrt{t_et_f}\,G_{H_{j-1}}(u_e,u_f)\)。有

\[
 Z_j\le\exp\!\left[\sum_{k\ge1}{\operatorname{tr}((A^0B^0)^k)\over 2k}\right].
                                                                         \tag{5}
\]

对 (2) 第一行的每个边子集，块内和外部各选一组 Wick 配对。两种颜色的配对在同一批互异边标签上组成不交交替圈。长二的圈是在两侧都配同一对不同的标签。按选定首标签先走块内配对，一个长 \(2k\) 的简单有色圈恰有 \(2k\) 种有根编码。其总权不超过 (5) 相应迹项。所有不交不同圈的乘积和受所有圈权之和的指数支配。这个计数允许多个端口共用格点，各端口标签仍不同。特别地，若 \(A^0,B^0\) 逐项受非负对称 \(Q\) 支配，且 \(\|Q\|_{\rm HS}\le q<1\)，则 \(M=\exp[q^2/(2(1-q^2))]\) 可同时用于 (2) 和 (3)。这是由 \(\operatorname{tr}Q^{2k}\le \|Q\|_{\rm HS}^2\|Q\|^{2k-2}\) 得到的。式 (5) 的交替圈去回弹来自本批平行推导。

现取边长 \(L\) 的三维格盒，\(B=C\cap{\rm box}\)，在所选端口的内端间要求 \(\ell^\infty\) 距离至少 \(s\ge4\)，取 \(t_e=\tanh\beta_c\)。设二点在异点的径向上包络为 \(g(r)\)，盒内和外域的自由两点均受原格两点支配。取 \(Q_{ef}=\tanh\beta_c\,g((|x_e-x_f|_\infty-2)\vee1)\) 于异项。每枚端点在距离 \([ks,(k+1)s)\) 内至多见到 \(C(k+1)^2\) 端点，端口总数至多 \(C(L/s)^3\)（\(4\le s\le L\)）。普通空间红外上盖 \(g(r)\le C/r\) 遂给 \(\|Q\|_{\rm HS}^2\le C L^4/s^6\)。以下为三组保证 \(M\le C\) 的间距；取足够大的固定 \(K\)，并作整数舍入：

\[
 \begin{array}{c|c|c}
 \text{适用的二点上盖} & s\text{ 的下界} & \text{相应规则网中可容端口数的量级}\\ \hline
 C/r & K L^{2/3} & L\\
 C/[r(\log(2+r))^\epsilon] &
 K L^{2/3}(\log(2+L))^{-\epsilon/3} & L(\log(2+L))^\epsilon\\
 C h_R(R/r)^p,\ 1<p<3/2 & K L[ h_R(R/L)^p]^{1/3}
                                    & [h_R(R/L)^p]^{-1}
 \end{array}                                                             \tag{6}
\]

末行取盒在严格记录的包络范围内，并取 \(s\ge4\)，右列相应截在格点总数。若指定间距超过 \(L\)，该行不提供非平凡点对。第二行的间距是 \(L\) 的正幂，故每个异项的对数至少为 \(c\log L\)。末行的平方行和用 \(\sum_{k\le CL/s} k^{2-2p}\le C_p(L/s)^{3-2p}\)。右列是包络容许的几何数目，实际端口位置由真根决定。一个子格平移上也可在相距至少 \(s\) 的格胞中自适应选真实跨边。[全尺度空间对数红外上盖 (9)](coulomb-rate.md) · [严格记录包络](response-intersection.md)

取原源正平台的窗 \(W\)，其中 \(F_u\asymp\sqrt h,\ h=\chi_R/R^3\)。对 \(0<b<1\)，只数外端在窗中、满足 \(F^D_u\ge bF_u,\ F^D_v\ge bF_v,\ K_{uv}\le b^2F_uF_v\) 的无序边对，称其集合为 \(\mathcal A_j\)。由 (1)、(3)、(6)，任意上述实测分块同时满足

\[
 h\, E_C\!\sum_j\sum_{\{e,f\}\in\mathcal A_j}G_{B_j}(x_e,x_f)
      \le C_b d.                                                         \tag{7}
\]

可在同一格点分量上先优化所有满足间距的不交盒和端口再取平均。由于 \(E_C|C\cap W|=\sum_{u\in W} F_u^2\asymp\chi_R\)，(7) 的双端口质量除以平均根格点数至多为 \(C_b d/J_R\)，\(J_R=\chi_R^2/R^3\)。故若实测接通的上述质量达到 \(c/h\)，无界尺度即有原 Binder 的正下界。缺口在于端口偏向同一根的边界，尚无定理保证其外腿存活、内块两点在增大分离上都有足够质量。对均匀距离点对的截断平均无法替代这份加权实测。

这一约束还覆盖增长块在实磁场下的全部偶热读数。给 \(H_0,\ldots,H_m\) 加同一 \(sY_D,\ s\ge0\)，使各 \(B_j\) 的新内点始终没有直接外源。写 \(Z_j(s)\) 为 (2) 第一行把外域换作实场态后的值，以及 \(M_H(s)=\langle e^{sY_D}\rangle_H\)。于是

\[
 \Delta_j(s)=\log{Z_j(s)\over Z_j(0)}
 =\log {M_{H_j}(s)\over M_{H_{j-1}}(s)},\qquad
 \sum_j\Delta_j(s)\le \tfrac12s^2 e^{d s^4/24}\ell(C).                \tag{7a}
\]

沿原边的每次耦合恢复积分即可得上界。每条键的 \(\partial_{J_e}\log M\) 是实场减零场的键均值，至多为 \(\tfrac12s^2 e^{d s^4/24}\partial_{J_e}\langle Y_D^2\rangle\)。源没有伸入新加的孤立块，故加入这些自由内点自身的 \(M\) 比为一。GKS 给每个偶 Walsh 矩在正场下的增量非负。因此 \(Z_j(s)-Z_j(0)\) 的确是 (2) 所有偶集合上，以 \(t_A G_{B_j}(x_A)\) 加权的实场矩增量之和。[单键的实场积分与单星 Palm 结论 (1)、(4)](palm-thermal-saturation.md)

在 (6) 的增长块上 \(Z_j(0)\le M\) 一致，令 \(s=d^{-1/4}\)、\(b_*=\max_\nu b_\nu\le\sqrt{d/12}\)，其中 \(b_\nu\) 是 \(\langle e^{sY}\rangle=\prod_\nu(1+b_\nu s^2)\) 的 Lee–Yang 系数。完整源根删域矩给 \(E\ell(C)^k\le (2k+1)k!\,d\,b_*^{k-1}/6\)。设 \(\lambda=\tfrac12d^{-1/2}e^{1/24}\)，则 \(\lambda b_*<1/2\)。由 \(\sum_j(e^{\Delta_j}-1)\le e^{\sum_j\Delta_j}-1\) 和指数级数得到

\[
 E_C\sum_j[Z_j(d^{-1/4})-Z_j(0)]
 \le M E_C(e^{\lambda\ell(C)}-1)\le C M\sqrt d .                     \tag{7b}
\]

故在这一级增强实场下，跨整根的**全部**加权偶读数增量仍趋零，端口数可以遵循 (6) 增长。对于任意固定 \(t>0,\ s=t d^{-1/4}\)，由 (7a) 及 \(\min(1,e^x-1)\le 2x\)（\(x\ge0\)），对总增量先与一取小同样有 \(O_{t,M}(\sqrt d)\) 期望界。[完整删域矩 CD14](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/current-deletion-flow.md) · [与单电流星形矩的区别 (2)–(4)](native-star.md)

## 恢复全部临界边时的几何限制

对任意固定被删块 \(B\)，接回所有原边后外域的精确附加作用为

\[
 W_B(s)=\log E_B\exp\!\left[\sum_{e=(x,u)}J_e s_u\sigma_x\right],
 \qquad -1\le s_u\le1.
\]

FKG 和任意外场下二点截断的零场上盖给

\[
 0\le\partial_{s_u}\partial_{s_v}W_B(s)
   \le\sum_{e=(x,u),\,f=(y,v)} J_e J_f G_B(x,y).                      \tag{8}
\]

因此固定一枚外端 \(u\)，同时翻转距 \(u\) 至少 \(r\) 的任意一批外部符号，\(W_B(s_u=+)-W_B(s_u=-)\) 的变化至多为 (8) 右端在这些 \(v\) 上的总和乘四。当前其余所有临界边和任意背景符号都已包括在内。[Ding–Song–Sun，推论 1.3](https://arxiv.org/abs/2107.09243)

设 \(B\) 的诱导图内每个格点至少缺一个最近邻。则最大度至多五，且在真实 \(\beta_c\) 下 \(4t_c<1,\ t_c=\tanh\beta_c\)。Fisher 高温路径界 \(G_B(x,y)\le\sum_{\omega:x\to y\ {\rm self\!-\!avoiding}}t_c^{|\omega|}\) 可直接由奇边图选一条自避路、再以完整偶图配分和上盖余图总权得到。从每个 \(x\) 出发的长 \(n\) 自避路至多 \(5\cdot4^{n-1}\)。每个终点至多对应六枚外接边，于是在所有 \(s\) 和体积上一致有

\[
 \sup_u\sum_{v:\,|u-v|_\infty\ge r}
         \sup_s|\partial_{s_u}\partial_{s_v}W_B(s)|
       \le C e^{-c r}.                                                  \tag{9}
\]

经典 Fröhlich–Simon–Spencer 上界 \(\beta_c\le0.25274<\operatorname{arctanh}(1/4)\) 已足够。更一般地，若从所考察内端出发的每条长度 \(n\ge r-2\) 自避路，在其中间格点至多有 \(\alpha n\) 个在 \(B\) 内六邻全齐，则 (9) 对这一端成立，只须 \(4t_c(5/4)^\alpha<1\)。确实按均匀非回头邻边行走，一条合资格自避路的概率至少是 \(1/[6\cdot4^{n-1}(5/4)^{\alpha n}]\)；遇死端的概率丢弃。对固定 \(n\) 求和即给长路计数。按 Qiu 的近期预印本定理 1.1 所报上界 \(\beta_c<0.229392\)，可具体取 \(\alpha=2/5\)，对应几何比小于 \(0.987\)。前一个最大度五的结论独立于新预印本。[经典红外界](https://doi.org/10.1007/BF01608557) · [Qiu，临界逆温区间、经典归一及 Fisher 路径界](https://arxiv.org/abs/2611.31872)

若 (9) 对块的一切外端成立，将边界自旋从全正按固定次序改为所给符号，\(W_B-W_B(+)\) 是每次单格翻转费用之和。每一步把距离大于 \(r\) 的先前符号暂置正，(9) 使误差至多 \(C e^{-cr}\)。所得作用中每一项只依赖于以相应外端为中心的 \(r\) 邻域，总作用的一致误差至多 \(C|\partial_V B|e^{-cr}\)，其中 \(\partial_VB\) 为外部端点集。故端点数为 \(N\) 的薄块即使完全接回，给定任意其余外部作用，取 \(r\gg\log(2+N)\) 后外部 Gibbs 律与上述局域作用所给律的总变差趋零。

## 真实整根有效作用的对数半径

在真实的源混合双电流律下，本批的另一项结果给任意固定源端、包括闭合根与自由盒边界的统一估计

\[
 E_C\big[\mathbf1_{\{x,y\in C\}}G_{\Lambda[C]}(x,y)\big]
        \le A_0e^{-b_0|x-y|_\infty}.                                  \tag{10}
\]

记方括号中的随机核为 \(g_C(x,y)\)。以下应用 (10) 于完整的强耦合对数作用，亦使各项系数可由局部内块本身计算。[真根内部次临界比较 (1)、(6)](palm-root-screen.md)

给定 \(C\) 和外部自旋 \(\tau\in\{\pm1\}^D\)，设 \(W_C(\tau)\) 是 (8) 之前定义的精确作用。可在内区先加任意固定实磁场，以下核的上盖仍是零场 \(g_C\)。固定有限测量窗 \(W\) 及格点次序，把 \(D\cap W\) 的自旋从全正逐个改成 \(\tau\)，域外 \(D\setminus W\) 原本保持给定的 \(\tau\)。每次更新到 \(u\) 时，构造一个只读 \(\tau|_{Q_r(u)}\) 及 \(C\) 在 \(Q_{2r+1}(u)\) 内形状的函数 \(\psi_{u,C}^{(r)}\)。把距 \(u\) 大于 \(r\) 的外部符号先置正，近处保持此步应有的值。只在自由内块 \(C\cap Q_{2r}(u)\) 上计算该步从 \(+\) 到 \(\tau_u\) 的两个场的对数配分函数之差，保留这只内块到真正 \(D\) 的全部原端口；对 \(u\in C\) 或没有端口时取零。于是

\[
 \begin{split}
 E_C\sup_\tau
 \left|W_C(\tau)-W_C(+_{D\cap W},\tau_{D\setminus W})
             -\sum_{u\in W}\psi_{u,C}^{(r)}(\tau)\right|
 \le C |W|(1+r)^2e^{-br}.                                               \tag{11}
 \end{split}
\]

每步的第一项误差是暂置正的远符号。由 (8) 以两次场积分，其一致上界为 \(C\sum_{x\sim u}\sum_{|x-y|_\infty\ge r-2}g_C(x,y)\)。第二项来自截去内块以外的物理根。为此在改变 \(s_u\) 的整个区间上给定 \(C\setminus Q_{2r}(u)\) 的内部自旋。真正内块条件律只比相同自由内块多一组位于内壳、绝对值至多 \(6\beta_c\) 的单点场。沿这些场积分，Ding–Song–Sun 将每枚 \(x\sim u\) 上的条件磁化改变量上盖为 \(6\beta_c\sum_{y\ \mathrm{内壳}}G_{C\cap Q_{2r}(u)}(x,y)\)，以 GKS 再上盖为相应 \(g_C\) 之和。对任何外部条件均成立，可以先平均内部的条件构形，再沿 \(s_u\) 积分。两项都由 (10) 按 \(y\) 的球壳计数支付，在所有 \(u\in W\) 求和即证 (11)。局部函数所用的 \(Q_{2r+1}\) 容许辨别一个内端的相邻顶点是 \(D\) 还是内块外的 \(C\)。

把 \(\sum\psi\) 作为自由余域在 \(D\cap W\) 的附加作用，可逼近**给定全部 \(D\setminus W\) 符号**的真实外部条件律。若一致作用误差为 \(\delta\)，两归一化条件密度之比在 \([e^{-2\delta},e^{2\delta}]\) 内，总变差至多 \(\min(1,e^{2\delta}-1)\le C\delta\)。所以 (11) 也上盖先对窗外条件取上确界、再取根平均的总变差，只花固定常数。这保留了所有阶偶作用和全部物理界面键。

对题面本身可把窗取为整只有限自由盒 \(\Lambda=Q_H\)。用盒内方差一的原源。真正源端项为

\[
 A_C=\langle Y^2-Y_D^2\rangle_\Lambda
       =2\sum_{x\in C}a_x F_x-\sum_{x,y\in C}a_xa_yG_\Lambda(x,y).
\]

令 \(\nu_C^{(r)}\) 为自由 \(D\) 律乘上 (11) 的局部作用之指数再归一化。在零场还可把作用与全体符号翻转后的作用平均，以保持精确的全局对称性和同一个误差界。由 (1)、(11) 及 \(\|a\|_1^2\le|\operatorname{supp}a|\sum a_i^2\le C_\varphi R^3\)，有

\[
 \left|{d_{R,H}\over2}-
 E_C\big[A_C+\nu_C^{(r)}(Y_D^2)-\langle Y_D^2\rangle_D\big]\right|
 \ \le C_\varphi R^3 H^3(1+r)^2 e^{-br}.                              \tag{12}
\]

可对每个指定 \(k>0\) 先取 \(H=\lceil R^{k+2}\rceil\)，再取 \(r=\lceil K_k\log(2+R)\rceil\)，使 (12) 连同自由盒换回无限体积的误差为 \(O_\varphi(R^{-k})\)（常数可依 \(k\)）。对于后一步，先用无限态方差一的源，盒内方差 \(v_H\) 满足 \(0\le1-v_H\le C_\varphi R/H\)。逐键负四点截断单调与原四阶矩的 GKS 单调给

\[
 0\le d_R-v_H^2d_{R,H}\le3(1-v_H^2).
\]

盒内自身的归一缺口至多为二，故 \(|d_R-d_{R,H}|=O(R/H)\)。选 \(k>3\) 时重复源下界 \(d_R\ge 2/|\operatorname{supp}a|\) 使上述误差相对于题面缺口也趋零。[全尺度自由盒方差镜像估计 (1)](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md) · [重复源下界](response-intersection.md)

这里的可局域化对象是**恢复根之后相对于自由余域的整份附加作用**。式 (12) 保留共同自由余域中的联合热平均、原两点的源端项以及原根抽样。局部对数配分函数差可以有符号，不交块的正项重建及其代价仍由 (2)、(3a) 给出。因而三维问题还需证明近邻外部接触经过该共同外域传递后，能留下尺度一致的 Binder 缺口。
