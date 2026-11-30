# 同一布朗噪声下的双层磁化与有限盒边界响应

2026-11-30，作者推导。给真实双层格点 Langevin 的第一层施加一正一负的体力，两份轨迹使用同一布朗运动。两轨迹中自旋读数的逐点分歧，给出一个控制原零体力双层磁化方差的局域不等式。所需系数是在一个**原单层**自由立方盒中，从边界噪声到中心读数的响应。若这项响应下降到固定阈值时，中心磁化还在原临界涨落尺度内，则 \(\gamma=1\) 的双层方差有一致上界。

## 双层力与局域比较

沿用题定非负探针 \(Y=a\cdot\sigma\)，零场方差为一。写 \(F=Ga,\ w_i=a_i/F_i\)，在 \(a_i=0\) 处取 \(w_i=0\)。两层之间只在同一格点添加耦合 \(\gamma w_i\)，\(0\le\gamma\le1\)。记零体力双层平衡态为 \(\nu_\gamma\)，\(V_\gamma=\nu_\gamma(Y_1^2)\)，另记 \(u_R=\sqrt{\chi_R/R^3}\)。在 \(p_*<3/2\) 的严格记录上，\(\|a\|_1\asymp u_R^{-1}\)，探针支撑上 \(F_i\le C u_R\)。令 \(B_r(x)=x+[-r,r]^3\)，\(G_{B_r(x)}\) 为原单层零场自由盒二点。固定 \(r=\lfloor\delta R\rfloor\)，令
\[
 q_R=\sup_x\sum_{j\in B_r(x)} G_{B_r(x)}(x,j)w_j.
\]
记录上的内区二点包络和 \(w_j\le C/\chi_R\) 给 \(q_R\le C(\delta+R^{-1})^{3-p'}\)，其中 \(p'<3/2\)。取固定 \(\delta\) 足够小，使所有入选大尺度有 \(q_R\le q<1/2\)。[严格记录、竖键校准与双层方差下界，式 (2)、(5)、(6)](vertical-response.md)

在单层盒 \(B_r(0)\) 中，置 \(e_j=\beta_c|\{z\notin B_r(0):z\sim j\}|\)。对量纲与自旋相同的 \(b\ge0\)，写
\[
 \Theta_r(b)=\langle\sigma_0\rangle_{B_r,be},\qquad
 \Theta_r'(b)=\sum_j e_j\operatorname{Cov}_{B_r,be}(\sigma_0,\sigma_j).
 \tag{1}
\]
若 \(\lambda=1-\gamma q_R-\Theta_r'(b)>0\)，则真实双层满足
\[
 \boxed{\qquad
 V_\gamma\le C_\varphi\left[
   \frac{q_R}{\lambda}
       +\frac{\Theta_r(b)^2}{\lambda^2 u_R^2}\right].
 \qquad}                                                               \tag{2}
\]
相同上界加上 \(\sum_i a_i^2/s^2\) 就给出第一层连续磁化读数的方差，其中 \(s>1\) 是固定的格点行系数。层交换与 Schwarz 也给共同磁化 \((Y_1+Y_2)/2\) 的同一上界。

先在足够大的有限外自由盒证明。对包括所有层内边、竖边和格点行的矩阵 \(Q\) 使用局域提升，平衡漂移为 \(-z+Q\tanh(Q^{\mathsf T}z)\)。取 \(c_a\) 只在第一层格点行放 \(a_i/s\)。两份扩散分别加常漂移 \(\pm c_a/\sqrt{V_\gamma}\)。其边际物理外场恰为 \(\pm a/\sqrt{V_\gamma}\)。从同一初态用相同布朗增量推进，连续坐标保持逐点有序，因为 \(Q\) 非负且原漂移的非对角偏导非负。有限盒两边际都收敛到相应平衡律，取联合律的一条极限，保留逐点次序。在同位点用相同均匀随机数从两份后验均值 \(\tanh(Q^{\mathsf T}z)\) 读出自旋。记正体力的点磁化为 \(m_k(x)\)，\(M=\max_{x,k}m_k(x)\)。全局反转和上述有序性给
\[
 \mathbb P(\sigma^+_{x,k}>\sigma^-_{x,k})=m_k(x).
\]
上标指两种体力，\(k\) 指物理层。局域矩阵提升和原近邻自旋边际来自已录的格点扩散构造。[格点 Langevin 及其热浴能量比较，式 (1)–(5)](lattice-langevin.md)

对一层的 \(x\) 分别只在两份边际中条件化，给出该层 \(B_r(x)\) 以外自旋及另一整层。两份内盒是原单层，仅普通场不同。其场差的一半在 \(j\in B_r(x)\) 为
\[
 U_j+\mathbf1_{\{k=1\}}a_j/\sqrt{V_\gamma}
     +\gamma w_j\mathbf1_{\{\sigma^+_{j,3-k}>\sigma^-_{j,3-k}\}},\qquad
 U_j=\beta_c\!\sum_{\substack{z\notin B_r(x)\\z\sim j}}
                  \mathbf1_{\{\sigma^+_{z,k}>\sigma^-_{z,k}\}} .
\]
记 \(g_x(H)\) 为该单层自由盒在场 \(H\) 中的中心磁化。对每对环境，Ding–Song–Sun 的外场比较将中心条件均值差的一半上界为 \(g_x\) 在上述非负场差一半处的值。GHS 再将 \(U\) 之外的两项所增的磁化上界为其与零场行 \(G_{B_r(x)}(x,\cdot)\) 的内积。若局域盒超出外自由盒，缺少的点没有分歧；先作上述比较，再在非负场下用 GKS 将局域图扩成完整平移立方盒。这里计算的是两边际条件均值之差的平均，无须条件于另一实验的环境。[Ding–Song–Sun，定理 1.1](https://arxiv.org/abs/2107.09243) · [Griffiths–Hurst–Sherman 不等式](https://doi.org/10.1063/1.1665211)

边界分歧可以任意相关。逐点有 \(\mathbb E U_j\le M e_{j-x}\)。GHS 在非负场上给每个 \(\partial_jg_x\) 随任一场坐标递减。因此
\[
 g_x(U)\le g_x(be+U)
       \le\Theta_r(b)+\sum_j U_j\,\partial_jg_x(be),\qquad
 \mathbb E g_x(U)\le\Theta_r(b)+M\Theta_r'(b).
\]
对真竖键项使用实际分歧概率，直接体力项用 \(a_j=w_j F_j\)。在所有位置和两层取上确界便得
\[
 (1-\gamma q_R-\Theta_r'(b))M
       \le \Theta_r(b)+C_\varphi q_R u_R/\sqrt{V_\gamma}.              \tag{3}
\]
另一方面，\(X=Y_1/\sqrt{V_\gamma}\) 在零体力双层对称且方差为一，故 \(\nu_\gamma e^X\ge3/2\)。取 \(\log\nu_\gamma e^{tX}\) 在 \(t=1\) 的左割线，得 \(\sum_i a_i m_1(i)\ge\sqrt{V_\gamma}\log(3/2)\)。于是 \(M\ge c_\varphi u_R\sqrt{V_\gamma}\)。将此式代入 (3) 并解二次不等式即得 (2)。对每个固定 \(R\) 先穷竭自由盒，竖场与体力各有固定有限支撑，归一化与局部平衡读数通过该极限。

## 较早的边界噪声

在同一自由盒 \(B_r(0)\) 上，运行原单层格点 Langevin，加常漂移 \(b c_e\)，平稳连续读数为 \(C_f=c_f\cdot z\)。令 \(J_t=\partial z_t/\partial z_0\) 是沿该真实轨迹的初值导数，\(c_0\) 指中心格点行上的 \(1/s\)。令 \(j_b(t)=\mathbb E[c_0^{\mathsf T}J_t c_e]\ge0\)。中心和边界不交，所以独立高斯读出噪声的交叉协方差为零。可逆梯度公式和有限时段的加性布朗漂移公式给
\[
 \begin{aligned}
 \Theta_r'(b)&=\int_0^\infty j_b(t)\,dt,\\
 \int_T^S j_b(t)\,dt
 &=\frac1{\sqrt2}\mathbb E\big[(C_0(z_S)-\mathbb E C_0)\,
                         c_e\cdot W_{S-T}\big]\quad (0\le T\le S),\\
 \int_T^\infty j_b(t)\,dt
 &=\operatorname{Cov}\big(C_0(z_T),C_e(z_0)\big).
 \end{aligned}                                                         \tag{4}
\]
第二式从平衡初态出发，只在 \([0,S-T]\) 内给面上的布朗驱动加无穷小常漂移，初态保持原平衡律。对漂移求导，Duhamel 的结果是第一行的被积函数，Girsanov 的得分是 \(c_e\cdot W_{S-T}/\sqrt2\)。给定任一结果所需精度，固定 \(r\) 后可再取足够大有限 \(S\)。[格点扩散的正端点响应，式 (1)–(2)](langevin-response.md)

对任意固定 \(A>0\) 可取 \(T=c_A r^2/\log(2+r)\)，使 \(\int_0^T j_b(t)\,dt=O(r^{-A})\)，在全部 \(b\ge0\) 上一致。具体地对中心与每个面点分别使用分开端点的短时响应界。两枚单点连续读数的中心化 \(L^2\) 范数至多 \(\sqrt{1+s^{-2}}\)，访问权内的 \(\operatorname{sech}^2\) 总是至多一，所以该界的证明对这里的场强一致。单对上界为 \(C[e^{-cr}+e^{-cr^2/(1+T)}]\)，再乘面权和 \(O(r^2)\) 即可。[扩散的短时空间界及其谱多项式证明，式 (3)](crossed-noise.md)

因此 (2) 中的斜率可通过 (4) 的旧噪声读数来检验。取固定 \(0<\epsilon<1-q\)，令
\[
 b_*=\inf\{b\ge0:\Theta_r'(b)\le1-q-\epsilon\}.
\]
GHS 和有限盒解析性给单调连续的斜率；中心磁化有界，故该集合非空。令 \(\theta(r-1)\) 为原单层在内边壳全正时的中心磁化，则 \(\Theta_r(\infty)=\theta(r-1)\)。积分至首次阈值给 \(0\le b_*\le \theta(r-1)/(1-q-\epsilon)\to0\)，最后一步使用临界自发磁化的连续性。[Aizenman–Duminil-Copin–Sidoravicius](https://arxiv.org/abs/1311.1937)

在实际竖键 \(\gamma=1\) 上，(2) 给 \(V_1\le C_{\varphi,\epsilon}[1+(\Theta_r(b_*)/u_R)^2]\)。若 \(D_R=3-\mu Y^4\to0\)，已有 \(V_1\ge c_\varphi D_R^{-1/2}\)，故
\[
                 \Theta_r(b_*)\ge c_{\varphi,\epsilon}
                                      u_R D_R^{-1/4}.                   \tag{5}
\]
对任何使 \(\Theta_r(b)=o(u_R D_R^{-1/4})\) 的场，(3) 与 \(M\ge c_\varphi u_R\sqrt{V_1}\) 还给 \(\Theta_r'(b)\ge1-q_R-o(1)\)。所以当中心只达到固定倍数的 \(u_R\) 时，来自至少 \(c_A r^2/\log(2+r)\) 以前的面噪声仍须承担近一单位的响应，误差含 \(q_R\)。若能在无界严格记录上使这项旧噪声响应低于 \(1-q-\epsilon\)，同时 \(\Theta_r(b)=O(u_R)\)，则 (2) 给出原题所需的一致上界。三维临界格点扩散的这项有限盒衰减仍待证明。全正边界磁化至多 \(C u_R\) 是一个已有的较强静态条件；三维 FK 的一般单臂上界仍是公开难题。[已有环带单臂判据](../../critical-3d-ising-non-gaussian-tangent/work/annular-arm.md) · [van Engelenburg 等，定理 1.12 后的讨论](https://arxiv.org/html/2510.23423v1)

## 保留双层零体力下的真实边场

也可以从始至终保持双层零体力，并保留每份环境的边场符号。以下两个年龄分别属于完整双层和条件单层的真实局域扩散。令 \(i\) 表示带层号的格点，\(L_i=\nu_\gamma(\sigma_iY_1)\)，\(P_t\) 表示完整双层的平衡半群。在连续状态 \(z\) 给定时，以后验乘积律抽取 \(i\) 之外的自旋 \(\eta\)。定义正测度
\[
 dH_i=\rho_\gamma(dz)\,\mathbb P(d\eta\mid z)\,
    \operatorname{sech}^2(\ell_i\cdot z)\,
           \ell_i\cdot\nabla P_t C_a(z)\,dt .
 \tag{6}
\]
其总质量为 \(L_i\)。对任一自旋函数 \(f\)，若 \(\Delta_i f(\eta)=f(\eta,i+)-f(\eta,i-)\)，有
\[
 \operatorname{Cov}_{\nu_\gamma}(f,Y_1)
                    =\sum_i\int \tfrac12\Delta_i f(\eta)\,dH_i .
 \tag{7}
\]
事实上给定自旋时 \(\mathbb E[C_a\mid\sigma]=Y_1\)。写 \(\mathcal T f=\mathbb E[f\mid z]\)，则左边也等于连续态的 \(\operatorname{Cov}(\mathcal T f,C_a)\)。后验独立性给 \(\nabla\mathcal T f=\sum_i\ell_i\operatorname{sech}^2(\ell_i\cdot z)\mathbb E[\Delta_i f/2\mid z]\)。将它放进可逆协方差的时间积分即得 (6)–(7)，取 \(f=\sigma_i\) 给总质量。格点漂移保序，保证 (6) 非负。这里 \(H_i\) 同时抽取真实扩散年龄和除 \(i\) 之外的一份完整自旋环境。

对第一层的 \(x\) 记 \(\mathcal E_x\) 为该层 \(B_r(x)\) 外和第二整层的信息，\(f_x=\nu_\gamma(\sigma_{x,1}\mid\mathcal E_x)\)，\(f=\sum_x a_x f_x\)。条件协方差公式和 (7) 给正分解
\[
 V_\gamma=I+J+B,\qquad
 I=\sum_xa_x\sum_{j\in B_r(x)}a_j\,
       \mathbb E\operatorname{Cov}(\sigma_{x,1},\sigma_{j,1}\mid\mathcal E_x).
 \tag{8}
\]
其中 \(J\) 是 (7) 应用于 \(f\) 时另一层格点的全部贡献，\(B\) 是同层外边壳的全部贡献。正性来自铁磁单调性。具体地，若外点 \(z'\) 邻接盒内 \(y\)，则立方盒中 \(y\) 唯一。对 \(i=(z',1)\)，\(\Delta_i f_x/2\) 等于 \(\beta_c\) 乘上下面的量：保持 \(\eta\) 决定的其余边层自旋和另一层的全部实际场，在 \(y\) 处把 \(z'\) 单独产生的场改为 \([-\beta_c,\beta_c]\) 的均匀值，此时取内盒 \(\operatorname{Cov}(\sigma_x,\sigma_y)\) 的平均。对 \(i=(j,2)\)、\(j\in B_r(x)\) 同理，只把这一项的系数和半区间长度都换成 \(\gamma w_j\)。因此 (8) 中每一份后续单层场仍由同一份双层记录产生。

记 \(q'_R=\sup_x\sum_{|j-x|_\infty\le r}G(x,j)w_j\le C(\delta+R^{-1})^{3-p'}\)。Ding–Song–Sun 给 \(I\le C q'_R\)。同样，
\[
 J\le\gamma\sum_j w_j L_{j,2}
              \sum_{|x-j|_\infty\le r} a_xG(x,j)
      \le C\gamma q'_R\sum_j a_jL_{j,2}
      \le C\gamma q'_R V_\gamma .
 \tag{9}
\]
中间一步对 \(w_j>0\) 使用 \(a_x=w_xF_x\) 和探针支撑上的 \(F_x\asymp u_R\)。故 (8) 中对实际异号外边场的响应已承担 \(V_\gamma\) 的任意接近一的固定比例，只需先把 \(\delta\) 取小。

还可同时在 (6) 中要求年龄 \(t>T\)，并将 (8) 的每个内盒协方差用 (4) 中的雅可比响应展开，仅保留该单层扩散的年龄 \(v>U\)。记此正贡献为 \(B(t>T,v>U)\)。给定 \(\eta_0>0\)，可依次选小的固定 \(\delta,c_{\eta_0},c_{\eta_0}'\)，在充分大的严格记录上得到
\[
 B\left(t>c_{\eta_0}\chi_R V_\gamma,\
        v>c'_{\eta_0}r^2/\log(2+r)\right)\ \ge\ (1-\eta_0)V_\gamma .
 \tag{10}
\]
证明全局年龄界时，两次条件 FKG 给
\[
 \nu_\gamma(f_x f_y)\le\nu_\gamma(\sigma_{x,1} f_y)
                       \le\nu_\gamma(\sigma_{x,1}\sigma_{y,1}).
 \]
第一步在 \(\mathcal E_x\) 上条件化，利用 \(f_y\) 是递增函数；第二步在 \(\mathcal E_y\) 上条件化。均值由翻转为零，所以 \(\operatorname{Var}(\mathcal T f)\le\operatorname{Var} f\le V_\gamma\)。年龄 \(t\le T\) 的整个 (7) 等于 \(\langle\overline{\mathcal T f},(I-P_T)\bar C_a\rangle\)，至多为 \(\sqrt{T V_\gamma}\|a\|_2/s\le C\sqrt{T V_\gamma/\chi_R}\)。边界部分被其上盖。对后续单层年龄，在每一个实际有符号场中，一对相距 \(r\) 的点以 \(v\le c_A r^2/\log(2+r)\) 传递的权重至多 \(C_A r^{-A}\)，证明与 (4) 后的有界范数估计相同。用 \(L_i\le\sqrt{V_\gamma}\)、每个盒的面权和 \(O(r^2)\)、\(\|a\|_1\le C R^{3/2}\) 求和，选 \(A\) 足够大，将后续年龄的错误降到 \(o(V_\gamma)\)。最后用 \(V_\gamma\ge1\) 和 (8)–(9) 即得 (10)。每个有限外盒的源方差先用该盒归一，或取固定 \(R\) 的穷竭保留这些界；所有局域盒对探针内的 \(x\) 都能放入外盒。

在 \(\gamma=1\) 且 \(D_R\to0\) 的严格记录上，(10) 给至少 \(cD_R^{-1/2}\) 的实际边壳响应，并要求双层年龄至少 \(c'\chi_R/\sqrt{D_R}\)。外盒穷竭时，(10) 可直接理解为对有限盒读数的下极限。它把完整双层零体力噪声和条件盒的远侧边界噪声放在同一项正读数中；(2) 则给可从一个确定性的单层弱边场支付这项质量的上界。

真实混合边场自身也有逐点阈值检验。在有限外盒取任一使 \(L_i\) 达到最大值 \(L_*\) 的 \(i=(x,k)\)。将 \(f_x\) 换成 \(k\) 层相同定义的 \(f_{x,k}\)，对其每个有邻边的同层外壳点 \(j\) 取 \(\mathbb Q_j=H_j/L_j\)，并定义
\[
 S_i=\sum_{j\ {\rm 同层外壳}}
    \frac{L_j}{L_*}\,\mathbb E_{\mathbb Q_j}
                             [\Delta_j f_{x,k}/2].
\]
零 \(L_j\) 项取零。条件化及 (7) 给 \(L_*=\text{盒内直接项}+\text{竖键项}+L_* S_i\)。前两项分别在 \([0,C q_Ru_R]\) 和 \([0,\gamma q_R L_*]\)。又 \(V_\gamma\le\|a\|_1 L_*\)，所以
\[
       1-\gamma q_R-C_\varphi q_R/V_\gamma\ \le\ S_i\ \le\ 1.         \tag{11}
\]
式 (11) 用的分歧位置由完整双层零体力噪声响应抽取。若其有符号环境平均在一串严格记录的充分大外盒满足 \(S_i\le1-q_R-\epsilon\)，则在 \(\gamma=1\) 已有 \(V_1\le C_\varphi q_R/\epsilon\)。式 (8) 后的单点面场插值给 \(S_i\) 的局域实验。确定面场阈值 (2) 及这里的实际环境阈值 (11) 均还有要支付的三维估计。
