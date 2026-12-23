# 空间刚度交叉处的相干磁化与横场能量

2026-12-01。在每站裸质量 \(1/N\) 的真实近邻高斯网中，给定原自旋后的横场位移含有一项微观能量和一条由原磁腿决定的空间轮廓。二者在交叉刚度有不同的观测结果。记 \(l=K_RR\)、\(d=3-\mu Y^4\)。**若 \(l\sqrt d\to\infty\)，全部原自旋与 Hubbard 平均模的联合律已在 \(\chi^2\) 中趋于参照律，无须选择易感率记录。** 若同时比较完整横场，仍需原迹条件 \(T_0\to0\)。在 \(l\sqrt d\to\lambda\in(0,\infty)\) 的高斯化候选序列上，下文计算减去 \(T_0/2\) 后的自由能、全部自旋的等效二次倾斜、确定空间方向与原快照读数的联合极限。在 \(K_R=k/R\) 处还得到真实局域平衡在 \(1/d\) 指数精度上的正反馈。[平质量局域网和完整实验的判据](tilted-local-stiffness.md) · [原临界场的空间涨落](tilted-spatial-fluctuation.md)

## 无记录的平方迹

沿用原体磁源 \(Y=\sum_i a_i\sigma_i\)、\(\mu Y^2=1\)、\(X_i=a_i\sigma_i\)、\(G_{ij}=\mu(\sigma_i\sigma_j)\)、\(F=Ga\)、\(\pi_i=a_iF_i\)。有 \(\sum_i\pi_i=1\)、\(\|\pi\|_\infty\le C/N\)。辅助立方的边长 \(m\asymp R\)、\(N=m^3\)。在 \(C=C_\perp\) 上加 \(b_0 l^{-1}\mathbf1\mathbf1^\mathsf T\) 得逐项非负的半正定 \(C_+\)。写 \(J=\operatorname{diag}(a)C_+\operatorname{diag}(a)\)、\(T_0=\operatorname{tr}(JG)\)。原 Neumann 核界给
\[
  0\le C_+(i,j)\le \frac C l\left(1+\frac R{1+|i-j|}\right),\qquad
  \|C_+\pi\|_\infty\le C/l .
 \tag{1}
\]
第二式用 \(C_+\) 行和 \(b_0N/l\)。下文的场能为 \(D=X^\mathsf T C X/2\)，其未经倾斜的原均值恰为 \((T_0-b_0/l)/2\)。参照 \(P_0\) 先取临界倾斜 \(\nu\propto e^{Y^2/2}\mu\)、在给定自旋时取 \(t=Y+N(0,1)\)，再独立抽 \(\eta\sim N(0,C)\)。实际局域网 \(P_1\) 使用 \(t=\bar H,\ \eta=H-\bar H\mathbf1\)，相对 \(P_0\) 的完整似然正比于 \(e^{X\cdot\eta}\)。忘掉 \(\eta\) 后其似然正比于 \(e^D\)，条件于 \(t\) 的参照自旋为原物理 Gibbs 律 \(\mu_t\propto e^{tY}\mu\)。[真实局域弹簧与条件高斯律](tilted-dipole-local-field.md)

