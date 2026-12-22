# 壳筛分费用与同一临界磁化场的尺度轨道

在精确临界、零场的三维最近邻无限自由态，记

\[
 q(r)=G(re_1),\qquad \chi_R=\sum_{|x|_\infty\le R}G(x),\qquad
 J_R=\sum_{k=0}^{R}(1+k)q(k),\qquad
 E_R=\frac{\chi_R J_R}{R^2}.
 \tag{1}
\]

这个费用允许历史平面质量 \(J_R/\sqrt R\) 无界。若 \(E_R\le A\)，这些尺度上的磁化场聚点全都高斯，每个聚点的零质量 Coulomb 谱权都有只依赖 \(A\) 的正常数下界。无体接触原子的聚点恰为题面方差归一的无质量 GFF。有体接触的聚点在向小尺度再放缩时趋白噪声，向大尺度再放缩时趋同一个 GFF。因此，对任何一枚不同于 GFF 的复返切向，每条实现它的原尺度序列都满足 \(E_R\to\infty\)。

若 \(d=\liminf_R E_R<\infty\)，每条 \(E_R\to d\) 的序列都有

\[
 \Psi_R\longrightarrow\mathsf G_\varphi,\qquad
 \frac{\chi_R}{R^{3/2}}\longrightarrow0,\qquad
 \frac{J_R}{\sqrt R}\longrightarrow\infty .
 \tag{2}
\]

