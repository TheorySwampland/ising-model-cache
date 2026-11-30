# 独立白外场的逐壳响应与横向半径

2026-11-30，作者推导。对每个固定外场强度，原自旋磁化在独立白外场中偏离其最佳线性预测的均方，可以逐壳分解。各个物理截断模型的非线性贡献之间有带符号的交叉项，系数由已揭示主磁化场与下一壳观测似然的相对熵决定。全部横向场只报告球半径时，平均磁化方差的修正严格为正。在原磁化高斯化的严格记录上，这项修正的精确量级为 \(1/\chi_R\)，比原 Binder 缺口还小。全部白场的非线性均方则在每个固定强度与原 Binder 正子列互为判据。[有限模的负二次权](disorder-projection.md) · [逐模有限盒实验](../output/mode-probe.md) · [单一强度参数的响应](disorder-force.md)

## 逐壳揭示

取原零场自旋，\(X_i=\sqrt{w_i}\sigma_i,\ K=\mu XX^{\mathsf T},\ u_i=\sqrt{a_i(Ga)_i},\ Y=u\cdot X\)，其中 \(w_i=a_i/(Ga)_i\)，限于 \(a_i>0\)。于是 \(Ku=u,\ |u|=1,\ \mu Y^2=1\)，且 \(|X|^2=b=\operatorname{tr}K\) 在每份自旋上确定。写 \(d=3-\mu Y^4\)。取固定 \(t>0\)、与自旋独立的 \(g\sim\gamma=N(0,I)\)、\(U=u\cdot g\)。按正交壳揭示 \(g\)，第一壳为 \(\mathbb Ru\)，其余可取 \(K\) 的任意分组特征空间。设 \(P_j\) 是至第 \(j\) 壳的投影，\(P_0=0,\ P_J=I,\ Q_j=P_j-P_{j-1}\)，\(\mathcal F_j=\sigma(P_jg)\)。置

\[
 L_j=\mu\exp(\sqrt t\,P_j g\cdot X-t|P_jX|^2/2),\quad
 M_j=\frac{\partial_U\log L_j}{\sqrt t},\quad
 V_j=\frac{\partial_U^2\log L_j}{t}\qquad(j\ge1).
\]

\(M_j,V_j\) 是这份截断权下的真实磁化均值及方差，满秩时恰是原模型在普通实场中的热读数。\(L_0=1,\ L_j=E_\gamma[L_J\mid\mathcal F_j]\)。令 \(\ell_j=L_j/L_{j-1}\) 且 \(k_j=-E_\gamma[\log\ell_j\mid\mathcal F_{j-1}]\)。给定已揭示的坐标，\(\ell_j\,d\gamma_j\) 为下一壳的预测数据律，\(k_j=\mathrm{KL}(\gamma_j\Vert\ell_j\gamma_j)\ge0\)。以下所有外场平均均用原独立白噪声。精确有

\[
 \boxed{\quad
 t(E_\gamma V_J-E_\gamma V_1)
      =-\sum_{j=2}^J E_\gamma[(U^2-1)k_j].\quad}                      \tag{1}
\]

证明只需将 \(\log L_J-\log L_1=\sum_{j\ge2}\log\ell_j\) 对 \(U\) 作两次高斯分部积分，再给定 \(\mathcal F_{j-1}\)。相应的逐环境均值式是

\[
 E_\gamma[M_J\mid\mathcal F_i]
   =M_i-\frac1{\sqrt t}\partial_U E_\gamma\!\left[
                           \sum_{j>i}k_j\mid\mathcal F_i\right],
 \qquad 1\le i\le J.                                                   \tag{2}
\]

有限图自旋有界，固定 \(R\) 时所有对数导数与所需高斯矩可积。题面采用无限自由态时，在每个固定 \(R\) 先穷竭自由盒，有限支撑自旋边际足以定义全部式子。

