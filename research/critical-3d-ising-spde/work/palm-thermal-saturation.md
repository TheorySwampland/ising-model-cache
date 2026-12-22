# 原根零面上的热饱和与实场邻点磁化

2026-11-30，作者推导。把原双电流的真实源根分量逐点自由删除，在每个删点前后都能用锐标量扩散的零面测量邻居。设方差一的正磁源为 \(Y\)，其原 Binder 缺口为 \(d\)。在普通实场 \(sY\)、\(s=t d^{-1/4}\) 下，沿整份根取样，把每枚局部自旋星分别模去整体翻号后，其边际总变差之和的期望至多为 \(C_t\sqrt d\)。若这份记录中有约 \(1/h_R\) 枚根邻点对各自保有两条 \(\sqrt{h_R}\) 磁腿，相同实场使它们的**连通**二点损失之和至少有 \(c_t/\sqrt d\) 的量级。两项估计都允许先前的穿孔由同一份源根记录决定。

单个局域方程容许如此饱和。文末在原来的无限体积三维临界最近邻律中，以分离单点磁源构造 \(d\to0\) 且有足够多远站点同时热饱和的例子。这个例子保留所有格点与近邻耦合，改变了题面固定体探针及真实根选点的几何。

## 一个热键在非零场的强度

设 \(D\) 为任意有限零场自由穿孔图，\(\mu_D\) 为其铁磁 Ising 律，\(Y=\sum_i a_i\sigma_i,\ a_i\ge0\)，写 \(v_D=\mu_DY^2\)、\(d_D=3v_D^2-\mu_DY^4\)，\(M_D(s)=\mu_D e^{sY}\)。\(E_{D,s}\) 表示在原哈密顿量中加入外场 \(sY\) 后的期望。对于任意两个相异顶点，写 \(B_e=\sigma_u\sigma_v\)、\(L_e=\operatorname{Cov}_{D,0}(B_e,Y^2)\)。有
\[
  \frac{s^2}{2M_D(s)}L_e
    \le E_{D,s}B_e-E_{D,0}B_e
    \le \frac{s^2e^{v_Ds^2/2}}{2M_D(s)}L_e
    \le \frac{s^2}{2}\exp(d_Ds^4/24)\,L_e .                          \tag{1}
\]
顶点对可以是原格键，也可以是被删中心的两个邻居。把该对的耦合增加 \(\delta\ge0\)，从有序 Wick 增量比较的式 (3) 作右微分，对 \(2k\) 个非负源标记求和，得
\[
 0\le \operatorname{Cov}_{D,0}(B_e,Y^{2k})
       \le k(2k-1)!!\,v_D^{\,k-1}L_e ,\qquad k\ge1 .
\]
这使用的辅助键仅用于取导数，(1) 的各项均在原穿孔律及其物理外场下计算。将这些不等式乘 \(s^{2k}/(2k)!\) 求和，低端保留 \(k=1\)，再除 \(M_D(s)\)。最后一步来自实轴 Lee–Yang 压力界 \(\log M_D(s)\ge v_Ds^2/2-d_Ds^4/24\)，也可逐个零点应用 \(\log(1+x)\ge x-x^2/2\)。[有序 Wick 增量定理](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md) · [本单元的模型比较与使用范围](source-geometry.md) · [原实场压力及零点规范](magnetic-tail.md)

每枚单点磁腿还满足全轴下界。写 \(F_i=E_{D,0}(Y\sigma_i)\)、\(m_i(s)=E_{D,s}\sigma_i\)，则对 \(s\ge0\)
\[
 \frac{s F_i}{1+s^2\sqrt{d_D/12}}\le m_i(s)\le s F_i .               \tag{2}
\]
确实，已知单插入的正 Stieltjes 表示用 \(m_i(s)/(sF_i)=\int(1+s^2c)^{-1}d\pi_i(c)\)。其支撑只来自 \(M_D\) 的虚零点以及可取的零，故 \(c\le\sqrt{d_D/12}\)，因为 \(12\sum_jc_j^2=d_D\)。当 \(F_i=0\) 两端均为零。此处没有将单点自身的四阶亏损归一成小量。[单插入表示及支撑](spatial-zero.md) · [实轴单根的证明 (7)](endpoint-screening-test.md)

## 一枚零面看到的全部偶资料

