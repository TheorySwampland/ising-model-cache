# 重新抽取真实 FK 图时，同一张磁场标签能保留什么

2026-11-30，作者推导。在同一份普通 iid 场 \(g\) 中，多次独立重抽实际平衡的无色 FK 键图。给每次重抽的图使用**同一张**额外高斯标签 \(z\)。若 \(z\) 独立于 \(g\)，则对任意有界 Lipschitz 磁化读数，给定 \(g,z\) 的几何平均渐近等于各图独立公平着色再平均。若标签与 \(g\) 有任意固定正相关，每次重抽又还原真正的热磁化。在每个固定强度 \(t>0\)，这两种几何方差相差一个正量的普通现场概率有统一下界。小强度时，从匹配标签换到独立标签，方差平均增加 \(t+O(t^2)+o_R(1)\)。两种方差在样本间的首项分别受零场几何和四点核控制，具有相反的相关符号。以下用的都是原最近邻成键概率，结论在平方泡有界的三维严格记录上成立。[簇颜色的先前解码界](cluster-color-clock.md) · [三盒的真实三阶数据](../output/cubic-fluctuation.md) · [真实热方差的样本间涨落](../output/variance-fluctuation.md)

## 在同一场中重抽键图

沿用 \(Y=a\cdot\sigma,\ \mu_0Y^2=1,\ F=Ga,\ w_i=a_i/F_i,\ X_i=\sqrt{w_i}\sigma_i,\ p_i=\sqrt{a_iF_i}\)，\(p\cdot X=Y,\ Kp=p\)，\(K=\mu_0XX^{\mathsf T}\)。只在 \(I=\{a_i>0\}\) 加 \(h_i=\sqrt{tw_i}g_i\)。记 \(m_h=\mu_hY,\ V_h=\operatorname{Var}_hY,\ T_h=\kappa_{3,h}(Y)\)。\(\nu_g\) 是给定这份普通场后的真实无色 Edwards–Sokal 图分布，\(\nu_0^{\rm FK}\) 是原零场图分布。每次独立抽 \(\mu_h\) 自旋，再以 \(1-e^{-2\beta_c}\) 独立打开同号最近邻边，即得一次 \(\nu_g\) 重抽。

对每个有源质量的簇 \(C\)，记 \(A_C=\sum_{i\in C}a_i,\ S_C=\sum_{i\in C}w_i\)，\(u_C(i)=\mathbf1_{i\in C}\sqrt{w_i/S_C}\)。定义

\[
 D(\omega,z)=\sum_C A_C\operatorname{sgn}(u_C\cdot z),\qquad
 J(\omega)=\sum_C A_C^2,\qquad J_g=\nu_g J .
\]

给 \(\omega\) 独立的标准高斯标签，簇符号本来就是各自独立的公平符号。现在把标签固定给整批从同一 \(\nu_g\) 抽出的图。对每个固定实数 \(-1\le\rho\le1\)，置 \(z_\rho=\rho g+\sqrt{1-\rho^2}\,z\)，\(z\) 与全部原变量独立。对固定 \(t>0\)，有

| 给整批键图的同一标签 | 只重抽几何的磁化均值 | 方差 | 三阶累积量 |
|---|---:|---:|---:|
| \(\rho>0\) | \(m_h+o(1)\) | \(V_h+o(1)\) | \(T_h+o(1)\) |
| \(\rho=0\) | \(o(1)\) | \(J_g+o(1)\) | \(o(1)\) |
| \(\rho<0\) | \(-m_h+o(1)\) | \(V_h+o(1)\) | \(-T_h+o(1)\) |

误差在 \((g,z)\) 的每个固定有限 \(L^q\) 中趋零。表中方差和三阶量使用同一张标签上的独立几何样本。对 \(\rho>0\)，在植入实验中，给定真实颜色，\(u_C\cdot z_\rho\) 是条件均值 \(\rho\sqrt{tS_C}\varepsilon_C\)、方差一的独立单簇高斯。因此原解码界在强度 \(t\rho^2\) 给出 \(D(\omega,z_\rho)-Y\to0\)，再由原强度 \(t\) 的似然换回普通场。负相关情形由整体翻号得到。原热方差的逆矩给 \(\mathbb E V_h\ge c_t>0\)。\(Z=p\cdot g\) 的一次高斯分部积分给 \(\mathbb E[Zm_h]=\sqrt t\,\mathbb E V_h\)，所以即使不假设 Binder 缺口，几何磁化均值在零标签相关处也有非消失的 \(L^2\) 跳幅。[逆矩与原热浴](screening-clock.md)

