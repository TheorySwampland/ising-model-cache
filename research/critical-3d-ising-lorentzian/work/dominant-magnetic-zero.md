# 承担四阶份额的首磁零点与实际删孔的实场费用

设 \(q(R)=G(Re_1)=R^{-p}\ell(R)\)、\(1<p<3/2\)，在精确临界无限自由态写 \(h=q(R)\)、\(F=\sum_x a_x\sigma_x\)，其中 \(a_x=F_0(x/R)/(R^3\sqrt h)\)，\(F_0\) 是固定正宽光滑包络。\(V=E F^2\asymp1\)、\(\delta=-\kappa_4(F)/2\to0\)。下文可用固定倍数可比的其他宽包络作为 \(\delta\) 的定义。宏观格臂若承担[双标记跳积 (11)–(13)](double-tag-vacuum-jump.md#保留宏观格臂所需的一对磁零点)的正首阶份额，则在同一条实际尺度子列上

\[
 \delta=R^{-o(1)},\qquad
 d:=\min\{s>0:E e^{isF}=0\},\qquad d^{-4}\asymp\delta . \tag{1}
\]

这一分支给出几项有限几何要求。首零点对格上源权的导数必须分布在正比例体积上，完全删除 \(o(d/\sqrt h)\) 条实际近邻键也只会使其相对位置改变 \(o(1)\)。以首零点处的余图特征函数平方重加权一条真实带源分量后，其两端精确独立，且均以上述空间分布选取。即使在整个中性孔周围留出 \(R^{p/2+o(1)}\) 格的无源领圈，实际删去该孔仍须以正的普通长臂钟质量造成常数级的正实场压强损失。

## 置正一枚格点后的严格无零性

在任意 \(\beta>0\) 的连通最近邻模型中，对有限支撑的任意实数 \(\theta_y\) 和任一格点 \(x\)，有

\[
 E\!\left[{\bf1}_{\sigma_x=+}\exp\!\left(i\sum_y\theta_y\sigma_y\right)\right]\ne0. \tag{2}
\]

先取一组非空有限正钉 \(S\)。条件于全组置正，删去 \(S\) 后的铁磁 Ising 规格在每个邻居 \(v\) 处有真实场 \(b_v=\beta\,\#\{w\in S:w\sim v\}>0\)。假设对应的带相位柱期望为零。在一枚邻居 \(v\) 处另乘 \(e^{(z-b_v)\sigma_v}\)。对 \(\operatorname{Re}z>0\)，所得整函数若有零点便恒零。确实，在有限自由外盒将其他未钉格点的总场实部均加 \(\epsilon>0\)，多变量 Lee–Yang 定理给开半平面无零。先让 \(\epsilon\downarrow0\)，再耗尽自由盒，连续两次 Hurwitz 二择仍然成立。第二次极限可直接看原自旋有限边缘的有界指数和，紧集一致收敛。原先的零值位于 \(z=b_v>0\)，故该函数恒零。沿正实轴将 \(z\to+\infty\) 并乘回 \(e^{-z}\)，说明再将 \(v\) 置正的柱期望也为零。沿连接 \(x\) 与全部非零 \(\theta_y\) 的有限树逐点重复，最后得到一个非零相位乘正概率的有限柱事件，矛盾。[多变量 Lee–Yang 定理](https://arxiv.org/abs/1205.6643)

令 \(Z(z)=E e^{zF}\)、\(b_x(z)=E[\sigma_xe^{zF}]\)。在 \(Z(iy)=0\) 时，(2) 给 \(b_x(iy)=2E[{\bf1}_{\sigma_x=+}e^{iyF}]\ne0\)。另一方面，\(b_x/Z\) 在右半平面实部非负，其虚轴极点皆一阶且留数非负。因此 \(Z\) 的所有零点均为单根，且每个格点 \(x\) 在每个正零点 \(iy_j\) 有严格正留数

\[
 \rho_{x,j}=\frac{b_x(iy_j)}{Z'(iy_j)}>0,\qquad
 \sum_xa_x\rho_{x,j}=1. \tag{3}
\]

第二式用 \(Z'=\sum_xa_x b_x\)。这里有限支撑可以不连通，投影后的权重可以不公度。对有限连通图的均匀场，Lee–Yang 零点的单性已有多变量多项式证明。(2) 直接在原无限态的有限支撑上保住严格性。[Sinclair–Srivastava，有限图的导数无零定理](https://arxiv.org/abs/1211.2376) · [局部正实函数及极点的证明 MR6–MR12](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md)

## 撤去局部磁源的有限代价

记 \(\pi_x=a_x\rho_{x,1}\)。混合正谱与原四点单尖端估计给

\[
 12d^{-4}\rho_{x,1}\le-\kappa_4(\sigma_x,F,F,F)
                         \le C\sqrt h\,\delta,\qquad x\in\operatorname{supp}a . \tag{4}
\]

后一估计用共同平移将尖端平均成体源，另三份平移源用固定宽包络上盖。紧窗和包络的常数独立于 \(R\)。由 (1) 得 \(\pi_x\le C/R^3\)，由 (3) 得 \(\sum_x\pi_x=1\)。故可在任意预定的有限枚数 \(k\) 个两两正宏观分离的固定小区中，使各区沿一条进一步子列均读到正下界的首极点留数。具体地，取 \(\sum_x\pi_x\delta_{x/R}\) 的弱聚点，它有有界 Lebesgue 密度和总质量一，从其支撑选 \(k\) 个不同密度点，以互不相交小球内的光滑 \(0\le g_i\le1\) 支撑它们。局部磁化 \(\sum_xa_x g_i(x/R)\sigma_x\) 的首极点留数为 \(\sum_x\pi_x g_i(x/R)\)。[原四点单尖端的平移上盖](connected-current-response.md#一枚实际条件格点的质量)

这项局域限制也容许**完整撤去**若干源系数。给格点集合 \(B\) 写 \(g_x=a_x{\bf1}_{x\in B}\)，并令 \(y(s)\) 是正源 \(F_s=F-\sum_x(1-s)g_x\sigma_x\) 的首零点高度，\(0\le s\le1\)。若余源非空，(2)–(3) 及隐函数定理给每个 \(s\) 处的单根延拓。实正源的零点留在虚轴，首根不能越过另一根。由 \(\partial_s Z_s(z)=z E[(\sum_xg_x\sigma_x)e^{zF_s}]\) 得

\[
 \frac{d}{ds}\log y(s)=-\rho_{g,1}^{(s)},\qquad
 0\le\frac{d}{ds}y(s)^{-4}
       \le -\tfrac13\kappa_4\!\left(\sum_xg_x\sigma_x,F_s,F_s,F_s\right).
\]

对后三槽使用逐点非负的负四阶核，以 \(F\) 上盖 \(F_s\)，再用 (4) 的尖端上界。积分得

\[
 0\le d^{-4}-y(0)^{-4}\le C\delta\,\frac{|B\cap\operatorname{supp}a|}{R^3}. \tag{5}
\]

余源全空时可取 \(y(0)=\infty\)，由 \(s\downarrow0\) 作极限。故在 (1) 支上，任意次体积格点集上撤尽磁场，首零点的相对改变趋零。该不等式逐集合成立，也可在取得任意随机几何后应用。此处磁场系数改变，格点及其所有原键均保留。

## 单条实际键的零点速度受到两端留数限制

令 \(e=\{u,v\}\) 的正耦合为 \(J\)，其余键固定。在任一正磁零点 \(iy\) 记 \(\rho_u,\rho_v\) 为 (3) 中的留数，\(b_{uv}=E[\sigma_u\sigma_v e^{iyF}]\)。有逐键的平方和界

\[
 (e^{4J}-1)\left[
       |\partial_J y|^2+(\rho_u-\rho_v)^2\right]\le 4\rho_u\rho_v .
 \tag{5a}
\]

证明只需这个原键和两枚自旋。按 \((\sigma_u,\sigma_v)\) 为 \(++,+-,-+,--\) 分拆特征函数，四个复分子依次为 \(A,B,\overline B,\overline A\)。零点上 \(\operatorname{Re}A=-\operatorname{Re}B\)。删除 \(e\) 后，同号的分子乘 \(e^{-J}\)，异号的分子乘 \(e^J\)，省去一个共同的正归一因子。在删键图上，把两个位置附加场的磁活度当作两个自由圆盘变量，其余各相位固定。多变量 Lee–Yang 与闭边界 Hurwitz 二择给多项式在开双圆盘无零或恒零。在第一变量置零后，一次式 \(e^{-J}A+e^JBw\) 遂给 \(|A|\ge e^{2J}|B|\)，两系数皆零的退化情形已由 (2) 排除。由于 \(b_u=2i(\operatorname{Im}A+\operatorname{Im}B)\)、\(b_v=2i(\operatorname{Im}A-\operatorname{Im}B)\)、\(b_{uv}=4\operatorname{Re}A\)，代入这个模长界，除以 \(|Z'(iy)|^2\) 即得 (5a)。此处隐微分给 \(|\partial_J y|=|b_{uv}|/|Z'(iy)|\)，因配分归一项在零点消失。论证亦适用于先耗尽再改变一条有限键。它同时给相邻站点的 \(\tanh J\le \rho_u/\rho_v\le\coth J\)。

给正源 \(F\) 记 \(T_x=-\kappa_{4,H}(\sigma_x,F,F,F)\)。在完整删除任意有限原键集 \(E_0\) 时有

\[
 0\le d^{-4}-d_{\rm cut}^{-4}
       \le C_{\beta_c}d^{-1}\sum_{\{u,v\}\in E_0}\sqrt{T_uT_v}
       \le C_{\beta_c,F}\,\delta^{5/4}\sqrt h\,|E_0| .               \tag{5b}
\]

共同调低所有待删键至 \(J=\lambda\beta_c\)，\(0<\lambda\le1\)，此时图仍连通。令 \(y\) 为途中模型首零点的高度。有符号偶阶累积量逐键单调，对零点倒数的偶次幂和取相应方根，再令阶数趋于无穷，给 \(y\ge d\)。沿途的 \(12y^{-4}\rho_x\le-\kappa_{4,\lambda}(\sigma_x,F,F,F)\le T_x\)。故在单键求导时，(5a) 给 \(|\partial_J y^{-4}|\le C(e^{4J}-1)^{-1/2}d^{-1}\sqrt{T_uT_v}\)。在 \(J\in(0,\beta_c]\) 积分费用有限，最后以配分函数在紧集上的连续性到达断键模型。对全空间的 \(T_x\le C\delta\sqrt h\)，先同移 \(x\) 和三枚 \(F\) 于半径 \(O(R)\) 的格盒中，三枚移动的 \(F\) 用原处的一枚宽源上盖，尖端成为 \(x\) 附近的另一枚平移宽源，最后用四槽 Hölder 与平移不变性。两宽源之间的格距不进入常数。于是 (5b) 的末式来自 \(d^{-1}\asymp\delta^{1/4}\)。若断键使首根对负四阶的贡献 \(12d^{-4}\) 减少固定比例，割集至少须含 \(c d/\sqrt h\) 条原键，并须满足 (5b) 中对格点位置加权的要求。[铁磁四槽 Hölder 与原磁源平移](first-order-current-diagonal.md#四端接通与原磁源的-hölder-不等式)

## 实际带源分量的两端在磁零点处独立

对给定 \(x,y\) 抽 \(xy+0\) 电流的完整带源分量 \(T\)，记律为 \(Q_{xy}\)。重合端点时取普通双真空的 \(x\) 分量。记 \(Z_{H-T}(z)\) 为删去 \(T\) 后以余图自身零场归一、磁源只留在余图的矩母函数。原实场源孔恒等式乘回分母给

\[
 G(x,y)\,E_{Q_{xy}}[Z_{H-T}(z)^2]
  =Z(z)E[\sigma_x\sigma_y e^{zF}]-b_x(z)b_y(z). \tag{6}
\]

在有限图两边对同一 \(z\) 都整，故可由实轴取到虚轴。对固定原格尺度、已指定的 \(x,y\) 和有限磁源，以自由外图耗尽。在此 \(p>1\) 分支，完整 \(T\) 可先限于半宽 \(N\) 的盒内。触及远盒边界的概率由原一访 \(G(x,v)G(v,y)/G(x,y)\) 在该边界的并集界上盖，于所有充分大的自由外图至多 \(C_{x,y}N^2 q(\lfloor cN\rfloor)^2=o(1)\)。有限内簇事件由局部电流确定，抽到给定有限删点集后，余图为该删点集以外的自由耗尽。对紧参数集，磁函数由有限支撑的 \(\sum_x a_x\) 共同控制。这识别了 (6) 的无限原图期望，也允许在每个固定尺度以自由有限图测同一协议。[真实带源分量的场恒等式](conditional-arc-scale.md#每组带固定标签的访问) · [零场根簇与余图的构造](connected-current-response.md#两种实际带源分量的揭示次序)

在 \(z=id\) 时 \(Z'\) 纯虚，\(Z_{H-T}(id)\) 是原余图的实数余弦期望。于是

\[
 G(x,y)\,E_{Q_{xy}}[Z_{H-T}(id)^2]
                 = |Z'(id)|^2\,\rho_{x,1}\rho_{y,1}. \tag{7}
\]

先以 \(a_xa_yG(x,y)/V\) 抽有序的两个磁端，再抽其真实 \(T\)。用非负权 \(Z_{H-T}(id)^2\) 重加权，归一分母准确是 \(|Z'(id)|^2/V>0\)。在这个实验中两端**精确地**按 \(\pi\otimes\pi\) 分布。尤其在 (1) 支上，两个端点各落在上节两枚指定正质量小区中的概率有正常数下界。对任意宏观距离参数 \(\epsilon>0\)，两端距离至多 \(\epsilon R\) 的概率至多 \(C(\epsilon+R^{-1})^3\)。这是一次零场源孔的重加权实验。第一对和第二对零点可能靠得很近，(7) 的归一分母本身可以很小。

略低于首零点还有一个有界平均量，不需要将分母在零点微分。对 \(0<s<d\) 令 \(L_T(s)=[Z_{H-T}(is)/Z(is)]^2\)。原负号交替偶阶累积量在删键、删点及撤去正源时逐阶下降，故余图首零点不低于 \(d\)。在这个开区间，两边的 \(\log Z(is)\) 都是各阶负系数之和，所以 \(L_T(s)\ge1\)。对上述原磁端及其分量取普通平均，(6) 给

\[
 E_{Q_{FF}}L_T(s)-1
 =\frac1V\sum_j\left[\frac1{(y_j-s)^2}+\frac1{(y_j+s)^2}-\frac{2}{y_j^2}\right]. \tag{8}
\]

在 (1) 支上，\(d\le y_j<2d\) 的零点数有共同常数上界，因为 \(\sum_j y_j^{-4}=\delta/6\)。在 \(y_j\ge2d\) 的项，方括号至多 \(Cs^2y_j^{-4}\)，其和至多 \(C\sqrt\delta\)。因此对每个固定 \(u>0\)，取 \(s=d-u\)，有 \(c/u^2\le E_{Q_{FF}}(L_T-1)\le C/u^2+o(1)\)，下界保留实际首零点且取充分大的 \(R\)。若 \(d-s\to\infty\)，则该均值趋零。这个宽度以原磁化方差为单位。它控制非负权的平均，个别源孔权的高尾仍可能支付该平均。[有符号 Ursell 的耦合单调性](https://arxiv.org/abs/2207.12247) · [原作者勘误](https://arxiv.org/abs/2611.09151)

## 宏观格臂在全正实场中的边界磁压强

在实际清除轨道上写 \(D=J_t\)，\(C\) 是当前的普通双真空分量，\(f\) 为已经选定的单跳磁化探针。写 \(\Delta_C V=G_D(f,f)-G_{D-C}(f,f)\)。下面的 \(d\Lambda\) 表无平方偏置的正测度 \(dt\,E\sum_C\mu_C(W)\)，含当前 \(D\) 自己的普通双真空平均。对 \(\operatorname{diam} C\ge\epsilon R\) 的限制记为 \(\Lambda_{\rm arm}\)。若这些格臂承担正首阶份额，已建立的界给

\[
 \Lambda_{\rm arm}(1)\le C,\qquad
 \int(\Delta_C V)^2\,d\Lambda_{\rm arm}\ge c\delta,\qquad
 \int(\Delta_C V)^3\,d\Lambda_{\rm arm}\le C\delta^{3/2}. \tag{9}
\]

将损失小于 \(a\sqrt\delta\) 及大于 \(A\sqrt\delta\) 的部分从中间积分扣除，费用依次至多 \(Ca^2\delta\) 及 \(C\delta/A\)。固定小 \(a>0\)、大 \(A<\infty\)，剩余集合 \(\mathcal E_R\) 的普通长臂钟质量至少为正常数。在 \(\mathcal E_R\) 上，\(\Delta_C V\in[a\sqrt\delta,A\sqrt\delta]\)。取固定 \(W'\ge1\) 于 \(f\) 支撑，双标跳积的 \(o(\delta)\) 界给 \(\int_{\mathcal E_R}\mu_C(W')\,d\Lambda_{\rm arm}=o(1)\)。因此可再限制 \(\mu_C(W')=o(1)\) 并保持正常数质量。[单标、双标与三次损失 (8)–(12)](double-tag-vacuum-jump.md)

取小的固定 \(b>0\) 和正实强度 \(s=b\delta^{-1/4}\)。对每个所选 \(D,C\)，令

\[
 P_D(s f)=\log E_{0,D}e^{s f},\qquad f^{\rm out}
       =\sum_{x\notin C} f_x\sigma_x .
\]

原场的零点乘积给 \(s^2 V_D/2-s^4[-\kappa_{4,D}(f^4)]/24\le P_D(sf)\le s^2 V_D/2\)。所有余图的四阶由未删宽源 \(C_0\delta\) 上盖。故对上述 \(\mathcal E_R\)，

\[
 \frac{a b^2}{2}-C_1b^4
 \le P_D(sf)-P_{D-C}(sf^{\rm out})
 \le\frac{A b^2}{2}+C_1b^4 . \tag{10}
\]

只撤去 \(C\) 上的源、保留 \(D\) 的所有键时，在 \(f^{\rm out}\) 与 \(f\) 之间插值。正场 GHS 给 \(\langle\sigma_x\rangle_{s f_\lambda,D}\le sG_D(f,x)\le C s\sqrt h\) 于探针支撑，场系数 \(f_x\le C/(R^3\sqrt h)\)。因此

\[
 0\le P_D(sf)-P_D(sf^{\rm out})
 \le C s^2\frac{|C\cap\operatorname{supp} f|}{R^3}
 \le C b^2\delta^{-1/2}h\,\mu_C(W')=o(1). \tag{11}
\]

最后一步使用同列 \(\delta=R^{-o(1)}\) 和 \(h=R^{-p+o(1)}\)。每个有场站点受到的实际格点强度也趋零。取 \(b\) 使 (10) 左侧正，得到在普通钟有固定正质量的同一批长臂上

\[
 0<c_1\le
    P_D(s f^{\rm out})-P_{D-C}(s f^{\rm out})
    \le C_2 . \tag{12}
\]

还可给同一整簇留一条宽度趋于无穷的无源领圈。取

\[
 w_R=\left\lfloor\frac{\delta^{1/4}}{\sqrt h}\right\rfloor
       =R^{p/2+o(1)},\qquad
 f^{\rm far}=\sum_{\operatorname{dist}_\infty(x,C)>w_R} f_x\sigma_x.
\]

这里 \(w_R=o(R)\)。取固定紧 \(W''\ge1\) 于探针支撑的一个正宏观邻域，也要求 \(\mu_C(W'')=o(1)\)，仍保持上述普通钟正质量。在 \(C\) 靠近探针的部分作间距 \(w_R\) 的极大网。各网点半径 \(w_R/3\) 的互不交小盒内有至少 \(c w_R\) 个本簇顶点，因为本簇连通且直径至少 \(\epsilon R\)。这些小盒都留在 \(W''=1\) 或 \(W''\ge1\) 的邻域。网的半径 \(2w_R\) 增广覆盖整个待撤场领圈在探针支撑内的部分，故

\[
 |\{x\in\operatorname{supp} f:\operatorname{dist}_\infty(x,C)\le w_R\}|
       \le C w_R^2 R^3h\,\mu_C(W'').
\]

在 \(D\) 与 \(D-C\) 中分别用 (11) 的 GHS 证明，撤去这个领圈内的源至多花 \(C s^2w_R^2h\,\mu_C(W'')=o(1)\)。所以 (12) 对 \(f^{\rm far}\) 仍有统一正常数上下界。所施外场现在与整个分量相距至少 \(w_R\) 个格距。

这项常数费用可以沿原格界面直接测量。保留 \(C\) 的内部键，把它与 \(D\setminus C\) 间的每个原键 \(\beta_c\) 一起乘 \(\lambda\)，从零调回一。零耦合时，因为 \(C\) 上没有磁场，归一压强就是删图的归一压强。故对 \(g=f^{\rm out}\) 或 \(f^{\rm far}\)，(12) 中相应的差正是

\[
 \beta_c\int_0^1\sum_{\substack{u\sim v\\u\in C,\ v\in D-C}}
 \left[\langle\sigma_u\sigma_v\rangle_{\lambda,s g}
       -\langle\sigma_u\sigma_v\rangle_{\lambda,0}\right]\,d\lambda . \tag{13}
\]

每一项由正场 GKS 非负。可在有限自由外图上计算 (10)–(13) 并按既有原钟协议固定 \(R\) 耗尽。在本分支，双真空根簇到达远盒边界的概率也能从一访 \(G(z,v)^2\) 逐点上盖后求和得到 \(O(N^2q(cN)^2)=o(1)\)，在删图中沿用未删图的上盖。因此对读到的单簇，界面几乎必只含有限条实际键。[普通双真空簇在长距离的占据](magnetic-occupation-on-backbone.md)

式 (12)–(13) 给出全正实场中的反例检验。若宏观长臂普通钟测度下，这个仅施于簇外的实际边界响应依测度趋零，则宏观臂不能在所选协议中承担首阶。首根的空间铺展及稀疏源稳定性已经由 (4)–(5) 证明，实际删除长臂与保留键而撤去其磁场之间仍有 (12) 所要求的严格差额。尚未从原格证明该边界响应趋零，介观格臂的分支也仍存在。