每项 \(k_j\) 可直接沿该壳的白噪声布朗运动积分。固定旧壳的自旋权，在新壳以 \(0\le s\le t\) 逐次加入 \(B_s\cdot Q_jX-s|Q_jX|^2/2\)，其中 \(B\) 是该壳的独立标准布朗运动。以 \(m_s\) 表示此时自旋 \(X\) 的热均值，配分函数相对旧值的对数满足 \(d\log\ell_s=Q_jm_s\cdot dB_s-|Q_jm_s|^2ds/2\)。故

\[
 k_j=\frac12\int_0^t E_{\gamma_j}|Q_jm_s|^2\,ds .                   \tag{3}
\]

把 (3) 代回 (1)，每一壳与纵向场平方的正负配对都可在同一顺序的噪声实验中测量。壳顺序可以改变各个配对，总和由两个端点固定。

## 非线性壳能量的交叉项

用 \(\mathcal H_{\ge3}\) 表示白高斯的三阶及以上 Hermite 混沌投影。磁化对全部 \(g\) 同时换号为奇，故 \(q_J=\mathcal H_{\ge3}M_J\) 恰是扣去全部坐标的最优白线性预测后的余量。置 \(e_j=\mathcal H_{\ge3}\partial_U\log\ell_j/\sqrt t\)。有

\[
 \boxed{\quad N(t):=E_\gamma q_J^2
 =\sum_{j=1}^J\|e_j\|_2^2
   -\frac2{\sqrt t}\sum_{i<j}
            \langle e_i,\mathcal H_{\ge3}\partial_U k_j\rangle_\gamma .\quad} \tag{4}
\]

事实上 \(q_J=\sum e_j\)，\(e_i\) 在 \(\mathcal F_i\) 可测。对 \(i<j\)，将第二因子条件到 \(\mathcal F_{j-1}\) 时，白噪声正交投影与混沌次数投影交换，且 \(\partial_U\) 与未揭示壳的积分交换。这给出 (4) 中每个交叉项的符号和系数。若按真正最优的部分预测分解，\(N(t)=\sum_j\|E_\gamma(q_J\mid\mathcal F_j)-E_\gamma(q_J\mid\mathcal F_{j-1})\|_2^2\)，这些项彼此正交。式 (2) 给出从实际截断自旋权算出的 \(M_i\) 到这份最优预测的全部修正。

## 横向半径的正号

令 \(P=uu^{\mathsf T}\)、\(n=\operatorname{rank}(I-P)\ge1\)、\(R_\perp=|(I-P)g|^2\sim\chi_n^2\)。只揭示 \((U,R_\perp)\)，令 \(L_{\rm rad}=E_\gamma[L_J\mid U,R_\perp]\)，\(V_{\rm rad}=t^{-1}\partial_U^2\log L_{\rm rad}\)。给定 \(U\) 的秩一自旋权记为 \(\pi_U\)，它正比于 \(e^{\sqrt t UY-tY^2/2}\mu\)。取 \(\lambda=t(b-Y^2)\)，由确定长度，

\[
 \frac{L_{\rm rad}}{L_1}=h_U(q)=E_{\pi_U}h_\lambda(q),\qquad
 h_\lambda(q)=e^{-\lambda/2}
       \sum_{k\ge0}\frac{(\lambda q/4)^k}{k!(n/2)_k},\qquad q=R_\perp. \tag{5}
\]

这里 \((n/2)_k\) 是上升阶乘。\(h_\lambda\) 是中心白噪声半径相对密度的非中心 \(\chi^2\) 似然，由球面平均高斯位移指数得到。\(k_{\rm rad}(U)=-E_{\chi_n^2}\log h_U(q)\) 是 \(|U|\) 的递减函数。因此每个 \(t>0\) 均有

\[
 E_\gamma V_{\rm rad}-E_\gamma V_1
     =-t^{-1}E_\gamma[(U^2-1)k_{\rm rad}(U)]\ge0.                     \tag{6}
\]

