# 幽灵幸存站的物理磁源、冻结与自由删点

2026-12-01，作者推导。让弱幽灵扩散中源支持内的全部原最近邻边同时运行至终态，所有边的累计确定时钟均为无穷。终端真实电荷 \(x_i u_i\) 的协方差绝对和至多为 \(C/R^3\)。在 \(p_*<3/2\) 的严格记录上，若原 Binder 缺口 \(d=D_R\to0\)，这些电荷按趋零稀度 \(\alpha\) 独立抽样后，可以在一份独立的原模型中实施强度 \(h=t/\sqrt d\) 的普通磁场。持续施场的整段真实热浴及局域 Langevin 轨迹，在 \(h^2(1+T)=o(\alpha\chi_R)\) 时与原探针所产生的轨迹在总变差上汇合，较长时段中两种仪器均有直接的判别统计。

在另一项干预中，取两个体磁源 \(U,V\)，在距两者各至少 \(cR\) 的中间体窗抽稀真正的幸存站。期望 \(O(R^3/\chi_R)\) 个这样的站，公开其实际符号就使两窗的平均截断关联下降固定正量。若用同一掩码删除入射原键，远窗的平衡二点及固定阶磁矩变化却趋零。冻结现场真符号的逐点热浴在所有物理时差上仍留有固定的跨窗初态记忆。[弱磁极限方程及原边热预算 (3)–(5)](rotor-ghost-diffusion.md)

## 原报告律中的存活概率

沿用弱扩散的 \(x_i,\pi_i,\theta_{ij},u_i=\sum_j\theta_{ij}x_j\)，其中 \(\theta_{ii}=0,\ 0\le\theta_{ij}\le1,\ x_i(0)=\pi_i,\ \sum\pi_i=1\)。先在固定图上选两个站集 \(B,C\)，彼此没有重合或观测边，且都与受测站 \(i\) 及其所有观测邻居分离。让 \(B,C\) 内的站照常参加原扩散。定义两站乘积的加权和
\[
 M_i(t)=\sum_{r\in B,s\in C}
             \theta_{ir}\theta_{is}\theta_{rs}x_r(t)x_s(t),
 \quad b_i(t)=\sum_{r\in B}\theta_{ir}x_r(t),\quad
 c_i(t)=\sum_{s\in C}\theta_{is}x_s(t),\quad m_i=M_i(0).
\]
对 \(\pi_i>0\)，在未经偏置的实际弱扩散终态，
\[
 \mathbb E[M_i(\infty)x_i(\infty)^2]
 \le m_i\pi_i^2+C\pi_i\sum_{j\sim i}\pi_j,\qquad
 \mathbb P\{x_i(\infty)>0\}
 \ge \frac{2m_i^2\pi_i}{m_i\pi_i+C\sum_{j\sim i}\pi_j}.
 \tag{1}
\]
当分子、分母均为零时只采用平凡下界零。常数与图大小无关。这里不要求单站在终点保持均值。

证明。\(M_i\) 是有界鞅。由正系数和逐路径热预算，有
\[
 M_i\le\tfrac12,\qquad M_i\le b_i c_i,\qquad
 b_i,c_i\le u_i,\qquad x_i u_i\le\tfrac12 .
\]
前后两个界分别只保留 \(B\) 到 \(C\)、以及 \(i\) 到其它站的无向热项。因 \(B,C\) 均与 \(i\) 分离，\([M_i,x_i]=0\)。在有限时刻对 \(M_i x_i^2\) 用 Itô，期望的增量为各邻边的
\(\lambda_{ij}\mathbb E[x_i x_j M_i u_j/u_i]\,dt\)，在吸收臂上将零项省略。展开 \(u_j=\sum_k\theta_{jk}x_k\)。\(k=j\) 项为零。对于 \(k=i\)，以 \(M_i x_i/u_i\le x_i u_i\le1/2\) 支付，剩下 \(\mathbb E x_i x_j\)。对于 \(k\in B\)，把 \(M_i/u_i\) 上盖为 \(c_i\)，所余每一项都是 \(i,j,k,s\) 四个不同站的乘积。对于 \(k\notin B\cup\{i,j\}\)，改上盖为 \(b_i\)，\(i,j,k,r\) 仍互异。这些四站矩均至多为相应初始乘积乘 \(e^{-\Lambda_{ij}(t)}\)，因为至少含边 \(ij\)。将余端初始质量求和至多一。因此三部分合计至多 \(C\pi_i\pi_j e^{-\Lambda_{ij}(t)}\)。对 \(\lambda_{ij}(t)\,dt\) 积分再用 Fatou，得第一式。对同一权重的三站矩，终端公式给 \(\mathbb E[M_i(\infty)x_i(\infty)]=m_i\pi_i\)。用 Cauchy–Schwarz 及 \(M_i\le1/2\) 得第二式。[终态多站矩与有限图构造](rotor-ghost-diffusion.md)