同一原模型还必须有另一条磁化场子列，其切向的单位立方体归一二点质量 \(M\) 在每个整数 \(m\ge0\) 都满足 \(M(2^m)\le2^m\)。在它的大尺度轨道闭包内能选到复返切向，其双向易感率对数增长指数相同且至多为一。该切向和 (2) 的 GFF 可以由二点直接区分。在 (2) 的同一列上，按自身尺度归一的尖锐平面场趋于与体 GFF 独立的二维白噪声。用整张原平面的任意线性组合预测一枚固定平滑体磁化，所解释的方差趋零。对正时间非负体源，完整微观面的非线性预测仍说明一份严格正的方差。题目的非高斯结论尚须判定第二个场，或处理全尺度 \(E_R\to\infty\) 的分支。[题面](../input/problem.md) · [原体磁化场的紧性与混合矩](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

## 两种归一化的尺度变换

对实际使用的场律 \(\mu\)，写 \(g_s(x)=g(x/s)\) 和 \(v_\mu(s)=\sqrt{\operatorname{Var}_\mu X(\varphi_s)}\)。在原格的每个实半径有精确变换

\[
 \Psi_{sR}(g)=\frac{\Psi_R(g_s)}{v_{\operatorname{Law}(\Psi_R)}(s)},\qquad
 \mathcal D_s\mu=\operatorname{Law}_\mu[g\mapsto X(g_s)/v_\mu(s)],\qquad
 v_\mu(st)=v_\mu(s)v_{\mathcal D_s\mu}(t).
 \tag{3}
\]

正探针的块比较使分母在任何固定紧尺度区间内有共同正下界。测试族的 Schwartz 紧性和共同矩界允许 \(s\) 在该区间内随 \(R\) 收敛，也允许将 \(sR\) 取整。故全部原场聚点构成紧的双向连续尺度流 \(\mathcal K\)。

为计算易感率单独将二点位移测度归一为 \(\chi_R^{-1}\sum_xG(x)\delta_{x/R}\)，其在场律 \(\mu\) 处的极限记为 \(C_\mu\)。这是原方差协方差除以它在 \(Q=[-1,1]^3\) 的质量。设 \(M_\mu(s)=C_\mu(sQ)\)，则 \(M_\mu(1)=1\)，且

\[
 \frac{\chi_{\lfloor sR\rfloor}}{\chi_R}\longrightarrow M_\mu(s),\qquad
 M_{\mathcal D_s\mu}(t)=\frac{M_\mu(st)}{M_\mu(s)}.
 \tag{4}
\]

正质量表示给 \(C_\mu=c_\mu\delta_0+k_\mu(|x|)\,dx\)，并有 \(r k_\mu(r)=\int e^{-mr}\,\nu_\mu(dm)\)，常数吸收在 \(\nu_\mu\) 内。\(M_\mu(s)/s^2\) 非增，对 \(s>1\) 有 \(1\le M_\mu(s)\le s^2\)。达到上端恰是 \(\mathsf G_\varphi\)，达到下端恰是归一白噪声。沿收敛子列，原二点梯度给 \(R^3q(\lfloor sR\rfloor)/\chi_R\to k_\mu(s)\) 在 \(s>0\) 的紧集局部一致。下文只在二点质量中使用 (4)，磁探针在每一尺度都用 (3)。[原方差换算及格点取整](coulomb-scale-selection.md) · [立方体质量和两个端点的原场刚性，式 (3)–(11)、(18)–(19)](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md) · [原场的正质量表示](positive-shell-jump.md)

## 有限费用的零质量谱权

置 \(H_R=\chi_R/R^{3/2}\)、\(P_R=J_R/\sqrt R\)，使 \(E_R=H_RP_R\)。MMS 和折叠点态下界给

\[
 cR^3q(R)\le\chi_R\le CRJ_R,\qquad Rq(R)J_R\ge c,\qquad
 E_R\ge c,\qquad H_R^2\le CE_R .
 \tag{5}
\]

特别地，\(E_R\le A\) 时，单位距离的轴向二点份额 \(R^3q(R)/\chi_R\ge c/A\)，原定性改进树图又因 \(H_R\) 有界而使每个体场聚点高斯。[三维折叠点态界](https://arxiv.org/html/2404.05700v2#S1.SS1) · [格点化简，式 (2)](marginal-shell-scale.md) · [改进树图的场推论](marginal-current-tree.md)

取任一这样的聚点，再使 \(H_R\to h\ge0\)。若 \(h>0\)，则 \(P_R\) 有界，[平面质量有界时的原格筛分](marginal-shell-scale.md)已经把体场定为 \(\mathsf G_\varphi\)。若 \(h=0\)，由 (5) 有 \(P_R\to\infty\)。对每个固定 \(s>0\)，MMS 给 \(q(k)\le C_s\chi_R/R^3\) 于 \(k\) 在 \(R\) 和 \(sR\) 之间的整个区间。因而

\[
 |J_{\lfloor sR\rfloor}-J_R|\le C_s\frac{\chi_R}{R},\qquad
 \frac{J_{\lfloor sR\rfloor}}{J_R}\longrightarrow1 .
 \tag{6}
\]

在 \(\lfloor sR\rfloor\) 使用 (5) 的点态下界，传到同一个切向即有 \(s k_\mu(s)\ge c/A\) 对每个 \(s>0\) 成立。令 \(s\to\infty\)，正质量表示给 \(\nu_\mu(\{0\})\ge c/A\)。特别地存在 \(c_A>0\)，使上述两种情形都满足

\[
 g_\mu:=\lim_{s\to\infty}\frac{M_\mu(s)}{s^2}
   =\nu_\mu(\{0\})\int_Q\frac{dx}{|x|}\ ge c_A .
 \tag{7}
\]

等式可将单质量的立方体核按 \(s\) 放缩后用控制收敛得到，支配函数取其 \(s=1\) 的立方体质量。因 \(M_\mu(2s)/M_\mu(s)\to4\)，(4) 和端点刚性给整个 \(s\to\infty\) 轨道收敛至 \(\mathsf G_\varphi\)，包含固定混合矩。有 \(c_\mu>0\) 时，向小尺度有 \(M_\mu(s)\to c_\mu\)，其翻倍比趋一，故另一端收敛至白噪声。

## 在原图支付厚壳通量

取 \(n\) 为 \(R\) 的固定正比例。六面折叠的 Simon–Lieb 出界核，其全部质量和半径 \(\delta n\) 内的短跳质量分别有期望上界

\[
 Cq(cn)(\chi_{Cn}+nJ_{Cn}),\qquad
 Cq(cn)\chi_{\lfloor\delta n\rfloor+1}.
 \tag{8}
\]

原根未保留的概率为 \(o(1)\)。固定倍数比较、\(q(cn)\le C\chi_R/R^3\) 以及 \(\chi_l\le C(l+1)J_l\)，使 (8) 两项分别至多 \(C E_R\) 和 \(C E_R(\delta+R^{-1})\)。所以 \(E_R\le A\) 时可先固定 \(\delta(A)>0\)，取得总通量有界而短跳通量至多一半的同一个确定域。按这一比例固定足够厚的壳 \(S\) 和与壳保持正距离的内、外正源 \(u,v\)。原源取格点总重一。对任一所需的固定距离比 \(s\)，(5) 与 \(J_{\lfloor sR\rfloor}\le C_sJ_R\) 保证跨源二点 \(C(u,v)\ge c_{A,u,v}\chi_R/R^3\)。外源方差则至多 \(C_v\chi_R/R^3\)。停止核的卷积在每张真实删点余图给同一个壳源，且其格点平方和至多 \(C_A R^{-3}\)。令 \(a_R=b_R^2R^3\asymp1/\chi_R\)，对实际源加真空完整分量 \(K\) 作有限图清除便有

\[
 E_{Q_{uv}}e^{-t a_R|K\cap S_R|}\le C_{A,u,v,S}/\sqrt t .
 \tag{9}
\]

先在固定 \(R\) 耗尽自由盒，所有 Simon–Lieb 比较和清除时钟都作用在原格。[折叠通量原式与六面估计](https://arxiv.org/html/2404.05700v2#S2.SS2) · [停止核、有限图清除和方差耗散，式 (2)–(5)](stopped-shell-contact.md)

若 \(c_\mu=0\)，原场高斯及有限强度的真实后验识别把 (9) 传给该高斯场。再令 \(t\to\infty\)，给出壳内全部宏观磁化后，预定内、外正源的条件协方差为零。只要逆谱的完全 Bernstein 表示有跳跃部分，固定两球之间的一次跳跃就给同一条件协方差正下界。因此逆谱只能是 \(\alpha+\beta|k|^2\)。式 (7) 的零质量权排除纯白噪声和有质量的 Yukawa 核，得到 \(\mu=\mathsf G_\varphi\)。有体接触时，(9) 仍针对真实原格成立，现有后验识别还需要消去近对角根的费用。[三维有限强度后验，式 (3)–(8)](volume-mask-prediction.md) · [固定两球的正跳跃下界](positive-shell-jump.md)

## 复返切向与整数半径

由 (7) 还能计算偏离 GFF 的总次数。任给 \(\mathsf G_\varphi\) 在 \(\mathcal K\) 中的邻域 \(U\)，由紧性和上端点刚性，\(\nu\notin U\) 时有 \(\log(4/M_\nu(2))\ge\eta_U>0\)。从 \(E_R\le A\) 得到的任一切向 \(\mu\) 满足

\[
 \sum_{n=0}^\infty\log\frac{4M_\mu(2^n)}{M_\mu(2^{n+1})}
     =\log(1/g_\mu)\le\log(1/c_A).
 \tag{10}
\]

每项非负，因此 \(n\ge0\) 中至多 \(\log(1/c_A)/\eta_U\) 个能使 \(\mathcal D_{2^n}\mu\notin U\)。这里计数的对象是同一切向的后续膨胀。对原整数半径，取磁化场律紧闭包上的一个相容度量 \(d_{\rm law}\)，则每个 \(A,\epsilon>0\) 满足

\[
 \lim_{W\to\infty}\limsup_{T\to\infty}\frac1W
 \sum_{\substack{e^T\le R<e^{T+W},\ E_R\le A\\
 d_{\rm law}(\operatorname{Law}(\Psi_R),\mathsf G_\varphi)\ge\epsilon}}
 \frac1R=0 .
 \tag{11}
\]

若有一列越走越远、长度也趋无穷的对数区间违反 (11)，在每个区间上把 \(t\mapsto\operatorname{Law}(\Psi_{e^t})\) 的均匀时间分布取极限，得到 \(\mathcal K\) 上的概率 \(\pi\)。式 (3) 和平移固定 \(\log 2\) 的两端误差使它在 \(\mathcal D_2\) 下不变。对只保留和式内整数所占的 \([\log R,\log(R+1))\) 作同样抽取，得到正质量子测度 \(\pi'\le\pi\)。区间权与 \(1/R\) 之差总和为 \(O(e^{-T})\)，(3) 也使格胞内所有场律的距离一致相差 \(o(1)\)。故 \(\pi'\) 的支撑在 \(E_R\le A\) 可实现的切向中，且与 GFF 的距离至少 \(\epsilon\)。由 (7)，这些切向的全部正向轨道趋于 GFF。它们没有一个是复返点，与不变概率的 Poincaré 复返矛盾。由此得到 (11)。同样的论证允许将“复返”直接取为存在 \(s_j\to\infty\) 使 \(\mathcal D_{s_j}\mu\to\mu\)。

## 费用极小的尺度

设 \(d=\liminf E_R<\infty\)，由 (5) 它严格为正。取任意 \(E_R\to d\) 子列。若一条进一步子列满足 \(H_R\to h>0\)，则 \(P_R\) 有界，可再用既有的原格轮廓。对每个固定 \(s>0\) 有 \(P_{\lfloor sR\rfloor}\to\lambda\sqrt s+\zeta/\sqrt s\)，其中 \(\lambda,\zeta>0\)。体场为 GFF，由 (4) 得 \(H_{\lfloor sR\rfloor}/H_R\to\sqrt s\)。因此 \(E_{\lfloor sR\rfloor}\to h(\lambda s+\zeta)\)。取 \(s<1\) 就严格小于 \(d=h(\lambda+\zeta)\)，违背全局下极限。[原平面总质量的尺度轮廓，式 (1)](marginal-shell-scale.md)

故 \(H_R\to0\)，\(P_R\to\infty\)。对任一场聚点，(4)、(6) 给

\[
 1\le\lim\frac{E_{\lfloor 2R\rfloor}}{E_R}
       =\frac{M_\mu(2)}4\le1 .
 \tag{12}
\]

由上端点的唯一等号场得到 (2) 在整个极小子列成立。另外，对每个固定非零非负光滑平面测试 \(g\)，原时间零层 \(b_R R\sum_u g(u/R)\sigma_{(u,0)}\) 的方差与 \(R J_R/\chi_R=P_R/H_R\) 可比，因而发散。此处可在 \(g\) 的正区域内取一小方块作下界，对平面位移用 MMS 及 \(J_{cR}\asymp_c J_R\) 求和。[原尖锐平面的位移测度](marginal-shell-scale.md)

## 从平面方差发散选出另一条切向

这个选择只需原格在一列上有 \(R J_R/\chi_R\to\infty\)。将半径取邻近的二幂，固定倍数比较保留发散。令 \(a_i=\log_2(\chi_{2^i}/2^i)\)。按二进壳和 \(2^{3i}q(2^i)\le C\chi_{2^i}\) 得

\[
 \frac{2^n J_{2^n}}{\chi_{2^n}}
      \le C\sum_{i=0}^n2^{a_i-a_n}.
 \tag{13}
\]

对 \(0<\delta<1/3\) 记 \(D_n=\max_{i\le n}(a_i-\delta i)-(a_n-\delta n)\)。右侧最多为 \(C2^{D_n}/(1-2^{-\delta})\)。原格还有 \(\chi_R\ge cR^{4/3}\)。确实，红外上界给 \(q(k)\le C/(1+k)\)，而 MMS 给 \(\sum_{k\le R}(1+k)^2q(k)\le C\chi_R\)。在 \(\sqrt{\chi_R}\) 分割求和得 \(J_R\le C\sqrt{\chi_R}\)，然后用 (5) 的前两个界。因此 \(a_n-\delta n\to\infty\)，而 \(a_i\) 的逐步变化由固定比例的易感率比较一致有界。[红外界、MMS 与多尺度易感率比较](https://arxiv.org/html/1912.07973v4#S5)

依次取 \(\delta_j\downarrow0\)。由 (13) 可令 \(n_j\) 足够大，使 \(D_{n_j}\to\infty\)。在对应最大值点 \(i_j\)，有 \(i_j\to\infty\) 且 \(n_j-i_j\to\infty\)。对 \(0\le m\le n_j-i_j\) 得 \(\chi_{2^{i_j+m}}/\chi_{2^{i_j}}\le2^{(1+\delta_j)m}\)。取 \(\Psi_{2^{i_j}}\) 的一个实际聚点 \(\mu_-\)，遂有

\[
       M_{\mu_-}(2^m)\le2^m\quad(m\ge0),\qquad
       M_{\mu_-}(s)\le2s\quad(s\ge1).
 \tag{14}
\]

在这条轨道上作二进时间平均。式 (4) 的伸缩乘法给极限不变概率关于 \(\log_2 M_\mu(2)\) 的积分至多一，因为长度 \(N\) 的平均是 \(N^{-1}\log_2 M_{\mu_-}(2^N)\)。至少一个遍历分量有平均值 \(\gamma\in[0,1]\)。对其中几乎每个点 \(\mu\)，正反两个方向的遍历定理及复返给

\[
 \lim_{n\to\infty}\frac{\log_2 M_\mu(2^n)}n
 =\lim_{n\to\infty}\frac{\log_2 M_\mu(2^{-n})}{-n}=\gamma .
 \tag{15}
\]

若 \(\gamma=0\)，因 \(M_\mu(2)\ge1\) 且等号仅在白噪声场，该分量集中在白噪声上。若 \(0<\gamma\le1\)，(15) 排除体接触和零质量原子。有质量的单一 Yukawa 核在大半径的质量有界，也被排除。于是逆谱非仿射，在固定隔离壳的两侧有严格正的高斯参考条件协方差。式 (7) 还说明，这个复返切向的每条格点实现均须有 \(E_R\to\infty\)。

反设全部切向都高斯时，有限 \(d\) 分支由此产生一条 GFF 子列，以及白噪声或 (15) 的无接触高斯子列。后一非局部协方差有壳内外预测差，原格的 (9) 只在有限费用尺度上给这个差相反的结论。即使所有最小尺度族都复返，也没有迫使费用有界的论据。在 \(1<p<3/2\) 的常数倍 \(r^{-p}\) 二点包络下，(1) 本身就给 \(E_R\asymp R^{3-2p}\to\infty\)。已有二值格场对照也能有完全高斯的周期尺度轨道，保留两点正谱和配对上界。实际三维最近邻模型的非高斯子列仍待证明。[壳内外的原格预测误差](microscopic-shell-prediction.md) · [二值格场的周期尺度对照](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/normalization-cycle-obstruction.md)

## 费用极小列上整张原平面的预测

仍取 (2) 的整条序列，记 \(L_R=\sum_{|u|_\infty\le R}G((u,0))\asymp J_R\)、\(s_R=(R^2 L_R)^{-1/2}\) 和 \(e_R=(\chi_R/(RL_R))^{1/2}\to0\)。平面另按 \(T_R(g)=s_R\sum_ug(u/R)\sigma_{(u,0)}\) 读出。由于 \(R^2q(cR)\le C_c\chi_R/R\)，任一固定宏观平面环中的二点质量除以 \(L_R\) 都趋零。单位方形质量恰为一，因此 \(L_R^{-1}\sum_uG((u,0))\delta_{u/R}\to\delta_0\)。这也是温和分布收敛，因滑动红外给 \(q(l)\le C\chi_R/(R^2l)\) 于 \(l\ge R\)，从而外圈 \(KR\le |u|_\infty\le 2KR\) 的归一化质量至多 \(CKe_R^2\)。平面和任何固定体源的交叉协方差至多 \(C s_R b_R R^2\chi_R=C e_R\)。两个不同固定平面的交叉协方差至多 \(C e_R^2\)。对于平行面用固定正距离处的二点上界，对于两个不同法向的坐标面，每个位移至多有 \(O(R)\) 个起点对。

这些二点确定实际的联合高斯极限。为给平面源的四点树图付费，令 \(w=s_R |g(\cdot/R)|\) 支撑在一枚平面。距它 \(k\) 格的内盒顶点 \(z\) 满足

\[
 (G*w)(z)\le C_gs_R\min\{J_R,\chi_R/(1+k)\}.
\]

按平面距离壳使用 \(q(\max\{k,|u|_\infty\})\) 即得，两种界分别用 \(\sum_{l\le CR}(1+l)q(l)\) 和 \(\sum_{l\le CR}(1+l)^2q(l)\)。内盒有每层 \(O(R^2)\) 个顶点，因此

\[
 \sum_{|z|_\infty\le CR}(G*w)(z)^4
 \le C R^2s_R^4 J_R^3\chi_R\le C E_R .
 \tag{16}
\]

这里对 \(k\) 在 \(\chi_R/J_R\) 分割。盒外用 \((G*w)(z)\le C\chi_R/(R\sqrt{J_R}\,|z|)\)，树图的尾至多 \(C E_R(\chi_R/(RJ_R))^3\)。有限个面及固定光滑体源的非负总包络也有一致有界树图，体源自己的树图至多 \(C H_R^2\)。若一对端点相距至多固定 \(l\)，对它们选交叉极小配对，再对另两端求和。这些格点四元组的总费用至多

\[
 C_l\Big(\sum_x w_x(G*w)(x)\Big)
        \|w\|_\infty\|G*w\|_\infty=O_l(R^{-2}).
\]

此处 \(w\) 取整个包络，其方差有界，最大系数至多 \(C/(R\sqrt{J_R})\)，最大势至多 \(C\sqrt{J_R}/R\)。对其余四元组，原改进树图的系数随 \(l\to\infty\) 趋零。先取尺度极限再令 \(l\to\infty\)，零场 Ising 的全阶 Wick 缺口比较给出任意有限组体、面探针的联合高斯及混合矩收敛。因此每个不同的坐标平面出现一份单位二维白噪声，彼此独立，也与体 GFF 独立。[原格改进树图及全阶结论](marginal-current-tree.md) · [有界平面负载时的联合尖层证明](marginal-shell-scale.md)

令 \(\Pi_R\) 为 \(L^2(\mu_c)\) 中投到时间零层全部单自旋闭线性张成的正交投影。即便系数随格距任意改变，仍有

\[
       \|\Pi_R\Psi_R(f)\|_2\longrightarrow0
       \qquad(f\in C_c^\infty(\mathbb R^3)).
 \tag{17}
\]

先考察 \(Y_R\) 为一枚固定体磁化与其横向平移 \(h\ne0\) 的差，平移格点按 \(Rh\) 取整。其对平面的交叉行 \(v_R(u)=R^2s_R E[Y_R\sigma_{(u,0)}]\) 满足

\[
 |v_R(u)|\le C_{f,h}e_R(1+|u|/R)^{-2},\qquad
 \|v_R\|_{2,R}^2:=R^{-2}\sum_u |v_R(u)|^2\le C_{f,h} e_R^2.
 \tag{18}
\]

内区用 \(\sup(G*b_R|f|)\le C b_R\chi_R\)。远区将横移转到核，逐步加性梯度及滑动红外给 \(|G(z)-G(z+(\lfloor Rh\rfloor,0))|\le C_h Rq(c|z|)/|z|\le C_h\chi_R/(R|z|^2)\)。[原格二点梯度](sharp-time-trace.md)

在二维 Brillouin 区，平面行的谱密度是 \(\rho_R(p)=\widehat G_{\rm plane}(p/R)/L_R\)，对应 Fourier 规范 \(R^{-2}\sum_u g_u e^{-ipu/R}\)。前述平面位移测度趋点质量使其谱局部弱趋常密度一。原格在两个横向坐标各自的转移表示又使 \(\rho_R\) 随各 \(|p_i|\) 分别非增。也可将原三维正谱密度在第三动量积分得到这点。对固定 \(K\)，在 \(|p|_\infty\le K\) 上的谱密度几乎处处至少为它在 \([K+1,K+2]^2\) 上的平均，故对充分大 \(R\) 有统一下界 \(c_K>0\)。对平面自旋的循环线性空间作 Fourier 分解，在此动量方窗内，以 Cauchy–Schwarz 和 Plancherel 得 \(\Pi_RY_R\) 的方差至多 \(c_K^{-1}\|v_R\|_{2,R}^2\)。窗外至多 \(C_f K^{-2}\)，因为平面投影与所有横向平移对易，且 \(R(U_{e_i}-1)Y_R\) 的范数有固定上界，差分直接作用于光滑体源。令 \(R\to\infty\) 再放大 \(K\)，即证所有固定横移差的结论。[格点傅里叶密度、逐坐标比值与弱极限](microscopic-shell-prediction.md)

对一般 \(f\)，用沿一个横轴的 \(N\) 个整数宏观平移取平均，所得固定形状记为 \(f_N\)。\(f-f_N\) 是有限个上述平移差之和。由体 GFF 核的 \(C/(1+|i-j|)\) 平移互协方差上界，有 \(\lim_R\|\Psi_R(f_N)\|_2^2\le C_f(1+\log N)/N\)。令 \(N\to\infty\) 即得 (17)。

另一方面，取 \(f\ge0\) 非零且支撑严格位于正时间，令 \(m_R=E[\Psi_R(f)\mid\sigma_{\{z_3=0\}}]\)。原格关于整个零层的最近邻条件独立及镜面对称给出准确等式

\[
 E m_R^2=E[\Psi_R(f)\Psi_R(f\circ\theta)]
     \longrightarrow C_{\mathsf G_\varphi}(f,f\circ\theta)>0,
 \qquad E|m_R-\Pi_R\Psi_R(f)|^2\longrightarrow
               C_{\mathsf G_\varphi}(f,f\circ\theta).
 \tag{19}
\]

这里 \(C_{\mathsf G_\varphi}(f,f\circ\theta)\) 取题面方差下的实际二点配对，\(\theta\) 为时间反射。固定光滑体场在这列已有 GFF 极限，式 (17)–(19) 把完整微观零层能够解释的方差全部定位到它的非线性函数。[原最近邻镜面的条件平方](plane-markov-spectrum.md)

## 同一原转移的能量和实时间读数

令 \(\rho_{g,R}\) 为上述 \(T_R(g)\Omega\) 关于 \(E=RH\) 的正谱，\(g\ne0\)。其总质量趋于 \(\|g\|_2^2\)，\(\int e^{-E}d\rho_{g,R}\to0\) 来自两个相隔 \(R\) 层的原平面互协方差。最近邻转移的单步和规则还给

\[
 \int E\,d\rho_{g,R}(E)
 \le R\int\sinh(E/R)\,d\rho_{g,R}(E)
 = R\,s_c s_R^2\sum_u g(u/R)^2
 \le C_g R/L_R ,
 \tag{20}
\]

其中 \(s_c=\cosh(2\kappa)-G(e_3)>0\)、\(\tanh\kappa=e^{-2\beta_c}\)。故 \(\rho_{g,R}([0,K])\to0\) 对每个固定 \(K\) 成立，\(\rho_{g,R}([M R/L_R,\infty))\le C_g/M\)。在极小列，\(R/L_R\to\infty\) 也由这两界和正总质量推出，而 \(R/L_R=o(\sqrt R)\)。[有限圆柱单步和规则及固定尺度耗尽](valley-transfer-noise.md)

用真实幺正演化写 \(W_R(s)=\langle T_R(g)(s)T_R(g)\rangle\)，宏观时间 \(s\) 对应格点时间 \(Rs\)。对 \(a>0\) 的正时间核，

\[
 K_R(a)=a\int_0^{1/a}(1-as)[-\operatorname{Im}W_R(s)]\,ds
       =\int\Phi(E/a)\,d\rho_{g,R}(E),\qquad
 \Phi(u)=\frac{1-\sin(u)/u}{u}.
\]

\(\Phi\ge0\)，\(\int_0^\infty\Phi(u)\,du/u=\pi/4\)。对固定 \(A\)，\(a<A\) 的积分随谱质量逃离每个有界窗而趋零。对 \(a>MR/L_R\) 的积分，由 \(\int_0^x\Phi(u)\,du/u\le Cx\) 和 (20) 至多 \(C_g/M\)。因此可选 \(A_R,M_R\to\infty\) 使 \(A_R<M_R R/L_R=o(\sqrt R)\)，且

\[
 \int_{A_R}^{M_R R/L_R} K_R(a)\,\frac{da}{a}
      \longrightarrow \frac{\pi}{4}\|g\|_2^2 .
 \tag{21}
\]

换回题面系数 \(b_RR\) 的原格平面磁化，左侧真实交换子积分乘精确因子 \(b_R^2R^4L_R\to\infty\)。它量到的是缩短时间窗内的二点谱。四个固定磁化源在同一极小列的连通极限已由 (2) 确定为零。[实时间核与 Mellin 积分](valley-transfer-noise.md)