若原态的 \(Y^2\) 取至少两个不同的值，不等式严格。证明如下。\(\pi_U\) 的 \(|Y|\) 边际相对 \(|U|=0\) 增加因子 \(\cosh(\sqrt t |U||Y|)\)，对两个递增的 \(|U|\) 其似然比随 \(|Y|\) 递增，因而随 \(\lambda\) 递减。若 \(q'>q\)，则 \(h_\lambda(q')/h_\lambda(q)\) 随 \(\lambda\) 递增。确实，将 (5) 的正系数幂级数按 \(k\) 正规化后，\(\log(\lambda q)\) 的对数配分函数二阶导数是 \(k\) 的方差。合并这两个似然比顺序，若 \(0\le U_1<U_2\)，\(h_{U_1}(q)/h_{U_2}(q)\) 随 \(q\) 递增。具体可把该比写为对 \(\lambda\) 的旧混合权之比的条件均值，再应用 \(q\) 的似然比次序。每个 \(h_U(q)\) 自身也随 \(q\) 递增。记 \(P_i=h_{U_i}\gamma_{\rm rad}\)，于是

\[
 k_{\rm rad}(U_1)-k_{\rm rad}(U_2)
   =-E_{\gamma_{\rm rad}}\log(h_{U_1}/h_{U_2})
   \ge -E_{P_2}\log(h_{U_1}/h_{U_2})
   =\mathrm{KL}(P_2\Vert P_1)\ge0.
\]

当 \(\lambda\) 的支撑含两点，以上似然比严格有序，两个混合分布不同。这证明 (6) 的严格情形。半径之后再揭示横向方向，其相对熵按同一链式法则与 \(U^2-1\) 配对。这个角向配对需要另行估计。

## 半径贡献的量级

令 \(m_2(U)=E_{\pi_U}Y^2\)。设 \(b\to\infty,\ b=o(\sqrt n)\)，则每个固定 \(t>0\) 上，

\[
 E_\gamma V_{\rm rad}-E_\gamma V_1
   =\frac{tb}{2n}E_\gamma[(U^2-1)m_2(U)]
      +O_t\!\left(\frac1n+\frac{b^2}{n^{3/2}}\right).                \tag{7}
\]

在 \(p_*<3/2\) 的严格二点记录，\(n\asymp R^3,\ b\asymp R^3/\chi_R\)，且 \(\chi_R/R^{3/2}\to\infty\)，因此有上述大小条件。\(b\) 的双边界可从记录上 \(F_i=(Ga)_i\asymp\sqrt{\chi_R/R^3}\) 以及 \(\sum_i a_i\asymp\sqrt{R^3/\chi_R}\) 直接相除求和得到。如果 \(d\to0\)，原 \(Y\) 趋于标准高斯，给定每个 \(U\) 的 \(\pi_U\) 中 \(m_2(U)\to(1+t)^{-1}+tU^2/(1+t)^2\)。这是固定实数场下有界连续的带权积分。分母由 Jensen 下盖于 \(e^{-t/2}\)，分子将 \(|Y|\le 4|U|/\sqrt t\) 与外部划分后得 \(m_2(U)\le C_t(1+U^2)\)。支配收敛及 (7) 给

\[
 E_\gamma V_{\rm rad}-E_\gamma V_1
      =\left[\frac{t^2}{(1+t)^2}+o(1)\right]\frac bn
      \asymp_t\chi_R^{-1}=o(d).                                      \tag{8}
\]

最后一项使用原自旋的 \(d\ge c_\varphi\chi_R/R^3\) 和严格记录的 \(\chi_R^2/R^3\to\infty\)。[严格记录的均匀校准](vertical-response.md) · [严格记录的幂包络](response-intersection.md) · [硬自旋四点下界](thermal-window.md)

