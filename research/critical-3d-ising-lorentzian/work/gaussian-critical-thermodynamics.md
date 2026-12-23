# 方差归一高斯反设对磁等温线的定量要求

取三维最近邻 Ising 原自由态，记 \(t=\beta_c-\beta\ge0\)，\(h\ge0\) 为进入 Gibbs 指数的均匀场。在单相区定义 \(\tau_{t,h}(x)=\langle\sigma_0;\sigma_x\rangle_{t,h}\)、\(\chi(t,h)=\sum_x\tau_{t,h}(x)\)。临界零场二点记 \(G\)、\(s_R=\sum_{|x|_\infty\le R}G(x)\)。本批的两个结论分别涉及真实热力学量与零场高斯反设。

* 在整个单相象限，若 \(\chi=\chi(t,h)\to\infty\)，二阶矩相关长度至少为 \(\sqrt{\chi}\exp[cJ(\chi)]\)，其中 \(J(x)=(\log x)^{1/3}/[\log\log x]^{2/3}\) 仅在充分大 \(x\) 使用。由磁化率定价的真实转移谱在 \(\chi^{-1/2}\exp[-aJ(\chi)]\) 以上的份额至多 \(C\exp[-bJ(\chi)]\)。在冷侧零场还得到 \(\chi(t,0)\le Ct^{-2}\exp[-cJ(1/t)]\)。
* 在零场锐长度以内，原模型的截断空间和满足 \(s_{\beta,r}\ge c r^{4/3}\exp[c'J(r)]\)。临界时适用全部大整数半径。这将伸缩红外上界也变成实际二点与磁化率的下界修正。
* 对 \(q(r)=G(re_1)=r^{-p}\ell(r)\)、\(1\le p\le3/2\)、\(\ell\) 正慢变的分支，若所有方差归一磁化切向高斯，则真实均匀场 \(h_R=(R^3s_R)^{-1/2}\) 已满足 \(R^3\Pi(h_R)\to\infty\)、\(m(h_R)/\sqrt{s_R/R^3}\to\infty\)。其中 \(m(h)=\langle\sigma_0\rangle_{0,h}\)、\(\Pi(h)=\int_0^h m(a)\,da\)。下文给出以固定原磁化的四阶缺口定价的发散率，以及对 \(m'(h)\) 本身的下界。所有场与二点各在固定格点参数上先取热力学极限。

## 近临界磁谱的尺度

已有的原格伸缩红外上界给 \(s_r\le C r^2e^{-cJ(r)}\)、\(G(x)\le C(1+|x|)^{-1}e^{-cJ(|x|)}\) 于大半径。下述估计只用到 \(J(x^a)\asymp_a J(x)\) 对每个固定 \(a>0\) 成立，且 \(J(x)=o(\log x)\)。[伸缩红外界及端点对数改进](stretched-infrared-bound.md)

由 GHS 与 GKS 有 \(0\le\tau_{t,h}(x)\le G(x)\)。写

\[
 \xi_2^2=\frac{\sum_x |x|_2^2\,\tau_{t,h}(x)}{6\chi}.
\]

在按 \(\tau_{t,h}/\chi\) 抽取的位移律中，以 \(4\xi_2\) 为半径的立方体含至少一半质量。故 \(\chi\le2s_{\lceil4\xi_2\rceil}\le C\xi_2^2 e^{-cJ(\xi_2)}\) 于大 \(\chi\)。先由粗界知 \(\xi_2\ge c\sqrt\chi\)，再代回 \(J\) 即得

\[
 \xi_2\ge c\sqrt\chi\,e^{c'J(\chi)}. \tag{1}
\]

对谱份额，记 \(S_{t,h}(k)=\sum_x e^{ikx_3}\tau_{t,h}(x)\)，令 \(\mathbb P_{t,h}(dE)\) 为原转移零横动量的自旋谱乘 \(\coth(E/2)/\chi\) 所得概率。原格正转移给

\[
 S_{t,h}(k)/\chi
  =\int\frac{\cosh E-1}{\cosh E-\cos k}\,d\mathbb P_{t,h}(E).
\]

非零频率的统一上界 \(S_{t,h}(1/r)\le Cs_r\) 可沿用正场轴的原格证明。具体地，在半径 \(Cr\) 内由 \(\tau_{t,h}\le G\) 付 \(Cs_r\)。在半径 \(l\ge r\) 的每一二进壳，沿坐标或面对角适当的反射法向分部 \(j>2\) 次，用正转移乘子 \(z^{c l}(1-z)^j\) 和两个对角反射范数，使该壳至多 \(C_j l^3 q(\lfloor c'l\rfloor)(l/r)^{-j}\)。每个对角范数的平方都由 \(\tau_{t,h}\le G\) 和临界 MMS 上盖。滑动红外给该壳至多 \(C_j s_r(l/r)^{2-j}\)。齐次降温保持相同格反射，所有常数可与 \(t,h\) 无关。固定单相参数时指数聚类保证原 Fourier 和的识别。[原格 Fourier 壳界及磁化率谱式 (4)、(6)](field-scale-orbit.md)

在 \(E\ge1/r\) 处谱乘子有统一正下界。取 \(r=\lfloor\sqrt\chi\,e^{aJ(\chi)}\rfloor\)，用 \(s_r/\chi\le C e^{2aJ(\chi)-cJ(r)}\)，固定充分小的 \(a>0\)，再调整取整及门槛中的常数，可得某 \(a,b>0\) 满足

\[
 \mathbb P_{t,h}\{E\ge\chi^{-1/2}e^{-aJ(\chi)}\}
          \le C e^{-bJ(\chi)}. \tag{2}
\]

这也控制该谱下缘。对立方对称的模型，(1) 本身已给出同量级的下缘上界，因为由上式谱表示有 \(\xi_2^2=\int[2(\cosh E-1)]^{-1}\,d\mathbb P_{t,h}(E)\)。式 (2) 进一步控制整段谱的权重。此处 \(\chi\) 为同一正场或同一冷侧态的真实截断磁化率。

## 冷侧热微分

在 \(h=0,\ t>0\) 置 \(B(t)=\sum_xG_{\beta_c-t}(x)^2\)。取 \(r=\lfloor\sqrt{\chi(t,0)}\rfloor\)。在 \(|x|\le r\) 中，\(|x|\le\sqrt r\) 部分由粗红外至多 \(C\sqrt r\)，剩余部分的壳和至多 \(C r e^{-cJ(r)}\)。在 \(|x|>r\) 中，只给一个二点因子用临界上包络，另一个因子总和为 \(\chi(t,0)\)。因此

\[
 B(t)\le C\sqrt{\chi(t,0)}\,e^{-cJ(\chi(t,0))}.
\]

令 \(y(t)=1/\chi(t,0)\)。Ising 的 Aizenman–Fernández 微分不等式给 \(y'(t)\ge c/(1+B(t))\)，故

\[
  t\le C\int_0^{y(t)}z^{-1/2}e^{-cJ(1/z)}\,dz
       \le C\sqrt{y(t)}\,e^{-cJ(1/y(t))}.
\]

最后用 \(\chi(t,0)\ge c/t\) 将右端指数换成 \(J(1/t)\)。从 (1) 同时得到

\[
 \chi(t,0)\le C t^{-2}e^{-cJ(1/t)},\qquad
 \xi_2(t,0)\ge c t^{-1/2}e^{c'J(1/t)}. \tag{3}
\]

这些加强可与已证 \(t\chi(t,0)\to\infty\) 同时成立。[Aizenman–Fernández，附录 (A.4)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf) · [原格两电流对 \(t\chi(t,0)\) 的下界](current-ergodic-intersection.md)

## 锐长度以内的二点下界

保持零场，写 \(q_\beta(r)=G_\beta(re_1)\)、\(s=s_{\beta,r}=\sum_{|x|_\infty\le r}G_\beta(x)\)。对 \(\beta\) 在临界附近及 \(r\le c_0L(\beta)\)，Duminil-Copin–Panis 给出

\[
 q_\beta(r)\ge\frac{c}{s_{\beta,4r}+r\sum_{j\le4r}(j+2)q_\beta(j)} .
\]

可取阈值 \(1/4\) 的 Simon–Lieb 锐长度，临界时置 \(L=\infty\)。MMS 给 \(\sum_{j\le4r}j^2q_\beta(j)\le C s_{\beta,4r}\le C's\)。例如在每个相应立方壳中，内缩固定倍数的体积可以用 \(q_\beta(\|x\|_1)\) 从下估，外壳则用 \(q_\beta(\|x\|_\infty)\) 从上估。将粗红外 \(q_\beta(j)\le C/(1+j)\) 先代入点态下界得 \(q_\beta(r)\ge c/r^2\)，从而在略缩小的锐长度范围内有 \(s\ge c r\)。因此 \(J(s)\asymp J(r)\)。

取 \(a=\lceil\sqrt{s}\exp[\epsilon J(s)]\rceil\)，其中 \(\epsilon>0\) 固定且充分小。在 \(j\le a\) 的径向和中，\(j\le\sqrt a\) 只花 \(C\sqrt a\)，其余由临界伸缩包络至多花 \(C a\exp[-cJ(a)]\)。由于 \(J(a)\asymp J(s)\)，合计至多 \(C\sqrt{s}\exp[-c'J(s)]\)。在 \(a<j\le4r\) 的项以 \(C a^{-1}\sum j^2q_\beta(j)\le C s/a\) 上盖。因此径向和至多 \(C\sqrt{s}e^{-c'J(r)}\)。另一项 \(s_{\beta,4r}\le Cs\) 也至多 \(C r\sqrt{s}e^{-c''J(r)}\)，这里用的是 \(s\le s_r\le C r^2e^{-cJ(r)}\)。得到

\[
 q_\beta(r)\ge \frac{c e^{c'J(r)}}{r\sqrt{s_{\beta,r}}},\qquad
 s_{\beta,r}\ge c r^{4/3}e^{c'J(r)}
 \qquad(r_0\le r\le c_1 L(\beta)). \tag{4a}
\]

第二式用 \(s_{\beta,r}\ge c r^3q_\beta(r)\)，调整指数系数即可。取 \(r\asymp L(\beta)\) 且位于所允许的范围，由 \(s_{\beta,r}\le\chi(t,0)\) 和 (3) 得 \(L(\beta_c-t)\le C t^{-3/2}e^{-cJ(1/t)}\)。反向，在半径 \(O(L)\) 的见证集用一次 Simon–Lieb，求和给 \(\chi(t,0)\le s_{\beta,CL}+\chi(t,0)/4\)。伸缩红外随即给 \(L(\beta_c-t)\ge c\sqrt{\chi(t,0)}e^{c'J(\chi(t,0))}\)。这些是原模型锐长度的两侧预算，仍容许纯幂或更快衰减的 Coulomb 振幅。[Duminil-Copin–Panis，定理 1.3 与注 2.6](https://arxiv.org/html/2404.05700v2) · [原格已有的临界 \(s_r/r^{4/3}\) 发散](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md)

## 以实际零场四阶缺口给等温线定价

选一个固定 \(0\le f\le1\) 的非零光滑紧支撑体源，写 \(S_n=\sum_x f(x/n)\sigma_x\)、\(V_n=\operatorname{Var}_{0,0}S_n\asymp n^3s_n\)，以及

\[
 d_n=-\kappa_{4,0,0}(S_n)/V_n^2,\qquad D(r)=\sup_{n\ge r}d_n,
 \qquad v_r=\sqrt{s_r/r^3}.
\]

所有磁化切向若高斯，则 \(D(r)\downarrow0\)，由紧性、混合矩传递和固定探针方差比较得到。现设 \(q(r)=r^{-p}\ell(r)\) 如上，则 \(s_r\asymp r^{3-p}\ell(r)\)，因为 MMS 将立方体求和夹在固定倍数的径向幂和之间。对任意固定 \(0<\eta<3-p\)，在 \(L\ge1\)、\(r\) 足够大时有

\[
 c_\eta L^{3-p-\eta}\le s_{\lfloor Lr\rfloor}/s_r
                      \le C_\eta L^{3-p+\eta}. \tag{4}
\]

若两点只有两侧常数倍的纯幂界 \(q(r)\asymp r^{-p}\)，亦可用 (4) 并取 \(\eta=0\)。这一纯幂版本无需比值极限。[体源方差比较](free-cylinder-variance.md)

由有限非负磁化的 Lee–Yang 乘积有 \(\log E e^{hS_n}\ge h^2V_n/2-h^4d_nV_n^2/24\)。另一侧，只在该有限源加场的均值由齐次 \(h\) 磁场上盖，将场强从零积分到 \(h\) 给 \(\log E e^{hS_n}\le (\sum_x f(x/n))\Pi(h)\le C n^3\Pi(h)\)。取 \(h=h_r=(r^3s_r)^{-1/2}\)、\(n=\lfloor Lr\rfloor\)。当 \(D(r)\) 充分小时，令 \(L=c_\eta D(r)^{-1/(6-p+\eta)}\)，常数取到 \(d_n h_r^2V_n\le 6\)。于是

\[
 \boxed{\quad \frac{m(h_r)}{v_r}\ \ge\ r^3\Pi(h_r)
 \ \ge\ c_\eta D(r)^{-(3-p-\eta)/(6-p+\eta)} .\quad} \tag{5}
\]

第一步是 \(h\,m(h)\ge\Pi(h)\)，第二步保留正的二次项并用 (4) 的下界。(5) 直接在零场方差选择的 \(h_r\) 上给真实均匀等温线和压强以增长率。它可取全部充分大整数半径，允许较快衰减的正慢变 Coulomb 振幅。先前在**压强本身的记录场**获得过四阶缺口与归一化方差之间的幂次联系。[有限源 Lee–Yang 压强界 LY3](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-scaling.md) · [压强记录上的结果 PB1–PB4](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/pressure-binder.md)

还可估计斜率。若 \(m(h)\le v_r\)，用已有的原正场方差损失不等式，在 \(n=\lfloor Lr\rfloor\) 有

\[
 \left(1-\frac{\operatorname{Var}_{0,h}S_n}{V_n}\right)^3
       \le C\,d_n\,\frac{m(h)^2}{v_n^2}
       \le C_\eta D(r)\,L^{p+\eta}.
\]

现在取 \(L=c'_\eta D(r)^{-1/(p+\eta)}\)，使 \(\operatorname{Var}_{0,h}S_n\ge V_n/2\)。该正场方差至多 \(C n^3\chi(0,h)\)，于是

\[
 \boxed{\quad \frac{m'(h)}{s_r}
 \ge c_\eta D(r)^{-(3-p-\eta)/(p+\eta)}
 \quad\text{当 }m(h)\le v_r .\quad} \tag{6}
\]

这是对齐次微分磁化率的下界。分母 \(D(r)\) 取全部较大尺度，来自实际使用的放大观测区域。此前在固定宽度比或固定频率的半响应场，已获得 \(m(h)\le K v_r\) 时 \(\chi(0,h)/s_r\to\infty\) 的判据。[方差损失式 (1)](centered-ghost-window.md) · [磁谱半响应场 (10)–(11)](field-scale-orbit.md)

在纯幂情形 \(q(r)\asymp r^{-p}\)，取 \(r=\lfloor c\,m(h)^{-2/p}\rfloor\) 使 \(m(h)\le v_r\)，在 (6) 取 \(\eta=0\)。用 \(h m'(h)\le m(h)\)，得到对**全部**充分小 \(h>0\) 的幅度界

\[
 \frac{m(h)}{h^{p/(6-p)}}
       \ge c_pD(\lfloor c\,m(h)^{-2/p}\rfloor)^{-(3-p)/(6-p)}. \tag{7}
\]

所以纯幂二点与幅度有界的匹配磁等温线足以排除所有切向高斯。Newman 的细化 Buckingham–Gunton 定理已有匹配幅度时的非高斯结论。(5)–(7) 的新增定量内容是原模型四阶量对齐次等温线、压强及微分磁化率的逐尺度限制。[Newman，*Critical point inequalities and scaling limits*](https://link.springer.com/article/10.1007/BF01197334)

## 热微分逆推的缺口

在 \(\beta<\beta_c,\ h=0\)，记 \(u_4^{\rm sum}\) 为三个自由顶点在全格求和的四阶累积量。Fernández–Fröhlich–Sokal 的 Ising 稀释不等式给

\[
 -u_4^{\rm sum}\ \ge\
 \frac{(\beta\,\partial_\beta\chi)^2}
      {48|J|^2B+2\chi^{-2}\beta\,\partial_\beta\chi} .
\]

这是冷侧未归一化的全空间量。将热导数除以 \(\chi^2\) 后，该比例在本原模型趋零。把此量换成有正下界的常数会丢掉实际的热响应抑制。四维高斯极限定理及有限 bubble 强制经典热指数的定理都没有给出从三维方差归一高斯性到经典二点幅度的反向估计。[Fernández–Fröhlich–Sokal 原始稀释估计 (12.115)–(12.119)](https://webspace.science.uu.nl/~ferna107/papers/root.pdf) · [原固定根接通与冷侧热导数](current-ergodic-intersection.md) · [Aizenman–Duminil-Copin，四维定理 1.2](https://arxiv.org/html/1912.07973v4)

当 \(1<p<3/2\) 且两点满足纯幂两侧界时，(7) 允许 \(m(h)=h^{p/(6-p)}\) 乘发散的慢变因子。对 \(9/7<p<3/2\)，原模型现有 \(m(h)\le C h^{(7p-9)/(9(p-1))}\) 的包络指数严格小于 \(p/(6-p)\)，仍容许该情形。对靠 Coulomb 的较快慢变振幅，(5) 要求磁量超过其同一原方差提供的刻度，热长度也可继续超过 (1) 的下界。尚无同一原尺度上的反向等温线或谱下界来导出矛盾。[现有均匀场上界 (5)](critical-field-alternative.md)