从概率 \(a_i a_jG_{ij}\) 独立抽两对真实磁端 \((I,J_1),(I',J'_1)\)。每个单端的分布均为 \(\pi\)。于是
\[
 \operatorname{tr}[(JG)^2]
   = E[C_+(I,I')C_+(J_1,J'_1)]
   \le E_{\pi\otimes\pi}C_+(I,I')^2 \le C/l^2 .
 \tag{2}
\]
最后一步在三维求和 \((1+|i-j|)^{-2}\)，并用 \(\pi_i\le C/N\)。这里只估计平方迹。微观的一次迹 \(T_0\) 全程保留。

定义从原二点即可计算的量
\[
  b_R=l\,\pi^\mathsf T C\pi,\qquad
  \lambda_R=l\sqrt d,\qquad \alpha_R=b_R/(2\lambda_R).
 \tag{3}
\]
在题设将源放在第一坐标首四分之一的几何中，第一非恒定余弦模及 (1) 给 \(c\le b_R\le C\) 于 \(l\ge1\)。若 \(m/R\to\gamma>0\)，离散测度 \(\sum_i\pi_i\delta_{i/m}\Rightarrow\pi_\infty\)，且 \(l\to\infty\)，则 \(b_R\) 收敛到
\[
  b=\gamma^{-1}\sum_{n\in\mathbb N_0^3\setminus\{0\}}
        \frac{|\int e_n\,d\pi_\infty|^2}{\pi_{\rm circ}^2|n|^2}.
 \tag{4}
\]
这里 \(\pi_{\rm circ}\) 为圆周率，\(e_n\) 是单位立方归一的 Neumann 余弦函数。离散单位模记为 \(w_n\)，单项系数是 \(l/[1+K_RN\,4\sum_j\sin^2(\pi_{\rm circ} n_j/(2m))]\)。尾部由 \(\sum_n|\pi\cdot\sqrt Nw_n|^2=N\sum_i\pi_i^2\le C\) 和 \(C/|n|^2\) 控制，固定模由弱收敛给极限。这就是 \(\pi_\infty\) 去掉均匀质量后的 Neumann 能量。

## 在真实普通场中扣除微观迹

以下首先对有限原自旋自由盒使用标准 Gibbs 不等式。令 \(G_s\) 是把 \(sJ\) 加入原相互作用后的零场二点，\(m_{s,t}\) 是在该模型上另施 \(ta\) 的均值向量，\(G_{s,t}^{\rm c}\) 是其连通二点。对任意固定 \(p>0,\ 0\le s\le p\)，当 \(l\to\infty\)，正耦合矩阵插值结合 (1)–(2) 给
\[
 \begin{aligned}
 0&\le\operatorname{tr}[J(G_s-G)]\le C_p/l^2,\\
 F&\le G_sa\le(1+C_p/l)F,\qquad v_s=a^\mathsf T G_sa\le1+C_p/l,\\
 0&\le m_{0,t}\le m_{s,t}\le t(1+C_p/l)F\qquad(t\ge0).
 \end{aligned} \tag{5}
\]
确实 \(JG a\le C a/l\)，逐项几何级数把 \(G_s\) 上盖于 \(G(I-sJG)^{-1}\)。迹增量由 (2) 与 \(\|G^{1/2}JG^{1/2}\|\le C/l\) 支付。最后一行使用 GKS 温度单调及全非负场的协方差上界。负 \(t\) 用翻号。固定 \(R,t,s\) 后先耗尽原自由盒即可应用于题定无限原态。在有限盒可按其真实原方差校准再取极限，辅助盒一直固定。[原正温移的二点插值](interaction-interpolation.md) · [普通实场的逐项协方差上界](https://arxiv.org/abs/2107.09243)

设
\[
     U=d^{1/4}t,\qquad V_R(U)=t^2/2-\log\mu(e^{tY}) .
\]
令 \(m(t)=\mu_tY\)，由非负源的 GKS、Lee–Yang 有
\[
 0\le t F_i-m_{0,t,i},\quad
 0\le t-m(t)\le d t^3/6,\qquad
 t(t-m(t))=U V_R'(U)\le4 V_R(U)\quad(t\ge0).
 \tag{6}
\]
最后一式逐零点用 \(x\psi'(x)\le2\psi(x)\)、\(\psi(x)=x-\log(1+x)\)。GKS 还给非中心二点在正场不减，配合 (5) 得
\(0\le G_s-G_{s,t}^{\rm c}\le m_{s,t}m_{s,t}^\mathsf T\) 逐项成立。对格距不超过 \(\epsilon R\) 的项，(1)、\(\|\pi\|_\infty\le C/N\) 将 \(J\) 加权的这项损失上盖于 \(C_p(t^2/l)(\epsilon+1/R)^2\)。其余格对上 \(C_+\le C/(\epsilon l)\)，而未乘 \(C_+\) 的损失总量至多 \(v_s\)。因此只要 \(l\to\infty\)、\(t^2/l\) 有界，先取尺度极限再取 \(\epsilon\downarrow0\)，便有
\[
       \operatorname{tr}(J G_{s,t}^{\rm c})=T_0+o(1)
 \tag{7}
\]
一致于上述 \(s\)。它给的是绝对误差，即使 \(T_0\) 随尺度增长。

对 \(\lambda_R\) 有正下界且 \(|U|\le M\)，设 \(q_{s,t}=(a_i m_{s,t,i})_i\)。取 \(t\ge0\)，(5)–(6) 给
\[
 \|q_{s,t}-t\pi\|_1\le C_p t/l+d t^3/6,\qquad
       |q_{s,t}-t\pi|\le C_p t\pi .
\]
故用 (1) 逐项估计有
\(\big|q_{s,t}^\mathsf T C_+q_{s,t}-t^2\pi^\mathsf T C_+\pi\big|
 \le C_p(t/l)(t/l+d t^3)=o(1)\)。
对 \(\log E_{\mu_t}e^{p X^\mathsf TC_+X/2}\) 作 \(s\) 插值，导数恰为 (7) 与这个均值平方项之和的一半。积分后还须撤去 \(p b_0Y^2/(2l)\)。在终点真正的 \(\mu_{p,t}\) 下 \(\operatorname{Var}Y\le v_p\)，且 \(|E Y-t|\le C_p t/l+d|t|^3/6\)，由此 \(Y^2/l-t^2/l\to0\) 于概率。因 \(t^2/l\) 有界，负二次因子的期望也可这样替换。结果为
\[
 \log E_{\mu_t}e^{p(D-T_0/2)}=p\alpha_R U^2+o(1)
 \quad (|U|\le M,\ l\to\infty,\ \inf\lambda_R>0).
 \tag{8}
\]
取 \(p=1,2\) 可知 \(\exp[D-T_0/2-\alpha_RU^2]\to1\) 于条件 \(L^2\)，在各个紧区间一致。

对全部 \(t\) 仍有精确到所需主阶的上盖
\[
 \log E_{\mu_t}e^{p(D-T_0/2)}
    \le p\alpha_R U^2+
       C_p\left[\frac{1+t^2}{l^2}+\frac{V_R(U)}l\right].
 \tag{9}
\]
正 \(C_+\) 温移的积分中用 \(\operatorname{tr}(JG_{s,t}^{\rm c})\le T_0+C_p/l^2\) 和 \(q_{s,t}^\mathsf T C_+q_{s,t}\le(1+C_p/l)^2t^2\pi^\mathsf T C_+\pi\)。在末端写 \(m_p=E_{\mu_{p,t}}Y\)。普通铁磁的一维 GHS 给 \(Y-m_p\) 的中心次高斯参数 \(v_p\)，对所有实 \(t\) 一致。展开负平方并丢弃中心平方，得
\[
    \log E_{\mu_{p,t}}e^{-p b_0Y^2/(2l)}
      \le-\frac{p b_0 m_p^2}{2l}
               +\frac{v_p p^2 b_0^2 m_p^2}{2l^2}.
\]
用 \(m_0(t)\le m_p\le(1+C_p/l)t\) 及 \(t^2-m_0(t)^2\le2t(t-m(t))\) 即得 (9)，其中 \(m_0(t)=m(t)\)。所有温移都只用于原有限真实 Ising 的场压力。

还有一项不需迹中心化的场中估计。对 \(p>0\)，若 \(X'\) 是给原场 \(t a\) 后的独立复制，则
\[
 \begin{aligned}
 E_{\mu_t}e^{p\|C^{1/2}(X-E_{\mu_t}X)\|^2}
 &\le E_{\mu_t^{\otimes2}}
          e^{p(X-X')^\mathsf T C_+(X-X')}\\
 &\le E_{\mu^{\otimes2}} e^{p(X-X')^\mathsf T C_+(X-X')}
 \le \big(E_\mu e^{2pX^\mathsf T C_+X}\big)^2 .
 \end{aligned} \tag{10}
\]
首末分别是 Jensen 与半正定二次型的平方和界。证明中间一项时，给两份自旋的重叠 \(O=\sigma\sigma'\)。差场仅在负域，其符号为零场 \(2\beta\) 铁磁。指数按 \(C_+\ge0\) 逐项展开，给定 \(O\) 的期望随负域扩大而不减。普通磁场使 \(O\) 的零场律按正域上的 \(Z(2|t|a)/Z(0)\) 重权，GKS 与指数展开使这个权随正域扩大而不减。重叠的 FKG 因而给所需上盖。对其它半正定 \(C\preceq C_+\) 同样成立。末项对数至多为 \(4pT_0+O_p(l^{-2})\)，由 (2)、(5) 或零场 Wick 给出。[真实两域与双簇 FKG，§3](https://arxiv.org/html/2609.01362v1#S3)

## 交叉时的局域平衡

以下先取 \(d\to0\)、\(\lambda_R\to\lambda\in(0,\infty)\)，抽子列使 \(b_R\to b\)，记 \(\alpha=b/(2\lambda)\)。令 \(\zeta_j\) 为原磁化特征函数的正 Lee–Yang 零点，按 \(c_{R,j}=\zeta_j^{-2}/\sqrt d\) 递减排列，再取子列使 \(c_{R,j}\to c_j\)。有 \(\sum_j c_{R,j}^2=1/12\)。由小参数下 \(\psi(x)=x^2/2+O(x^3)\)，
\[
 \begin{aligned}
 V_R(u)&=\sum_j\psi(c_{R,j}u^2)\longrightarrow
 V(u)=\tfrac12\Big(\tfrac1{12}-\sum_j c_j^2\Big)u^4
                      +\sum_j\psi(c_j u^2),\\
 \tau&=\lim_{u\to\infty}V(u)/u^2
  =\begin{cases}
     \sum_j c_j,&\sum_j c_j^2=1/12,\ \sum_j c_j<\infty,\\
     +\infty,&\text{其它情形}.
    \end{cases}
 \end{aligned} \tag{11}
\]
收敛在每个紧集上一致。 \(\psi(x)/x^2\) 递减还给 \(V_R(u)\ge\psi(u^2/\sqrt{12})\)，所以参照的 \(U\) 在总变差中趋于 \(P(du)\propto e^{-V(u)}du\)。另一方面 \(V_R(u)/u^2\) 随 \(|u|\) 单调不减，这由 \(\psi(x)/x\) 递增得到。若 \(\tau\) 有限，则 \(\tau\ge1/\sqrt{12}\)。[原标量临界倾斜的实轴包络](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/zero-spectrum.md#product-envelope)

几何常数下文只依赖固定探针、辅助盒倍率和源的位置。(5)、(8)、(9) 针对每个固定 \(p>0\) 取 \(l\ge l_p\)，紧场余项还可依赖 \(M\) 与 \(\inf\lambda_R>0\)。下述亚阈值的指数矩余量可依赖于 \(\alpha<\tau\) 的严格间隔。因 \(\tau\ge1/\sqrt{12}\)，若 \(\lambda>\sqrt3\, b\)，每种零点谱都在亚阈值区。软区 (18) 的常数在 \(L\sqrt d\) 充分小时统一，(19)–(22) 的常数还可依赖固定的 \(l\) 下界。

若 \(\alpha<\tau\)，设 \(z_\alpha=E_Pe^{\alpha U^2}<\infty\)。则
\[
 \begin{aligned}
   \log(Z_{\rm loc}/Z_\nu)-T_0/2&\longrightarrow\log z_\alpha,\\
   \bigg\|P_1^{\sigma,t}-
      \frac{e^{(\pi^\mathsf TC\pi)t^2/2}}
                 {E_{P_0}e^{(\pi^\mathsf TC\pi)t^2/2}}\,P_0^{\sigma,t}
          \bigg\|_{\rm TV}&\longrightarrow0 .
 \end{aligned} \tag{12}
\]
特别地，**全部微观自旋**的实际律在总变差中等价于
\(\mu(d\sigma)\exp[Y^2/(2(1-\pi^\mathsf TC\pi))]\) 的归一化。这里 \(\pi^\mathsf TC\pi=b_R/l\to0\)。给定 \(U\) 时同一参照的原普通场自旋律为 \(\mu_t\)。实际 \(U\) 以总变差趋于 \(P_\alpha(du)=e^{\alpha u^2}P(du)/z_\alpha\)。在所取空间读数的原协方差矩阵也收敛的子列上，给此重权后的紧 \(U\)，普通场中 \(X_R(f)-t\,\mu(YX_R(f))\) 的既有高斯极限也随 (12) 转移，且其极限与 \(U\) 独立。[原普通场的联合磁化涨落 (1)–(3)](tilted-spatial-fluctuation.md)

为证尾部，先使 \(p>1\) 足够接近一，取 \(M\) 满足 \(V(M)/M^2>p\alpha+\delta\)。由 (11) 的单调性，对大 \(R\) 和 \(|u|\ge M\)，有 \(V_R(u)/u^2>p\alpha+\delta/2\)。在 (9) 中 \(t^2/l^2=U^2/(\lambda_R l)\)，两项误差都可吸收，故 \(\exp[p(D-T_0/2)]\) 的均值一致有界，\(|U|>M'\) 上的积分有高斯尾。对 \(e^{p\alpha_RU^2}\) 同理。与 (8) 合用即得 (12) 及 \(D-T_0/2-\alpha_R U^2\to0\) 在参照及实际律下均依概率成立。

若 \(\alpha\ge\tau\)，取任一固定紧集先用 (8)，再扩大积分区间，得到
\[
   \log(Z_{\rm loc}/Z_\nu)-T_0/2\longrightarrow\infty,\qquad
   |U|\longrightarrow\infty,\quad D-T_0/2\longrightarrow\infty
                  \quad(P_1\text{ 概率}).
 \tag{13}
\]
在 \(\alpha=\tau<\infty\) 时，\(e^{\tau u^2-V(u)}=\prod_j(1+c_j u^2)\ge1\)，故仍发散。紧 \(U\) 的分子由 (8) 有界，中心化能量低于 \(M\) 的分子至多为 \(e^M\)。这证明了两个真实逃逸结论，也使实际与参照的 \(U\) 边际总变差趋一。

若 \(\lambda_R\to\infty\)，无须另假设 \(d\to0\)，有
\[
  \log(Z_{\rm loc}/Z_\nu)-T_0/2\to0,\qquad
     \chi^2(P_1^{\sigma,t}\Vert P_0^{\sigma,t})\to0 .
 \tag{14}
\]
此时 \(l\to\infty,\alpha_R\to0\)，(8) 对固定 \(p\) 收敛到零。用 (9) 和普适下包络 \(V_R(u)\ge\psi(u^2/\sqrt{12})\) 支付 \(p=1,2\) 的高斯尾即可。正规化后 (14) 的二阶散度恰为 \(E_\nu e^{2D}/(E_\nu e^D)^2-1\)。所以即使 \(T_0\) 留有非零费用，物理自旋和平均模已经恢复。若还保留全部横场，给定自旋时的高斯平移长度是 \(\sqrt{2D}\)，其消失仍要求 \(T_0\to0\)。

对 (14) 还可获得不含 \(T_0\) 的幂率。临界倾斜 \(\nu\) 本身就是加入 \(a a^\mathsf T\) 相互作用的零场铁磁律，其二点记 \(G_\nu\)。GKS 与普通场的 Hubbard 分解逐项给
\[
  G\le G_\nu\le G+C d^{-1/2}F F^\mathsf T,\qquad
  \operatorname{tr}[(JG_\nu)^2]\le C/(l^2d).
 \tag{14a}
\]
其中 \(E_\nu t^2\le C/\sqrt d\)。用非负矩阵展开平方迹，第一项为 (2)，混合项中 \(F^\mathsf T JGJF\le \|J^{1/2}GJ^{1/2}\|\,F^\mathsf T JF\le C/l^2\)，秩一项中 \(F^\mathsf T JF\le C/l\)。令 \(D_+=X^\mathsf T C_+X/2\)。由 Lebowitz 有 \(\operatorname{Var}_\nu D_+\le\operatorname{tr}[(JG_\nu)^2]/2\)，而 \(0\le E_\nu D_+-T_0/2\le C/\lambda_R\)。再用 \(D=D_+-b_0Y^2/(2l)\) 及 \(E_\nu Y^4\le C/d\)，得到
\[
 \|D-T_0/2\|_{L^2(\nu)}\le C/\lambda_R,\qquad
   E_\nu\exp[c\lambda_R(D-T_0/2)_+]\le C .
 \tag{14b}
\]
第二式可将 \(D\) 从上替为 \(D_+\)。正二次型的幂只有非负系数，临界倾斜后的零场铁磁 Wick 上界使 \(E_\nu e^{uD_+}\) 至多为协方差 \(G_\nu\) 的同二次型高斯行列式。取 \(u=c\lambda_R\)，由 (14a) 有 \(u\|G_\nu^{1/2}JG_\nu^{1/2}\|<1/2\)。扣去 \(uE_\nu D_+\) 后的对数余量为 \(O(u^2/\lambda_R^2)\)。这证明 (14b)，两式适用于所有 \(l>0\)。

写 \(Z=D-T_0/2\)。若 \(\lambda_R\) 充分大，则在 \(Z\le0\) 用 \(|e^Z-1|\le |Z|\)，在正半轴用 (14b) 的指数尾，得到 \(\|e^Z-1\|_{L^2(\nu)}\le C/\lambda_R\)。同样的二阶余项估计给
\[
 \chi^2(P_1^{\sigma,t}\Vert P_0^{\sigma,t})\le C/\lambda_R^2,\qquad
 \|P_1^{\sigma,t}-P_0^{\sigma,t}\|_{\rm TV}\le C/\lambda_R,\qquad
 \log(Z_{\rm loc}/Z_\nu)=E_\nu D+O(\lambda_R^{-2}).
 \tag{14c}
\]
两实验中 \(t\mid\sigma\) 都是同一个 \(N(Y,1)\)，所以这里的总变差和二阶散度分别**精确等于只保留实际自旋**时的值。按 (12)，亚阈值有限交叉处的这一总变差趋于 \(\|P_\alpha-P\|_{\rm TV}\)。式 (13) 则在超阈值及等号情形使之趋一。

## 从同一份快照分出相干方向

除原读数 \(S=X\cdot\eta/\sqrt{X^\mathsf TCX}\) 外，取仅使用确定两点轮廓的统计量
\[
       W=\frac{\pi\cdot\eta}{\sqrt{\pi^\mathsf TC\pi}},\qquad
       B=\frac{\pi^\mathsf TCX}{\sqrt{\pi^\mathsf TC\pi}} .
\]
在 \(\alpha<\tau\) 的有限交叉窗，参照和实际下均有
\[
          B-\sqrt{2\alpha_R}U\ \longrightarrow\ 0
          \quad\text{于概率}.
 \tag{15}
\]
由 (1) 有 \(\|C\pi\|_\infty\le C/l\)，故在原普通场下 \(B\) 的条件方差至多 \(C/l\)，其条件均值与 \(t\sqrt{\pi^\mathsf TC\pi}\) 的差至多 \(C d|t|^3/\sqrt l\)。再对紧 \(U\) 使用 (12) 即得。给定同一自旋，参照 \(W\) 是独立标准正态，实际 \(W=B+G_1\) 且 \(G_1\) 是独立标准正态。于是**不论 \(T_0\) 多大**，实际及参照的可见二元极限分别为
\[
   (U,\sqrt{2\alpha}\,U+G_1),\quad U\sim P_\alpha,\qquad
   (U,G_1),\quad U\sim P .
 \tag{16}
\]
例如事件 \(UW>0\) 的两概率之差趋于 \(E_{P_\alpha}\Phi(\sqrt{2\alpha}|U|)-1/2>0\)。

若 \(T_0\to T<\infty\)，实际 \(S\) 给定极限 \(U\) 的分布为 \(N(\sqrt{T+2\alpha U^2},1)\)。它和 \(W\) 的中心高斯噪声条件相关系数为 \(\sqrt{2\alpha}\,U/\sqrt{T+2\alpha U^2}\)，由同一裸高斯场的线性投影精确得到。完整实验的总变差也有极限
\[
   \tfrac12 E_{P,G}\left|
     \exp(\sqrt{T+2\alpha U^2}\,G-T/2)/z_\alpha-1\right|,
 \tag{17}
\]
其中 \(G\) 与 \(U\) 独立。确实在参照下原 \(S\) 独立标准正态，完整似然为 \(e^{\sqrt{2D}S}/E_\nu e^D\)。对 \(p>1\) 足够近一，以上尾界也适用于 \(p^2\alpha<\tau\)。若 \(T_0\to\infty\)，则完整总变差趋一，即便 (12) 的标量联合仍成立。实际 \(S-\sqrt{T_0}\) 此时趋于一枚独立于 (16) 的标准高斯，因两读数的噪声相关系数趋零，且 \(\sqrt{2D}-\sqrt{T_0}\to0\)。所以 (16) 可将磁源相关的位移从微观自能中直接读出。

## 软弹簧中的真实磁反馈

在每一有限盒，实际场边际具有有效势
\(\mathcal F(H)=H^\mathsf T C_{\rm all}^{-1}H/2-\log\mu e^{\sum_i a_i H_i\sigma_i}\)，其中 \(C_{\rm all}=\mathbf1\mathbf1^\mathsf T+C\) 是近邻有质量的正 Green 核。取确定的正场轮廓 \(g=C_{\rm all}\pi=\mathbf1+C\pi\)、\(\theta=\pi^\mathsf TC\pi\)、\(Y_g=\sum_i a_i g_i\sigma_i\)。有
\[
 g^\mathsf T C_{\rm all}^{-1}g=1+\theta,\qquad
 \mu(Y_gY)=1+\theta,\qquad
 \nabla^2\mathcal F(0)[g,g]\le-(1+\theta)\theta .
 \tag{17a}
\]
第一阶自旋响应已超过裸弹簧的回复力。在 \(l=k>0\) 固定时，\(\theta\) 有依 \(k\) 的正下界，且 \(\|g\|_\infty\le1+C/k\)。原四点亏损核逐项非负，故 \(-\kappa_4(Y_g)\le\|g\|_\infty^4d\)。将 Lee–Yang 实压下界用于 \(Y_g\) 并利用 (17a)，给出两侧 \(t^2\asymp_k 1/d\) 的实际势值低于中心至少 \(c_k/d\)。这一项直接计算了高维场势的一条截线。

当 \(l\to\infty\) 时，同一截线对所有 \(t\) 满足
\[
 \mathcal F(tg)-\mathcal F(0)
       =V_R(U)-\alpha_R U^2+
                       O\!\left(V_R(U)/l+t^2/l^2\right).
 \tag{17b}
\]
确实在原普通场 \(t a\) 下插入 \(t\sum_i a_i(C\pi)_i\sigma_i\)。DSS 的逐项协方差界与 \(\|C\pi\|_\infty\le C/l\) 给压力二阶余项 \(O(t^2/l^2)\)。一次项与 \(t^2\theta\) 的差至多 \(C|t|\,|t-m(t)|/l\)，用 (6) 即可。(8)–(13) 独立处理了截线以外的全部空间涨落。

令 \(L=1+l,\ L\sqrt d\to0\)。不需选择记录，实际局域网满足
\[
  \log(Z_{\rm loc}/Z_\nu)\ge\frac{c}{L^2d},\qquad
  P_1\{S\le c/(L\sqrt d)\}\le C e^{-c/(L^2d)} .
 \tag{18}
\]
可从一个具体真实普通场区间证明。取 \(t\in[h,2h]\)，\(h^2=\epsilon/(Ld)\)，其中 \(\epsilon>0\) 为足够小的固定数。由 (6)，\(m(t)\ge(1-C\epsilon)t\)。第一余弦模式对源的正性给 \(E_{\mu_t}D\ge c\,m(t)^2/L\)，原 Hubbard 密度相对于其零点的比为 \(e^{-V_R(d^{1/4}t)}\ge e^{-d t^4/24}\)。Jensen 后，两项合成的指数至少为 \(c t^2/L\)，而选择的区间宽度相对于正规化尺度 \(d^{-1/4}\) 为 \(\sqrt{\epsilon/(L\sqrt d)}\to\infty\)。这给第一式。实际自旋由 \(\nu\) 按 \(e^D\) 重权，故 \(P_1(D\le c'/(L^2d))\) 指数小。给定自旋，实际 \(S\sim N(\sqrt{2D},1)\)，得第二式。

特别在 \(l=k>0\) 固定时，连微观自能也可以一并扣除。更一般，若 \(\inf l>0\) 且 \(L\sqrt d\to0\)，则有仅依几何及该下界的常数，使
\[
  \log(Z_{\rm loc}/Z_\nu)-T_0/2\ge\frac{c}{L^2d},\qquad
  P_1\{D-T_0/2\le c/(L^2d)\}\le C e^{-c/(L^2d)} .
 \tag{19}
\]
在同一场区间，把 \(E_{\mu_t}D\) 分为中心协方差迹及均值平方。原 \(s=0\) 的 (7) 证明在任意 \(t\ge0\) 定量给
\[
   \operatorname{tr}(J G_{0,t}^{\rm c})
   \ge T_0-C(t^2/l)(\delta+1/R)^2-C/(\delta l).
\]
撤去平移常数模在迹里再减至多 \(b_0/l\)。均值平方本身仍至少为 \(c\,m(t)^2/L\)，由第一余弦腿得到。因为 \(l/L\) 有正下界，可以固定小的 \(\delta\)，令迹损中乘 \(t^2/l\) 的部分小于均值平方贡献的一半。余下有界费用由 \(1/(L^2d)\to\infty\) 吸收。然后如 (18) 积分和重权即得 (19)。若还 \(l\to\infty\)，(9) 对每个紧 \(U\) 的上盖为 \(O_M(1+1/\lambda_R)\)，因而与 (19) 比较也给实际 \(|U|\to\infty\)。

由 (14b)，在 (19) 的软区参照自旋下这份中心化能量的 \(L^2\) 范数仅为 \(C/\lambda_R\)。此处 \(L/l\) 有界而 \(\lambda_R\to0\)，所以只查询自旋的事件 \(D-T_0/2\ge c'/\lambda_R^2\) 在两实验间已有趋一的概率差。结合 (12)–(14)，在任何 \(d\to0\)、\(\inf l>0\) 的序列上，全部原自旋两律的总变差趋零当且仅当 \(l\sqrt d\to\infty\)。这一个充要条件无需任何易感率记录或 \(T_0\) 上界。

## 原热浴和近邻场在正时间的返回

令每枚实际自旋以速率一按给定其余变量的 Gibbs 律重抽，各站场同时按近邻势运行单位迁移率的梯度扩散。该联合生成元可逆于 \(P_1\)。设 \(\inf l>0\)、\(M=(L\sqrt d)^{-1}\to\infty\)，全过程从 \(P_1\) 平稳出发。则有
\[
  P_1\!\left(\inf_{0\le v\le T} S(v)\le cM\right)
       \le C(1+T)e^{-c'M^2}.
 \tag{20}
\]
特别可在 \(T=e^{c''M^2}\) 内持续监测。此界不用把单时概率乘以体积中的站数。

写 \(z=C^{1/2}X,\ A=\|z\|,\ n=z/A,\ V=S-A\)。给自旋，\(\eta=CX+C^{1/2}G_\perp\)，其中 \(G_\perp\) 是均值零子空间的标准高斯，故 \(V=n\cdot G_\perp\)。第 \(i\) 处改变实际符号令 \(z'=z+\delta z\)，\(\|\delta z\|=h_i=2a_i\sqrt{C_{ii}}\)。有
\[
              \sum_i h_i^2\le C\,R/(l\chi_R)\le C,\qquad
  V'-V=(n'-n)\cdot G_\perp-n'\cdot\delta z,\qquad
            \|n'-n\|\le 2h_i/A.
 \tag{21}
\]
这里比较的是同一份 \(H\) 上的自旋单翻，\(C\) 的对角上界为 \(C_1/K_R\)。第一式只需原临界易感率 \(\chi_R\ge cR\)，可直接使用更强的已有下界。[原临界二点下界](https://arxiv.org/abs/2404.05700) · [单位时钟和站权的规范](tilted-dipole-local-field.md)

取 \(A_0=c_0M\)，由 (18) 的自旋能量估计选 \(c_0>0\) 使 \(P_1(A\le4A_0)\le Ce^{-c'M^2}\)。用 \(g(A)\in[0,1]\) 作平滑截断，\(A\le2A_0\) 时为一，\(A\ge3A_0\) 时为零。用 \(j(V)\in[0,1]\) 作平滑截断，\(V\le-A_0\) 时为一，\(V\ge-A_0/2\) 时为零。两者的 Lipschitz 常数均至多 \(C/A_0\)。定义 \(F=g+(1-g)j\)。在 \(S\le A_0\) 时总有 \(F=1\)，而 \(P_1 F^2\le C e^{-c M^2}\)，后一式用给定自旋后 \(V\) 的标准高斯尾。

对同场单翻，\(|F'-F|\le |g'-g|+(1-g)|j'-j|\)。第一项只在 \(A\le4A_0\) 发生，幅度至多 \(Ch_i/A_0\)。第二项只需考虑 \(A\ge2A_0\)。给原自旋后，\(V,V'\) 均为方差一的高斯，后者的均值绝对值不超过 \(h_i\)。只有它们至少一个低于 \(-A_0/2\) 时截断差可非零。(21) 还给 \(E[|V'-V|^4\mid\sigma]\le C h_i^4\)。因而 Cauchy–Schwarz 和 Lipschitz 界给该站的第二项平方期望至多 \(C h_i^2 A_0^{-2}e^{-cM^2}\)。原热浴的实际跳率至多为一，按 (21) 对站求和。连续部分用 \(\|\nabla_H V\|=\|P_\perp X\|/A\le C/(\sqrt{\chi_R}A)\)，梯度只在 \(A\ge2A_0,\ V\le -A_0/2\) 时生效。两部分给实际联合型 \({\cal E}(F,F)\le C e^{-cM^2}\)。

最后，对固定物理时间 \(T\) 用正向与反向的平稳 Dynkin 鞅。两者的相应增量作差，漂移积分相消，等于 \(2(F(v)-F(0))\)。Doob 不等式及 \(E M_T^2=2T{\cal E}(F,F)\) 给 \(E\sup_{v\le T}|F(v)|^2\le C[P_1F^2+T{\cal E}(F,F)]\)。可先对有理 \(v\) 同时作时间反演，再以轨迹的右连续性取上确界。必要时把截断等于一的区域稍作扩大，以涵盖下确界等于阈值而未取到的路径。以上先用真正有限自由自旋盒，常数与外盒无关，固定辅助尺度后可照原次序耗尽。由此得 (20)。

同一真实路径上，单独监测自旋也满足
\[
  P_1\!\left(\inf_{0\le v\le T}[D(v)-T_0/2]\le c M^2\right)
        \le C(1+T)e^{-c'M^2}.
 \tag{22}
\]
取 \(D-T_0/2\) 上宽度 \(c M^2\) 的平滑低阈指标，使其支撑含于 (19) 的稀有带。它没有场梯度。对每个旧构形，原单翻的能量差满足
\[
    \sum_i|\delta_iD|^2\le
      C\left[\|a\|_\infty^2\|C\|(2D)+\sum_i a_i^4 C_{ii}^2\right]
      \le C\left[\frac{D}{l\chi_R}+\frac{1}{l^2 R\chi_R^2}\right].
\]
这是由 \(|\delta_iD|\le2a_i|(CX)_i|+2a_i^2 C_{ii}\)、\(\|C\|\le C N/l\) 得到。详细平衡允许在整条有贡献的边上选择低端作初态，只付常数二，所以该型最多为 \(C M^{-4} e^{-c M^2}\) 乘方括号在 \(D\le T_0/2+C M^2\) 时的上界。原迹界 \(T_0\le C[R/(l\sqrt{\chi_R})+l^{-1}]\) 和 \(\chi_R\ge cR\) 使最终型至多为 \(C e^{-c'M^2}\)。再用 (20) 的正反鞅估计即可。

这项反馈来自原 Gibbs 的真实磁均值在同一个 Neumann 空间方向上增大。原场付的实轴代价至多为 \(dt^4/24\)，获得的局域能量至少为 \(c t^2/L\)，在 \(t^2\asymp1/(Ld)\) 形成 (18)–(22)。对题定原三维临界态，尚无独立证据表明 \(K_R=k/R\) 的实际快照在固定有界区间保有正质量，因此原 Binder 正子列仍未得证。
