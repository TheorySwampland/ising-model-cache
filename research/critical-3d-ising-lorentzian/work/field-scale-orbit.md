# 以一个时间频率选择普通正场的固定磁化探针

取题面的三维最近邻临界无限态。\(s_R=\sum_{|x|_\infty\le R}G_c(x)\)，\(v_R=(s_R/R^3)^{1/2}\) 是一个 \(R\) 块的平均磁化标准差的量级，\(A_R=s_R/R^{3/2}\)。对直接进入 Gibbs 指数的均匀正场 \(h\)，记 \(m(h)=\langle\sigma_0\rangle_h\)、\(\tau_h(x)=\langle\sigma_0;\sigma_x\rangle_h\)、\(\chi(h)=m'(h)=\sum_x\tau_h(x)\)，并写

\[
 S_h(k)=\sum_{x\in\mathbb Z^3} e^{ik x_3}\tau_h(x),\qquad
 F_R(h)=\frac{S_h(1/R)}{S_h(0)} .
 \tag{1}
\]

这是原转移在零横向动量处的中心化自旋响应。若 \(m(h)\le K v_R\)，对每个固定 \(\lambda>0\) 有 \(S_h(\lambda/R)\asymp_{K,\lambda}s_R\)。\(S_h(0)\) 可以远大于它。在原实际高振幅记录上，令 \(h_R^*\) 是 \(F_R(h)\) 首次达到 \(1/2\) 的场。在一个固定倍数 \(L R\) 上，有一枚固定形状的原零场磁化 \(X\) 满足

\[
       \frac{-\kappa_{4,c}(X)}{(\operatorname{Var}_c X)^2}
       \ \ge\ c\,\frac{v_R^2}{m(h_R^*)^2}.
 \tag{2}
\]

在 \(p_*=3/2\) 分支，全部充分大的整数半径上都有 \(h_R^*=R^{-9/4+o(1)}\)。真实正场的一自旋谱边在整条正场轴上为 \(\Delta_\sigma(h)=h^{4/9+o(1)}\)，按真实磁化率定价的转移能量也在这一幂次。若高振幅记录上的原场都高斯，(2) 强制 \(m(h_R^*)/v_R\to\infty\)，而此比只能是 \(R^{o(1)}\)。留在 \(m(h_R)\le K v_R\) 的正场，其宏观质量下界 \(cR h_R/m(h_R)\) 在全部半径上均趋零。[已有中心化场窗及记录构造](centered-ghost-window.md) · [端点静态等温线](critical-field-alternative.md) · [原场及极限次序](../input/problem.md)

## 块均值范围内的静态费用

GHS 和 GKS 从两侧给 \(G_c(x)-m(h)^2\le\tau_h(x)\le G_c(x)\)。前一侧是齐次增场时未截断的偶二点不减。滑动红外使 \(s_{\lfloor\delta R\rfloor}\ge c\delta^2s_R\) 对固定 \(0<\delta<1\) 及充分大 \(R\) 成立，\(c\) 独立于 \(\delta\)。若 \(m(h)\le K v_R\)，在此小盒求和得到 \(\chi(h)\ge(c\delta^2-C K^2\delta^3)s_R\)。先选 \(\delta(K)>0\)。因为 \(m\) 凹且 \(m(0)=0\)，有

\[
  \frac{m(h)}{h}\ge\chi(h)\ge c_K s_R,\qquad
  \frac{Rh}{m(h)}\le C_K\frac{R}{s_R}=o(R^{-1/3}).
 \tag{3}
\]

末项用原格已得 \(s_R/R^{4/3}\to\infty\)。特别在 \(A_R\to\infty\) 的记录，右侧是 \(C_K/(\sqrt R A_R)\)。若正则变化 \(q(r)=r^{-p}\ell(r)\)，直接代入则为 \(O_K(R^{p-2}/\ell(R))\)。[滑动红外定理 5.6](https://arxiv.org/html/1912.07973v4#S5.SS3) · [原格全尺度易感率的严格改进](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md)

## 非零频率的原格上界及下界

写全三维 Fourier 函数为 \(\widehat\tau_h(k)\)。对 \(0<|k|\le c_0\)、\(r=\lceil |k|^{-1}\rceil\)，有与 \(h>0\) 无关的界

\[
  0\le\widehat\tau_h(k)\le C s_r,\qquad
  |\nabla_k\widehat\tau_h(k)|\le C r s_r .
 \tag{4}
\]

这里说明轴线与非轴方向同时适用的理由。对一个坐标或面对角整数法向 \(w\)，当 \(|w\cdot x|\ge c |x|\)、\(|x|\asymp l\) 时，两镜面之间的正转移给任意固定阶数 \(j\) 的前差

\[
       |\nabla_w^j\tau_h(x)|\le C_{c,j} l^{-j}q(\lfloor c' l\rfloor),
       \qquad q(n)=G_c(ne_1).
\]

截断自旋 \(\sigma_x-m(h)\) 仍是相同反射的局部对称插入。将法向间距保留一半作两个自配对，其余转移乘子在 \([0,1]\) 上为 \(z^{c l}(1-z)^j\)，至多 \(C_j l^{-j}\)。两个对角反射配对均由 GHS 与 MMS 上盖于 \(q(\lfloor c'l\rfloor)\)。面对角方向用两个相邻格镜面的合成作整数法向平移，正性估计与零场相同，齐次磁场保持这些反射。[反射正矩的法向差分与锥分片，式 F5–F6](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-energy-spectrum.md) · [原格逐壳 Fourier 分部](rotation-spectral-reserve.md)

在 \(|x|\le Cr\) 用 \(\tau_h\le G_c\) 求和。对其外半径 \(l\ge r\) 的每个光滑二进壳，以有限个平滑角分片同时保证 \(|w\cdot x|\ge c l\)、\(|1-e^{ik\cdot w}|\ge c|k|\)。若两个向量的主坐标不同，取这两坐标的和或差，余情形取同一主坐标或相应面对角法向。所用有限锥覆盖由前述原格分片保证。从该壳往 Fourier 侧作 \(j\) 次分部，花费至多 \(C_j l^3 q(\lfloor c'l\rfloor)(l/r)^{-j}\)。由 MMS 和滑动红外，该项至多 \(C_j s_r(l/r)^{2-j}\)。对 Fourier 一阶导数只多 \(l\)，在选定的 \(k\) 处先对原和乘 \(x_i\) 再分片。取 \(j>3\) 即得 (4)。固定 \(h>0\) 先耗尽原格，正场指数聚类保证原 Fourier 和与其导数有意义。

对下界，取非负非零光滑 \(H\)，支撑在 \([1,2]^3\) 的内区。对全部充分大的 \(r\)，有

\[
   \int H(p)\widehat G_c(p/r)\,dp \ge c_H s_r .
\]

这里的零场 Fourier 变换允许先作分布配对。否则抽取单位立方体二点质量归一的场聚点，其 Stieltjes 正谱密度在这个动量盒正且连续，给出矛盾。齐次增场的两点夹逼给 \(0\le G_c-\tau_h\le m(h)^2\)，故同一 Fourier 配对的差的绝对值至多 \(C_H m(h)^2 r^3\)，由 \(\sum_x|\check H(x/r)|\le C_Hr^3\) 即得。置 \(r=\lfloor R/T\rfloor\)，取固定充分大的 \(T\ge2\max(1,\lambda)\)。由滑动红外，\(m(h)^2r^3/s_r\le C K^2/T\)。在 \(m(h)\le K v_R\) 时，\(H\) 的正场配对保留原下界的一半。[原场正谱与归一化尺度流](gaussian-scale-orbit.md)

最后，正场协方差 Fourier 密度在各坐标的绝对值上分别非增。确切地说，在固定横向动量的正转移纤维中，轴向 Fourier 密度是 \((1-z^2)/(1-2z\cos k_i+z^2)\) 的正混合，\(z\in[0,1)\)。齐次正场的绝对可和性将纤维的几乎处处比较传给实际连续 Fourier 函数。于是 \(S_h(\lambda/R)\) 从上支配 \(H\) 在 \(p/r\) 处所见的平均。结合 (4) 及 \(s_r\ge c_Ts_R\)，得到

\[
    c_{K,\lambda}s_R\le S_h(\lambda/R)\le C_\lambda s_R
                \qquad (m(h)\le K v_R).
 \tag{5}
\]

其中上界适用于所有正场。[原格逐轴谱表示及连续版本](microscopic-shell-prediction.md) · [Aizenman–Duminil-Copin 的转移谱表示](https://arxiv.org/html/1912.07973v4#S5.SS3)

## 按真实磁化率定价的一自旋谱

固定正场后，在每层先取一大片横向磁化，按面积归一其协方差，再耗尽横向窗。指数聚类给
\(C_h(n)=\sum_{u\in\mathbb Z^2}\tau_h((u,n))=\int e^{-|n|E}\pi_h(dE)\) 的正谱。可先在 \(z=e^{-E}\in[0,1]\) 上取矩极限，若 \(z=0\) 有质量则记为 \(E=\infty\)。其在 \(E=0\) 无原子。轴向点谱边为 \(\Delta_\sigma(h)\)。由于 \(0\le\tau_h(x)\le\tau_h(|x|_\infty e_3)\le e^{-\Delta_\sigma(h)|x|_\infty}\)，层和 \(C_h(n)\) 由依 \(h\) 的常数乘 \((1+n)^2 e^{-\Delta_\sigma(h)n}\) 上盖，且至少为 \(\tau_h(ne_3)\)。故 \(\inf\operatorname{supp}\pi_h=\Delta_\sigma(h)\)。第一项轴向比较是最大坐标方向作转移、横向平移用 Cauchy–Schwarz。[正场轴向自旋谱与全格截断二点](centered-ghost-window.md)

用静态磁化率给这份原转移谱定价，定义概率

\[
 \mathbb P_h(dE)=\frac{\coth(E/2)}{\chi(h)}\pi_h(dE),\qquad
 \frac{S_h(k)}{\chi(h)}
    =\int\frac{\cosh E-1}{\cosh E-\cos k}\,\mathbb P_h(dE).
 \tag{6}
\]

这是对所有正负时间层求几何级数得到的离散时间式，\(E=\infty\) 处两乘子都取一。对每个固定 \(\lambda>0\)，(4) 立即给

\[
      \mathbb P_h(E\ge \lambda/R)
          \le C\max(1,\lambda^{-2})\,s_R/\chi(h).
 \tag{7}
\]

的确在这个能区，(6) 取 \(k=1/R\) 的乘子至少为 \(c\min(1,\lambda^2)\)。对 (5) 的场窗，\(F_R(h)\asymp_K s_R/\chi(h)\)。在已有前向增长记录上，有界归一均值的齐次场若仍与零场高斯聚点相容，则 \(\chi(h_R)/s_R\to\infty\)。式 (7) 强制这份真实磁化率概率的 \(RE\to0\) 依概率成立。它控制的是谱权，允许任意小的下端谱权。[记录上正场端点逃逸，式 (4)–(6)](centered-ghost-window.md)

更具体地，假设沿该列零场已经趋于某个高斯，且 \(m(h_R)\le K v_R\)。对 \(k\) 位于任一紧穿孔动量环，\(\big(\widehat\tau_{h_R}(k/R)-\widehat G_c(k/R)\big)/s_R\to0\) 一致成立，零场函数取其穿孔连续版本。已有中心化场定理使二者在归一后的固定光滑测试上具有相同的二点极限。二点位移测度在远壳受滑动红外的共同多项式界，故此识别也给 Fourier 分布收敛。(4) 的一阶导数及零场同一分部估计提供动量紧环上的等度连续性。因此同一列上静态极限与每个固定非零宏观频率的实际响应可以直接比较。[中心化场的定理，式 (2)–(3)](centered-ghost-window.md)

## 上端点正场轴的质量与能量幂次

现在设 \(p_*=3/2\)。已有原格推导给 \(q(r)=r^{-3/2+o(1)}\)、\(m(h)=h^{1/3+o(1)}\)、\(\chi(h)=h^{-2/3+o(1)}\)。旧库针对三维的折叠域推导另给，在全局满足 \(q(r)\le C_p(1+r)^{-p}\) 且 \((5-\sqrt5)/2<p<3/2\) 时，

\[
 \Delta_\sigma(h)^{-1}\le C_p (m(h)/h)^{1/D(p)},\qquad
 D(p)=\frac{2p}{5-2p}-(3-2p).
 \tag{8}
\]

这里的三维结论来自按该临界包络重新估计正场骨架导数与冷侧锐长度，原论文的主要质量标度结论以 \(d\ge4\) 为假设。本节只使用既有 (8)。在上端点，每个固定 \(p<3/2\) 都有相应包络，\(D(p)\uparrow3/2\)。令 \(p\uparrow3/2\)，得 \(\limsup_{h\downarrow0}\log(1/\Delta_\sigma(h))/\log(1/h)\le4/9\)。[三维包络下的质量界，式 (1)–(3)、(24)–(27)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/magnetic-mass-bound.md) · [Panis 的原论文与维数范围](https://arxiv.org/abs/2608.24868) · [端点磁化与磁化率，式 (7)](ghost-crossover-scale.md)

在严格的正则变化分支 \(q(r)=r^{-p_0}\ell(r)\)、\((5-\sqrt5)/2<p_0<3/2\)，(3) 还能判断 (8) 本身在固定磁探针尺度上的量级。可在 (8) 取任一固定 \((5-\sqrt5)/2<p<p_0\)，此时 \(D(p)<3-p_0\)，故

\[
       R\,(h_R/m(h_R))^{1/D(p)}
       \le C_{p,K} R^{1-(3-p_0)/D(p)}\ell(R)^{-1/D(p)}
       \longrightarrow0\qquad(m(h_R)\le K v_R).
\]

在高振幅上端点，就算直接估计 \((h_R/m(h_R))^{2/3}\)，其放缩量由 (3) 至多为 \(C_K A_R^{-2/3}\to0\)。上述消失指所使用的下界表达式，实际谱边另由 (9) 和 (7) 约束。

反过来，固定 \(0<\epsilon<4/9\)，取 \(r=\lfloor h^{-4/9+\epsilon}\rfloor\)。GKS 给 \(\tau_h(r e_3)\ge q(r)-m(h)^2\ge q(r)/2\) 于充分小 \(h\)，因为 \(q(r)=h^{2/3-3\epsilon/2+o(1)}\)。用 \(\tau_h(r e_3)\le e^{-r\Delta_\sigma(h)}\) 并令 \(\epsilon\downarrow0\)，即有

\[
 \boxed{\ \Delta_\sigma(h)=h^{4/9+o(1)},\qquad
 \mathbb P_h\{h^{4/9+\epsilon}\le E\le h^{4/9-\epsilon}\}\to1\ } .
 \tag{9}
\]

概率下端由谱支撑直接保证。上端在 (7) 取 \(R=\lfloor h^{-4/9+\epsilon}\rfloor\)，用 \(s_R=R^{3/2+o(1)}\) 与实际 \(\chi(h)\) 的幂次即可，取整可用固定倍数余量。若取场 \(m(h_R)=v_R\)，则全部充分大的整数半径都有 \(h_R=R^{-9/4+o(1)}\)、\(\Delta_\sigma(h_R)=R^{-1+o(1)}\)。这与固定宽度比、零场自由圆柱的最低奇能量具有相同几何幂次，两种谱分别由其自身的转移定义。[自由圆柱的奇能量，式 (2)](cylinder-magnetic-speed.md)

## 半响应场与分离原四点

对固定充分大的 \(R\)，\(F_R\) 在 \(h>0\) 连续。可利用正场解析性与紧正场区间的一致指数聚类，也可用 (4) 的原壳截断使非零频率 Fourier 和在这类区间一致收敛。\(h\downarrow0\) 时 \(\chi(h)\to\infty\)，(4) 给 \(F_R(h)\to0\)。固定某个 \(h_0>0\) 后，由可和性 \(F_R(h_0)\to1\) 当 \(R\to\infty\)。于是 \(h_R^*=\min\{h>0:F_R(h)=1/2\}\) 存在，且 \(h_R^*\to0\)。无需对场强假设比值单调。由 (4) 有

\[
                         \chi(h_R^*)\le C s_R .
 \tag{10}
\]

取已得高振幅记录 \(R_i\) 满足 \(s_{2^jR_i}\ge2^{3j/2}s_{R_i}\) 于 \(0\le j\le j_i\)、\(j_i\to\infty\)。零场的固定非负光滑平台源 \(X=\sum f(x/(L R))\sigma_x\) 在某个充分大且固定的二幂 \(L\) 满足 \(V=\operatorname{Var}_c X\asymp (LR)^3 s_{LR}\)。由 (10)，\(\operatorname{Var}_{h_R^*} X\le C_f (LR)^3s_R\le V/2\)。原格 Lee–Yang 与 GHS 的方差损失式给

\[
 \left(1-\frac{\operatorname{Var}_{h_R^*}X}{V}\right)^3
    \le\frac94\frac{-\kappa_{4,c}(X)}{V^2}
               \frac{(E_{h_R^*}X)^2}{V},\qquad
 \frac{(E_{h_R^*}X)^2}{V}\le C_{f,L}\frac{m(h_R^*)^2}{v_R^2}.
 \tag{11}
\]

因此 (2) 成立。任一子列保住 \(m(h_R^*)/v_R\le K\)，便从固定测试的正缺口取得四枚预先固定、支撑彼此分离的光滑原磁探针。同理，一枚预定正场若在 \(m(h_R)\le K v_R\) 内保有 \(\mathbb P_{h_R}(E\ge\lambda/R)\ge\eta>0\)，(7) 与同一个方差损失证明也给固定临界四点。在 \(q(r)=r^{-p}\ell(r)\) 的正则变化分支，对每个先固定的 \(L\)，有 \(\liminf_R s_{LR}/s_R\ge c L^{3-p}\) 且 \(c\) 独立于 \(L\)。因此 (2) 的证明在 \(1\le p\le3/2\) 的该分支适用于全部充分大整数半径。[实际记录构造与方差损失，式 (1)、(4)](centered-ghost-window.md) · [固定完全分离探针的传递，式 FI19–FI23](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

在 \(p_*=3/2\) 时，取任意小的固定 \(\epsilon>0\)。对 \(h\le R^{-9/4-\epsilon}\)，GHS 使 \(\chi(h)\ge\chi(R^{-9/4-\epsilon})=R^{3/2+2\epsilon/3+o(1)}\)，故 (4) 使 \(F_R(h)\to0\) 一致成立。在 \(h=R^{-9/4+\epsilon}\)，(9) 使 \(R\Delta_\sigma(h)\to\infty\)。(6) 的乘子在实际谱支撑上一致趋一，给 \(F_R(h)\to1\)。故

\[
             h_R^*=R^{-9/4+o(1)},\qquad
             \frac{m(h_R^*)}{v_R}=R^{o(1)} .
 \tag{12}
\]

此外，高振幅记录上 (2) 与零场标准化第四缺口至多二给 \(m(h_R^*)/v_R\ge c\)。在仍属高斯的记录上，这个比值必须趋于无穷。相同记录取 \(m(h_R)=v_R\) 时，(7) 与 (9) 要求按磁化率定价的原格 \(RE\) 趋零，而 \(RE<R^{-\epsilon}\) 对每个固定 \(\epsilon>0\) 最终没有权重。当前幂次界仍允许整个谱份额在这一缓慢移动的能区内。取得 (2) 中比值的有界子列，或者在有界均值下给 (7) 指定的能区留下固定份额，仍须额外的临界原模型估计。
