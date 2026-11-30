# 端点的屏蔽盒长、磁化率与硬壁响应

2026-11-30，作者推导。设三维临界最近邻模型处在 \(p_*=3/2\) 分支。若一列真实二点记录上的原 Binder 缺口 \(D_R\to0\)，任何有界归一化强度 \(v\chi_R\) 的普通独立高斯场，都迫使首次通过双臂阈值的物理盒长与 \(R\) 之比趋于无穷。这比只检验其对数指数更严格。纯模型还满足一条有限尺度不等式，将四点缺口从下控制在真实硬壁磁化的平方倒数上。它给端点全部充分大尺度的 \(D_R\ge R^{-o(1)}\)。

## 普通场中的固定方壳

写 \(G(x)=\mu(\sigma_0\sigma_x)\)、\(\chi_R=\sum_{Q_R}G(x)\)、\(h_R=\chi_R/R^3\)，\(\mu\) 是无限自由态。在 \(v\) 处的物理现场是同一份逐格独立 \(N(0,v)\)，随后两套副本条件独立。以下 \(\pi_\ell(v)\) 以**方差**为自变量。可以取实测的 \(Q_\ell\subset Q_{3\ell}\) 几何，\(\ell\ge4\)，两份只分别固定最外壁全正、全负。也可以取给定自由格胞及其加厚 \(\lfloor\ell/3\rfloor\) 的外盒，\(\ell\ge6\)。对前者固定 \(0<\rho<2/247\)，对后者固定 \(0<\rho<(23+6\sqrt{14})^{-1}\)，定义

\[
 L_\rho(v)=\min\{\ell:\pi_\ell(v)\le\rho\},\qquad
 v_\rho(R)=\inf\{v>0:L_\rho(v)\le R\}.
 \tag{1}
\]

空集取无穷。两种几何各自使用本身的阈值与首过长度。两种几何的固定场拼接均已给出如下估计。如果在 \(\ell\) 处成功，则半径 \(S\)、厚度与 \(S\) 成正比的硬方壳，在 \(S/\ell\) 充分大时，实际正分歧贯穿概率至多为 \(C_\rho(1+S/\ell)^2e^{-c_\rho S/\ell}\)。取贯穿路径在两壁之间的内部片段即可原样应用互不相邻格胞的估计，硬壳的两面不参与子盒的固定壁。[加厚格胞的拼接 (3)–(3a)](screening-block.md) · [实测方盒的计数和几何 (8)](core-field-step.md)

取实际指数记录 \(R\to\infty\)，包络指数为固定的 \(3/2<p<2\)。任意给定 \(a,T>0\)，在 \(D_R\to0\) 时，

\[
 \boxed{\quad
 \inf_{0<v\chi_R\le T}\frac{L_\rho(v)}R\longrightarrow\infty ,
 \qquad \chi_R v_\rho(\lfloor aR\rfloor)\longrightarrow\infty .
 \quad}                                                            \tag{2}
\]

为证此式，先在半径 \(S=\lfloor bR\rfloor\) 和 \(3S\) 的两壁之间取壳 \(\mathcal A\)，\(b>0\) 任意固定。取正体窗 \(F,G_1\)，分别严格位于内壁之内和外壁之外，各自距壁固定比例的 \(R\)，按 \((R^3\chi_R)^{-1/2}\) 归一。两窗和方壳均置于一个固定倍数的宏观盒 \(I\) 内，盒中全部施普通 iid 场。盒外可用原无限态，在每个 \(R\) 先穷竭自由边界即可。