证明 (7)。对 \(q=|g_\perp|^2\) 写 \(S(q)=(q-n)/(2n)\)。有 \(E S=0,\ E S^2=1/(2n)\)。将球面平均的高斯位移指数按多元 Hermite 次数展开，有 \(h_\lambda=\sum_{k\ge0}\lambda^k H_k\)，\(H_k\) 在第 \(2k\) 次混沌中，\(H_0=1,H_1=S\)。两个独立均匀球面方向 \(\omega,\omega'\) 给

\[
 E_{\gamma_{\rm rad}}[h_\lambda h_{\lambda'}]
  =E_{\omega,\omega'}e^{\sqrt{\lambda\lambda'}\,\omega\cdot\omega'}
  =\sum_{k\ge0}\frac{(\lambda\lambda')^k}{4^k k!(n/2)_k}.
\]

故 \(\|H_k\|_2^2\le[(2n)^k k!]^{-1}\)。用高斯超收缩的 \(\|H_k\|_p\le (p-1)^k\|H_k\|_2\)，任意固定 \(p\ge2\)、\(0\le\lambda\le tb\) 上有

\[
 \|h_\lambda-1-\lambda S\|_p\le C_{p,t}\lambda^2/n,\qquad
 \|\partial_\lambda h_\lambda-S\|_p\le C_{p,t}\lambda/n .
\]

对数的误差还需逆矩。令 \(z=\lambda q/(2n)\)，(5) 的级数除去 \(e^{-\lambda/2}\) 可写为 \(e^z\) 乘 \(\operatorname{Pois}(z)\) 下的 \(\prod_{j=0}^{k-1}(1+2j/n)^{-1}\) 的均值。由 \(\log(1+x)\le x\) 后对 \(e^{-k(k-1)/n}\) 用 Jensen，得 \(h_\lambda(q)\ge e^{-\lambda/2+z-z^2/n}\)。在 \(q\le2n\) 由此可用 \(\exp[tb(n-q)_+/(2n)+t^2b^2/n]\) 上盖全部逆数；在 \(q>2n\) 用 \(h_\lambda\) 单调和 \(q=2n\) 的界。中心 \(\chi_n^2\) 的 Laplace 变换及 \(b=o(\sqrt n)\) 使此上盖的每个固定矩一致有界。任意这些似然的概率混合享有同一逆矩界。

令 \(x_*=h_{tb}-1,\ \Delta=h_U-h_{tb}\)，则 \(\|x_*-tbS\|_p\le C b^2/n\)、\(\|\Delta+t m_2 S\|_p\le C b m_2/n\)，且 \(E\Delta=0\)，这些概率范数只对横向中心半径求。对 \(x_v=x_*+v\Delta\) 沿 \(0\le v\le1\) 展开负对数差，得到 \(\int_0^1 E[\Delta x_v/(1+x_v)]dv\)。用上面的范数和逆矩，以 \(E[\Delta x_v]\) 替代其中被积式的总误差至多 \(C b^2 m_2/n^{3/2}\)，因为 \(m_2\le b\)。因此

\[
 k_{\rm rad}(U)+E_{\gamma_{\rm rad}}\log h_{tb}
  =-\frac{t^2 b\,m_2(U)}{2n}
      +O_t\!\left(\frac{m_2(U)^2}{n}
               +\frac{b^2m_2(U)}{n^{3/2}}\right).
\]

常数项对 \(U^2-1\) 的积分为零，用上面 \(m_2(U)\) 的二次多项式界即得 (7)。

## 主模的三阶混沌与角向项

令 \(v=1+t\)、\(H_3(z)=z^3-3z\)。在任意 \(d\to0\) 的序列和固定 \(t>0\) 上，有精确的首项

\[
 \mathcal H_{\ge3}M_1(U)
      =-\frac{t^{3/2}d}{6v^4}H_3(U)+O_{L^2(\gamma),t}(d^{3/2}),
 \qquad E_\gamma V_1-\frac1v
      =\frac{t^2d}{2v^4}+O_t(d^{3/2}).                                \tag{9}
\]

为证明，令 \(p\) 为 \(\sqrt t\,Y+N\) 的密度，独立 \(N\) 标准正态，\(\phi_v\) 是方差 \(v\) 的高斯密度。\(M_1=(\partial_U\log p+U)/\sqrt t\)。对 \(Y+N/\sqrt t\) 应用已有的相对密度及一阶导数展开，然后缩放到 \(U\)，给出 \(p/\phi_v=1-t^2 d H_4(U/\sqrt v)/(24v^2)+O_t(d^{3/2}(1+|U|)^C)\)。在足够缓慢增长的 \(|U|\le d^{-c}\) 区间，求对数和导数保留这种多项式误差；区间外 \(M_1^2\le m_2(U)\le C_t(1+U^2)\)，在白高斯底测度下的所有固定矩误差均可吸收。因此 \(M_1-\sqrt t U/v=-t^{3/2}d H_3(U/\sqrt v)/(6v^{5/2})+O_{L^2,t}(d^{3/2})\)。用 \(H_3(U/\sqrt v)=v^{-3/2}(H_3(U)-3tU)\)，并用 \(\sqrt t E_\gamma V_1=E_\gamma[UM_1]\) 即得 (9)。秩一磁化的白非线性均方等于 \(t^3d^2/(6v^8)+O_t(d^{5/2})\)。[一维平滑后相对密度的可微展开，式 (13)](transport-correction.md)

若 \(\Omega=g_\perp/|g_\perp|\)，定义 \(k_{\rm ang}(U,q)=-E_\Omega[\log(L_J/L_{\rm rad})\mid U,q]\)。结合 (1)、(8)、(9)，在严格高斯化记录上

\[
 E_\gamma V_J-\frac1{1+t}
    =\frac{t^2d}{2(1+t)^4}
        -\frac1t E_\gamma[(U^2-1)k_{\rm ang}(U,R_\perp)]
        +o_t(d).                                                       \tag{10}
\]

完整场的主模偏离在 \(d\) 一次精度内仅需扣除这枚角向熵的纵向有符号系数。角向观测保留每个实际格点上的普通白场。直接在一串三维尺度上从下控制有界强度的完整平均偏差，仍需要这个角向项的物理估计。

## 一条最近邻键上的角向换号

取两自旋、零场、任一有限铁磁耦合，相关系数记为 \(0<\rho<1\)。取 \(Y=A\sigma_1+B\sigma_2\) 且 \(A>B>0,\ \mu Y^2=1\)，仍用上述 \(w_i,u_i\)。取横向自旋读数 \(Z=(-u_2,u_1)\cdot X\)，则 \(\mu YZ=0\)、\(Y^2+Z^2=b\)。在这一维横向空间，球半径以外的数据仅是一个符号。对固定图令 \(J_{31}=\kappa(Y,Y,Y,Z)\)，则

\[
 E_\gamma V_J-E_\gamma V_{\rm rad}
      =-\tfrac23 J_{31}^2 t^3+O_\Gamma(t^4)\qquad(t\downarrow0).    \tag{10a}
\]

确实，固定 \(U\) 及横向白场半径 \(r=|g_\perp|\)，令 \(L_+,L_-\) 为两个实际符号的完整似然，有 \(k_{\rm ang}=\log\cosh((\log L_+-\log L_-)/2)\)。二阶项的交叉协方差为零，且 \(\kappa(Y,Z,Z,Z)=-J_{31}\)，因为 \(\mu YZ=0,\ Z^2=b-Y^2\)。分别展开两个压力，半对数比的首项是 \(t^2 J_{31}Ur(U^2-r^2)/6\)。对给定有限图，实场中固定阶累积量一致有界，Taylor 余项受常数乘 \(t^3(|U|+r)^6\) 控制。再展开 \(\log\cosh\)，所得余项乘 \(U^2-1\) 后的高斯积分为 \(O_\Gamma(t^5)\)。用 \(E[(U^2-1)U^2r^2(U^2-r^2)^2]=48\) 代入角向的 (1) 得 (10a)。\(J_{31}=\mu Y^3 Z\ne0\)，因为 \(Y^3=(A^3+3AB^2)\sigma_1+(3A^2B+B^3)\sigma_2\) 的系数同 \(Y\) 的系数不成比例，两自旋协方差矩阵可逆。

同一个模型的强场可以给相反的符号。记 \(x_i=\sqrt{w_i}\)，则

\[
 \lim_{t\to\infty}\sqrt{\frac{\pi t}{2}}\,
           (E_\gamma V_J-E_\gamma V_{\rm rad})
   = A u_1+B u_2
      -\left(A-B+\frac{2B}{\sqrt{1+(x_1/x_2)^2}}\right).             \tag{10b}
\]

完整外场的首项来自 \(\sqrt t E_\gamma V_J=E_\gamma[U M_J]\)，各自旋在给定 \(g_i\ne0\) 时趋于 \(\operatorname{sgn}g_i\)。对半径实验同样作 \(U\) 分部积分。在 \(U>0\) 处有两个候选读数 \(A+B\) 及 \(A-B\)，其横向模分别为 \(|u_1 x_2-u_2 x_1|\) 和 \(u_1 x_2+u_2 x_1\)。自旋在 (5) 中按 \(\sqrt t\) 指数择取 \(UY+r|Z|\) 最大者。因 \(u_2x_1/(u_1x_2)=(Ga)_2/(Ga)_1<1\)，较大读数当且仅当 \(U>(x_1/x_2)r\) 胜出。平局概率零，负 \(U\) 用对称性。利用 \(E[|U|\mathbf1_{|U|>c|g_\perp|}]=\sqrt{2/\pi}/\sqrt{1+c^2}\) 即得 (10b)。

固定权比 \(A:B=4:1\)。当 \(\rho\uparrow1\)，(10b) 的右边趋于 \((7-3\sqrt5)/(5\sqrt5)>0\)。因此选定一个充分大的**有限**铁磁耦合后，角向修正先在小强度为负，再在大强度为正。这个反例在真实单键和每个相同强度的白噪声底测度上实现。它确定了 (10) 中所需的角向符号无法由铁磁性单独决定。[完整两点场的强度比较](white-variance.md)


## 任意固定强度的双向判别

在有统一严格二点包络的尺度，任给固定 \(t>0\)，存在只依赖 \(t\) 及该包络的正常数与指数，使

\[
 c_t d^{p_t}\le N(t)\le C_t d^{\eta_t}.
 \qquad\text{在 }0<t<1\text{ 可取左端的 }p_t=2.                      \tag{11}
\]

因此原零场 Binder 正子列等价于在同一串严格记录、一个预定强度下，全部真实独立外场壳的非线性均方具有正上极限。下界的证明允许用辅助观测的似然作积分权，最终的 \(N(t)\) 始终由独立无序抽样定义。

令 \(dP=L_Jd\gamma\)，辅助输入为 \(g=\sqrt t X+N_0\)，其中 \(N_0\) 为独立标准高斯向量。\(P\) 下最佳线性系数是 \(b_*=\sqrt t\,u/(1+t)\)，因为 \(\operatorname{Cov}_P(g)=I+tK\)。取 \(S=U^3-3(1+t)U\)，并在 \(P\) 下去掉它对全部线性坐标的投影，\(S^\perp=S-c\cdot g,\ c=(I+tK)^{-1}E_P[g S]\)。有 \(\|c\|\le C_t\)，由 \(S\) 的有界二阶矩以及 \(\|\operatorname{Cov}_P(g)\|=1+t\) 可得。若 \(b_\gamma\) 是实际白底上的最佳线性系数，则

\[
 E_\gamma[(M_J-b_\gamma\cdot g)L_J S^\perp]
   =E_P[(M_J-b_*\cdot g)S]
   =-\frac{t^{3/2}}{1+t}\,d .                                        \tag{12}
\]

第一步同时使用两个 \(P\) 下的线性正交关系。第二步用 \(E_P[M_J\mid g]=M_J=E_P[Y\mid g]\)，然后对 \(U=\sqrt t Y+N\) 的标量高斯噪声积分。三次读数在辅助观测下的这个基本矩关系已有推导；此处另去掉全部线性回归，以便在原 iid 外场计算最优非线性均方。[观测三次恒等式](strong-observation.md)

若 \(t<1\)，取 \(s\in(t,1)\)。强度 \(s\) 的满秩似然由双副本行列式界在 \(L^2(\gamma)\) 一致有界。将它用 OU 半群平滑到强度 \(t\)，高斯超收缩给 \(\|L_J\|_{L^{1+s/t}(\gamma)}\le C_s\)。所以 \(\|L_J S^\perp\|_2\le C_t\)，对 (12) 用 Cauchy–Schwarz 得 \(N(t)\ge c_t d^2\)。[双副本行列式与白噪声 OU 流](disorder-projection.md)

一般固定 \(t\)，已有某个 \(\delta=\delta(t)>0\) 使 \(\|L_J\|_{1+\delta}\) 一致有界。取 \(\delta\le1\)、\(p=2(1+\delta)/\delta\)。\(M_J\) 关于 \(g\) 的梯度为 \(\sqrt t\,\operatorname{Cov}_{\sqrt t g}(X)u\)，算子界使其范数至多 \(\sqrt t\)，且 \(M_J\) 为奇。其线性回归也是 Lipschitz 常数至多 \(\sqrt t\) 的奇函数，故 \(r=M_J-b_\gamma\cdot g\) 在白高斯下有任意固定阶的一致矩。对 (12) 作 Hölder 得 \(d\le C_t\|r\|_p\)，而 \(L^2,L^{2p}\) 间的插值给 \(\|r\|_p\le C_t\|r\|_2^{1/(p-1)}\)。这证明 (11) 左端可取 \(p_t=2(p-1)\)。右端直接用已有完整外场均值的正幂误差，以 \(b_*\cdot g\) 作白底线性候选，并同样用一致高阶矩插值到二阶。[全强度似然矩](strong-observation.md) · [真实白场均值的幂误差，式 (6)](observation-extrapolation.md) · [任意实场的协方差比较](https://arxiv.org/abs/2107.09243)

式 (4) 或等价的最优逐壳正交分解只须测同一固定强度。单凭有限盒主模解释份额还不能确定其余谱壳的总能量在无界尺度上的大小。

## 每个谱壳的真实磁响应涨落

现在只使用**完整普通外场**的热协方差 \(H_g=\operatorname{Cov}_{\sqrt t g\cdot X}(X)\)、\(\bar H=E_\gamma H_g\)。给任意正交空间投影 \(Q\)，取两份独立标准白场 \(g,g'\)，令 \(g_\rho=\rho g+\sqrt{1-\rho^2}\,g'\)。定义

\[
 I_Q=\tfrac12E_\gamma\|Q(H_g-H_{g'})u\|^2,\qquad
 N_Q=t\int_0^1 E_\gamma\langle Q(H_g-\bar H)u,\,
                                  Q(H_{g_\rho}-\bar H)u\rangle\,d\rho .
\]

设 \(B_0=\operatorname{tr}K^2\)。在每一有限图、每一强度，有绝对常数 \(C\) 使

\[
       \frac{(t I_Q)^2}{t+Ct^2B_0}\le N_Q\le\frac{t I_Q}{3},\qquad
                     \sum_j N_{Q_j}=N(t).                             \tag{13}
\]

每个 \(N_Q\) 的被积函数非负。这里按每个 Hermite 单项式在不同空间壳中出现的坐标比例分配其能量；这一分配与壳揭示的顺序无关。式 (4) 则衡量真正截断自旋权之间的带符号相互作用。结合 (11)、(13)，只须在两份独立产生的外场中分别测量纵向磁响应向量的样本间差，即有固定强度的双向 Binder 判别。

关键是任意实场 \(h\) 下都有

\[
 \|\kappa_h(Y,X,X)\|_{\rm HS}\le C\sqrt{B_0},\qquad
 \|\partial_u^k\operatorname{Cov}_h(X)\|_{\rm HS}
       \le C\,2^k k!\sqrt{B_0}\quad(k\ge1).                            \tag{14}
\]

证明中对沿 \(u\) 的复磁场 \(h+zu\) 延拓协方差矩阵。在实部的自旋律 \(\nu=\mu_{h+(\Re z)u}\) 中令 \(m=E_\nu X\)、\(A f=E_\nu[(X-m)f]\)，从 \(L^2(\nu)\) 映至格点坐标空间。于是 \(AA^*=\operatorname{Cov}_\nu X\)，而任意实场协方差比较给 \(\|A\|_{\rm op}\le1,\ \|A\|_{S^4}^2=\|\operatorname{Cov}_\nu X\|_{\rm HS}\le\sqrt{B_0}\)。对 \(|y|=|\Im z|\le1\)，\(|E_\nu e^{iyY}|\ge1-y^2\operatorname{Var}_\nu Y/2\ge1/2\)，因为中心化后的实部由 \(\cos v\ge1-v^2/2\) 控制。置 \(\xi=e^{iyY}/E_\nu e^{iyY}\)。复协方差等于 \(A M_\xi A^*-(A\xi)(A\xi)^{\mathsf T}\)，其中 \(M_\xi\) 是乘法算子。第一项的 Hilbert–Schmidt 范数至多 \(\|A\|_{S^4}^2\|\xi\|_\infty\)，第二项至多 \(\|A\|_{\rm op}^2\|\xi\|_2^2\)。由于 \(B_0\ge1\)，半径 \(1/2\) 的 Cauchy 积分公式给 (14)。这一步控制每份物理外场，包括极少出现的样本。[任意实场的协方差上界](monotone-noise.md) · [Ding–Song–Sun 原文](https://arxiv.org/abs/2107.09243)

写 \(M_{[j]}\) 为同一完整 \(M_J\) 在白高斯第 \(j\) 阶的投影，\(A_j=\|M_{[j]}\|_2^2\)。有 \(\nabla M_J=\sqrt t H_g u\)、\(\|\nabla^2 M_J\|_{\rm HS}\le Ct\sqrt{B_0}\)。高斯各阶等距给

\[
 \sum_{j\ge1} j^2 A_j
 =E_\gamma\|\nabla M_J\|^2+E_\gamma\|\nabla^2M_J\|_{\rm HS}^2
 \le t+Ct^2B_0 .                                                      \tag{15}
\]

令 \(b_{j,Q}=E_\gamma\|Q\nabla M_{[j]}\|^2\)，经 Mehler 公式，\(N_Q=\sum_{j\ge3}b_{j,Q}/j,\ t I_Q=\sum_{j\ge3}b_{j,Q}\)，因为第 \(j\) 阶的梯度是第 \(j-1\) 阶，且偶数阶 \(M_{[j]}\) 为零。由此显出各项符号，求和后用 \(\sum_Q b_{j,Q}=j A_j\) 得 (13) 的等式。对 \(\sum_{j\ge3}b_{j,Q}\) 用 Cauchy–Schwarz，并用 \(\sum_j j b_{j,Q}\le\sum_j j^2A_j\)，得 (13) 的下界。特别地，高于次数 \(k\) 的磁化能量至多为 \(Ct^2B_0/[k(k+1)]\)，因为二阶导数的平方和是 \(\sum j(j-1)A_j\)。

最后，按 \(K\) 的大特征值保留包含 \(u\) 的 \(m\) 个方向，投影记为 \(P\)。由有限模逼近和白底条件期望的最优性，\(\delta_P^2=E_\gamma|M_J-E_\gamma(M_J\mid Pg)|^2\) 在严格记录上满足 \(\lim_{m\to\infty}\limsup_R\delta_P=0\)，此处无需假设 \(d\to0\)。投影所舍的 Hermite 单项式恰为至少有一个横向指标者。对这些项在 (15) 中再用 Cauchy–Schwarz，由高斯条件期望的微分公式得

\[
 t E_\gamma\|H_g u-P E_\gamma[H_g u\mid Pg]\|^2
  \le \delta_P\sqrt{t+Ct^2B_0}.                                       \tag{16}
\]

所以检测 (11) 的固定正缺口时，宏观协方差模的有限集合同时足以承载外场坐标及所测的响应方向。更精确地，在给定严格记录上 \(\limsup_R d>0\) 当且仅当某个固定 \(m\) 的 \(\limsup_R I_{P_m}>0\)。式 (16) 给的是绝对误差，在缺口趋零时，角向项 (10) 的相对精度仍然需要独立估计。[白底有限模极限，式 (2)](disorder-projection.md)