在自由图 \(B\) 中准备删除 \(x\)，要求 \(a_x=0\)，写 \(D=B\setminus\{x\}\) 及 \(\ell_x=v_B-v_D\)。将 \(x\) 的符号求和，外部自旋的边际相对 \(D\) 中的同一实场律由
\[
 W_x(\eta)=\cosh\!\left(\sum_{u\sim_B x}J_{xu}\eta_u\right)
   =\prod_{u\sim_B x}\cosh J_{xu}
       \sum_{\substack{S\subset N_B(x)\\ |S|\ {\rm 偶}}}
              \left(\prod_{u\in S}\tanh J_{xu}\right)\eta_S             \tag{3}
\]
归一化加权。原锐标量扩散在 \(x\) 的平衡局部时间 Palm 律给出这个外部边际。用有界权 \(W_x^{-1}\) 重新采样即得 \(D\) 的自由律。独立半高斯模长仍是参与测量的同一台时钟。原模型中度数至多六，存在的键均为同一 \(\beta_c>0\)，所以 (3) 的每个偶系数有统一正下界，并且 \(1\le W_x\le\cosh(6\beta_c)\)。[零面 Palm 的外部边际与真实热浴核](scalar-excursion-clock.md) · [平衡局部时间的实测归一 (1)](excursion-thermal-response.md)

设 \(d\) 是原图、原磁源的四阶缺口，下删穿孔并降低剩余个别耦合时均有 \(d_D\le d\)。把 \(x\) 放作孤点，逐段将其余下邻边恢复到原耦合。因 \(a_x=0\)，起始的 \(M\) 和 \(v\) 是 \(M_D,v_D\)。每一段沿实际边耦合 \(K_e\) 有 \(\partial_{K_e}\log M=E_s B_e-E_0 B_e\)、\(\partial_{K_e}v=L_e\)。由 (1) 积分，
\[
 0\le\log\frac{E_{D,s} W_x}{E_{D,0}W_x}
      =\log\frac{M_B(s)}{M_D(s)}
      \le\tfrac12s^2e^{d s^4/24}\ell_x .                             \tag{4}
\]
所用四阶单调性是对零场原始负 Ursell 核逐项的结论；源的四条腿均非负。[有限图四阶的单调性及穿孔用法](dynamic-wick-square.md)

令 \(\bar\eta_N\) 表示 \(N=N_B(x)\) 上的符号向量模去**这一星**的整体翻号。两个场的边际之差在该商空间可用全部偶 Walsh 系数读出。每个 \(E_{D,s}\eta_S-E_{D,0}\eta_S\ge0\)，由 GKS 将非负场从零逐站开启即可。因此 (3) 中的正加权和同时支付这些差的绝对值之和，再按 Walsh 反演上盖总变差。把 (4) 的对数改成 \(W_x\) 的均值差只花 \(\cosh(6\beta_c)\) 的常数。在删前 Palm 律重乘同一个有界 \(W_x\) 后，总变差亦只增加固定倍数。于是
\[
 \begin{split}
 &\|\mathcal L_{D,s}(\bar\eta_N)-\mathcal L_{D,0}(\bar\eta_N)\|_{\rm TV}
   +\|\mathcal L^{\rm Palm}_{B,s}(\bar\eta_N)
                -\mathcal L^{\rm Palm}_{B,0}(\bar\eta_N)\|_{\rm TV}\\
 &\hspace{44mm}\le C_{\beta_c}s^2e^{d s^4/24}\ell_x .                \tag{5}
 \end{split}
\]
在删前的零面还可把出发游程按现场热浴核染色。由于 \(a_x=0\)，核相同且与翻号等变，故 (5) 也控制包括该新符号在内的整颗星模整体翻号的一切读数。这包括局部热键及新热浴符号与各邻点的积。

## 沿真实根顺序取样

先在原有限自由盒 \(\Lambda\) 抽取精确的源混合双电流根分量 \(C\)。在一个与源支撑分离的观测窗中，从 \(C\) 任意取有序子集 \(x_1,\ldots,x_n\)，允许随机稀薄和适应根几何的次序。置 \(B_1=\Lambda,\ B_{j+1}=B_j\setminus\{x_j\}\)，各 \(\ell_j=v_{B_j}-v_{B_{j+1}}\)。端点及方差归一沿用原 \(Y\)，零场 GKS 与真正的根删域式给
\[
                  E_C\sum_j\ell_j\le E_C[v_\Lambda-v_{\Lambda\setminus C}]
                                      =d/2.                            \tag{6}
\]
当 \(C\) 还删到磁源时，\(Y\) 在最终删域按保留站点限制。这里的次序先由源电流决定，外场试验对此有序记录使用相同几何。[精确根删域及一访、二访公式](deletion-capacity.md)

