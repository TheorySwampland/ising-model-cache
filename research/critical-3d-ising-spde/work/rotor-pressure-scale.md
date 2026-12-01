# 原自由盒温移的压力尺度

2026-12-01，作者推导。对原自由盒整盒冷却，在磁方差仍有固定下界的每个温度，对应**真实键能方差**比平方泡的上界小一个 Binder 缺口的正幂。这个估计把完整热压力有界的冷侧窗口扩大到 \(\chi_R^{-1}\) 的一个负缺口幂倍。对跨过 \(\beta_c\) 的有符号温移，原测度的整份似然在明确的 \(\log(1/D_R)/\chi_R\) 窗内仍趋于一。另有两种应用到独立随机热键的结论，分别给出其有效亚临界温度以及真实随机端点的磁方差精度。[几何平均的 Binder 压力判据](rotor-bridge-pressure.md)

## 冷却时整盒的能量方差

取三维自由立方体 \(\Gamma_R\) 的全盒平源
\(M=(N\chi_R)^{-1/2}\sum_{i\in\Gamma_R}\sigma_i\)，\(N=|\Gamma_R|\asymp R^3\)，\(v_b=\mu_{\Gamma_R,b}(M^2)\)。这里 \(\chi_R=\sum_{Q_R}G_c\) 是原无限态的截断易感率，\(D=D_R\) 是题面固定正探针的临界缺口。取已建立的严格二点记录，固定 \(\max(1,p_*)<p'<3/2\)。写
\[
 h=\chi_R/N,\quad J=N h^2,\quad U=D[1+\log_+(1/D)]^2,\quad
 P=3-2p',\quad \lambda=\frac{P}{3-p'},\quad
 \gamma=\min\!\left(\lambda,\frac{1+2\lambda}{9}\right).
\]
以下考虑 \(D\) 充分小。令 \(H(U)=U^\gamma\)，当 \(\lambda=1/7\) 时改取 \(H(U)=U^{1/7}[1+\log(1/U)]\)。对任意预定 \(c_0>0\)，所有满足 \(\beta_c/2\le b\le\beta_c,\ v_b\ge c_0\) 的真实温度同时有
\[
 \boxed{\qquad {\rm Var}_{\Gamma_R,b}\mathcal E
            \le C_{p',c_0}\chi_R^2 H(U),\qquad
        \mathcal E=\sum_{e\subset\Gamma_R}\sigma_e .\qquad}             \tag{1}
\]
同一上界适用于 \(\sum t_e\sigma_e\) 的方差，只要 \(|t_e|\le1\)，因为边间协方差由 GKS 非负。以前的能量方差估计在无穷临界态中使用有统一磁腿下界的热窗。这里温度可由实际磁方差定标，所有自由面和靠面原键都计入 (1)。[体内标记边 Gram 估计 (6)](dynamic-wick-square.md) · [真实自由盒磁腿分层及 (12)](fusion-descent.md)

记 \(F_i=\mu_{\Gamma_R,b}(M\sigma_i)\)，\(s_i=1+{\rm dist}(i,\partial\Gamma_R)\)。自由盒的深度估计给
\(c(s_i/R)^2\sqrt h\le F_i\le C\sqrt h\)。按一枚键指定的一端将所有键分成二进类 \(I_w\)，使 \(F_i\asymp w\sqrt h,\ w=1,1/2,\ldots\)。相邻两端的 \(F_i\) 可比。设 \(\eta_w=|I_w|/N\)，则 \(\eta_w\le C\sqrt w\)，因为每个非空类的 \(w\ge cR^{-2}\)。写 \(c_e={\rm Cov}_{b}(M^2,\sigma_e)\ge0\)。已有同源删键证明在每个深度类给出
\[
       \frac{1}{\chi_R}\sum_{e\in I_w}c_e
                \le C\min\{\eta_w w^2,U/w^2\}.                         \tag{2}
\]
第一项为交叉两腿上界，第二项保留该类两条真磁腿在删键估计中的实际大小。按固定方向分配各键比把所有入射键都计入的原估计更小。[自由壁各深度类的热导上界](fusion-descent.md)

对 \(e=ij\in I_w\)，设 \(t_e=c_e/(h w)\)。其完整热协方差行和满足
\[
 \sum_f{\rm Cov}_b(\sigma_e,\sigma_f)
                \le C J\,[R^{-P}+t_e^\lambda].                       \tag{3}
\]
确实，选 \(R^{-1}\le r\le1\)。距 \(e\) 至多 \(rR+2\) 的部分由 Lebowitz 和严格记录的平方泡截断比上盖为 \(CJ(r+R^{-1})^P\)。远处令 \(H_k=\sqrt{G_b(i,k)G_b(j,k)}\)。标记边 Gram 表示将 \({\rm Cov}_b(\sigma_e,\sigma_k\sigma_l)\) 与 \(H_kH_l\|z_k-z_l\|^2\) 上下比较。以权 \(a_k H_k\)、\(a_k=(N\chi_R)^{-1/2}\) 取这些向量的均值，权和 \(W_e\asymp w\sqrt h\)。平方三角不等式、\(\sup_{\rm far}H_k\le C h r^{-p'}\) 和每站最多六邻点，将所有远键行和上盖为
\(C(a_k W_e)^{-1}h r^{-p'}c_e\le C J r^{-p'}t_e\)。
这两个论证只用有限图的真实关联及 \(G_b(i,k)\le G_c(i-k)\)。在两项之间取 \(r\asymp t_e^{1/(P+p')}\)，过小则截在 \(R^{-1}\)，过大可直接用完整平方泡上界，得 (3)。

在 (3) 内对每个深度类用凹性及 (2)，该类除以 \(N\) 的幂和至多
\[
 \frac1N\sum_{e\in I_w} t_e^\lambda
 \le C\min\{\eta_w w^\lambda,\,
                    \eta_w^{1-\lambda}U^\lambda w^{-3\lambda}\}.
\]
小于 \(U^{2/9}\) 的类总贡献至多 \(C U^{(1+2\lambda)/9}\)。其余的至多为 \(C U^\lambda\sum_{w\ge U^{2/9}}w^{(1-7\lambda)/2}\)，正给所列 \(H(U)\)。严格记录的过去包络给 \(h\ge cR^{-p'}\)，硬自旋缺口下界给 \(D\ge c h\)。因 \(p'<3-p'\)，有 \(R^{-P}\le C U^\lambda\)。现在 \(NJ=\chi_R^2\)，证得 (1)。[严格记录的核和及硬自旋下界](thermal-window.md)

令 \(w_R=1/[\chi_R U^{5/9}]\)。已有同一自由盒的斜率界保证 \(v_b\ge c_*>0\) 且 \(|\partial_b v_b|\le C/w_R\)，只要 \(0\le\beta_c-b\le c w_R\)。若 \(b_-<b_+\) 都在这段内，\(b=\alpha b_-+(1-\alpha)b_+\)，\(t=b_+-b_-\)，\(A\) 为这条弦的真实对数配分差，则
\[
  A\le C\alpha(1-\alpha)t^2\chi_R^2 H(U).                             \tag{4}
\]
这是把 (1) 代入精确的二阶差分积分。因此 \(t\le C_0/[\chi_R\sqrt{H(U)}]\) 的整个冷侧窗口均有有界费用，任意固定 \(C_0\) 均可。两端磁方差之差在这个窗中至多 \(C C_0 U^{5/9}/\sqrt{H(U)}=o(1)\)。压力的有界区间和可证实的磁方差变化都在未改动边界的同一自由盒内。

## 穿过临界点的有符号热键

有一个通用有限窗估计可处理高于 \(\beta_c\) 的一端。令 \(\mu\) 是零场铁磁态，\({\cal I}\) 是所有受热键端点的集合，\(G_{\cal I}\) 是其二点矩阵。设
\[
 \|G_{\cal I}/\chi\|_{\rm HS}\le C_0,\quad
 X=\sum_{e} b_e(\sigma_e-\mu\sigma_e),\quad
 |b_e|\le 1/\chi,\quad
 0<\mu X^2\le\varepsilon<1/4 .
\]
耦合沿所用区间始终非负。写 \(F(s)=\log\mu e^{sX}\)。存在只依赖 \(C_0\) 和格点度数的 \(c,C,\zeta>0\)，使
\[
       F(s)+F(-s)+\|\mu_s-\mu\|_{\rm TV}
                   \le C\varepsilon^\zeta,\qquad
       |s|\le c\log(1/\varepsilon),\quad
       \mu_s=e^{sX-F(s)}\mu .                                         \tag{5}
\]
对每个固定 \(q<\infty\)，将 \(c\) 再按 \(q\) 缩小即得似然在 \(L^q(\mu)\) 中趋于一。零方差时 \(X=0\)，相应结论直接成立。

为证，抽 \(\mu_s\) 的两份独立副本，取 \(O=\chi^{-1}\sum_{i\in{\cal I}}\sigma_i\tau_i\)。其二阶矩等于 \(\|G_{s,{\cal I}}/\chi\|_{\rm HS}^2\)。逐个四点展开后，用 Wick 的三个非负配对及 \((a+b+c)^2\le3(a^2+b^2+c^2)\)，得 \(\mu_s^{\otimes2}O^4\le9(\mu_s^{\otimes2}O^2)^2\)。只要 \(\|\mu_s-\mu\|_{\rm TV}\le\eta_0\)，其中 \(\eta_0\) 是足够小的绝对常数，Paley–Zygmund 及两副本的 TV 比较即给 \(\|G_{s,{\cal I}}/\chi\|_{\rm HS}\le C C_0\)。Lebowitz 对每对键求和，键系数矩阵的最大绝对行和至多 \(6/\chi\)，于是 \({\rm Var}_{\mu_s}X\le C\)。

置 \({\cal B}=\{|X|>\varepsilon^{1/4}\}\)，在 \(\mu\) 下其概率至多 \(\varepsilon^{1/2}\)。在上述 TV 区间内，\({\cal B}^c\) 的 \(\mu_s\) 概率大于 \(1/2\)，故由方差界有 \(|\mu_s X|\le C\)，以及 \({\rm KL}(\mu_s\Vert\mu)=s\mu_sX-F(s)\le C|s|\)。令 \(S=k\log(1/\varepsilon)\)，固定小 \(k>0\)。对 \(|s|\le S\)，在 \({\cal B}^c\) 上 \(e^{sX}=1+o(1)\) 一致成立。若 TV 第一次达到 \(\eta_0\)，则必有 \(\mu_s({\cal B})\ge\eta_0/3\)；否则比较两律在 \({\cal B}^c\) 上的条件密度，其 TV 为 \(o(1)\)，再加两律的坏集概率会小于 \(\eta_0\)。此时只读这个二元事件，KL 至少为 \((\eta_0/6)\log(1/\varepsilon)-\log2\)，与小 \(k\) 矛盾。两侧均能走到 \(S\)，且
\(\mu e^{\pm S X}=\mu[1_{{\cal B}^c}e^{\pm S X}]/\mu_{\pm S}({\cal B}^c)\le C\)。
最后在 \({\cal B}^c\) 用 \(|s|\varepsilon^{1/4}\)，在 \({\cal B}\) 用 Hölder 及两端指数矩，得 \(\sup_{|s|\le S/2}\mu|e^{sX}-1|\le C\varepsilon^\zeta\)，例如可取 \(\zeta=1/8\)。在 \(S/(2q)\) 内同样控制 \(q\) 次绝对矩。较大的 \(\varepsilon\) 只需由局部曲率估计取一个固定短区间，或只对充分小的 \(\varepsilon\) 陈述上述窗口。

在严格记录的有限自由 \(\Gamma_R\) 可由 (1) 取 \(\varepsilon=C H(U)\)，\(\chi=\chi_R\)。在原无限自由态、仅在固定倍窗内温移时，可由已证体内能量方差取 \(\varepsilon=C D^{P/[2(3-p')]}\)。两种情形的原均有界 HS 范数来自该窗的平方泡。故
\[
 \max_e |\Delta J_e|\le c_{p'}\frac{\log(1/D)}{\chi_R}
 \quad\Longrightarrow\quad
 \text{整份热键倾斜的双侧压力及 TV 均为 }O_{p'}(D^{\zeta'})
                                                                         \tag{6}
\]
对某个 \(\zeta'>0\) 和任意预定不规则键掩码、任意正负方向成立。严格记录的硬自旋下界确保该单键幅度趋零，途中仍铁磁。在有限图的 (5) 可先取足够大的自由盒逼近固定 \(R\) 的原有限支撑倾斜，也可直接在无限态的这组有限坐标上比较。已知的固定 \(L/\chi_R\) 似然界由此得到明确增长的 \(L\)。[此前固定 \(L\) 的窗口 (1)–(3)](paired-edge-noise.md)

## 独立热键的两个亚临界比较态

在任意有限自由图上取 \(J_e=b+u_e\xi_e\)，\(\xi_e\) 独立公平取正负，\(0\le u_e<b\)。两个实际端点用同一份 \(\xi\) 及相反号。其逐样本归一几何平均准确为原 \(b\) 态。对任意非负系数的自旋单项式和 \(Q\)，包括 \(M^{2k}\)，有
\[
 \mu_{K^-}Q\ \le\ \mathbb E_\xi\mu_{b+\mathbf u\xi}Q\
                   \le\ \mu_{K^+}Q,\qquad
 K_e^-=b-\tfrac12\log\cosh(2u_e),\quad
 K_e^+=\operatorname{arctanh}
       \frac{\tanh(b+u_e)+\tanh(b-u_e)}2 .                            \tag{7}
\]
取正幅度的每条键严格有 \(K_e^-\le K_e^+<b\)，且 \(b-K_e^+=(\tanh b)u_e^2+O_b(u_e^4)\)，\(b-K_e^-=u_e^2+O(u_e^4)\)。比较两端均处于冷侧，实际正负端点本身仍各自含有增强键。

证明只需先移走一条边，令 \(g\in[0,1]\) 为删边态中其两端的相关。重新放入 \(j\) 后，\(\mu_jQ=\mu_{\rm del}Q+c\,t/(1+gt)\)，其中 \(c={\rm Cov}_{\rm del}(Q,\sigma_e)\ge0,\ t=\tanh j\)。对独立的该边取平均相当于用
\(t_g=\mathbb E[t/(1+gt)]/\mathbb E[1/(1+gt)]\) 替换其 \(t\)。这是带权的一维平均，随 \(g\) 递减，因为其权的对数导数 \(-t/(1+gt)\) 随 \(t\) 递减。两端 \(g=0,1\) 分别给 \(\tanh K_e^+,\tanh K_e^-\)。对各边逐一积分并以 GKS 替换成预定比较强度即得 (7)。

设 \(A(\xi)=\{\log Z(b+\mathbf u\xi)+\log Z(b-\mathbf u\xi)\}/2-\log Z(b)\)，\(L=\sum_e u_e^2\)。对 \(b,u_e\) 在固定铁磁紧区间，有
\[
           c L\le A(\xi),\qquad
       \mathbb E_\xi A(\xi)\le\sum_e\log\cosh(u_e)\le L/2 .            \tag{8}
\]
上界是先对 \(\log\) 用 Jensen，再利用每条实际键积的平方为一。下界甚至逐号成立。在二分立方格上给定一个棋盘色，其余中心的自旋独立且条件方差至少为 \(c>0\)。对任何真实的带号边得分 \(H_t=\sum t_e\sigma_e\)，全方差给 \({\rm Var}\,H_t\ge c\sum_{i\in A}\mathbb E(\sum_{j\sim i}t_{ij}\sigma_j)^2\ge c'\sum_e t_e^2\)。最后使用有限能量使六邻点的每个符号取值均有统一正概率。将此界沿两条实际温移积分即得 (8) 的下界。这样独立随机化可在期望压力中去掉泡因子，其实际费用仍至少为各键平方幅度之和。

在题面归一化及固定倍自由盒，全域 \(F_i=\mu_b(M\sigma_i)\le C\sqrt h\)，\(b\le\beta_c\)。若要求单凭 (7) 的冷却给宏观方差一个固定损失，则 \(L\gtrsim1/h\)。确实沿确定的降温路径，Lebowitz 及 FKG 给每边热斜率至多 \(2F_i F_j\)，而 \(\sum(b-K_e^-)\le C L\)。因此有限 \(L\) 所能保证的降幅至多 \(C h L\)。

## 实际随机端点在较大温窗内的磁矩

在第一节的原自由盒及相同严格记录，取 \(b=\beta_c\)，设
\[
       s=\max_e u_e^2,\qquad z=s/w_R .
\]
当 \(z\) 充分小时，对每个固定 \(k\ge1\) 有
\[
 \mathbb E_\xi\left|
   \mu_{\beta_c+\mathbf u\xi}M^{2k}-\mu_{\Gamma_R,\beta_c}M^{2k}
              \right|
   \le C_k z^{1/3}\,[1+\log(1/z)]^{k-1}.                              \tag{9}
\]
同式同时控制相反热源。因而在
\(\max_e u_e=o(\chi_R^{-1/2}U^{-5/18})\) 时，两份端点各自的真实磁方差在无序概率中贴近临界自由盒方差。若该纯磁化高斯化，它们全部固定磁矩也在概率中传递。这里无须端点的逐样本耦合全在临界耦合以下。

先在低于 \(\beta_c\) 的小区间内暂改共同基温 \(b\)。写 \(m_k(b,\xi)=\mu_{b+\mathbf u\xi}M^{2k}\)。对每条边，\(\partial_{J_e}m_k\ge0\) 且 \(\partial_{J_e}^2 m_k=-2\mu_J(\sigma_e)\partial_{J_e}m_k\)，故该边两可能值之间的一阶导数最多相差固定倍数。Efron–Stein 与真实单键协方差平方界
\({\rm Cov}_J(M^{2k},\sigma_e)^2\le C_k{\rm Cov}_J(M^{4k},\sigma_e)\) 因此给
\[
 \int_{\beta_c-\Delta}^{\beta_c}{\rm Var}_\xi m_k(b,\xi)\,db
 \le C_k s\,\mathbb E_\xi
       [m_{2k}(\beta_c,\xi)-m_{2k}(\beta_c-\Delta,\xi)]\le C_k s .   \tag{10}
\]
最后一步在上端以 (7) 和临界 Wick 矩比较。所有中间图仍为真正铁磁 Ising。[FK 单次合并给出的单键平方界 (1b)](radial-thermal-deficit.md)

由 (7)、(2) 所据的全盒温导界，在 \(0<\Delta+Cs\ll w_R\) 有
\(0\le v_{\beta_c}-\mathbb E_\xi m_1(\beta_c-\Delta,\xi)
 \le C(\Delta+s)/w_R\)。对 \(2k\) 次磁矩，右侧可换为
\(C_k x[1+\log(1/x)]^{k-1}\)，\(x=(\Delta+Cs)/w_R\)。具体地，在两份确定比较温度的单调 FK 耦合下，各次簇合并带来的 \(2k\) 阶磁矩增量至多为二阶增量乘以 \(C_k\) 倍最终条件二阶矩的 \(k-1\) 次方。最终二阶矩由条件 Jensen 和 Wick 界有统一指数尾，在 \(C_k[1+\log(1/x)]\) 截断即可。然后将两份确定比较态夹回随机态平均。[簇合并与磁矩截尾的证明](radial-thermal-deficit.md)

由 (10) 可选 \(b'\in[\beta_c-\Delta,\beta_c]\)，使该点随机磁矩的方差至多 \(C_k s/\Delta\)。给定 \(\xi\) 后 \(m_k(b,\xi)\) 随 \(b\) 递增，故平均绝对误差在真正所需的 \(b=\beta_c\) 至多为
\(C_k\sqrt{s/\Delta}+C_k x[1+\log(1/x)]^{k-1}\)。取 \(\Delta=w_R z^{1/3}\) 即为 (9)。在 \(k=1\)，两端的加权调和磁方差也在 \(L^1(\xi)\) 中趋于 \(v_{\beta_c}\)，因为调和值总介于两端较小值与较大值之间。

## 两个严格亚临界端点上的固定磁缺口

在同一自由盒，若严格记录上 \(D\to0\)，可以使**两端温度均从下方趋于** \(\beta_c\)，以及压力判据中的磁方差调和缺口有一个固定正下界。先给不依赖有限盒热容幂次的费用估计。令 \(t=b_+-b_->0,\ b_+\le\beta_c\)，\(q(r)=G_c(\lfloor r\rfloor e_1)\)、\(B_r=\sum_{Q_r}G_c^2\)。任何 \(1\le r\le R/4\) 均满足
\[
 \frac{\mu_{\Gamma,b_+}\mathcal E-\mu_{\Gamma,b_-}\mathcal E}{N}
 \le C\min\!\left\{tB_{CR},\
       q(cr)+tB_{Cr}+\frac{r}{R}\,tB_{CR}\right\}.                   \tag{11}
\]
第一项是 Lebowitz 的整盒热行和。对距壁至少 \(r+2\) 的键，在上端由 GKS 放大到无限态，在下端截成以这条键为中心的半宽 \(r\) 自由盒。零场六面镜像比较将在上端采用同一小盒的代价控制为 \(Cq(cr)\)。小盒在两端之间的单位键能增量至多 \(Ct B_{Cr}\)。其余至多 \(C r N/R\) 条边仍用原真盒的全行热界。故 (11) 既没有外部能量的温度导数，也允许下端相当靠近零温度参数 \(b=0\)。在无限格相同证明给单键能量的冷侧连续模 \(\inf_r C[q(cr)+tB_{Cr}]\le C\sqrt t\)，后式使用经典红外界。[自由盒镜像的原电流比较，式 (39)–(54)](https://arxiv.org/html/2011.02814#S3) · [三维点态红外界](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf#page=3)

在上述严格记录上置 \(x=t\chi_R\)，\(\theta=p'/(3-p')\)。则所有冷侧弦同时有
\[
 A\le C_{p'}\alpha(1-\alpha)\min\{x^2,x^{1+\theta}\}.                 \tag{12}
\]
确实 (11) 的第二项至多
\(C[h(r/R)^{-p'}+t J(r/R)^P]\)，其中 \(0<P<1\)，故边界比例项已被吸收。当 \(x\ge1\) 时取 \(r\asymp R x^{-1/(3-p')}\)。若该半径小于一，严格记录的 \(h R^{p'}\ge c\) 保证 \(h x^\theta\ge c\)，单键有界即可。\(x\le1\) 时用 (11) 第一项。两情况所得单位能量增量为 \(C h\min\{x,x^\theta\}\)，再乘 \(\alpha(1-\alpha)Nt\) 即为 (12)。在 \(x\to\infty\) 时，此式比全程使用临界泡图省去 \(x^{1-\theta}\)。

为在真实三温度间产生确定磁缺口，取 \(s_R=U^{5/18}\)，设
\[
 b_-=\beta_c-s_R,\quad b_+=\beta_c-\chi_R^{-1},\quad
 a_R=\frac{K\chi(b_-)}{\chi_R},\qquad
             b=a_R b_-+(1-a_R)b_+.                                    \tag{13}
\]
\(K\) 为足够大的固定数。三维普通红外界与 Aizenman–Fernández 的易感率微分不等式给 \(\chi(\beta_c-s)\le C s^{-2}\)。因此 \(a_R\le C_K U^{-5/9}/\chi_R=C_K w_R\to0\)，且
\[
 \beta_c-b\le\chi_R^{-1}+C_K/(\chi_R s_R)=o(w_R).
\]
这里 \(w_R\to0\) 及 \(s_R\gg\chi_R^{-1}\) 也可由严格记录的 \(D\ge ch,\ h\ge cR^{-p'},\ \chi_R=Nh,\ p'<3/2\) 直接验证。由真实冷却斜率 \(v_b=v_{\beta_c}+o(1)\ge c_*>0\)。另一方面 \(v_{b_-}\le\chi(b_-)/\chi_R\)，两端磁方差的加权调和值至多 \(v_{b_-}/a_R\le1/K\)。于是 \(v_b-v_{\rm eff}\ge c_*/2\)。所有三温度及源均属于同一个原铁磁自由盒，仍可用 \(b<\beta_c\) 时的实际四阶缺口核转回原临界无限态。此例的热费可用 (11)–(12) 或两个实际端点平均能量直接估计；由此还不能证明费用有界。[亚临界易感率微分界及有限盒转移](thermal-window.md)

## 看过随机温度后的逐站磁源分配

令 \(b=\beta_c\)，\(u_e\le u_0<\beta_c/2\)。在固定倍自由盒内取题面正探针 \(a_i\) 或上述整盒平源，有 \(\|a\|_1\|a\|_\infty\le C/\chi_R,\ \sup_i(G_0a)_i\le C\sqrt h\)。记 \(G_0,G_\xi\) 为该盒的原临界、实际随机热键二点矩阵。在任意尺度满足
\[
 \mathbb E_\xi\sum_{ij}a_i a_j|G_\xi(i,j)-G_0(i,j)|
 \le C hL+C e^{C L}\sqrt L\,\frac{B_{CR}}{\chi_R},\qquad
 L=\sum_e u_e^2 .                                                       \tag{14}
\]
因此，当 \(L\) 有界时，即使可以查看所有热键符号，才各自独立选择两端任意非负磁源 \(a^+,a^-\) 使 \(a^++a^-=2a\)，所得最优二次费用与 \(v_0=a^{\mathsf T}G_0a\) 的平均绝对差仍为 \(o(1)\)。确实 \(0\le a^\pm\le2a\)，用 (14) 分别换回 \(G_0\) 后，平均二次型至少为 \(v_0\)，而选择 \(a^+=a^-=a\) 即达该值。三维红外与易感率定倍比较给 \(B_{CR}\le C\sqrt{\chi_R}\)，足以得出收敛。在严格记录上 \(B_{CR}/\chi_R\le Ch\)，误差还至多 \(C_L h\)。这里无需假设纯态 \(D\) 小。(8) 的逐号下界说明独立随机温移若要以固定概率在优化源后开出固定缺口，其真实热费用必须发散。

证明时先对任意至多四枚二点函数之积 \(P=\prod_l G_{\mathbf J}(i_l,j_l)\) 作一维比较。每个因子 \(f(j)\) 随单边 \(j\) 递增，满足 \(f''=-2\langle\sigma_e\rangle f'\) 及 \(f'/f\le C\)。最后一式由删边表达式 \((a+t b')/(1+gt)\)、\(a,b'\ge0,\ t=\tanh j\) 和 \(j\ge\beta_c/2\) 得到。因此 \(|P''|\le C P'\)。沿该边从中心 \(\beta_c\) 向两侧作 Taylor，便有
\(\mathbb E_{\xi_e}P(\beta_c+u_e\xi_e)\le P(\beta_c+C_1u_e^2)\)。具体地，左端超过 \(P(\beta_c)\) 至多 \(C u_e^2P'(\beta_c)\)，而正向短段满足 \(P'(\beta_c+s)\ge e^{-Cs}P'(\beta_c)\)。在充分小 \(u_e\) 可取固定 \(C_1\) 实现比较，较大 \(u_e\) 则增大 \(C_1\) 使 \(C_1u_e^2\ge u_e\)。逐边迭代，最后用 \(f'/f\le C\) 将这些确定增强全部积掉，得 \(\mathbb E_\xi P\le e^{CL}\prod_l G_0(i_l,j_l)\)。热图中重复的端点和因子同样允许。

由 (7) 可知 \(G_0(i,j)-\mathbb E_\xi G_\xi(i,j)\ge0\)。加权后这项偏差至多 \(C hL\)，来自对确定 \(K^-\) 的逐键降温。对剩余波动用 Efron–Stein，利用 \(|\partial_{J_e}^2G|\le2\partial_{J_e}G\) 及 Lebowitz 两条交叉腿，得到
\[
 {\rm Var}_\xi G_\xi(i,j)\le C e^{CL}
 \sum_{e=kl}u_e^2
   [G_0(i,k)^2G_0(j,l)^2+G_0(i,l)^2G_0(j,k)^2] .
\]
这里恰使用上段的四因子比较。再用
\(\sum_i a_iG_0(i,k)^2\le\|a\|_\infty B_{CR}\)，在 \(i,j\) 上对标准差作带 \(a_i a_j\) 的 Cauchy–Schwarz，便得到 (14) 的第二项。该排除只涉及独立热符号，未经无序平均的稀有确定方向须另行检验。

## 原格点 Langevin 在方差调温后的热响应

在同一自由盒选 \(\beta_1<\beta_2<\beta_c\)，使 \(v_{\beta_1}=v_{\beta_c}/4,\ v_{\beta_2}=v_{\beta_c}/2\)，记 \(\omega=\beta_2-\beta_1\)。该真温窗有 \(\omega\le C J/\chi_R\)。确实 \(\chi(\beta_1)\ge c\chi_R\)，在记录上 \(B_{CR}\le C J\)，原单尺度热泡的积分上界即给此宽度。现在沿用原格点 Langevin 的站点行系数 \(\ell_0>1\)、每条键行两端系数 \(\sqrt b\)；记这个矩阵为 \(Q_b\)。令 \(H=Q_b^{\mathsf T}z\)，\(C_M=\ell_0^{-1}\sum_i a_i z_{{\rm site}\,i}\)。中心化的实际连续温度得分为
\[
 S_b(z)=\sum_{e=ij}\frac{z_e(\tanh H_i+\tanh H_j)}{2\sqrt b}
            -\rho_b\!\left(\sum_{e=ij}
                   \frac{z_e(\tanh H_i+\tanh H_j)}{2\sqrt b}\right),
 \qquad
 {\rm Var}_{\rho_b} S_b\le C\chi_R^2 H(U).                            \tag{15}
\]
它等于 \(\partial_b\log\rho_b(z)\)，包含真边行载荷对物理温度的依赖。事实上给定硬自旋有 \(z=Q_b\sigma+\xi\)，分量 \(\xi_e\) 为独立标准高斯。联合律的温度得分为
\(\mathcal E-\mu_b\mathcal E+\sum_e\xi_e(\sigma_i+\sigma_j)/(2\sqrt b)\)。
高斯噪声对硬态均值为零，联合方差不超过 \({\rm Var}_b\mathcal E+C N\)。由有限能量和边协方差非负，\({\rm Var}_b\mathcal E\ge cN\)，(1) 吸收该项。再以给定 \(z\) 的条件期望取回连续得分，证明 (15)。[原局域梯度扩散及平衡表示](lattice-langevin.md) · [同尺度热泡积分](thermal-window.md)

写 \(\tau=\ell_0^{-2}\sum_i a_i^2\) 及 \(v=v_b+\tau\)，置 \(H_{2,b}(y)=y^2-v,\ H_{4,b}(y)=y^4-6v y^2+3v^2\)，让 \(P_T^b\) 为各温度的实际平稳 Langevin 半群。作真实温度响应面积
\[
 I_k(T)=\int_{\beta_1}^{\beta_2}
          {\rm Cov}_{\rho_b}(S_b,P_T^b H_{k,b}(C_M))\,db,\qquad k=2,4 .
\]
由于 \(C_M\) 给定自旋后只比 \(M\) 多独立 \(N(0,\tau)\)，有 \(I_2(0)=v_{\beta_c}/4\)，\(|I_4(0)|\le C D\)。后者是同一分母下两端硬自旋四阶累积量之差，两端的绝对缺口各自由临界正源上盖。站点行读数的梯度固定，由平衡 Wick 矩和独立高斯的矩得到
\(\mathcal E_{\rho_b}(H_{k,b}(C_M),H_{k,b}(C_M))\le C/\chi_R\)。
因此谱不等式 \(\|(I-P_T)f\|_2^2\le T\mathcal E(f,f)\) 和 (15) 给
\[
 |I_k(T)-I_k(0)|\le C\omega\sqrt{T\chi_R H(U)} .
\]
特别有原连续时钟的定量结论
\[
 I_2(T)\ge c\quad
  \left(T\le c'\frac{\chi_R}{J^2 H(U)}\right),\qquad
 \frac{|I_4(T)|}{I_2(T)}\le C D\quad
  \left(T\le c'\frac{D^2\chi_R}{J^2 H(U)}\right).                    \tag{16}
\]
相对于只以临界泡上盖热容，这两项保证的时间均多出 \(H(U)^{-1}\)。积分使用的两个温度完全由宏观磁方差指定，读数及温度导数均取同一份原连续平衡律。[硬热浴的对应温度面积及四点单调性](thermal-window.md)

式 (4) 给出磁方差稳定时的有界热压力，式 (13) 在另一段严格亚临界温区给出固定磁缺口。要由这条路线取得原非高斯标度子列，还须在同一温段同时得到这两项结论。[原问题](../input/problem.md)