这里原记录对每个固定 \(b\) 都有效。令 \(q(r)=G(re_1)\)，记录给 \(q(R/2)\ge c h_R,\ q(R/4)\le C h_R\)。轴向转移谱的对数凸性将此割线延至任一固定 \(b'R\)，给 \(q(\lfloor b'R\rfloor)\ge c_{b'}h_R\)。MMS 将此界传至 \(I-I\) 的所有格距，历史记录的内区幂上界在 \(R\) 以外可用单调性延长。因此 \(C_0=\operatorname{Cov}_0(F,G_1)\ge c_b>0\)。两源的方差及归一观测算子范数均有固定上界。取 \(\lambda_R=\|G|_I\|/\chi_R\asymp_b1\)、\(X_i=\sigma_i/\sqrt{\lambda_R\chi_R}\)、\(K=\mu XX^{\mathsf T}\)。三段传播上界和严格正下界使 \(K\) 的归一 Perron 向量处处与 \(|I|^{-1/2}\) 同阶。其四阶缺口由有限多次平移题面正平台的覆盖控制在 \(C_bD_R\) 内。这个均匀阵列的现场恰是所用的 iid 场，匹配强度为 \(t=\lambda_R v\chi_R\)。[记录外的对数凸延拓及均匀场的 Perron 校准](screening-scale.md) · [原探针的正平台覆盖](slow-force-response.md)

给定真正的白环境，\((F,G_1)\) 的条件律趋近匹配高斯，后者的协方差取自 \(C_t=K(I+tK)^{-1}\)。这项比较对 \(0\le t\le T'\) 一致，包括 \(t\downarrow0\)。具体在端点补偿通道统一以 \(T'\) 选择小格，使 \(T'\|A\|<1/2\) 并控制全部二次权的矩。所有被标记的观测从强度 \(T'+k\) 的固定植入测量降级得到。有限秩截断误差及回到白环境所用的密度矩对整个区间有同一上界。截断的有限维函数对 \((t,t^2/2)\) 在闭区间上一致连续，\(t=0\) 时衰减矩阵和资料协方差都是恒等矩阵。这里仅比较未加额外源的条件律。对非负两窗，真实 FKG、后验比较与预解式的正响应下界给 \(C_t(F,G_1)\ge c_{b,T}>0\) 对充分大的 \(R\) 及 \(v\chi_R\le T\) 成立。也可先抽 \(t\to t_*\) 的子列，再用预解式的算子连续性。[端点的有限维普通场后验 (2) 及补偿通道 (4)–(6)](endpoint-white.md) · [正远窗的统一下界 (1)–(3)](screening-floor.md)

令 \(D_{\mathcal A}(h)=\log[Z^{++}Z^{--}/(Z^{+-}Z^{-+})]\) 为壳内场下的四边界张力。对任意固定 \(M>0\)，最近邻空间 Markov 性和边界配分核的格不等式给

\[
 D_{\mathcal A}(h)\ge
 \log\frac{\mu_h e^{M(F+G_1)}\,\mu_h e^{-M(F+G_1)}}
               {\mu_h e^{M(F-G_1)}\,\mu_h e^{-M(F-G_1)}}
       =4M^2 C_t(F,G_1)+o_{\mathbb P}(1).                            \tag{3}
\]

在等式右端的推导中把两源均减去各自热均值，四个线性项精确消掉了。真实中心化磁化及匹配高斯都具与场实现无关的次高斯尾，因为在任意背景及任意追加实源下，DSS 给共同的方差上界。于是每个固定指数的四个中心化矩都可由截断的有界 Lipschitz 测试恢复，且对数的分母至少为一。这个步骤把确定源加在已经获得的热分布上，\(v\chi_R\to0\) 时仍适用。先固定任意大的 \(M\)，再令 \(R\to\infty\)，得到 \(D_{\mathcal A}(h)\to\infty\) 依普通无序概率成立。真实同场、两壁均正和两壁均负的独立副本，其无贯穿概率恰为 \(e^{-D_{\mathcal A}(h)}\)，所以平均贯穿概率趋一。[四配分函数的有限图交比与分歧恒等式 (1)–(4)](field-screening-length.md)

若有 \(L_\rho(v)\le aR\) 且 \(v\chi_R\le T\) 的无界子列，先选固定 \(b/a\) 足够大，使 (1) 后的物理拼接上界在 \(S/\ell\ge b/(2a)\) 时均小于 \(1/2\)。在同一个 \(bR\) 硬壳上，(3) 给相反的概率极限。该论证对所有候选 \(\ell\le aR\) 一致。若 (1) 的方差下确界没有达到，取定义集内逼近它的方差即可，故得 (2)。整个论证允许 \(\pi_\ell(v)\) 随场强或盒长非单调。

同一探针还给单壁的热浴观测。以一张硬壁把 \(F\) 与 \(G_1\) 分开，在壁内保留同一份 iid 场，令 \(\Delta_h F=\mu_{+,h}F-\mu_{-,h}F\)。空间 Markov 性与单调性给 \(\Delta_h F\ge\mu_{h+MG_1}F-\mu_{h-MG_1}F\)。由 (3) 中同样的中心化截断，可在两个指数矩各插入一枚中心化 \(F\)，右侧遂为 \(2M C_t(F,G_1)+o_{\mathbb P}(1)\)。因此 \(\Delta_h F\to\infty\) 依概率成立。从全正和全负运行任意固定或随尺度选择的热浴时间，各自的**热期望**差上盖这项平衡壁响应。

## 三个原模型的方差标尺

仅在本节把 \(L_\rho(v)=v^{-2/3+o(1)}\) 作为指定几何的输入。它给

\[
                         v_\rho(R)=R^{-3/2+o(1)}.                    \tag{4}
\]

具体取任意小 \(\epsilon>0\)，将首过长度夹在 \(v^{-2/3+\epsilon}\) 与 \(v^{-2/3-\epsilon}\) 之间，对下界用所有充分小的 \(v\)，对上界只在一个显式方差 \(v=R^{-1/(2/3+\epsilon)}\) 处使用，再令 \(\epsilon\downarrow0\)。加厚格胞的该输入见本单元的弱场腔体推导。[首过盒长度的对数指数 (12)](cavity-scale.md)

取正下密度的端点记录，在其上 \(A_R=\chi_R/R^{3/2}\to\infty\)、\(B_R=\sum_{Q_R}G(x)^2\)、\(B_R/A_R^2\to\infty\)。其中泡的发散份额来自 \(1\ll |x|\ll R\) 的真实格距。\(R^3B_R\) 与体盒限制二点矩阵的平方迹同阶，故 \(v_{\rm bub}(R)=(R^{3/2}\sqrt{B_R})^{-1}\) 是两份独立零场自旋的无标记重叠二阶项达到常数量级的方差。沿这些记录，若 \(D_R\to0\)，则

\[
 \boxed{\quad
 v_{\rm bub}(R)\ \ll\ \chi_R^{-1}\ \ll\ v_\rho(R),\qquad
 \frac{v_\rho(R)}{v_{\rm bub}(R)}
   =[\chi_R v_\rho(R)]\frac{\sqrt{B_R}}{A_R}.
 \quad}                                                            \tag{5}
\]

两个因子各自趋于无穷。由端点的全尺度空间幂和 (4)，三个方差均为 \(R^{-3/2+o(1)}\)。即使另有严格的振幅比较 \(L_\rho(v)\asymp v^{-2/3}\)，在这批记录上也有 \(L_\rho(T/\chi_R)/R\asymp T^{-2/3}A_R^{2/3}\to\infty\) 对每个固定 \(T>0\) 成立。这里消除潜在冲突的量就是实测静态磁化率的振幅。反向若在其中一串记录有 \(\chi_R v_\rho(R)\) 有界，则 (2) 给予这串原 Binder 缺口正下界。[真实端点泡的来源及两项密度一选择 (1)–(2)](endpoint-bubble.md)

首过定义还给同一物理降温路径的**纯谱相关长度**。令 \(\rho_{\rm pin}(v)=\mathbb E\tanh^2(\sqrt v g)\)，取 \(\tanh\beta'(v)=(1-\rho_{\rm pin}(v))^{1/3}\tanh\beta_c\)，以 \(\mathfrak m(\beta')=-\lim_{n\to\infty}n^{-1}\log G_{\beta'}(ne_1)\) 记齐次纯模型的轴向谱质量。对已具有上述首过指数及软硬切换的几何，即有

\[
  L_\rho(v)\,\mathfrak m(\beta'(v))\le C_\rho\log(1/v),\qquad
  \xi_{\rm exp}(\beta'(v))=\mathfrak m(\beta'(v))^{-1}
                       =v^{-2/3+o(1)} .                              \tag{5a}
\]

事实上 \(\ell=\lfloor L_\rho(v)/2\rfloor\) 趋于无穷且必有 \(\pi_\ell(v)>\rho\)。由首过长度指数和全尺度 \(\chi_\ell=\ell^{3/2+o(1)}\)，在这个**尚未通过**的物理盒上 \(v\chi_\ell=\ell^{o(1)}\)。软场向独立硬钉切换的误差受此强度的固定次幂乘 \(\ell^{-1/4+o(1)}\) 上盖，故硬钉双臂概率至少为 \(\rho/2\)。硬钉删点的物理降温上界遂给 \(\rho/2\le C\ell^5\exp[-c\ell\mathfrak m(\beta'(v))]\)，得到 (5a) 第一式及 \(\mathfrak m(\beta'(v))\le v^{2/3+o(1)}\) 的对数上界。反向由纯 Simon–Lieb 锐长度的已有端点指数和有限见证的迭代给 \(\mathfrak m(\beta'(v))\ge v^{2/3+o(1)}\) 的对数下界。因 \(v\mapsto\beta_c-\beta'(v)\) 连续严格递增且在零点与 \(v\) 同阶，第二式也给全部齐次 \(\beta\uparrow\beta_c\) 的轴向谱长度幂。此推导不以 \(D_R\to0\) 为前提。[同场软硬切换、纯谱质量和硬钉双臂上界 (7)、(13)–(14)](cavity-scale.md)

谱长度与首过长度仍有不同的振幅要求。设 \(J(v)=\mathfrak m(\beta'(v))/v^{2/3}\)。在 \(v=T/\chi_R\) 时精确有 \(R\mathfrak m(\beta'(v))/\sqrt T=T^{1/6}J(T/\chi_R)/A_R^{2/3}\)。齐次降温的无表面前因子远窗上界与高斯屏蔽下界比较，在高斯化记录上给 \(R\mathfrak m(\beta'(T/\chi_R))\le C(1+\sqrt T)+o_R(1)\)，每次先固定 \(T\)。式 (5a) 只给 \(\log J(v)=o(\log(1/v))\) 及带一个对数因子的首过长度比较。越过这项远窗要求，还需要沿同一批真实记录控制 \(J(T/\chi_R)/A_R^{2/3}\)。[真实降温的两窗估计 (5)–(6)](cavity-scale.md) · [高斯预解式的强度常数 (1a)](screening-floor.md)

纯磁化率也能单独核验谱长度的幂，并给真实泡的振幅范围。令 \(s=\beta_c-\beta\)、\(\xi(s)=1/\mathfrak m(\beta_c-s)\)，\(\chi(s)\) 表示这份齐次亚临界模型的无限体积磁化率。由 Lebowitz 四点上界逐边微分，\(\partial_\beta\chi\le C\chi^2\)。从临界处积分得 \(\chi(s)\ge c/s\)。另一方面，(5a) 前的轴向转移谱界与 MMS 给 \(G_{\beta_c-s}(x)\le e^{-c|x|/\xi(s)}q(\lfloor c|x|\rfloor)\) 于充分大格距。按半径 \(\lceil\xi(s)\rceil\) 内部及其外二进壳求和，分别对二点和其平方使用同一估计，得到 \(\chi(s)\le C\chi_{\lceil\xi(s)\rceil}\) 以及亚临界全泡至多为 \(CB_{\lceil\xi(s)\rceil}\)。外壳的格点数增长由指数权吸收，MMS 将内壳的轴向标尺与临界体和比较。因此 \(s\chi_{\lceil\xi(s)\rceil}\ge c\)，本身已给端点谱长度的对数下界。对反磁化率的温度导数另用 Aizenman–Fernández 的泡下界，在 \([s/2,s]\) 上积分，得

\[
              c\ \le\ s\chi(s)\
                   \le C\,[1+B_{\lceil\xi(s/2)\rceil}].             \tag{5b}
\]

这些纯量在原格上可以分别测量。式 (5b) 中间的磁化率取自降温模型，(2)、(5) 中的 \(\chi_R\) 始终取自精确临界模型。[Aizenman–Fernández，式 (5.31)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=42)

## 硬壁磁化给出的四点下界

在任意有限零场铁磁 Ising 图中，取两枚非负系数的磁化 \(F,G_1\)，写 \(C=\mu(FG_1)>0\)、\(K_4=-\kappa(F,G_1,G_1,G_1)\)。在分隔它们的物理壁上钉全正，记内侧 \(H=\mu_+F\)。则

\[
       K_4 H^2\ge \frac32 C^3,\qquad
       K_4\,\operatorname{Var}_0(F)\,D_{\mathcal A}(0)\ge 3C^3       \tag{6}
\]

其中第二式用两源之间的任一完整分隔壳。先证单插入的谱表示。\(u(z)=\mu_{zG_1}F\) 在 \({\rm Re}\,z>0\) 全纯且有非负实部。事实上加上小的正实背景后，把配分函数在单点的 fugacity 中写为 \(A+\zeta B\)。多元 Lee–Yang 的无零性给 \(|B/A|\le1\)，于是该自旋的均值 \((A-\zeta B)/(A+\zeta B)\) 有非负实部。正组合与撤去背景保有此性质。分母的无零性由 Hurwitz 及正实轴上的非零值保证。对正实 \(t\)，右半平面正调和函数的 Poisson–Herglotz 表示给

\[
 \frac{u(t)}t=b+\int_{\mathbb R}\frac{d\nu(s)}{s^2+t^2}
             =C\,{\mathbb E}\frac1{1+t^2V},
 \qquad {\mathbb E}V=\frac{K_4}{6C},\qquad b\ge0,\ \nu\ge0.        \tag{7}
\]

最后的概率测度取 \(b/C\) 质量在 \(V=0\)，其余由 \(s^{-2}d\nu(s)/C\) 在 \(V=s^{-2}\) 处给出。令 \(t\downarrow0\)，先对 \(u(t)/t\)、再对 \([C-u(t)/t]/t^2\) 用单调收敛，两个极限来自原零场的 \(u(t)=Ct-K_4t^3/6+O(t^5)\)。因此 \(K_4>0\)，否则 (7) 给 \(u(t)=Ct\)，与有界自旋矛盾。Jensen 给 \(u(t)\ge Ct/(1+t^2K_4/(6C))\)。取 \(t=\sqrt{6C/K_4}\)，得 \(u(t)^2\ge3C^3/(2K_4)\)。无论外侧用了多大正实源，空间 Markov 性及单调性总给 \(u(t)\le H\)，故得第一式。[Lee–Yang 的多变量无零定理](https://journals.aps.org/pr/abstract/10.1103/PhysRev.87.410) · [本单元已经使用的单插入 Stieltjes 表示](spatial-zero.md)

把外源分别取 \(\pm tG_1\)，写 \(P_+,P_-\) 为壳内壁以内所有自旋的这两个边际。壳核的任意四项交比至多 \(e^{D_{\mathcal A}(0)}\)，乘以两份外区权并求和，给 \(\sup(dP_+/dP_-)/\inf(dP_+/dP_-)\le e^{D_{\mathcal A}(0)}\)。于是相对熵至多 \(D_{\mathcal A}(0)\)。在 \(P_-\) 中 \(F-E_{P_-}F\) 的次高斯方差参数为 \(\operatorname{Var}_0(F)\)，因为继续施任意 \(sF\) 后 DSS 仍将 \(F\) 的热方差上盖于零场。两边均值差为 \(2u(t)\)。熵变分给相对熵至少 \(2u(t)^2/\operatorname{Var}_0(F)\)，从而得到 (6) 第二式。有限源支撑下让自由图穷竭，两式均保留。[分隔核的交比 (1)–(2)](field-screening-length.md) · [Ding–Song–Sun 的实场关联比较](https://arxiv.org/abs/2107.09243)

为应用 (6)，在题面固定正探针的一处正平台内放两枚相离的小体窗，安排分隔壁距窗口至少 \(c_\varphi R\)，两枚源的系数按题面方差归一并逐点受题面系数上盖。由四点核的符号 \(K_4\le D_R\)。由 MMS、两窗的正平台及 \({\rm Var}_0 M_R(\varphi)\asymp_\varphi R^3\chi_R\)，有 \(C\ge c_\varphi R^3q(\lceil C_\varphi R\rceil)/\chi_R\)。若 \(m^+(r)\) 是半径 \(r\) 的纯加边立方盒的中心磁化，以每个内源点为中心内接一枚半径 \(r=\lfloor c_\varphi R\rfloor\) 的盒，得 \(H\le C_\varphi\sqrt{R^3/\chi_R}\,m^+(r)\)。于是

\[
 D_R\ge c_\varphi\frac{\chi_R}{R^3 m^+(r)^2}
          \left[\frac{R^3 q(\lceil C_\varphi R\rceil)}{\chi_R}\right]^3 .
 \tag{8}
\]

在记录上方括号有常数下界。一般尺度仍有 \(q(cR)=R^{-3/2+o(1)}\)、\(\chi_R=R^{3/2+o(1)}\) 和 \(m^+(cR)=R^{-3/4+o(1)}\)，因此对每个 \(\eta>0\)，所有充分大的 \(R\) 均有 \(D_R\ge R^{-\eta}\)。原端点的臂指数和磁化指数在 (8) 相消，尚余真实振幅 \(m^+(r)/\sqrt{h_R}\)。它在高斯化记录上至少为 \(c_\varphi D_R^{-1/2}\)。此外，(6) 给固定分隔壳的纯无贯穿概率 \(\le e^{-c_\varphi/D_R}\) 于这些记录。已有固定比例内核的硬壳乘积下界遂给每一格的纯无双臂概率 \(\le e^{-c'_\varphi/D_R}\)，常数可依格胞数。式 (8) 与这条零场张力估计均不使用 (4)。[全尺度端点的纯模型输入 (13)](cavity-scale.md) · [硬壳无贯穿与实际格胞失败 (3b)](screening-block.md)

## 普通弱场对实际稀有事件的乘性费用

仍取厚度固定比例的硬方壳。记 \(a_R=m^+(\lfloor cR\rfloor)\)、\(\bar a_R=R^{-1}\sum_{r=0}^{\lceil C R\rceil}m^+(r)\)，小半径取平凡上界一。常数 \(c>0\) 足够小，\(C\) 包含壳的直径。给每个壳内自由点独立 \(N(0,v)\) 实场，写 \(q_{\mathcal A}(v)=\mathbb E e^{-D_{\mathcal A}(\sqrt v g)}\)。有限格点上，对所有 \(v\ge0\) 有

\[
 0\le \log\frac{q_{\mathcal A}(v)}{q_{\mathcal A}(0)}
    \le C v R^3 a_R\big[\bar a_R+\sqrt{v B_{CR}}\big].             \tag{9}
\]

该式控制同一壳的**无贯穿概率之比**。设 \(m_i^{\epsilon\eta}\) 是固定内壁 \(\epsilon\)、外壁 \(\eta\) 时第 \(i\) 点在场 \(h\) 中的磁化，逐点精确写成

\[
 m_i^{\epsilon\eta}=b_i+\epsilon u_i+\eta w_i+\epsilon\eta z_i,\qquad
 \partial_i D_{\mathcal A}=4z_i,\qquad
 \partial_i^2 D_{\mathcal A}=-8(b_i z_i+u_i w_i).
 \tag{10}
\]

单调性给 \(u_i,w_i\ge0,\ |z_i|\le\min(u_i,w_i)\)。若点 \(i\) 到两壁的距离为 \(d_1,d_2\)，则 \(u_i\le m^+((d_1-2)_+)\)、\(w_i\le m^+((d_2-2)_+)\)。为证第一式，以 \(i\) 为中心取尚未遇到发生改变的内壁的小立方，条件外面自旋。其余固定钉在这立方中作为共同现场。用任意实场的极端边界影响比较上盖于这立方在零场、无钉时的两极壁磁化差，除以二即得。第二式交换两壁。由于 \(\max(d_1,d_2)\ge c'R\)，故 \(|z_i|\le a_R\)。再从两壁逐层计数，每层 \(O(R^2)\) 点，得 \(\sum_i u_iw_i\le C R^3a_R\bar a_R\)。[Ding–Song–Sun 的共同实场边界影响比较](https://arxiv.org/abs/2107.09243)

在 \(h=\sqrt{s}\,g\) 中，\(b_i\) 随全场翻号为奇函数。其对 \(h_j\) 的导数是四种壁条件下截断二点的平均，逐项介于零与纯全格 \(G(i-j)\) 之间。Gaussian Poincaré 给 \(\mathbb E b_i^2\le s B_{CR}\)。由热方程 \(\partial_s\mathbb E D_{\mathcal A}(\sqrt s g)=\tfrac12\sum_i\mathbb E\partial_i^2D_{\mathcal A}\) 和 (10)，

\[
 D_{\mathcal A}(0)-\mathbb E D_{\mathcal A}(\sqrt v g)
       \le C vR^3a_R\,[\bar a_R+\sqrt{v B_{CR}}].
 \tag{11}
\]

同时 \(D_{\mathcal A}(\sqrt v g)\) 对标准高斯坐标的 Lipschitz 常数至多 \(4\sqrt{v|\mathcal A|}\,a_R\)。对其负值用高斯指数浓缩，向 (11) 添加 \(C v R^3 a_R^2\) 即控制 \(\log q_{\mathcal A}(v)+D_{\mathcal A}(0)\)。该项由 \(\bar a_R\ge c'a_R\) 吸收。另一向是逐场的 \(D_{\mathcal A}(h)\le D_{\mathcal A}(0)\)。这证明 (9)。原点的一阶系数就是 \(4\sum_i u_i(0)w_i(0)\)，因为零场有 \(b_i=z_i=0\)。[硬壳张力的任意实场上界 (6)](field-screening-length.md)

端点全尺度有 \(a_R,\bar a_R=R^{-3/4+o(1)}\)、\(B_{CR}=R^{o(1)}\)。所以对任何 \(\epsilon>0\)，\(v\le R^{-3/2-\epsilon}\) 时，(9) 的右侧至多为 \(R^{-\epsilon+o(1)}\)。尤其在实测方差 \(8/R^2\) 的普通场中，即使纯壳无贯穿概率趋于零，施场后的这项概率也只乘以 \(1+O(R^{-1/2+o(1)})\)。这里测量的是有**内、外两壁**的方壳。式 (1) 的局部块始终只固定最外壁。[单外壁自由内核的同场总变差](core-field-step.md)

若固定比例硬壳的无贯穿概率已经至少为 \(1/2\)，在 (6)、(9) 代入 \(T=v\chi_R\)、\(H_R=a_R/\sqrt{h_R}\)、\(\bar H_R=\bar a_R/\sqrt{h_R}\)，得到同一记录必须支付的有限尺度费用

\[
 \frac{c}{D_R}\ \le\ \log 2+
          C T H_R\bar H_R+
          C T^{3/2}H_R\frac{\sqrt{B_{CR}}}{A_R}.                    \tag{12}
\]

首个双臂成功盒若至多为该壳半径的一个足够小的固定比例，(1) 后的拼接便保证这里的 \(1/2\)。右边只含两壁的真实磁化廓线和原两点平方泡。仅凭长度对数指数，仍没有把这两个幅度控制到能与 \(D_R^{-1}\) 作严格比较的精度。