对每个 \(j\) 在各自的穿孔图上作真正的平衡测量。由 (5)–(6) 有
\[
 E_C\sum_j \mathrm{TV}_j^{\rm even}(s)\le C s^2e^{d s^4/24}d .
                                                                         \tag{7}
\]
其中可读删前零面上的全星，也可读删后自由态的邻居。若给定记录后，每个阶段用独立平衡样本，则包含根记录和全部偶报告的联合总变差也受 (7) 上盖，由乘积的总变差耦合及对记录平均可见。逐个边际的和本身无需这些样本独立。\(s=t d^{-1/4}\) 时 (7) 为 \(O_t(\sqrt d)\)。更一般取 \(s=(\theta\log(1/d)/d)^{1/4}\)、\(0<\theta<12\)，它仍趋零。

在删后的邻居中每次可选一对相异的 \(u_j,v_j\)，取其零场磁腿 \(F^j_i=E_{B_{j+1},0}(Y\sigma_i)\)。令 \(W=\sum_{j\in{\cal G}}F^j_{u_j}F^j_{v_j}\)，其中 \(\mathcal G\) 为由几何和零场数据选出的好记录集合。前述稀薄根条件可直接用 \(E_CW\ge c_0\) 表示。例如一事件有统一正概率，事件上有至少 \(c/h_R\) 个阶段的两个磁腿均至少为 \(c'\sqrt{h_R}\)，便足够。这里把该条件作为输入。对 \(T^j_{uv}(s)=G^j_{uv}-\operatorname{Cov}_{B_{j+1},s}(\sigma_u,\sigma_v)\)，有
\[
 E_C\sum_{j\in{\cal G}} T^j_{u_jv_j}(s)
   \ \ge\ \frac{s^2 E_C W}{(1+s^2\sqrt{d/12})^2}
                    -C s^2 e^{d s^4/24}d .                            \tag{8}
\]
确实，逐点 \(T^j=m^j_um^j_v-(E_{s}\sigma_u\sigma_v-E_0\sigma_u\sigma_v)\)。第一项用 (2)，第二项是 (5) 的一个偶试探。于 \(s=t d^{-1/4}\)、固定 \(t>0\)，第一项至少为 \(c_t c_0/\sqrt d\) 且第二项至多 \(C_t\sqrt d\)。故无条件根平均可用的负误差趋零。式 (8) 读取带混合符号的局部**连通**响应时应实际减去各自场均值。若有上面举出的正概率好事件，给定该几何后，每个好阶段独立读出一枚有向邻点自旋，取恰好 \(\lfloor c/h_R\rfloor\) 枚。其和在场 \(sY\) 与零场下的均值相距至少 \(c_t s\sqrt{1/h_R}\)，两边的方差均至多为样本数。于 \(s=t d^{-1/4}\) 条件判别误差为 \(O_t(s^{-2})\)。与 (7) 合看，沿该好事件多数几何的全部偶报告依旧无法区分这两个制备。

上述协议可以直接记录**一整段真实正时间**中的游程。由站 \(x\) 的平衡零面启动，令 \(\tau_x\) 为任一现存邻居首次触零的实际时刻，并运行原图中所有站的动力学。独立的平衡模长给
\[
 P(\tau_x>T)=r(T)^{|N_B(x)|},\qquad r(T)=\frac2\pi\arcsin(e^{-T}).
                                                                         \tag{8a}
\]
在 \([0,\tau_x)\) 内，所有邻居符号都固定。本站的半径是从零启动的反射 OU，所有游程符号各自由同一个真实条件热浴核着色。因 \(a_x=0\)，从初始邻居符号及独立时钟到这整段本站路径、邻居符号和邻居模长的概率核与外场强度无关，且对同时翻号等变。故 (7) 对各阶段的**完整停前路径模整体翻号**继续成立，\(\tau_x\) 本身也可报告。[真实游程时钟的寿命律与平稳等待 (4)、(10)](excursion-thermal-response.md)

此外在任一固定 \(T>0\) 可输出真正的有向读数 \(\mathbf1_{\{\tau_x>T\}}\operatorname{sgn}X_x(T)\)，均值为 \(r(T)^{|N_B(x)|}m_x^B(s)\)。给定时钟和邻居，包含 \(T\) 的游程着色均值是 \(\tanh(\sum J_{xu}\eta_u)\)，而初始 Palm 邻居具有原 \(B\) 的外部边际。由零场 GKS 和 \(G_B(x,u)\ge\tanh\beta_c\)，\(F_x^B\ge\tanh(\beta_c) F_u^{B\setminus x}\)。故上述好事件上，此单站正时滞读数之和也能以 \(O_{t,T}(s^{-2})\) 错误率区分零场与 \(sY\)。这两类读数可取自同一份停前原始路径。

## 一份原自旋快照上的共同取向

在严格二点记录上，单星和共同读取还可在同一份**未穿孔模型**中比较。选与 \(Y\) 的支撑宏观分离的体窗 \(Q\)，在其上 \(F_x\asymp\sqrt h\)、\(h=\chi_R/R^3\)、\(J_R=R^3h^2\)，并有 \(\sum_{|z|\le c R}G(z)^2\le C J_R\)。从独立抽取的真实根 \(C\cap Q\) 以 \(p=\lambda/J_R\) 按站稀薄成 \(S\)，固定 \(\lambda>0\)。设 \(N=|S|\)、\(E_S=\sum_{x,y\in S}G_\Lambda(x,y)\)。一访及二访估计给
\[
 E_C N\asymp_\lambda h^{-1},\qquad
 E_C N^2\le C_\lambda h^{-2},\qquad E_C E_S\le C_\lambda h^{-1}.      \tag{8b}
\]
记号 \(E_C\) 在此也包括稀薄。对 \(x\ne y\)，其同时保留概率至多 \(2p^2 F_xF_yG_\Lambda(x,y)\)。求和时第二式使用一行的 \(\chi_{cR}\le C\chi_R\)，第三式多乘一个 \(G_\Lambda(x,y)\) 并使用平方行界。对角用第一式。于是有概率至少 \(c_\lambda>0\) 的记录同时满足 \(c_\lambda/h\le N\le C_\lambda/h\)、\(E_S\le C_\lambda/h\)，由 Paley–Zygmund 与 Markov 即得。[两访问的原电流界](deletion-capacity.md) · [严格记录的磁腿和局部泡界](response-intersection.md)

对这些记录，在一份与根独立的**原格平衡样本**上读 \(L_S=\sum_{x\in S}\sigma_x\)。式 (2) 对 \(s=t d^{-1/4}\) 给 \(E_s L_S\ge c_{t,\lambda}s/\sqrt h\)，而零场均值为零。两种制备的中心化 \(L_S\) 均以 \(E_S\) 为次高斯方差参数，因继续加任意实场 \(r L_S\) 后，Ding–Song–Sun 的逐对协方差比较仍将其热方差上盖于 \(E_S\)。因此在两均值的中点设阈值，单凭 \(|L_S|\) 便以 \(C\exp(-c_{t,\lambda}s^2)\) 的两类错误区分零场与 \(sY\)。这个偶函数可以完全由真正的近邻热键读出。取连接 \(S\) 的任一格树，将树边的自旋积沿唯一路径相乘，就能求出所有 \(S\) 中自旋对于同一参照点的取向。因此在上述正概率根记录上，
\[
 \left\|\mathcal L_{\Lambda,s}\big((\sigma_u\sigma_v)_{uv\in\mathcal T}\big)
       -\mathcal L_{\Lambda,0}\big((\sigma_u\sigma_v)_{uv\in\mathcal T}\big)
       \right\|_{\rm TV}\ge1-C e^{-c_{t,\lambda}s^2}.                  \tag{8c}
\]
树可以全取在连通的真实源根分量中，连线此时可能离开远窗。若要求每条被测边均在远窗，可在 \(Q\) 内选至多 \(C R h^{-2/3}\) 条边。将 \(Q\) 每边分成 \(\lceil N^{1/3}\rceil\) 段，连接各格胞代表点，再将每个选点接到本格胞代表点，所得路网长度至多 \(C(RN^{2/3}+N)\)，取其生成树即可。这两种树均先由几何决定。所有边可在原平稳锐扩散的同一确定时刻读取。[Ding、Song、Sun 的任意实场协方差比较](https://arxiv.org/abs/2107.09243)

同一未穿孔模型中，分别在所选 \(x\) 实测的**单个停前偶星边际**仍有
\[
 E_C\sum_{x\in S}\mathrm{TV}^{\rm even}_{\Lambda,x}(s)
     \le C_\lambda s^2e^{d s^4/24}d\log^2(e/d)
       =O_{t,\lambda}\big(\sqrt d\log^2(e/d)\big) .                   \tag{8d}
\]
为证，对任意单站自由删除有 \(\ell_{\Lambda,x}\le C_\beta\sum_{e\ni x}\operatorname{Cov}_{\Lambda,0}(Y^2,\sigma_e)\)。只将本站至多六条边降低时，任一热键温导是两个交叉源电流在标记分量不相交时的权重之和，除以真空配分函数的平方。分子是非负系数之和，在降低耦合后至多为原值，真空配分比至多 \(e^{6\beta_c}\)。因此逐段恢复这些键，将各温导以相应的原温导上盖即可。此处所有磁标记与本站空间相离。再对原图逐个 \(x\) 用 (5)、(8a)，乘 \(P(x\in S)=p F_x^2\le C_\lambda h/J_R\)。严格记录上，原温导在 \(Q\) 的总和至多 \(C\chi_R d\log^2(e/d)\)，而 \(h\chi_R/J_R=1\)。该已证总和界可先用一枚大正包络同时包含远源并在 \(Q\) 有正平台，由 GKS 和固定形状亏损比较控制原源，每个 \(R\) 再取足够大的自由盒。[同一正源的热导数与不相交电流 (1)–(3)](fusion-descent.md)

(8c) 的一份物理快照保有所有被测树边的共同相对取向。(8d) 控制每个选点的完整局域热浴历史分别去取向后的边际。若希望以 (6) 的删域损失上盖 (8c)，待控量是连接各星的联合相对取向信息。

两种读取之间还有一个逐对的强场结论。记 \(K_{xy}=-\kappa_{\Lambda,0}(Y,Y,\sigma_x,\sigma_y)\)、\(A_x=-\kappa_{\Lambda,0}(Y,Y,Y,\sigma_x)\)。对原图任意两点和任意实 \(s\)，
\[
 0\le G_{xy}-\operatorname{Cov}_{\Lambda,s}(\sigma_x,\sigma_y)
                   \le \tfrac12 s^2 e^{d s^4/24}K_{xy}.               \tag{8e}
\]
事实上 (4) 的压力积分适用于同时自由删除任意顶点集。先降低全部相关键，孤立已删点后再撤去其残余外场，逐个代价 \(\log\cosh(sa_i)\le s^2 a_i^2/2\) 恰由相应零场方差损失支付。对任一保留域 \(D'\) 因此有 \(0\le\log(M_\Lambda/M_{D'})\le s^2e^{ds^4/24}(v_\Lambda-v_{D'})/2\)。精确的两根有源、无源电流公式给 \(\operatorname{Cov}_s(\sigma_x,\sigma_y)=G_{xy}E^{xy,\varnothing}(M_{D'}/M_\Lambda)^2\)，并给 \(K_{xy}=2G_{xy}E^{xy,\varnothing}(v_\Lambda-v_{D'})\)。使用 \(1-e^{-2z}\le2z\) 得 (8e)。此处消除了早先上界在 \(s\asymp d^{-1/4}\) 的 \(e^{s^2/2}\) 费用。[真实根配分比与零场损失 (2)–(3)](source-geometry.md)

条件于 (8b) 后所选概率有正下界的好事件，从 \(S\) 均匀选取 \(x\)，再在余点中均匀选 \(y\)。另取 \(x\) 的一枚预定最近邻 \(u\)，窗预留一层即可。对这两种点对都用原未穿孔图的同一实场 \(s=t d^{-1/4}\)。在 \(d\to0\) 的严格记录上，有联合的依概率收敛
\[
 \begin{array}{c|cc}
      &\displaystyle\frac{E_s(\sigma_i\sigma_j)-G_{ij}}{s^2F_iF_j}
      &\displaystyle\frac{G_{ij}-\operatorname{Cov}_s(\sigma_i,\sigma_j)}
                                      {s^2 F_iF_j}\\[4pt]\hline
  (i,j)=(x,u)&0+o_P(1)&1+o_P(1)\\
  (i,j)=(x,y)&1+o_P(1)&0+o_P(1)
 \end{array} .                                                        \tag{8f}
\]
为证，(2) 所用的单插入谱还给 \(0\le sF_i-m_i(s)\le s^3A_i/6\)，由 \(1-(1+s^2c)^{-1}\le s^2c\) 和谱的首矩得到。正四点核与固定宏观包络比较给 \(\sum_{i\in Q^+}A_i\le C\sqrt{V_R}\,d\) 和 \(\sum_{i,j\in Q^+}K_{ij}\le C V_R d\)，\(Q^+\) 是扩张固定一层的窗，\(V_R\asymp R^3\chi_R\)。由 \(P(i\in S)\le C_\lambda h/J_R\) 和 \(F_i\asymp\sqrt h\)，在 \(N\ge c_\lambda/h\) 时均匀根或其定向邻居的相对单腿亏损期望至多 \(C_{t,\lambda}s^2d\to0\)。同一根的原边有 (8d)，也可直接用 \(E_C\sum_{x\in S}L_{xu}\le C_\lambda d\log^2(e/d)\) 与 (1)。因此第一行的原始键增量趋零，减去两枚均值得其余一项。

对第二行，逐项 \(0\le K_{xy}\le2F_xF_y\le Ch\)，因此 \(\sum_{Q^+\times Q^+}K_{xy}^2\le C h V_R d\le C\chi_R^2d\)。平方泡给 \(\sum G_{xy}^2\le C\chi_R^2\)。在二访上保留一个 \(G_{xy}\)，得到
\[
 h E_C\sum_{x\ne y\in S}K_{xy}
   \le C_\lambda\frac{h^2}{J_R^2}\sum_{x,y\in Q}G_{xy}K_{xy}
   \le C_\lambda\sqrt d .
\]
由 \(N\gtrsim1/h\)、\(F_xF_y\gtrsim h\)，(8e) 控制第二行的连通损失。再用两枚单腿和原始二点与连通二点的恒等式，即得剩余一项。在 \(s=(\theta\log(1/d)/d)^{1/4}\)、固定 \(0<\theta<12\) 时同样成立，因为 \(e^{ds^4/24}\sqrt d\to0\)、\(s^2d\to0\)。原核在给定根对的热读数上只发生上述一种分配，空间平均时根对的选法决定所见的分配。

上述正信号还可以落实到**逐条实测、保留此前报告**的原热键。取 (8c) 中完全在远窗的树，任选参照根并按每次只加入一个新顶点的次序读边，记已有边积报告为 \(\mathcal F_{j-1}\)，第 \(j\) 个真实报告为 \(B_j=\sigma_{x_j}\sigma_{y_j}\)，其中 \(y_j\) 新加入。对每份已选好的根几何有
\[
 c_{t,\lambda}s^2\ \le\
  \sum_j E_s\!\left[\big(E_s(B_j\mid\mathcal F_{j-1})
                    -E_0(B_j\mid\mathcal F_{j-1})\big)^2\right]
        \ \le\ C s^2,\qquad s=t d^{-1/4}.                             \tag{8g}
\]
两边取相同的此前报告，底层的取样期望为带场制备。设 \(P_s,P_0\) 是树上全部键积的两律。由 (8c) 校准的二元检验及相对熵的数据加工 \(D(P_s\Vert P_0)\ge c_{t,\lambda}s^2\)，对 \(d\) 足够小成立。上界是全态的 \(D(\mu_s\Vert\mu_0)=\int_0^s r\operatorname{Var}_r(Y)\,dr\le s^2/2\)。链式法则将树熵等于各条件 Bernoulli 熵之和。给出除新点 \(y_j\) 外的全部自旋，过去报告已确定，零场新点两种取向均有统一有限能量概率下界。平均去掉额外条件，故零场条件键参数始终在 \([\epsilon_\beta,1-\epsilon_\beta]\)。在该区间，二元相对熵与两条件均值差的平方具有统一双边比较，即得 (8g)。交换零场和带场同样成立，因为远窗中 \(a_{y_j}=0\)。

每项都可由钉住真实格点后的热浴测量。相连的过去报告将已见顶点集 \(A\) 的符号固定为 \(\eta\) 或 \(-\eta\)，选 \(\eta\) 使参照根为正。在边 \(xy\) 的旧端为 \(x\) 时，
\[
 E_s(B_{xy}\mid\mathcal F)
       =\eta_x\frac{Z_\eta(s)m_y^\eta(s)+Z_\eta(-s)m_y^\eta(-s)}
                      {Z_\eta(s)+Z_\eta(-s)} .                       \tag{8h}
\]
这里 \(Z_\eta(r)\) 和 \(m_y^\eta(r)\) 是钉住 \(A\) 为 \(\eta\)、并在远处加 \(rY\) 后的原有限盒配分函数和单站磁化，第一条边以前将裸参照点视作两种允许的符号。按两种整体取向分解，再将 \(-\eta\) 分支的全图翻号即可得到 (8h)。因此在真实读数所产生的有符号外壁中，所有条件热键无法继续同时饱和。(8g) 所用的场平均与 (6) 的**自由**删域不同，尚无从后者支付前者的总响应的估计。

相同树也有一个直接作用于**零场两枚远磁腿**的结论。在概率仍有统一正下界的好几何上，
\[
 \operatorname{Var}_0 E_0[Y^2\mid\mathcal F_{\mathcal T}]\ge c_\lambda,
 \qquad
 c'_{\beta,\lambda}\le
  \sum_j E_0\!\left[
    \operatorname{Cov}_0(Y^2,B_j\mid\mathcal F_{j-1})^2\right]\le C .
                                                                         \tag{8i}
\]
在 (8f) 证明中，非对角 \(\sum_{x,y\in S}K_{xy}=o_P(1/h)\)。对角 \(K_{xx}=2F_x^2\)，在 \(N\le C_\lambda/h\) 时只贡献 \(O_\lambda(1)\)。而 \((\sum_{x\in S}F_x)^2\ge c_\lambda/h\)。故在所述正概率几何上 \(\operatorname{Cov}_0(Y^2,L_S^2)=2(\sum F_x)^2-\sum K_{xy}\ge c_\lambda/h\)。零场 Wick 比较给 \(\operatorname{Var}_0(L_S^2)\le 2 E_S^2\le C_\lambda/h^2\)。因为 \(L_S^2\) 对整树键资料可测，线性回归给出 (8i) 第一式。依次揭示二值键报告的 Doob 鞅有精确括号
\[
 \operatorname{Var}_0 E_0[Y^2\mid\mathcal F_{\mathcal T}]
   =\sum_jE_0\frac{\operatorname{Cov}_0(Y^2,B_j\mid\mathcal F_{j-1})^2}
                      {\operatorname{Var}_0(B_j\mid\mathcal F_{j-1})}.
\]
新增点的条件有限能量将每个分母夹在 \(c_\beta\) 与一之间，且左边至多 \(\operatorname{Var}_0(Y^2)\le2\)。这证明第二式。对 (8h) 的同一有符号壁，条件温导恰为 \(\eta_x\operatorname{Cov}_{\eta,0}(Y^2,\sigma_y)\)，由零场翻号和 \(Y^2\) 的偶性可见。分解后它含 \(\kappa_{\eta,0}(Y,Y,\sigma_y)+2E_{\eta,0}Y\,\operatorname{Cov}_{\eta,0}(Y,\sigma_y)\)。后一项保留了真实已见取向对远磁化均值的预测。这给出了从联合原热键提取常数信号时，自由删域比较还须支付的具体项。

## 原三维临界态中的局域限制

一个真实临界格模型的远源例子表明，仅凭每枚根周围的局域 DLR 方程、有限能量、磁腿数量级和好星数目，无法排除热饱和。取原 \(\mathbb Z^3\) 临界零场唯一态 \(\mu\)。每个整数 \(n\) 选 \(n\) 处彼此极远的平移，记其单点源为 \(y_1,\ldots,y_n\)，令
\[
        Y_n=\frac{\sum_{j=1}^n \sigma_{y_j}}
                     {\sqrt{\mu(\sum_j\sigma_{y_j})^2}} .             \tag{9}
\]
对任意固定有限的单元，可使这些平移的全部有限自旋阵列在总变差上任意接近 \(n\) 个独立同律单元。理由是临界自由态与加、减态一致。把单元分别装进夸大的不交立方，给共同外部后它们条件独立；对任意边界，其单元边际与无限自由态的总变差都由每枚单元自旋的加减边界耦合分歧概率之和控制，该和对固定单元随包围盒扩大趋零。每个 \(n\) 先定全体单元内容，才选此包围盒，再选相隔足够远的平移。误差可小于该 \(n\) 所需的任一正阈值。故可同时令 \(Y_n\Rightarrow N(0,1)\)、\(3-\mu Y_n^4=2/n+o(1/n)\)。[临界自发磁化的连续性，Aizenman、Duminil-Copin、Sidoravicius](https://arxiv.org/abs/1311.1937)

在每一单元内，将观察窗放到距该单点源 \(\asymp L\) 的位置。取严格二点记录 \(L\)，设 \(q_L\asymp\chi_L/L^3\)，几何可使该窗内以及其小幅扩张上的各点都满足 \(G(z-y_j)\asymp q_L\)。由于 \(L^3q_L^2\to\infty\)，可在每个窗预置 \(k_L=\lfloor q_L^{-2}\rfloor\) 个中心，要求其半径 \(r_L\) 的邻域两两不交，其中 \(r_L\to\infty\) 且 \(r_L^3=o(L^3q_L^2)\)。例如在小一点的定比例立方中用间距 \(3r_L\) 的网格。按 \(n,L\to\infty\) 的任意预定对角选上述单元间距，记 \(\widehat h=q_L^2/n\)。则共有 \(\asymp\widehat h^{-1}\) 个中心，每个邻点满足
\[
              \mu(Y_n\sigma_u)\asymp\sqrt{\widehat h}.                 \tag{10}
\]
在真正的独立单元参照中，任何只读某一单元的有界偶函数 \(b\) 满足 \(\operatorname{Cov}(Y_n^2,b)=0\)。其中同单元的磁源平方等于一，交叉项总有独立公平的单元符号。更强地，每个单元的全部自旋模该单元的整体翻号，其联合阵列在对 \(\sum_j\sigma_{y_j}\) 施任意实场后仍与零场完全同律。这来自 \(\exp(\alpha\sigma_{y_j})=\cosh\alpha+\sigma_{y_j}\sinh\alpha\)，单元的偶函数对第二项期望为零。把独立参照比较转回同一份原临界格场时，可使对所有 \(\|b\|_\infty\le1\) 的误差为 \(o(\widehat h)\)，因为每个阶段涉及有限配置、\(Y_n^2\le O(n)\)，而间距可任意增大。对任何预选发散的场强 \(s_n\)，先按有限 \(\exp(s_n\|Y_n\|_\infty)\) 再缩小比较误差，整组预置邻域分别模去整体翻号后的联合阵列仍在总变差上趋同。[严格记录的远窗二点和方差比较](response-intersection.md)

上述中心可拥有半径趋于无穷的完整立方格环境，所有局部热浴核均为原三维 \(\beta_c\) 的核。这个例子选的是分散的单点磁源和预设中心；其源方差由同点项主导，没有题面固定体源的宏观交叉端点权，也没有证明这些中心可按同一份真实源根的稀薄规则抽得。故要排除 (7)–(8) 的同时饱和，仍需用一片固定体源下两条真正远磁腿及根选择的共同几何。原硬自旋的非高斯子列尚未由此得到。

还可在同一原三维模型中直接检验一个可能的确定集比较。将源取在第一坐标轴上，在平行的格直线上选 \(w_j=y_j+L e_2\)，令 \(A\) 为连接全部 \(w_j\) 的格线段。它与源支撑的最短距离为 \(L\)。令 \(U_n=n^{-1/2}\sum_j\sigma_{w_j}\)、\(b_L=G(Le_2)>0\)。由于 \(A\) 没有删掉任何源，零场 GKS 给
\[
 0\le v_\Lambda-v_{\Lambda\setminus A}
       \le 1-\frac{n}{\mu_\Lambda(\sum_j\sigma_{y_j})^2}.
                                                                         \tag{11}
\]
对各固定 \(n,L\)，增大源之间的横向间距并取足够大的原自由盒，右边可任意逼近零。给定 \(L\) 再让 \(n\) 增大，\((Y_n,U_n)\) 可按上述对角法使其依分布及至四阶矩都趋于相关系数 \(b_L\) 的标准二维正态。因 \(U_n^2\) 由线段上全部近邻键积确定，得到
\[
 \operatorname{Var}_0 E_0[Y_n^2\mid(\sigma_u\sigma_v)_{uv\in E(A)}]
       \ge 2b_L^4+o(1).                                               \tag{12}
\]
所以对一般的连通顶点集，即使它是一条直线，也不能只用自由删除方差损失的趋零函数上盖联合热键信息。

若要求整条线与源的距离趋于无穷，取 \(L\to\infty\)、\(n^{1/4}b_L\to\infty\)。在独立单元参照中，\(s=t d_n^{-1/4}\sim t(n/2)^{1/4}\) 时 \(E_sU_n=\sqrt n\, b_L\tanh(s/\sqrt n)\sim b_Ls\to\infty\)，零场及带场方差均至多一。保持实际方差归一时的微小系数变化及换律误差可同时用更大的平移间距支付。于是仅用线段键积算出的 \(|U_n|\) 即使零场与带场的总变差趋一，而 (11) 照样可任意小。此例针对确定集及变动磁源，不能代替真正源根的概率律。
