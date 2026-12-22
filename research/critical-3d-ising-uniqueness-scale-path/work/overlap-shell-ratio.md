# 从双副本的分离球壳识别边缘指数

取三维最近邻原临界自由态和欧氏球，定义
\[
 H_R=\sum_{|z|\le R}G(z),\quad B_R=\sum_{|z|\le R}G(z)^2,\quad
 U_R=B_{2R}-B_R,\quad J_R=\frac{B_{3R}-B_R}{U_R},\quad
 j_*=\frac{\log3}{\log2}.
\]
\(R\) 取任意充分大的实数，\(U_R>0\)。\(G^2\) 是两份独立原自旋逐点乘积的二点函数。这个比值只计固定比例的分离点；即使以 \(B_R\) 归一的重叠场协方差趋于白噪声，观察仍能分辨其被短距总量掩盖的壳层。

**选择定理。** 原固定光滑窗的二点协方差有全尺度唯一极限，当且仅当 \(J_R\) 有极限。此时原极限核为 \(C_\psi |x|^{p-3}\)，而
\[
 \lim J_R=\frac{3^\gamma-1}{2^\gamma-1},\qquad
 \gamma=2p-3,\quad 3/2\le p\le2,                                    \tag{1}
\]
在 \(\gamma=0\) 处取 \(j_*\)。尤其 \(J_R\to j_*\) 就选出边缘核 \(C_\psi |x|^{-3/2}\)，允许 \(B_R\) 的慢变修正任意。两个不同聚点足以严格否定原场唯一性。以下论证采用[已有原切线径向性和分离点紧性](../input/foundation.md)、原格 MMS 及临界 Duminil-Copin–Panis 下界，不需要逐点 Yukawa 的定量展开或四点反泡图。最后提及的 Binder 下界单独标明。

## 真正低于或高于边缘的一整段尺度

对数轴上取 \(b=\log2,\ a=\log3\)，令 \(\sigma((x,y])=B_{e^y}-B_{e^x}\)。在 \(Y-X\ge a\) 的区间、任意 \(d>1\)，有精确等式
\[
 \int_X^Y [J_{e^x}-d]\,U_{e^x}\,dx
   =\int K(u)\,\sigma(du),\quad
 K(u)=|[X,Y]\cap[u-a,u]|-d|[X,Y]\cap[u-b,u]| .                    \tag{2}
\]
内部 \(X+a\le u\le Y\) 上 \(K=a-db\)。若 \(1<d<j_*\)，右端边界 \(Y<u\le Y+a\) 上 \(K\ge0\)：在 \(u-Y\le b\) 时为 \(a-db+(d-1)(u-Y)\)，再往右为非负余长。若 \(d>j_*\)，左端边界 \(X<u<X+a\) 上 \(K\le0\)，由 \(\min(a,u-X)-d\min(b,u-X)\) 可见。于是有两条无格点取整误差的原尺度比较：
\[
\begin{array}{ll}
 J_r\le d<j_*\text{ 在 }[R,S]
 &\Longrightarrow B_S-B_{3R}\le C_d(B_{3R}-B_R),\\
 J_r\ge d>j_*\text{ 在 }[R,S]
 &\Longrightarrow B_S-B_{3R}\le C_d(B_{3S}-B_S),
\end{array}                                                          \tag{3}
\]
其中 \(R=e^X,\ S=e^Y\ge3R\)。这两条都能作用于带中的每个子区间。