下面证明中行。对两图 \(\omega,\eta\)，置

\[
 B(\omega,\eta)=\sum_{C\in\omega,D\in\eta}
       A_C A_D\,\langle u_C,u_D\rangle,\qquad
 0\le B(\omega,\eta)\le\sqrt{J(\omega)J(\eta)}.                                \tag{1}
\]

上界用各图内部的 \(u_C\) 正交。若两张图独立服从 \(\nu_0^{\rm FK}\)，把重叠按位置展开得

\[
 \mathbb E_0 B(\omega,\eta)=
     \sum_iw_i\left(\mathbb E_0\frac{A_{C(i)}}{\sqrt{S_{C(i)}}}\right)^2=o(1).    \tag{2}
\]

严格记录给 \(F_i\asymp F_*\) 于支撑内，\(w_*=\max_iw_i\to0\)。在 \(S_{C(i)}>M\) 时，括号至多付 \(F_i/\sqrt M\)，因为 \(\mathbb E_0 A_{C(i)}=F_i\)。在 \(S_{C(i)}\le M\) 时，至多付 \(F_*\mathbb E_0[\sqrt{S_{C(i)}}\mathbf1_{S_{C(i)}\le M}]\)，因为 \(A_C\le F_*S_C\)。原临界 FK 簇几乎处处有限，且 \(S_{C(i)}\le w_*|C(i)|\)，故对固定 \(M\) 后一系数一致趋零。有限自由盒也可用全空间原图支配其根簇。最后用 \(\sum_iw_i F_i^2=1\)，再取 \(M\to\infty\)。[临界 FK 簇的有限性](https://arxiv.org/abs/1311.1937)

在同一强度 \(t\) 的普通场中独立抽两张图，(2) 仍成立。给出换律细节。令参考制备先抽两份独立原零场自旋和各自的键，再抽 \(g\sim N(\sqrt t(X^1+X^2),I)\)。真实联合制备相对参考的密度为 \(e^{t O}/L_t(g)^2\)，\(O=X^1\cdot X^2\)，\(L_t\) 是单份植入资料相对白场的似然。在真实制备下 \(O\) 有一致双侧指数尾，\(g\) 是普通白场，\(L_t^{-1}\) 有固定阶的一致矩。故在 \(|O|\le M,L_t\ge\epsilon\) 上密度有界，余事件的真实概率可任意小。只依赖两图的事件在参考下恰按独立零场图评价，故 (2) 先给真实制备下 \(B\to0\) 依概率。对单图，\(J^k\le \mathbb E[Y^{2k}\mid\omega]\) 在零场成立，单份植入与白场的换律再给真实边际下一切固定矩界。由 (1) 得 \(\mathbb E B\to0\)。这一论证对所有固定 \(t>0\) 成立，无须 Binder 假设。[实际共享场两副本的重叠尾界 (3)](quenched-replica.md) · [固定强度的似然矩](strong-observation.md)

若 \(f\) 的 Lipschitz 常数为 \(L\)，则固定两图时

\[
 |\operatorname{Cov}_z(f(D(\omega,z)),f(D(\eta,z)))|
           \le L^2 B(\omega,\eta).                                               \tag{3}
\]

将两个独立标签之间的共同高斯相关系数从零增至一。分别穿过簇 \(C,D\) 的符号阈值时，函数跳量绝对值各至多 \(2LA_C,2LA_D\)。高斯协方差微分给这一对的积分上界
\(4L^2 A_C A_D\int_0^1 r[2\pi\sqrt{1-s^2r^2}]^{-1}ds\)，其中 \(r=\langle u_C,u_D\rangle\in[0,1]\)。它等于 \((2/\pi)L^2 A_C A_D\arcsin r\le L^2 A_C A_D r\)。可先将符号阈值作单变量正平滑，再取极限。即使 \(r=1\)，积分也有限。对线性 \(f\)，该反正弦公式逐项取等直到最后一个不等号。

因此 \(\nu_g f(D(\omega,z))\) 对 \(z\) 的条件方差再取场平均趋零，条件均值恰为 \(\nu_g\mathbb E_\varepsilon f(\sum_C A_C\varepsilon_C)\)。对多项式可先作 Lipschitz 截断，利用给定单图后公平符号和的任意 \(k\) 阶绝对矩由 \(C_k J^{k/2}\) 控制，(1) 后的矩界允许在每个固定 \(L^q\) 中去截断。这给表中间一行。尤其，独立标签下重抽几何的热涨落仍有宏观强度。原零场图上 \(\mathbb E J=1,\ \mathbb E J^2\le3\)，故 \(J\ge1/2\) 有正概率。单份植入到真场的双向连续性给 \(\mathbb E_g J_g\ge c_t\)。

## 可随尺度减弱的标签

按 \(\mathbb E_0\sum_C A_C^2=1\) 定义抽取零场图及其中一簇的概率 \(\mathbb P_*\)，单簇权重为 \(A_C^2\)。记 \(\Phi_{\rm N}\) 为标准正态分布函数。当 \(\rho_R\to0\) 时，同一真实图上解码器在植入律 \(\mathsf P\) 中满足

\[
  \mathbb E_{\mathsf P}(D(\omega,z_{\rho_R})-D(\omega,z))^2
     =4\mathbb E_*\big[\Phi_{\rm N}(|\rho_R|\sqrt{tS_C})-1/2\big]
             +O(|\rho_R|).                                                      \tag{3a}
\]

给定零场图后，各簇的颜色、原标签的高斯噪声、新标签均按簇独立，同时翻转这三个符号使单簇差居中。故只需计算翻色概率。先把新标签坐标 \(Z_C=u_C\cdot z\) 移到 \(Z_C+\rho_R\sqrt{tS_C}\varepsilon_C\)，其翻色概率为右侧括号。再把其中的 \(Z_C\) 换为和它相关 \(\sqrt{1-\rho_R^2}\) 的标准高斯。在任一相同固定阈值处，这后一次跨越的概率至多为 \(\arcsin|\rho_R|/\pi\)，因为对阈值两侧的指示作高斯相关微分时，阈值处的双高斯密度由零阈值处的值上盖。条件于公平颜色再计算即可。

严格记录给 \(A_C\asymp F_* S_C\)，且 \(\mathbb E_* A_C^2=\mathbb E_0\sum A_C^4\le3\)。因此 (3a) 至多 \(C_t|\rho_R|/\sqrt{F_*}\)。在 \(|\rho_R|=o(\sqrt{F_*})=o((\chi_R/R^3)^{1/4})\) 时，真场重抽的均值、方差和三阶量仍为表中 \(\rho=0\) 的读数。两套估计量在植入下给定零场图后各有公平独立颜色边际，故矩一致有界，单份似然换律可将趋零结论传至普通场。在另一端，恢复真实 \(Y\) 的单簇平方误差精确是 \(4\mathbb E_*\Phi_{\rm N}(-|\rho_R|\sqrt{t S_C})\)，读出的整体符号取 \(\operatorname{sgn}\rho_R\)。因而恢复等价于 \(t\rho_R^2 S_C\to\infty\) 依 \(\mathbb P_*\) 概率，严格记录的双向换律也保留此等价性。

在两者之间的预定尺度 \(\rho_R=\lambda\sqrt{F_*}\)，每个固定 \(\lambda>0\) 都有更具体的判断。此时 (3a) 的主项在趋零意义下等价于 \(\mathbb E_0\sum_C A_C^4\)。若这一簇质量趋零，\(A_C\to0\) 依 \(\mathbb P_*\) 概率，括号趋零。反之若括号趋零，则 \(A_C\to0\) 依概率，且 \(\mathbb E_* A_C^4=\mathbb E_0\sum A_C^6\le\mathbb E_0Y^6\le15\)，所以 \(\mathbb E_* A_C^2\to0\)。这是在相关系数已经趋零时，对一张实际重抽图上的颜色变化作平方的簇质量检验。它分辨承担宏观磁化的单簇，与后文必须补偿的图间磁化方差分别可测。

## 端点只需检查的几何上界

在同一现场 \(g\) 给定后，记 \(b(g)=\mathbb E_{\nu_g^{\otimes2}} B(\omega,\eta)\)。对任意正整数 \(N\)，逐根 Cauchy–Schwarz 给出

\[
 b(g)\le 2F_*^2\Big(\sum_iw_i\Big)w_*N
                +2J_g\sup_{i\in I}\nu_g(|C(i)|>N).                              \tag{3b}
\]

确实，(2) 的求和恒等式在固定 \(g\) 下仍成立。根簇大小至多 \(N\) 时，\(A_{C(i)}/\sqrt{S_{C(i)}}\le F_*\sqrt{w_*N}\)。在另一事件上，条件均值平方至多为其条件概率乘二阶矩，且 \(\sum_iw_i\nu_g(A_{C(i)}^2/S_{C(i)})=J_g\)。

假设探针距自由壁趋于无穷，\(F_*^2\sum w_i\le C\)、\(w_*\log(2+|I|)\to0\)，耦合取精确 \(\beta_c\)。固定 \(t\) 的普通高斯场满足 \(\max_i|h_i|\to0\) 依概率。对任意固定 \(N\)，(3b) 中的根簇概率一致趋于 \(\nu_0^{\rm FK}(|C(0)|>N)\)。否则可在一列 \(\max|h|\to0\) 的确定现场选取违例根，平移到原点并取局部子列。有限程 Gibbs 条件律传到精确零场，临界态唯一给出同一原自旋局部极限，给定自旋开同号键的额外随机性也局部收敛。至少有 \(N+1\) 个连通格点是固定半径的局部事件。先取尺度极限后令 \(N\to\infty\)，该概率趋零。因此在任意 \(J_g\le A\) 的截断上，\(b(g)\to0\) 依概率，任取固定 \(A\)。如果可见的 \(J_g\) 紧，便得到所有有界 Lipschitz 新标签读数的解耦。若 \(J(\omega)\) 的相应高阶矩还一致可积，同一截断论证也给方差、三阶。这条端点上界直接用原图大小及可测的 \(J_g\)，无需平方泡或副本似然界。[临界态的唯一性](https://arxiv.org/abs/1311.1937)

## 几何方差增加中的正项和补偿

所有固定 \(t>0\) 上，实际匹配标签与独立新标签的两种几何方差已有正概率的分离。在植入资料律 \(\mathsf P\) 中，\(\omega\) 的边际为原零场图，故 \(\mathbb E_{\mathsf P}J_g=1\)。全方差公式给 \(\mathbb E_{\mathsf P} V_h=1-\mathbb E_{\mathsf P}m_h^2\)。在 \(Z=\sqrt tY+N\) 中 \(N\) 为独立标准高斯，\(\ell=\sqrt t Z/(1+t)\) 是相对于这个坐标的最优线性预测，故残差 \(m_h-\ell\) 与 \(\ell\) 正交。于是精确有

\[
 \mathbb E_{\gamma}[L_t(g)(J_g-V_h)]
      =\frac{t}{1+t}+\mathbb E_{\mathsf P}(m_h-\ell)^2 .                        \tag{3c}
\]

又 \((J_g-V_h)_+\le J_g\)，\(\mathbb E_{\mathsf P}J_g^2\le\mathbb E_0J^2\le3\)。因此 \(\mathsf P\{J_g-V_h>t/[2(1+t)]\}\ge t^2/[12(1+t)^2]\)。用严格记录上 \(L_t\) 的 \(1+\epsilon_t\) 阶矩换回普通白场，该事件有与尺度无关的概率下界 \(c_t>0\)。在两种实际重抽实验中取稍低门限可吸收表中 \(o_R(1)\)。式 (3c) 指出高斯线性预测本身也会付 \(t/(1+t)\)。以植入似然作权时，超过此量的部分才是线性预测的净误差。

令 \(J_{ij}(\omega)=\sqrt{w_iw_j}\mathbf1_{\{i\leftrightarrow j\}}\)，则标量 \(J=\sum_{ij}p_i p_jJ_{ij}(\omega)\)。用纯零场期望定义两个对称阵

\[
 U_{ij}=\operatorname{Cov}_{\nu_0^{\rm FK}}(J,J_{ij}),\qquad
 B_{ij}=-\kappa_0(Y,Y,X_i,X_j).
\]

\(U\) 的元素由 FK 正关联非负，对角元为零。\(B\) 的元素由零场 Lebowitz 非负，\(p^{\mathsf T} Bp=d\) 为原 Binder 缺口，\(p^{\mathsf T}Up=\operatorname{Var}_0 J\)。以下余项对全部严格记录及 \(0\le t\le t_0\) 一致。以 \(:g^{\otimes2}:=gg^{\mathsf T}-I\) 表示中心二阶高斯多项式，有

\[
 \begin{aligned}
 J_g&=1+\tfrac t2\langle U,:g^{\otimes2}:\rangle+O_{L^2}(t^2),\\
 V_h&=1-t-\tfrac t2\langle B,:g^{\otimes2}:\rangle+O_{L^2}(t^2),\\
 \operatorname{Cov}_h(J,Y)&=\sqrt t\,(Up)\cdot g+O_{L^2}(t^{3/2}),\\
 T_h&=-\sqrt t\,(Bp)\cdot g+O_{L^2}(t^{3/2}).                            \tag{4}
 \end{aligned}
\]

\(\operatorname{Cov}_h(J,Y)\) 用同一外场内的真实自旋和 FK 图，也可用 \(J\) 和匹配标签的解码磁化在重抽图中的协方差，\(L^2(g)\) 误差随尺度趋零。由 (4)，几何方差的平均增加为 \(\mathbb E_g(J_g-V_h)=t+O(t^2)\)，其在 \(Z^2-1\) 上的有符号投影为 \(t(\operatorname{Var}_0J+d)+O(t^2)\)。相应的两种三阶响应之差在 \(Z\) 上的投影为 \(\sqrt t(\operatorname{Var}_0J+d)+O(t^{3/2})\)。完整二阶和一阶外场模式还给

\[
 \begin{aligned}
 \operatorname{Cov}_g(J_g,V_h)&=-\tfrac12t^2\langle U,B\rangle_{\rm HS}+O(t^3),\\
 \operatorname{Var}_g(J_g-V_h)&=\tfrac12t^2\|U+B\|_{\rm HS}^2+O(t^3),\\
 \mathbb E_g\big[(\operatorname{Cov}_h(J,Y)-T_h)^2\big]
             &=t\|(U+B)p\|^2+O(t^2).
 \end{aligned}                                                               \tag{5}
\]

最后一行的平方在每份场内取后再平均。两个和中的交叉项均非负。如果零场几何的 \(\operatorname{Var}_0 J\) 有独立下界，(5) 就在足够小的固定强度给出匹配与独立色标之间的样本方差下界。原非高斯判据实验仅测 \(V_h,T_h\)，所以必须扣除真实几何的 \(U\) 项。即使这项补偿不为零，\(B\) 的相关宏观投影仍可能趋零。[热方差涨落的固定强度判据](screening-curvature.md)

为证 (4)，对零场联合自旋和图上的固定观测 \(F\) 定义白底密度

\[
 N_{F,s}(g)=\mathbb E_0[F\exp(\sqrt s\,g\cdot X-s\|X\|^2/2)],\qquad L_s=N_{1,s}.
\]

这里 \(\|X\|^2=\sum_iw_i\) 确定，所以普通场平均 \(\mu_hF=N_{F,t}/L_t\)，对含图的观测也成立。取 \(F\) 属于 \(1,Y,Y^2,Y^3,J,JY\) 及其中心化版本，其零场一切固定矩由 Wick 界和条件 Jensen 一致控制。在足够小的固定 \(s_0\) 有 \(\|N_{F,s_0}\|_2\le C\)，因为其平方积分为 \(\mathbb E_{0,0} F_1F_2e^{s_0 X^1\cdot X^2}\)，可用 Cauchy 以及 \(\|K\|\le1,\ \operatorname{tr}K^2\le C\) 给出的零场重叠指数矩。\(N_{F,t}\) 为 \(N_{F,s_0}\) 的高斯 OU 平均，相关参数 \(\sqrt{t/s_0}\)。第 \(k\) 阶 Hermite 系数为 \(t^{k/2}\mathbb E_0[F X^{\otimes k}]/k!\)，配未归一化的 Wick 张量。偶 \(F\) 在二阶后的余项为 \(O_{L^q}(t^2)\)，奇 \(F\) 在一阶后的余项为 \(O_{L^q}(t^{3/2})\)，对任意所需固定 \(q\) 可由 OU 超契约性取小的 \(t_0\)。用 \(L_t^{-1}\) 的一致固定阶矩除回，\(L_t^{-1}=1+O_{L^q}(t)\)，偶 \(F\) 的二阶系数变为 \(\operatorname{Cov}_0(F,XX^{\mathsf T})\)。取 \(F=J\) 就是 \(U\)，因为给定零场图后 \(\mathbb E_0[XX^{\mathsf T}\mid\omega]=(J_{ij})\)。对于 \(V_h\) 再减去 \(m_h^2=t Z^2+O_{L^2}(t^2)\)。对于另外两式分别减去相应热均值乘积即可。此证明只用有限强度的原热矩并可先在各有限自由盒进行。[零场重叠的一致指数矩和普通场换律](strong-observation.md)

## 逐条揭开最近邻键时的三阶补偿

先固定一份真实场 \(h\) 及有限自由盒。将全套 ES 图中每条已开边独立赋予均匀时标 \(u_e\in[0,1]\)，令 \(\eta_u\) 包含时标已到的边。给定到 \(u\) 的完整历史，条件自旋律 \(\pi_u\) 为收缩 \(\eta_u\) 中的开边、其余边使用

\[
        \beta(u)=\tfrac12\log[\,u+(1-u)e^{2\beta_c}\,]
\]

的铁磁 Ising 模型，原普通磁场按收缩点相加。确实，对于尚未开出的边，相等两自旋的原权重多乘 \(1-p_bu\)，异号时乘一，\(p_b=1-e^{-2\beta_c}\)。已开的边则确定同号，具体到达时标只引入常数。记 \(E_e=\mathbf1_{\sigma_i=\sigma_j}\)。在尚未开出的边 \(e\)，条件打开率为 \(p_b\pi_u(E_e)/(1-p_bu)\)，届时任意自旋观测 \(F\) 的条件均值跳量为 \(\operatorname{Cov}_{\pi_u}(F,E_e)/\pi_u(E_e)\)。这只改变对一张真实图的揭示进度。

写 \(U_h=Y-m_h\)，\(F_1=U_h,F_2=U_h^2\)。两枚条件均值是可同时观测的纯跳过滤鞅，其可预测交叉变差的场内平均为

\[
 \mathcal G_{jk}(h)=
  \int_0^1\frac{p_b}{1-p_bu}\sum_e
  \mathbb E\!\left[\mathbf1_{e\notin\eta_u}
     \frac{\operatorname{Cov}_{\pi_u}(F_j,E_e)
           \operatorname{Cov}_{\pi_u}(F_k,E_e)}{\pi_u(E_e)}
                 \,\middle|\,h\right]du .                                        \tag{6}
\]

有限图中鞅由实际开边计数减其补偿构成，两次同时到达的概率为零。由等距与全协方差公式，

\[
 \mathcal G_{11}=V_h-D_h,\qquad
 T_h=\mathcal G_{12}
       +\mathbb E[\operatorname{Cov}_{\pi_1}(U_h,U_h^2)\mid h],\qquad
 \mathcal G_{22}=\operatorname{Var}_h(U_h^2)
       -\mathbb E[\operatorname{Var}_{\pi_1}(U_h^2)\mid h].                      \tag{7}
\]

这里 \(D_h\) 是固定整张图后剩余的平均颜色方差。由条件 Cauchy 和中心四矩的一致界 \(\mu_h U_h^4\le C\)，(7) 中三阶余项的平方至多 \(C D_h\)。最后的条件方差也在场平均下趋零，因为匹配标签的图估计量在全部固定阶矩中恢复了 \(Y\)。所以三阶平方的非消失等价于式 (6) 两种真实开边反应有非消失的带符号内积平方。

两种开边反应**各自**的能量都有与尺度无关的正下界。第一条由 \(\mathbb E V_h\ge c_t\) 及颜色冻结即得。对第二条，若 \(\mathbb E_g\operatorname{Var}_h(U_h^2)\to0\)，则在 \(g\) 和 \(g+p\) 两处，这个方差同时依概率趋零，因纵向高斯平移的密度有一致二阶矩。同时 \(V_h\ge c_t/2\) 有正概率。选取满足以上性质的现场序列，热中心磁化有统一次高斯矩，故能提取弱极限并传全部矩。在 \(g\) 处，极限中心磁化必为等概率的 \(\pm\sqrt v\)，\(v\ge c_t/2\)。平移到 \(g+p\) 使热律倾斜 \(e^{\sqrt t U_h}\)，新的平方中心磁化在极限的方差为 \(4v^2\tanh^2(\sqrt{tv})\operatorname{sech}^2(\sqrt{tv})>0\)，与所选性质矛盾。故 \(\liminf_R\mathbb E_g\mathcal G_{22}>0\)。要得到无界尺度的真实三阶平方下界，还需这两种正能量在同一条被揭示的边上保有足够有符号的配对。