选严格记录并按固定比例取足够的余量。记 \(N=R^3,\ H=\chi_R/N\)。在原固定探针 \(\varphi\) 的一个正平台内预定 \(B,A,C\) 三个两两分离的小体窗，边长及两窗间隙均为 \(R\) 的固定比例，\(A\) 位于中间。每窗内 \(\pi_i\asymp1/N\)，所有站有 \(\pi_i\le C/N\)。写 \(\delta_{jk}=1-\theta_{jk}\)，则 \(\sum_{jk}\pi_j\pi_k\delta_{jk}=d/2\)。因 \(1-uvw\le(1-u)+(1-v)+(1-w)\) 对 \([0,1]\) 内三数成立，
\[
 m_i\ge\pi(B)\pi(C)-\pi(C)\sum_{r\in B}\pi_r\delta_{ir}
                    -\pi(B)\sum_{s\in C}\pi_s\delta_{is}-d/2.
\]
两个远窗各有固定正的初始质量。上述平均行界已经给除 \(O(dN)\) 个确定站外的 \(m_i\ge c>0\)。末节的平移估计 (8) 对原临界无限自由态把它加强到 \(A\) 的每一站。若 \(d\) 充分小，有固定 \(0<\eta<1<K\)、\(c'>0\)，使各平台站满足
\[
       \mathbb P\{\eta\le x_i(\infty)/\pi_i\le K\}\ge c'.             \tag{1a}
\]
在 \(\mathbb E[M_ix_i]=m_i\pi_i\) 中，低于 \(\eta\pi_i\) 的质量至多为 \(\eta m_i\pi_i\)，高于 \(K\pi_i\) 的质量由 (1) 至多为 \(C\pi_i/K\)。留下至少 \(m_i\pi_i/2\) 后再以 \(M_i\le1/2\) 和 Cauchy–Schwarz 得 (1a)。因此在 \(A\) 中终态权与初始权可比的真正独立站数，期望至少为 \(c''N\)，且以固定正概率达到此量级。这一结论允许所有原最近邻钟自开始就同时运行。[严格记录的平台与点态二点界](response-intersection.md)

## 稀疏冻结两个远窗之间的真实自旋

在 \(B,C\) 各固定一枚非负光滑体源，记原方差尺度归一后的磁化为 \(U,V\)。在 \(A\) 的原站上一致有 \(F_i^U=\mu(U\sigma_i)\asymp\sqrt H,\ F_i^V\asymp\sqrt H\)，且 \(\sup_{i\in A}\sum_{j\in A}G_{ij}\le C\chi_R\)。终态中 \(A\) 内的存活集记为 \(S_0\)。给定真实读数 \(w_i=x_i(\infty)/\pi_i\)，用独立站币按 \(\rho l(w_i)\) 留下每个站，得 \(S\)。可以在全部幸存站上均匀抽稀，即 \(l(w)=\mathbf1_{\{w>0\}}\)，也可按实际磁臂取 \(l(w)=\min(1,w)\)，或只取 (1a) 中相对强度适中的站。一般允许 \(0\le l\le1,\ l(0)=0,\ \inf_{[\eta,K]}l>0\)。整个掩码独立于下面的真实临界自旋。写
\[
 L_{\rm pin}(S)=\mu(UV)-
        \mathbb E_\mu\,{\rm Cov}_\mu(U,V\mid\sigma_S).
\]
存在只依赖固定窗和记录常数的 \(c,C>0\)，使 \(d\) 充分小的每个入选尺度、所有 \(0\le\rho\le1\) 都有
\[
 c\min(1,\rho\chi_R)\le\mathbb E_S L_{\rm pin}(S)
                        \le C\min(1,\rho\chi_R),\qquad
 \mathbb E|S|\asymp\rho N .
 \tag{2}
\]
特别地，固定原单位的跨窗损失由真正位于两个磁源之外的幸存符号产生。

给定任一确定 \(S\)，逐站公开符号。以 \(D\) 表示当前已见站，\(i\) 为下一站，设 \(v_i={\rm Var}(\sigma_i\mid\sigma_D)\)，\(g_{Ui}={\rm Cov}(U,\sigma_i\mid\sigma_D)\)。\(g_{Vi}\) 同理。二元回归使下一步解释的交叉协方差精确为 \(\mathbb E_\mu[g_{Ui}g_{Vi}/v_i]\)。原近邻有限能给 \(v_i\ge\operatorname{sech}^2(6\beta_c)>0\)，即使此前只给了一部分邻居亦成立。FKG、Ding–Song–Sun 的任意场比较及余图的 GKS 单调性给 \(0\le g_{Ui}\le F_i^U,\ 0\le g_{Vi}\le F_i^V\)。因此每步解释量非负，完整 \(L_{\rm pin}\le C\min(1,H|S|)\)。常数上界也可直接用条件均值的 \(L^2\) 收缩。[Ding–Song–Sun](https://arxiv.org/abs/2107.09243)

反向将同一逐站公式用于 \(U,\sigma_i\)，只公开 \(D\)，得
\[
 F_i^U-\mathbb E_\mu g_{Ui}
 \le C\sum_{j\in D}F_j^U G_{ij}.
\]
对 \(V\) 同理，用 \(v_i\le1\) 和正矩形上的乘积差界，进而有
\[
 L_{\rm pin}(S)\ge
 \sum_{i\in S} F_i^U F_i^V
       -C H\sum_{\substack{i,j\in S\\ i\ne j}}G_{ij}.                \tag{3}
\]
第一项取平均后由 (1a) 至少为 \(c\rho N H\)，常数可依赖 \(l\) 在该区间的下界。任意不同站同时入 \(S\) 的概率至多为 \(\rho^2\)，仅此处使用最后独立抽稀的两枚币，实际存活指标之间可以相关。故误差至多为 \(C H\rho^2 N\chi_R\)。当 \(\rho\chi_R\) 足够小时得 (2) 的线性下界。用同一组站点均匀数比较不同的 \(\rho\)，加钉时的交叉增量非负，得到其余范围。上界和期望钉数直接逐站相加。对于任何独立于物理快照的选点法，\(L_{\rm pin}(S)\le CH|S|\) 还说明在同一个中央窗中取得固定损失需要至少常数倍的 \(N/\chi_R\) 个点（按期望计）。

## 自由删去同一掩码

写 \(\mu_{\setminus S}\) 为将 \(S\) 的全部入射键断开后的自由零场 Ising，在两个远源上即为自由删点读数。沿上述严格记录，若 \(d\to0\)，对于某个固定 \(c_0>0\)，
\[
 \sup_{\rho\chi_R\le c_0\log(e/d)}
  \mathbb E_S\big[\mu(UV)-\mu_{\setminus S}(UV)\big]\ \le C d^\alpha
  \ \longrightarrow\ 0\qquad(\alpha>0).
 \tag{4}
\]
即使 \(\rho\chi_R\) 增长到这里的对数倍数也成立。给定任何终态磁臂记录后对最后抽稀取平均，(4) 的上界仍一致。该结论对固定个数的非负规范磁化的偶数乘积也成立，它们的支撑与 \(A\) 分离。

先证所需的稀疏删星比较。取任一有限铁磁图的 \(q=2\) 自由 FK 律 \(\phi\)，原键的开边赔率 \(v_e=e^{2J_e}-1\)，\(0\le J_e\le\beta_c\)，度至多六。只以概率 \(\rho\) 删去某个中心的入射星 \(D\)。删星的 FK 律为 \(\phi\) 给定 \(\mathcal C_D=\{\text{星中原边全闭}\}\) 的条件律。写 \(a=\phi(\mathcal C_D)\ge a_0=e^{-12\beta_c}\)，则混合律相对于 \(\phi\) 的密度为 \(1-\rho+\rho\mathbf1_{\mathcal C_D}/a\)。在一枚星内边的单边条件开闭赔率中，至多出现一次乘数 \((1-\rho)/(1-\rho+\rho/a)\)，恰在其它星边全闭时出现。其余条件赔率保持原值。因 FK 条件赔率随外部开边递增，逐边耦合给出整个混合律从下随机支配在这颗星上把 \(v_e\) 乘以
\[
                  l_\rho=\frac{1-\rho}{1-\rho+\rho/a_0}
\]
的确定 FK 律。固定其它删除币，逐星使用此比较。确定的赔率缩放与其它星的删边可交换，\(a_0\) 在所有中间图上通用。给定终态记录，实际各站抽稀率至多为 \(\rho\)，故其 FK 混合从下支配在 \(S_0\) 的每颗星上都作一次 \(l_\rho\) 确定缩放的 FK。\(S_0\) 是原格独立集，所以每条键至多缩放一次。再以 GKS 将 \(A\) 的全部入射键都作同一次缩放，从下得到**完全确定**的局部降温图。对 \(\rho\le1/2\)，它在这些边上的耦合改变量至多 \(C_{\beta_c}\rho\)。对一般 \(S_0\subset A\)，每条键最多缩放两次，仍给同一量级。

在原无限临界自由态、固定倍窗内，将各键作 \(O(\log(e/d)/\chi_R)\) 的确定温移，若常数足够小，整份原自旋律与扰动态的总变差为 \(O(d^{2\alpha})\)，其中某个 \(\alpha>0\) 依赖严格记录的二点包络指数。这里使用已有体内键能方差 \(\operatorname{Var}(\sum_{e\in A^+}\sigma_e)/\chi_R^2=o(1)\) 的定量幂界及其实场压力延拓，\(A^+\) 包含 \(A\) 的全部入射键。令上述确定 FK 作为下界，未删图作为上界。两标记点的连接事件给二点函数。一般偶自旋积在 FK 中等于「各分量所含被标记站次数均为偶数」的概率，该事件随开边增加。乘非负系数并求和。两端的固定阶磁矩趋近，因为相应磁化乘积在两端均有统一二阶矩（用零场 Wick 界及 \(G_{\rm cool}\le G\)），总变差的平方根便足以支付误差。这证明 (4)。每个 \(R\) 先穷竭充分大自由盒，仅使用原固定体窗上的物理温移。[局部热移的全律界 (5)–(6)](rotor-pressure-scale.md) · [体内原键能方差 (6)](dynamic-wick-square.md)

取 \(\rho=\kappa/\chi_R\)，\(\kappa>0\) 固定。(2)、(4) 联合给出固定正概率的一批实际掩码，\(|S|\le C_\kappa N/\chi_R\)，同一掩码的 \(L_{\rm pin}(S)\ge c_\kappa\)，而自由删除的远窗损失为 \(o(1)\)。确实 \(L_{\rm pin}\) 有统一上界，先由其均值保留正概率，再用 Markov 去掉点数过大或自由损失超过趋零阈值的样本。若在该稀度上能于某串严格记录中独立证明真实自由删除有固定正概率的固定远窗损失，(4) 即给原 Binder 正子列。

同一掩码还能成为真正的普通磁源。令
\[
 W_S=(\rho\sqrt{N\chi_R})^{-1}\sum_{i\in S}\sigma_i .
\]
由单、双站入选概率上界 \(\rho,\rho^2\) 得 \(\mathbb E_S\mu W_S^2\le C(1+1/(\rho\chi_R))\)。在上一段的正概率事件中再要求 \(\mu W_S^2\le C_\kappa'\)，只要常数取得足够大即可。因 \(L_{\rm pin}(S)\le CH|S|\)，这些样本还有 \(|S|\ge c_\kappa N/\chi_R\)。于是 \(\mu(W_SU),\mu(W_SV)\asymp |S|/(\rho N)\) 两者皆有固定正下界。对任一固定 \(h>0\)，在真实普通场 \(hW_S\) 下
\[
 \mu_{hW_S}U,\ \mu_{hW_S}V\ \ge c_\kappa h\, e^{-C_\kappa h^2}.
 \tag{4a}
\]
分子中只保留 \(\mu(U\sinh(hW_S))\) 的一次项可作下界，其余项由 GKS 非负；分母至多 \(e^{h^2\mu W_S^2/2}\)。另一远窗相同。每枚选中站的物理外场仅为 \(h\sqrt H/\kappa\to0\)。

## 两种原热浴从同一现场启动

在足够大自由盒中先独立抽 \(S\) 和原平衡自旋，按相同的原自旋快照启动以下逐点热浴。其一永久冻结 \(S\) 上的初始符号，所有其余站以原率一热浴演化。其二在零时断开 \(S\) 的所有入射键，以其余站的原热浴演化。第一种动力学给定 \(\sigma_S\) 后从自己的条件平衡出发。吸引性使 \(P_T^{\rm pin}V\) 随剩余自旋递增，每一份带符号边界的条件 Gibbs 态仍满足 FKG。因此在每个 \(T\ge0\) 有
\[
 \mathbb E[U(0)V_{\rm pin}(T)\mid S]\ge L_{\rm pin}(S),\qquad
 \lim_{T\to\infty}\mathbb E[U(0)V_{\rm pin}(T)\mid S]= L_{\rm pin}(S).
 \tag{5}
\]
恒等式的余项为给定钉扎符号后的时滞协方差，有限盒遍历性使其趋零。第二种热浴的余图也遍历，在每个 \(S\) 的零场平衡态 \(V\) 均值为零，故从相同现场出发有 \(\lim_{T\to\infty}\mathbb E[U(0)V_{\rm del}(T)\mid S]=0\)。两种协议也可共用未冻结站点的更新时钟。取 \(\rho=\kappa/\chi_R\)，第一种在所有时差均有原单位、跨越 \(cR\) 的正记忆，第二种的晚时记忆消失，尽管其平衡等时两窗关联由 (4) 逼近原值。晚时陈述在各有限盒先取足够长的物理时间，当前论证没有统一混合时间上界。

对 (4a) 的同一批样本，普通场的施加及撤去还有定量传播时间。令 \(P_T^0\) 为原零场率一逐点热浴，\(P_T^h\) 为仅在 \(S\) 加上述普通场的热浴，则对 \(G=U,V\) 均有
\[
 \big|\mu_{hW_S}P_T^0G-\mu_{hW_S}G\big|
 +\big|\mu P_T^{h}G-\mu G\big|
 \le C_{h,\kappa}\{e^{-cR}+e^{-cR^2/(1+T)}\}.                       \tag{6}
\]
原行坐标的局域 Langevin 也满足此界，远窗可用同一套物理自旋发射核读取。故从零场平衡打开磁源，取得 (4a) 变化量的一半至少需 \(c_{h,\kappa}R^2\)；反向撤场后至少同样久才可能丢掉一半。

证法对每个给定 \(S\) 使用原局域半群。两个平衡态之间，初态相对于随后生成元平衡态的密度在两个方向均有统一 \(L^2\) 范数，由 \(\mu W_S^2\le C_\kappa'\)、GHS 和翻号对称性得到。远窗的 \(L^2\) 范数亦有界，由相同的密度界与零场四阶矩得到。时长不超过 \(cR\) 时，将改场与未改场的轨迹从同一初态用公共时钟耦合。到达远窗的有序更新链至少长 \(c'R\)，故此时均值变化至多 \(Ce^{-c''R}\)，零场及带场初态分别用各自未改场参考的平稳性。格点 Langevin 在同一布朗噪声下的行漂移差只受 \(S\) 上常量外力及局域有界 Lipschitz 项驱动，迭代积分给相同的阶乘路径尾。连续初态密度由格点行上的线性提升倾斜，附加高斯方差为 \(O(|S|/(\rho^2 N\chi_R))=O_\kappa(1)\)；远窗发射均值保持相同。各读数的确定上界和站数仅多项式增长，可吸收进短时指数。最后对可逆半群用 Chebyshev 多项式展时，将阶数不超过 \(cR\) 的各项用短时误差支付，其余项以初态密度和远磁读数的两个 \(L^2\) 范数上盖，所占权重至多 \(2e^{-cR^2/(1+T)}\)。[局域热浴及相同噪声的扩散传播证明 (6)](quenched-shell.md) · [普通场的格点 Langevin 提升](lattice-langevin.md)

## 用真正的终端磁臂实施原强场

还可让幸存站实施题给的整枚原磁源，覆盖 \(h\asymp d^{-1/2}\) 的普通场，并比较施场后运行的完整物理轨迹。这次在整个源支持取终端非负电荷
\[
 z_i=x_i(\infty)u_i(\infty),\qquad
 \bar u_i=\sum_{j\ne i:\,ij\notin E}\theta_{ij}\pi_j,\qquad
 \mathbb E z_i=\pi_i\bar u_i .
\]
原热预算强制 \(\sum_i z_i\le Q_0=\sum_{ij}\theta_{ij}\pi_i\pi_j=1-d/2\)。它也控制这些电荷的全部协方差：
\[
       \sum_i\mathbb E z_i^2+
       \sum_{i,j}\big|{\rm Cov}(z_i,z_j)\big|
                       \le C(\Delta+1)\max_i\pi_i .                    \tag{7}
\]
这里 \(\Delta\le6\) 为观测度数。证明用有序端点对的正测度 \(Q_{ij}=\theta_{ij}x_i(\infty)x_j(\infty)\) 与其初始值 \(Q^0_{ij}=\theta_{ij}\pi_i\pi_j\)。\(Q\) 的总质量逐样本至多为 \(Q_0\)。若两对端点的四个标签互异，且相互之间无观测边，真实二对矩 \(\mathbb E[Q_{ij}Q_{kl}]\) 恰为 \(Q^0_{ij}Q^0_{kl}\)。其它标签组在初始二对测度中的总质量至多 \(6(\Delta+1)\max\pi_i\)，因为对四次独立 \(\pi\) 抽样可逐对并计，而 \(\theta\le1\)。从总二对质量上界 \(Q_0^2\) 中扣掉相同项，真实二对测度在余组上的总质量也不超过这个数。其中包括 \(\sum_i\mathbb E z_i^2\) 的全部项。一对测度的均值与初始值只在观测邻边损失，绝对差和至多 \(\Delta\max\pi_i\)。合并这两个估计，再把有序对投到第一端点，给出 (7) 的协方差总变差界。这一步在原未偏置终态进行。

原支撑上的全部行可以统一校准。写 \(K_i=-\kappa_4(\sigma_i,Y,Y,Y)\)。若 \(i\) 在该支撑内，则
\[
 0\le K_i\le C\sqrt H\,d,\qquad
 0\le1-\bar u_i=\frac{K_i}{2F_i}
                    +\sum_{j\sim i}\theta_{ij}\pi_j\le C(d+N^{-1}).
 \tag{8}
\]
选一个固定放大光滑平台，格点系数 \(b\) 使用原 \(V_R(\varphi)\) 归一，令 \(Y_b=b\cdot\sigma\)。平台容纳 \(\operatorname{supp}a\) 的全部 \(|k|_\infty\le\epsilon R\) 平移及根窗，\(\epsilon>0\) 固定。逐项有 \(\tau_k a\le Cb,\ b_{i+k}\ge c/\sqrt{N\chi_R}\)。由平移不变性及负四点核非负，\(K_i(a)=K_{i+k}(\tau_k a)\le C K_{i+k}(b)\)。乘 \(b_{i+k}\) 并对这些位移求和，得 \(cN K_i(a)/\sqrt{N\chi_R}\le-\kappa_4(Y_b)\le C d\)。最后一步由正探针的有限平移覆盖及四次根三角不等式。又 \(\sum_j\theta_{ij}\pi_j=[\mu(\sigma_iY^3)-F_i]/(2F_i)\)，且严格记录给 \(F_i\ge c\sqrt H\)；扣去近邻行便得 (8)。此处平移的是原无限态与放大探针，不要求一般有限自由盒的行彼此相同。固定 \(R\) 后充分大自由盒对这些有限个数值可任意逼近。[正核与平移覆盖](tilted-spatial-fluctuation.md) · [严格记录的支撑一腿下界](vertical-response.md)

取 \(0<\alpha\le1\)。独立地按概率 \(\alpha\) 保留真正的幸存站，站币记为 \(J_i\)。当 \(d\) 充分小时，\(\bar u_i\ge1/2\)。在具有正原磁源的站上使用非负物理场系数
\[
 \widehat a_i=\frac{J_i z_i}{\alpha F_i\bar u_i},\qquad
 \widehat Y=\sum_i\widehat a_i\sigma_i .
\]
其余站系数为零。每个系数恰有 \(\mathbb E_{x,J}\widehat a_i=a_i\)，并有
\[
 \sup_{\sigma}\mathbb E_{x,J}[(\widehat Y-Y)^2]
 +\mathbb E_{x,J}\sum_i(\widehat a_i-a_i)^2
                                      \le\frac{C}{\alpha\chi_R}.
 \tag{9}
\]
在严格记录上 \(\pi_i\le C/N\)。对任意给定的硬自旋，用 \(|\sigma_i/(F_i\bar u_i)|\le C/\sqrt H\) 和 (7)，未抽稀加权磁化的方差至多 \(C/(NH)\)。独立站币只增加 \(C/(\alpha NH)\)，用的正是 (7) 的平方和。对欧氏系数的平方和同样使用 \(\sum_i\mathbb E z_i^2\)。当 \(\alpha=1\) 且 \(d\to0\) 时，(9) 的均方误差为 \(o(d)\)。这里 \(d\gtrsim H\) 是原硬自旋磁化幅度给出的全尺度下界，严格记录使 \(\chi_R H\to\infty\)。若固定这些幸存站上的真实初态符号，在其余原站继续热浴，该次固定读数 \(\widehat Y\) 不随时钟改变。条件平衡及 (9) 进一步给全时滞 \(\mathbb E[(Y(T)-Y(0))^2]\le4C/(\alpha\chi_R)\)。[原硬磁化下界](thermal-window.md) · [严格记录的一腿和平方泡](vertical-response.md)

更强的是普通实磁场的直接转移。给定 \((x,J)\)，分别对同一物理系统施场 \(h\widehat a\) 和 \(ha\)，分别从各自平衡启动，并在随后时长 \(T\) 持续施场。记相应的物理路径律为 \(\mathcal P_{\widehat a},\mathcal P_a\)。下式适用于率一最近邻自旋热浴，也适用于共同格点行坐标、固定辅助参数 \(s>1\) 的原局域 Langevin：
\[
 \boxed{\quad
 \mathbb E_{x,J}\!\left[
 {\rm KL}(\mathcal P_{\widehat a}\Vert\mathcal P_a)+
 {\rm KL}(\mathcal P_a\Vert\mathcal P_{\widehat a})\right]
 \le C_s \frac{h^2(1+T)}{\alpha\chi_R}.
 \quad}                                                               \tag{10}
\]
若两种平衡准备后都撤场，右端使用 \(T=0\) 对任意随后路径长度均有效。该界也适用于将所有选点和权重一同交给读数者的联合律。

对 (10)，沿 \(h[(1-v)a+v\widehat a]\) 插值，\(0\le v\le1\)。全程各场的符号相同。已证同号场下的协方差矩阵在 Loewner 序受零场协方差上盖，因此即使 \(\widehat a-a\) 有两种符号，压强的二阶导数仍至多为 \(h^2\,\mu[(\widehat Y-Y)^2]\)。积分给两个初态的双向相对熵和。此处仅用逐项 GHS 不能控制这个二次型。对逐点热浴用共有的率一尝试时钟，单次正负更新是场参数的二元指数族，\((\log\cosh)''\le1\)。无论当前临近自旋如何，任一方向的条件 KL 至多为 \(h^2(\widehat a_i-a_i)^2/2\)。按尝试强度积分并对轨迹作数据处理。对于局域 Langevin，平衡的线性读数在给定硬自旋下多一份方差 \(s^{-2}\sum_i(\widehat a_i-a_i)^2\) 的独立高斯，压强 Hessian 只多相应项。两漂移的差为格点行上的常量，Girsanov 另付 \(h^2T\sum_i(\widehat a_i-a_i)^2/(4s^2)\)。代入 (9) 即得 (10)。[同号场下有符号探针的 Loewner 比较](sparse-tilt.md) · [原证明 (3.1)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md) · [共同格点提升及其生成元](lattice-langevin.md)

特别地，在 \(d\to0\) 的严格记录上取 \(h=t/\sqrt d\)，\(t\) 为固定实数。选 \(\alpha_R\downarrow0\) 且 \(\alpha_R\chi_R d\to\infty\)，这样的稀度存在。对 \(T_R=o(\alpha_R\chi_R d)\)，(10) 给完整路径的双向 KL 与总变差均趋零，撤场后无时长限制。各微观所施物理场的平方和期望也仅为 \(O(1/(\alpha_R\chi_R d))\)。更一般，只要 \(h^2(1+T)=o(\alpha\chi_R)\) 即可传递持续施场的整段原动力学。新外场实际仅支撑于独立抽稀后的幽灵幸存站，期望站数至多为 \(\alpha_R|\operatorname{supp}a|\)。

持续施场在共同格点行坐标的真实 Langevin 上还给出匹配的下界。令 \(\Delta a=\widehat a-a\)，有
\[
 \mathbb E_{x,J}\|\Delta a\|_2^2\asymp\frac1{\alpha\chi_R},\qquad
 \mathbb E_{x,J}\big[{\rm KL}(\mathcal P_{\widehat a}\Vert\mathcal P_a)
              +{\rm KL}(\mathcal P_a\Vert\mathcal P_{\widehat a})\big]
                  \asymp_s\frac{h^2(1+T)}{\alpha\chi_R}.               \tag{11}
\]
独立抽稀及无偏性给第一项下界 \((\alpha^{-1}-1)\sum_i a_i^2\)。即使 \(\alpha=1\)，也可在原正平台上取 \(\asymp N\) 条不交近邻键，每条至少有一个端点的 \(\widehat a_i=0\)，故逐样本有 \(\|\Delta a\|_2^2\ge c/\chi_R\)。两界合并足够。原零场对任一有符号向量 \(v\) 也有 \(\mu(v\cdot\sigma)^2\ge c\|v\|_2^2\)，因为选择承载较大欧氏平方质量的棋盘色，给定另一色后的自旋独立且方差一致非零。因此 (9) 的原磁化平均均方误差同阶。对于连续初态，上述压强 Hessian 至少为 \(h^2s^{-2}\|\Delta a\|_2^2\)，持续施场的两向漂移费用之和恰为 \(h^2T\|\Delta a\|_2^2/(2s^2)\)，给 (11)。

还可指出真正分辨两种持续场的轨迹读数。若 \(\alpha N\to\infty\)，则以趋一概率 \(\|\Delta a\|_2^2\ge c/(\alpha\chi_R)\)。事实上 \(\sum_i F_i\widehat a_i\) 的均值是一，方差由 (7) 和独立抽稀至多为 \(C/(\alpha N)\)，而采样总数以趋一概率至多 \(C'\alpha N\)。因此 Cauchy 及 \(F_i^2\le C H\) 给 \(\sum_i\widehat a_i^2\ge c'/(\alpha\chi_R)\)。对小的 \(\alpha\) 扣去 \(\|a\|_2\) 即可，\(\alpha\) 有固定下界时用不交近邻键的确定估计。给定实际权重，设 \(c_{\Delta a}\) 为共同提升中只在格点行取 \(\Delta a_i/s\) 的向量，\(b_a(z)\) 为原场 \(ha\) 的漂移。观测
\[
 \frac{\displaystyle\int_0^T c_{\Delta a}\cdot(dz_v-b_a(z_v)\,dv)}
      {\sqrt{2T}\,\|c_{\Delta a}\|_2}.
\]
在原场下它严格为标准正态，在幸存磁场下仍为方差一的正态、均值为 \(h\sqrt{T/2}\,\|\Delta a\|_2/s\)，由两漂移的常量差直接得到。因此 \(h^2T/(\alpha\chi_R)\to\infty\) 时，连同磁臂记录的两种真实连续路径律的总变差趋一。在这个检验中初态可取各自平衡，也可取同一初态。

率一物理热浴也有只用真实翻转的判别。设 \(h^2/(\alpha\chi_R)\to0\)，则由 (9)，两种外场的逐点绝对值以趋一概率都至多一。记 \(N_i\) 为第 \(i\) 站的翻转计数，\(\lambda_i^a(\sigma)=[1-\sigma_i\tanh(\beta_c\sum_{j\sim i}\sigma_j+h a_i)]/2\)。沿实际轨迹读取
\[
 H_T=-{\rm sgn}(h)\sum_i\Delta a_i\int_0^T
   \sigma_i(v-)\,[dN_i(v)-\lambda_i^a(\sigma(v-))\,dv].
\]
在原场下这是均方至多 \(T\|\Delta a\|_2^2\) 的鞅。在幸存磁场下以相应真实率补偿，仍得同一均方上界的鞅，而新增的可预测项至少为 \(c_{\beta_c}|h|T\|\Delta a\|_2^2\)。这是 \(\tanh\) 在 \([-6\beta_c-1,6\beta_c+1]\) 上的导数下界逐站相加所得。观察真翻转时刻和邻居自旋即可计算 \(H_T\)。取上述预测量下界的一半判别，用两侧鞅的 Chebyshev 不等式。于是当 \(\alpha N\to\infty,\ h^2/(\alpha\chi_R)\to0,\ h^2T/(\alpha\chi_R)\to\infty\) 时，两种原热浴的完整翻转轨迹连同已知场权也有趋一的总变差。此结论对共同或各自的任意初态都成立。

原近邻热浴使用独立的真实快照，终态选点按弱幽灵扩散 (3) 的原报告律取得。每个 \(R\) 可用原自由态的有限源矩定义该有限维方程，或先在充分大的有限自由盒取得同一组统一界。有限 \(h\) 幽灵仪器逼近弱方程的原论证只覆盖有限观测时段上的局域停止，以上终态结论保留先取弱场极限的次序。