令 \(r_k=3^kR,\ A_k=B_{3r_k}-B_{r_k},\ c_u=H_u^2/(\omega u^3 B_u)\)，\(\omega=4\pi/3\)。若低于边缘的假设保持至 \(r_n\)，则 \(\sum_{k=j+1}^{n-1}A_k\le C_d A_j\) 对 \(0\le j<n\) 成立。故尾和 \(T_j=\sum_{k=j}^{n-1}A_k\) 满足 \(T_{j+1}\le\rho_d T_j\)，\(\rho_d=C_d/(1+C_d)<1\)。特别 \(A_{n-1}\le C'_d\rho_d^{n-1}A_0\) 且 \(B_{r_n}\le B_R+C'_d A_0\le C''_dB_R\)。末步用了泡图的固定倍率比较。另一方面，原 Duminil-Copin–Panis 轴向下界、MMS 及 Cauchy–Schwarz 给 \(G(z)\ge c/(r^{3/2}\sqrt{B_{Cr}})\) 于 \(r<|z|\le3r\)，所以 \(A_{n-1}\ge c/B_{C r_n}\ge c_d/B_R\)。因此
\[
       n\le C_d[1+\log(1+B_R A_0)]
          \le C_d'[1+\log(1+c_R B_R^2)].                             \tag{4}
\]
此处 \(A_0\le C H_R^2/R^3\) 同样由 MMS 得出。该 DCP 下界还说明 \(B_R\to\infty\)：若 \(B\) 有界，各不交三倍壳均有统一正质量。[原轴下界至泡图估计的推导，式 (4)](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

在高于边缘的假设下，(3) 给 \(\sum_{k=1}^{j-1}A_k\le C_d A_j\)，\(2\le j\le n\)。从而 \(A_n\ge c_d(1+1/C_d)^{n-2}A_1\)，且 \(B_{r_n}\le B_R+A_0+C_d A_n\)。这里 \(A_1\ge c_d A_0\) 对 \(n\ge2\) 成立。确实在带内 \(U_{2r}\ge(J_r-1)U_r\)，两次得 \(U_{4R}\ge(d-1)^2U_R\)，而 \(A_1\ge U_{4R}\)、\(A_0\le C U_R\)。后一个普适界来自 \(U_{2R}\le C U_R\)：外壳 \(2R<|z|\le4R\) 用 \(G(z)\le q(\lfloor2R/\sqrt3\rfloor)\)，\(q(n)=G(ne_1)\)；内壳 \(R<|z|\le2R\) 中有至少 \(cR^3\) 个点满足 \(|z|_1\le1.1R\)，这些点的 \(G(z)\ge q(\lfloor1.1R\rfloor+1)\)。两半径严格错开，充分大 \(R\) 即得。故若
\[
           n\ge C_d'\,[1+\log^+(B_R/A_0)],
              \qquad J_r\ge d>j_* \quad(R\le r\le3^nR),              \tag{5}
\]
就有 \(A_n\ge B_R\)、\(B_{r_n}\le C_d A_n\) 以及 \(c_{r_n}\ge c_d>0\)，末步用 \(A_n\le C H_{r_n}^2/r_n^3\)。这给一段高于边缘的原观测克服过去泡图积累所需的明确长度。另采用仓内[原四点反泡图下界](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)时，(5) 的同一终点已有固定窗 Binder 正下界。

## 对数球壳的正卷积方程

由上节 \(1\le J_R\le C\)。若 \(J_R\to d\)，(3) 与 \(B_R\to\infty\) 排除 \(d<j_*\)：否则所有足够晚的半径同落在一个 \(1<d'<j_*\) 的低带，令其终点趋无穷即矛盾。特别 \(d>1\)。此时 \(U_{2R}/U_R\) 在所有晚半径有统一正上下界。沿任意 \(R_i\to\infty\)，把 \(\sigma\) 平移到 \(\log R_i\)，用 \(U_{R_i}\) 归一，得正测度 \(\sigma_i\)。固定紧区间被有限个二倍壳覆盖，由上述倍率比较可取模糊极限 \(\xi\)。且每个 \(\sigma_i\) 在 \([0,b]\) 中有至少单位质量，故极限非零。

对 \(t=a,b\) 写 \(D_t\xi(x)=\xi((x,x+t])\)。先对 \(x\) 与紧支光滑测试积分，交换次序后只是连续紧支核与 \(\sigma_i\) 的配对，得到 \(D_a\xi=dD_b\xi\) 的分布恒等式。此处误差由固定紧区间上一致的 \(J_{e^xR_i}-d=o(1)\) 与局部质量界支付。取分布导数得
\[
 \tau_b\xi=d^{-1}\tau_a\xi+(1-d^{-1})\xi,\qquad
          (\tau_h\xi)(E)=\xi(E+h).                                   \tag{6}
\]
这是实加法群上的正 Radon 测度卷积方程，两步为 \(a-b,-b\)，相应概率 \(d^{-1},1-d^{-1}\)。步长异号且相除无理，闭生成半群为整条实轴。[Deny 的正测度卷积定理](https://www.numdam.org/item/SBCD_1959-1960__4__A5_0/) 因而给 \(\xi\) 为密度 \(e^{\gamma x}\) 的非负混合，指数满足 \(e^{\gamma b}=d^{-1}e^{\gamma a}+(1-d^{-1})\)。零始终是根；由归一后的两点指数矩的严格凸性，至多有另一实根。非零根必满足 (1) 中的等式：右侧关于 \(\gamma\) 严格递增，这是指数倾斜时 \(\int_b^a e^{\gamma u}du/\int_0^b e^{\gamma u}du\) 的严格递增性。当 \(d=j_*\)，零根为双根，是唯一实根。当 \(d>j_*\)，有唯一正根；回到未微分的 \(D_a\xi=dD_b\xi\) 可消掉零根的权，因为 Lebesgue 测度在两段的质量为 \(a,b\)。因此 \(\xi\) 总是单一指数密度，指数 \(\gamma\ge0\)，乘法常数由 \(\xi((0,b])=1\) 确定。现在边界无原子，可以将单位质量从每一 \(\sigma_i\) 传递。所有初始序列给出同一极限，故 \(U_{sR}/U_R\to s^\gamma\) 对全部固定 \(s>0\) 成立。

## 从平方壳回到原自旋

令 \(T_R=R^{3/2}\sqrt{U_R}\)。每个二倍壳内原磁化率至多为 \(C T_R\)，由 Cauchy–Schwarz 可见。正则变化使 \(T_{2R}/T_R\to2^{(3+\gamma)/2}>1\)；向内做几何求和，得 \(H_R\le C T_R\)，且 \(H_{\epsilon R}/T_R\le C\epsilon^\kappa+o(1)\)，任取 \(0<\kappa<(3+\gamma)/2\)。相反的比较 \(H_R\ge c T_R\) 来自 \(U_R\le C H_R^2/R^3\)。因此以 \(T_R\) 校准原二点只改变固定窗校准的一个有统一正上下界的因子，且其位移测度在零点无接触质量。

在穿孔环带上对格胞常数密度 \(h_R(u)=R^{3/2}G(\lfloor Ru\rfloor)/\sqrt{U_R}\) 使用[原格梯度与环带紧性](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/two-point-regularity.md)。因 \(H_R\asymp T_R\)，任一原场收敛子列再取子列后，\(h_R\) 在每个固定正环带局部一致趋向径向密度 \(h\)。对数半径上的 \(h_R^2\,d^3u\) 推前正好以上节的 \(\sigma_i\) 为极限：格胞半径与格点半径在紧环带相差 \(O(1/R)\)，局部有界与连续测试足以通过极限。由该唯一指数密度，
\[
              4\pi r^3 h(r)^2=C_\gamma r^\gamma,\qquad r>0 .
\]
非负性和无接触结论确定整个原协方差，\(p=(3+\gamma)/2\)，固定光滑窗再确定其归一。已有任意切线的远场上界给 \(p\le2\)。反之，协方差唯一时已有齐次径向核，且 \(p\in[3/2,2]\)；在两个固定正环带上使用同一核的分离点收敛，平方后分别积分即给 (1)，无须控制碰撞点。[唯一协方差的指数范围](ball-variance.md)

## 全尺度白重叠时的加权边缘读数

即使 \(J_R\) 不收敛，当全尺度 \(c_R\to0\) 时，[原重叠的白协方差等价式](participation-ratio.md) 给 \(B_{sR}/B_R\to1\)。这时在发散的原泡图增量上选取晚尺度，会出现一个已确定的边缘平均：
\[
 \frac{\int_1^S U_r J_r\,dr/r}{\int_1^S U_r\,dr/r}
                  \ \longrightarrow\ j_* .                           \tag{7}
\]
确实对任何固定 \(t>0\)，
\(\int_R^S (B_{e^t r}-B_r)dr/r
=\int_{\log S}^{\log S+t} B_{e^x}dx-\int_{\log R}^{\log R+t}B_{e^x}dx\)。
取 \(R=1\)，由 \(B_S\to\infty\) 及慢变性，右端为 \(t B_S(1+o(1))\)。更一般地，允许两端同时移动，只要 \((B_{3R}-B_R)+(B_{3S}-B_S)=o(B_S-B_R)\)，同一恒等式在 \(t=a,b\) 上仍给 (7) 的极限。该平均允许单个尺度振荡；按照 (1)，哪些壳层偏离 \(j_*\) 以及它们能否持续存在才决定边缘二点是否已被原场选择。

## 原模型必须实际超过边缘值的总量

下式直接约束 \(J_r\) 的正向偏离，包括它仍可能趋向 \(j_*\) 的分支。令
\[
 h(u)=\mathbf1_{(0,a)}(u)-j_*\mathbf1_{(0,b)}(u),\qquad
 T(u)=-\int_{-\infty}^{u} h(v)\,dv,\qquad
 M(x)=\int T(v-x)\,\sigma(dv).
\]
\(T\) 为支在 \([0,a]\) 的非负连续三角函数，在其内部严格正，因而充分大 \(x\) 上 \(M(x)>0\)。原格点测度在紧区间只有有限个跳跃，\(M\) 局部 Lipschitz，并且对几乎处处 \(x\) 有精确恒等式
\[
              M'(x)= U_{e^x}(J_{e^x}-j_*).                            \tag{8}
\]
当 \(R=e^x\) 且 \(J_R\ge j_*\)，还可用 \(M(x)\ge c(J_R-1)U_R\ge c' U_R\)。把 \(2R<|z|\le3R\) 中每个格点各坐标的绝对值乘 \(3/4\)、向下取整、再恢复符号。所得位移的坐标逐个向内，故 \(G\) 由 MMS 非减；映射的重数有固定上界。对于充分大的 \(R\)，其半径在 \([1.45R,2.25R]\)，此处 \(T(\log(|z'|/R))\ge c>0\)。将 \(G(z)^2\) 求和就得所需的内壳质量下界。由 (8) 遂有
\[
 (\log M(x))'\le C (J_{e^x}-j_*)_+ .
\]
在 \(x\in[X,Y]\) 上对 \(M(x)\) 积分，内部 \([X+a,Y]\) 的每份 \(\sigma\) 质量恰按 \(\int T>0\) 被计入，边界贡献非负。因而对固定充分大的 \(R_0=e^X\)，任意 \(S\ge3R_0\) 有
\[
 \log\!\left(2+\frac{B_S}{\log S}\right)
          \le C_0+C\int_{R_0}^S (J_r-j_*)_+\frac{dr}{r}.              \tag{9}
\]
这是原尺度确定性预算，用到的是三角函数的精确平移导数和格点的向内比较。

现另采用[原临界泡图的历史最大下界 (5)](../../critical-3d-ising-lorentzian/work/bubble-amplitude-budget.md)，保留该相邻研究稿及其加权原四点、壳清除等输入的证明地位。它对每个充分大 \(S\) 给 \(\max_{3\le r\le S}\log(2+B_r/\log r)\ge c\sqrt{\log\log S}\)。源稿用立方，包含于半径 \(\sqrt3 r\) 的欧氏球，改截止 \(S/\sqrt3\) 和固定常数即可。把 (9) 用在达到这个最大值的半径，再利用正部积分的单调性，得到
\[
 \int_{R_0}^S (J_r-j_*)_+\,\frac{dr}{r}
       \ge c_1\sqrt{\log\log S}-C_1,\qquad
 \limsup_{R\to\infty}
    (\log R)\sqrt{\log\log R}\,(J_R-j_*)_+ \ge c_2>0.                 \tag{10}
\]
若第二式左端任意小，则第一式的积分从某个固定点以后至多是该小常数乘 \(2\sqrt{\log\log S}\)，矛盾。特别，(1) 若选出边缘指数，也不能用一个可积的正向误差或 \(o(1/[\log R\sqrt{\log\log R}])\) 的误差趋到边缘值。这给分离球壳的**实际**正偏离，而 (7) 仍允许其加权均值恰好选中边缘。是否有固定大小的偏离持续到任意晚尺度，还有待原模型的进一步信息。

(8) 还直接比较任意两个真实起点，不需历史最大下界。置 \(I(R,S)=\int_R^S(J_r-j_*)_+\,dr/r\)。由 \(M(\log R)\le C(B_{3R}-B_R)\le C'U_R\)，以及整个壳 \(S<|z|\le2S\) 在以 \(3S/4\) 为起点的三角权内有统一正权，得 \(U_S\le C M(\log(3S/4))\)。当 \(S\ge4R/3\)，对 \(\log M\) 积分即给第一式；更近的端点用 \(U_S\le U_R+U_{2R}\le C U_R\)。从 \(R\) 起将 \(H_S-H_R\) 分为二倍壳和最后的不完整壳，各壳质量至多 \(C r^{3/2}\sqrt{U_r}\)。求几何和，再用 \(U_R\le C H_R^2/R^3\)，得到
\[
 \frac{U_S}{U_R}\le C e^{C I(R,S)},\qquad
 \frac{H_S}{H_R}\le C (S/R)^{3/2}e^{C I(R,S)}
                         \qquad(S\ge R\gg1).                          \tag{11}
\]
因此任何实际长区间若有 \(H_S/H_R\ge(S/R)^{3/2+\varepsilon}\)，在 \(\log(S/R)\gg1/\varepsilon\) 时就有 \(I(R,S)\ge c\varepsilon\log(S/R)\)。因 \(J_r\le C\)，其中 \(J_r\ge j_*+c'\varepsilon\) 的半径至少占该区间对数长度的 \(c''\varepsilon\)。这将[原磁化率的长区间上增长指数](../../critical-3d-ising-uniqueness-source-flow/work/supporting-momentum-tangent.md)直接传给同一段中的实际分离重叠读数，不必选择另一批起点。
