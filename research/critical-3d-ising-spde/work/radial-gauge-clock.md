# 匹配随机键后验的热浴慢谱

2026-11-30，作者推导。将临界 Ising 的每份键积独立送入具有额外符号对称性的匹配仪器。在给定报告后，所有自旋仍各以率一按真正后验更新。此热浴的普通磁化及相对于植入自旋的磁化，在所有正质量的 resolvent 中均比原纯热浴慢一个体积一致的严格因子。对严格尺度记录，两个磁化可以在同一份现场、同一条轨迹上同时保留到扩散时间。对题定的整枚磁化，普通与相对磁化平方之差在给定现场扣去热均值后，仍在 \(C/R^2\) 以下具有固定正的平均热谱质量。原磁化平方的涨落因此有一部分必须由真正的热运动承担。

## 固定现场的真实时钟

设 \(\Lambda\) 为连通的有限自由格盒，零场纯自旋律为 \(\mu_\beta\)。用 \(\tau\) 表示被测量的原自旋，\(K=(K_e)\) 表示后验的真实键耦合。每条键有对称的概率测度 \(\nu(dK)=P(dK\mid\tau_i\tau_j=-1)\)，正键积时的密度为 \(e^{2K-2\beta}\nu(dK)\)。具体的有界仪器可取 \(K=\pm k\)、\(\cosh(2k)=e^{2\beta}\)，在负键积下各半。给定 \(K\)，\(\tau\) 与另一条独立平稳热浴的初态均服从零场 \(\mu_K(\sigma)\propto\exp(\sum_e K_e\sigma_i\sigma_j)\)。热浴正生成元记为 \(H_K=\sum_i(1-P_{i,K})\)。普通读数为 \(f(\sigma(t))\)，相对读数为 \(f(\tau\sigma(t))\)。[Wiese–Das–Nahum 的匹配条件及二元例，式 (29)–(33)](https://arxiv.org/html/2604.23346v2#S2.SS5)

以下使用一个对真实动态读数有用的条件独立性。选取 \(K\) 在格点规范变换 \(K_{ij}\mapsto g_i g_jK_{ij}\) 下所属轨道的一个代表 \(J\)。已知轨道后可抽相互独立的 \(g,h\sim\mu_J\)，另以 \(\mu_J\) 独立启动热浴 \(x(t)\)，得到

\[
 K_{ij}=g_i g_j J_{ij},\qquad
     \tau_i=g_i h_i,\qquad \sigma_i(t)=g_i x_i(t),\qquad
      \tau_i\sigma_i(t)=h_i x_i(t).                                    \tag{1}
\]

确实，原联合权为 \(\prod_e\nu(dK_e)e^{\sum K_e}\exp(\sum K_e\tau_i\tau_j)\) 乘一个常数。轨道上对称底律的条件分布均匀，配分函数在轨道上恒定，余下的 \(e^{\sum K_e}\) 正给 \(g\) 的 Gibbs 权。可能的整体双计数不影响推前。热浴单点条件概率逐项随规范变换，故 (1) 沿整条演化成立。下文只用后验的实际单位时钟。特别地，在固定 \(J\) 后，普通和相对读数的**条件自谱**是两份独立同分布的模板函数，两份观测本身可共用同一条 \(x(t)\)。另有 \(E_K\langle\sigma_i\sigma_j\rangle_K^2=G_\Lambda(i,j)\)，因为相对场的单时边际是纯态。二元仪器的自由长方盒中，轨道由每张基本方片的四个键号乘积确定，沿生成树选规范后，每条剩余边由其闭路乘积给出。

## 后验热浴对纯热浴的严格降速

对任意实 \(f\in L^2(\mu_\beta)\)、\(q>0\)，二元仪器有体积一致的比较

\[
 E_K\langle f,(q+H_K)^{-1}f\rangle_K
  \ \ge\ \langle f,[q+(1-\delta_\beta)H_\beta]^{-1}f\rangle_\beta,
 \quad
 \delta_\beta=p_{\min}(1-p_{\min})(1-e^{-4\beta}),\qquad
 p_{\min}=(1+e^{12\beta})^{-1}.                                        \tag{2}
\]

这里 \(p_{\min}\) 是单站有限能量概率。相对读数在 \((K,\tau)\) 下先作热配对再平均，同样满足 (2)。当 \(f\) 为奇函数时，每份现场的热均值均为零，式 (2) 包含所有真实奇观测的自相关时间积分。一般 \(f\) 则保留其现场均值。

取任意硬自旋试探 \(u\)，在植入与资料的联合平衡律中计算其单站能量。固定 \(\sigma_{\ne i}\)，令 \(p=\mu_\beta(\sigma_i=+1\mid\sigma_{\ne i})\in[p_{\min},1-p_{\min}]\)。真实热方差项为 \(E[p_K(1-p_K)\mid\sigma_{\ne i}]\,(u_+-u_-)^2\)，其中 \(p_K=\mu_K(\sigma_i=+1\mid\sigma_{\ne i})\)。仅给出一条关联边的 \(K_e\) 时，在 \(\sigma_i=\pm1\) 两种条件下，事件 \(K_e>0\) 的概率之差的绝对值为 \(d=\tfrac12\sqrt{1-e^{-4\beta}}\)。回归到该事件的指示，解释的方差至少为 \(4p^2(1-p)^2d^2\)，因指示量方差至多四分之一。给出全部资料只会继续减少残差。因而

\[
 E_K\mathcal E_K(u)\le(1-\delta_\beta)\mathcal E_\beta(u).
\]

在左侧 resolvent 的变分式中仅试不读 \(K\) 的 \(u\)，其线性配对及平方范数在联合平均后都是原纯态的相同量，便得到 (2)。对每一非平凡匹配仪器，改用区分两种键积的一枚事件也有正的速度改进，常数按该事件的概率差调整。对纯单点无边图，去掉严格因子即可。

写 \(\Delta_\beta(t;f)=\langle f,(1-e^{-tH_\beta})f\rangle_\beta\)，后验半均方增量同样定义。用 \(x/(1+x)\le1-e^{-x}\le2x/(1+x)\) 转回确定时刻有

\[
                E_K\Delta_K(t;f)\le2\Delta_\beta((1-\delta_\beta)t;f).
                                                                         \tag{3}
\]

这项单向比较不要求随机键为铁磁。它使纯态中任意指定的慢可观测量保持到后验真实热浴。

## 普通磁化与相对植入磁化的共同弛豫

令 \(Y=\sum_i a_i\sigma_i\) 为固定非负体探针的方差一磁化，\(Y_g(x)=\sum a_i g_i x_i\)，\(Y_h(x)\) 同理。采用三维严格记录 \(p_{\rm c}=\liminf_{n\to\infty}[-\log G(ne_1)]/\log n<3/2\)，在 \(p_{\rm c}<p'<3/2\) 的记录上写 \(h_L=\chi_L/L^3\)。探针尺度 \(L\) 的内部满足 \(G(z)\le C h_L[L/(1+|z|)]^{p'}\) 及固定内窗上的同阶下界。可用包含探针的充分大自由盒，也可用边长为足够大固定倍数 \(L\) 的自由盒并按它自身的方差归一。严格记录的有限盒磁腿下界保证两种方差可比。对需要高斯化的结论，使用该盒自身的 \(D=3-EY^4\)。原无限体 \(D_L\to0\) 时，定倍自由盒的缺口也趋零，由归一化可比和零场负四点的域单调性得到。[严格记录及固定比例自由盒的下界](block-entropy.md) · [原等时四点的有限域比较](dynamic-wick-square.md)

对任意 \(0<\kappa<3-p'\)，有

\[
 E\big|Y_g(x(t))-Y_g(x(0))\big|^2+
 E\big|Y_h(x(t))-Y_h(x(0))\big|^2
       \le C_\kappa\left(\frac{\sqrt{1+t}}L\right)^\kappa ,
                        \qquad 0\le t\le L^2 .                           \tag{4}
\]

由 (3) 只需计算纯时钟。把支撑划成边长 \(\ell\) 的小块，读数 \(Y_B\) 的纯方差由二点包络至多为 \(C(\ell/L)^{6-p'}\)。相邻的小块对在 \(\langle Y,(1-P_t)Y\rangle\) 中合计至多为 \(C(\ell/L)^{3-p'}\)。远块对使用局域可逆热浴的 Chebyshev 延时，合计至多为 \(L^{C}e^{-c\ell}+C(L/\ell)^{p'}e^{-c\ell^2/(1+t)}\)，因为延时项的系数是两枚块读数的 \(L^2\) 范数积。取 \(\ell=\lceil L(\sqrt{1+t}/L)^{\kappa/(3-p')}\rceil\)。这一步只在原纯态作空间分块，再用 (1) 同时传给两份观测。[分格后的可逆半群延时](release-reversal.md) · [纯热浴的传播不等式](low-frequency-response.md)

固定任意 \(A>0\)，用有界奇函数 \(F(y)=\max(-1,\min(1,y))\) 观测两份磁化。纯态 \(EY^2=1,EY^4\le3\)，故 \(EF(Y)^2\ge c>0\)。由 (4) 的 Lipschitz 比较，某个固定 \(a>0\) 仍有 \(E\langle F(Y_g),e^{-aL^2H_J}F(Y_g)\rangle_J\ge c/2\)。直接积分的正谱测度经 Jensen 延至 \(A L^2\)，平均自相关至少是 \(c(A)>0\)。由于自相关在 \([0,1]\)，它以固定正概率超过 \(c(A)/2\)。给定轨道 \(J\)，两份模板的此事件条件独立，故同一 \((K,\tau)\) 中两份真实自相关同时超过该阈值的概率至少是单份概率的平方。任意固定数目独立模板也有相应幂次下界。

若 \(D_L\to0\)，普通和相对磁化各自的整个单时律均趋于 \(N(0,1)\)，零场 Lee–Yang 与偶矩上界亦给所有固定矩的收敛。令 \(B_g=\operatorname{sgn}Y_g\)，平手取零。对每个 \(\epsilon>0\)，存在 \(c_\epsilon>0\)，在所有充分大记录上，以至少 \(1-\epsilon\) 的 \((K,\tau)\) 概率，

\[
 \min_{s\in\{g,h\}}\ \inf_{0\le t\le c_\epsilon L^2}
                   \langle B_s,e^{-tH_J} B_s\rangle_J\ge1-\epsilon .    \tag{5}
\]

先以高斯小球概率使 \(P(|Y|\le b)\) 很小，再由 (4) 使 \(P(|Y(t)-Y(0)|>b)\) 很小，便控制两次符号不同的概率。对其条件平均使用 Markov 不等式及两模板并集，给同一个时刻的结论，正自伴性令自相关在时长上单调。故每个确定 \(t_L=o(L^2)\) 时两份符号自相关同时依概率趋一。用 \(1+B_s\) 作给定现场的初态密度，其相对平衡密度至多二，末时在 \(B_s\) 上的均值正是 (5) 的自相关。因此在 (5) 窗口中，两种具体初态与平衡的 TV 距离各至少为 \((1-\epsilon)/2\)。相同论证把 (5) 用谱 Jensen 延至任给固定 \(A L^2\)，阈值换成依赖 \(A,\epsilon\) 的严格正数。这里比较的是预定时刻的真实读数和混合距离。

## 纯四点在偶慢谱与方片挫折中的分配

在一个固定 \(J\) 上写

\[
 \begin{split}
 W(g,x)&=Y_g(x)^2,\qquad S_J=E_{g,x} W(g,x),\\
 u(g)&=E_xW(g,x)-S_J,\qquad
 V(g,x)=W(g,x)-S_J-u(g)-u(x).
 \end{split}
\]

两枚模板均服从 \(\mu_J\)。\(W\) 关于两者交换对称，\(V\) 关于任一坐标积分均为零。这给独立变量上的正交分解。记 \(W_g^\circ(x)=W(g,x)-E_xW(g,x)\)。对 \(P=e^{-tH_J}\) 或实际谱投影 \(P={\bf1}_{(0,\lambda]}(H_J)\)，定义普通平方自配对和普通与相对平方的真正交叉配对

\[
 A(P)=E_{J,g}\langle W_g^\circ,PW_g^\circ\rangle_J,\qquad
 C(P)=E_{J,g,h}\langle W_g^\circ,PW_h^\circ\rangle_J .
\]

它们都先在同一固定现场运行同一条热轨迹，且两枚平方各自去掉该现场的热均值。等时多副本还给出三角与四边环的高阶张量分解。[等时副本环恒等式](radial-replica-tensor.md)独立积分给

\[
 \begin{split}
 C(P)&=E_J\langle u,Pu\rangle_J\ge0,\\
 A(P)-C(P)&=E_{J,g}\langle V(g,\cdot),P V(g,\cdot)\rangle_J\ge0,\\
                2-D&=\operatorname{Var}_J S_J+A(1)+C(1).
 \end{split}                                                            \tag{6}
\]

最后一式用 \(E Y^4-1=2-D\)。虽有负随机键和不同模板，每个真实偶频带的交叉配对在上述平均后是非负谱测度。

令 \(T_L=L^2/\omega_L\)、\(\lambda_L=\omega_L/L^2\)，其中 \(\omega_L\to\infty,\ \omega_L=o(L^2)\) 可任意缓慢。令 \(P_L={\bf1}_{(0,\lambda_L]}(H_J)\)。由 (4)，\(E|Y_g(x(T_L))-Y_g(x(0))|^2=o(1)\)。等时纯偶矩一致有界，Hölder 及 \(L^2,L^8\) 插值亦给平方读数的均方增量 \(o(1)\)。因 \(1-e^{-T_L\lambda}\ge 1-e^{-1}\) 于 \(\lambda>\lambda_L\)，有 \(A(1)-A(P_L)=o(1)\)。交叉量的误差夹在零和同一误差之间，从而

\[
           2-D=\operatorname{Var}_J S_J+A(P_L)+C(P_L)+o(1).           \tag{7}
\]

同一式可用整段物理时滞 \(t_L=o(L^2)\) 的 \(P=e^{-t_LH_J}\)。若在一条 \(D\to0\) 的子列上 \(\operatorname{Var}_J S_J\le2-\epsilon\)，便有 \(A(P_L)\ge\epsilon/2-o(1)\)，这是真正的热平方涨落在低正频的质量。由于纯八阶矩有界，也以固定正现场概率有正的低频热质量。

还可让相对自旋的两个因子都真正运动。给定同一份 \(K\)，以独立热浴驱动两份平稳副本，读取其逐站乘积的磁化平方，减去本现场的共同热均值 \(S_J=\sum_{ij}a_i a_j\langle\sigma_i\sigma_j\rangle_K^2\)。记此读数在时滞 \(t\) 的退火热自相关为 \(M(t)\)，\(P=e^{-tH_J}\)。有

\[
 \frac{[A(P)-C(P)]^2}{A(1)-C(1)}
       \le M(t)-2C(P)
       =E_J\langle V,(P\otimes P)V\rangle
       \le A(P)-C(P).                                                   \tag{8}
\]

两份都运动时的条件生成元是两枚原热浴之和，插入正交分解便得等式。右界用 \(P\otimes P\preceq I\otimes P\)。对左界，把 \(V(g,x)\) 视为 \(L^2(\mu_J)\) 上的正半定核 \(T\)，它是居中的 \(\sqrt{a_i a_j}\,g_i g_j\) 特征的 Gram 核。于是单运动项为 \({\rm tr}(PT^2)\)，双运动项为 \({\rm tr}(TPTP)\)。对 \(T^{1/2}PT^{1/2}\) 与 \(T\) 用 Hilbert–Schmidt Cauchy–Schwarz，再对轨道平均，得到左界。分母为零时退化项恒为零。

## 整枚磁化平方必有的热偶频率

对题定有正平台的固定非负磁源 \(a\)，在所有充分大尺度及充分大自由盒中，

\[
 E_K{\rm Var}_{\mu_K}(Y^2)\ \ge\ A(1)-C(1)\ \ge c_\varphi>0 .
                                                                         \tag{8a}
\]

对严格记录取 \(L\) 为探针尺度。存在与记录无关的 \(\lambda_0,c_\varphi'>0\)，使

\[
 \begin{split}
 A({\bf1}_{(0,\lambda_0/L^2]})-C({\bf1}_{(0,\lambda_0/L^2]})
                         &\ge c_\varphi',\\
 \tfrac12 E_{K,\tau}\!\left\langle
       Q^\circ,e^{-uL^2H_K}Q^\circ\right\rangle_K
                         &\ge c_\varphi'e^{-u\lambda_0}
                                      \qquad(u\ge0),\\
 Q(\sigma)&=Y(\sigma)^2-Y(\tau\sigma)^2,\quad
 Q^\circ=Q-\langle Q\rangle_K .
 \end{split}                                                            \tag{8b}
\]

这里整枚磁源从头至尾固定，额外的局部探针只用于证明。正频投影均取各自实际有限自由盒的生成元。等时的 \(E_K{\rm Var}_{\mu_K}(Y^2)\ge c_\varphi\) 也适用于无限态的全部键报告。确实只给有限枚报告会增大均方误差，可先对这些固定报告令自由盒穷竭，再用条件期望的 \(L^2\) 鞅极限增加报告至全格。取 \(0\le b_i,c_i\le a_i\) 为两个小正子源，定义 \(X=Y_b,Z=Y_c\)。可取两枚边长 \(\delta L\)、相隔 \(c_0 L\) 的正平台小立方，使

\[
                   E_{\mu_\beta}[(XZ)_-^2]\ge c_1>0 .                  \tag{8c}
\]

具体地，纯 GKS 给 \(E X^2Z^2\ge(EX^2)(EZ^2)\)，纯八阶配对给 \(E|XZ|^4\le105(EX^2)^2(EZ^2)^2\)。插值得 \(E|XZ|\ge\sqrt{EX^2 EZ^2}/\sqrt{105}\)。定倍二点与滑动红外比较给归一化子源方差 \(\gtrsim\delta^5\)，其相关系数至多 \(C\delta\)。固定足够小的 \(\delta\)，由 \(2(XZ)_-=|XZ|-XZ\) 即得 (8c)。在任一固定 \(L\) 可先穷竭自由盒。严格记录上也能在固定足够大倍数的自由盒中使用，子盒各自的有限盒方差下界由自由域比较取得，而跨盒二点用全格上界。必要时先固定两枚小窗的宽度比例，再固定外盒余量。[两个原磁源的反号下界，式 (3)–(4)](radial-bond-information.md)

对每一轨道 \(J\)，引入有限实向量 \(v_{ij}(g)=\sqrt{b_i c_j}\,g_i g_j\)。令 \(m=E_g v(g)\)、\(B={\rm Cov}_g(v)\succeq0\)。由 (1)，

\[
 W_{bc}(g,x)=X(gx)Z(gx)=\langle v(g),v(x)\rangle,\qquad
 S_{bc}=E_{g,x}W_{bc}=\|m\|^2\ge0 .
\]

其退火分布正是两个原纯磁化的乘积。故 \(E\,{\rm Var}_{g,x\mid J}W_{bc}\ge E[(W_{bc})_-^2]\ge c_1\)。独立模板给
\({\rm Var}_{g,x\mid J}W_{bc}=2m^\mathsf T Bm+{\rm tr}(B^2)\)，而 \(m^\mathsf T Bm\le S_{bc}\sqrt{{\rm tr}(B^2)}\)。由 Jensen 与纯四阶矩，\(E S_{bc}^2\) 一致有界。于是 \(c_1\le C\sqrt{E\,{\rm tr}(B^2)}+E\,{\rm tr}(B^2)\)，迫使 \(E\,{\rm tr}(B^2)\ge c_2>0\)。逐项展开

\[
 {\rm tr}(B^2)=\sum_{ij,kl} b_i c_j b_k c_l
        {\rm Cov}_{\mu_J}(g_i g_j,g_k g_l)^2
 \le\sum_{ij,kl} a_i a_j a_k a_l
        {\rm Cov}_{\mu_J}(g_i g_j,g_k g_l)^2
       = E_{g,x\mid J}V(g,x)^2 .                                      \tag{8d}
\]

最右的 \(V\) 恰是 (6) 中整枚磁化平方去掉两个单模板分量后的函数。这个逐项比较对任意挫折 \(J\) 都成立。由 (6) 遂得 (8a)。在严格记录上再将 (4) 用于时间 \(t=\varepsilon L^2\) 并插值到平方，先固定充分小的 \(\varepsilon>0\)，使全部平方读数的平均半均方增量小于 \(c_2(1-e^{-1})/2\)。取 \(\lambda_0=1/\varepsilon\)，(6) 的正性及高频耗散将 \(V\) 的至少一半质量留在 \((0,\lambda_0/L^2]\)。两模板独立，差读数的半自谱正是 \(A-C\)。这证明 (8b)。纯八阶矩也给该低频权的一致二阶矩，故在固定正现场概率上，普通与相对磁化平方的真实差在同样频带具有固定正热权。两种平方的和与差的退火谱矩阵分别有本征值 \(A+C,A-C\)，两者均有统一下界。

由 (8) 及 \(A(1)-C(1)\le E Y^4\le3\)，两份都运动时 \(M(uL^2)-2C(e^{-uL^2H_J})\) 至少为 \(c_\varphi'^2 e^{-2u\lambda_0}/3\)。即使没有严格记录，也可将 (8b) 中的 \(L^2\) 改成 \(\chi_L\) 用于全部充分大尺度，采用无限纯态归一或先取充分大自由盒。确实一次更新对 \(Y\) 的改变量至多 \(2|a_i|\)，纯等时固定阶矩给 \(E\mathcal E_K(Y^2)\le\mathcal E_\beta(Y^2)\le C\sum_i a_i^2\le C/\chi_L\)。相同上界对 \(Y,H_3(Y)\) 也成立。用该能量直接截去 \(B/\chi_L\) 以上的频率再用 (8a)，便得全部尺度的结论。式 (7) 仍允许 \(D\to0\)，因为真实偶频率的正质量与 \(E Y^4\to3\) 可以并存。

## 无须四点假设的典型有限盒混合下界

对任意 \(\epsilon>0\)，在 \(p_{\rm c}<3/2\) 分支有一串真实自由立方边长 \(n\to\infty\)，其普通后验率一热浴满足

\[
        P_K\{t_{\rm mix}^K(1/4)\ge n^{2-\epsilon}\}\longrightarrow1 .  \tag{9}
\]

还可控制低频特征值的重数。具体地，选 \(p_{\rm c}<p'<3/2\) 的严格记录 \(L\)，取 \(n=\lfloor L^3\rfloor\)，任给 \(\epsilon'>0\) 和上述 \(\omega_L\)，有

\[
 P_K\!\left\{\#\{\text{奇扇区特征值 }\lambda\le\omega_L/L^2\}
                    \ge L^{\,3-2p'-\epsilon'}\right\}\longrightarrow1 .
                                                                         \tag{10}
\]

以下在本身边长 \(n\) 的有限自由盒测量全部键。取盒中央定比例区域，用边长 \(\asymp L\) 的 \(N\asymp(n/L)^3\) 个平移格块铺满。各块取正平台磁化 \(Y_j\)，按该有限纯盒自身方差归一，所以 \(E_{\mu_\beta}Y_j^2=1\)。每块都包含在有固定倍数余量的小自由盒中，全格二点上界与小自由盒的严格记录磁腿下界给其归一系数 \(\asymp (L^3\chi_L)^{-1/2}\)。这些比较及 (4) 的常数统一于全部格块与 \(n\)。

设 \(G(x)\le C_p(1+|x|)^{-p}\)，其中 \(p=1\) 总成立，\(p_{\rm c}>1\) 时还可取 \(1\le p<p_{\rm c}\)。纯四点 Lebowitz 不等式给 \(\operatorname{Cov}(Y_j^2,Y_k^2)\le 2(EY_jY_k)^2\)。当两块相距 \(r\ge C L\)，右侧至多 \(C h_L^{-2}r^{-2p}\)，因为每块系数总和至多 \(C h_L^{-1/2}\)。近块直接用纯四阶矩。若 \(p<3/2\)，对距离壳求和得

\[
 {\rm Var}_K\left(\frac1N\sum_j\langle Y_j^2\rangle_K\right)
 \le {\rm Var}_{\mu_\beta}\left(\frac1N\sum_jY_j^2\right)
 \le C_p\big[(L/n)^3+h_L^{-2}n^{-2p}\big].                            \tag{11}
\]

第一步是条件期望收缩，未对挫折现场使用正关联。写 \(\mathsf G_{jk}=\langle Y_j,Y_k\rangle_K\)，\(\mathsf G^{\rm low}_{jk}=\langle Y_j,{\bf1}_{(0,\lambda_L]}(H_K)Y_k\rangle_K\)。这些是真实奇扇区 Gram 矩阵，且 \(0\preceq\mathsf G^{\rm low}\preceq\mathsf G\)。由 (4) 的一致均方冻结，\(N^{-1}E\,{\rm tr}(\mathsf G-\mathsf G^{\rm low})=o(1)\)。当 \(n=L^{1+\alpha}+O(1)\) 及 \((1+\alpha)p>p'\) 时，\(h_L\ge c L^{-p'}\) 使 (11) 趋零，故

\[
                N^{-1}{\rm tr}\,\mathsf G^{\rm low}
                              \longrightarrow1\quad\hbox{于概率}.       \tag{12}
\]

至少有一个真实奇特征值落在 \((0,\omega_L/L^2]\)。最大模的相应本征函数给最坏初态 TV 下界 \(\tfrac12 e^{-t\omega_L/L^2}\)，所以 \(t_{\rm mix}^K(1/4)\ge(\log2)L^2/\omega_L\) 以趋一概率成立。对任意所给 \(\epsilon\) 先取足够小的 \(\alpha>0\) 使 \(2/(1+\alpha)>2-\epsilon\)，再把 \(p,p'\) 足够接近 \(p_{\rm c}\) 的两侧，\(p_{\rm c}=1\) 时用 \(p=1\)。取 \(\omega_L=\log L\) 即得 (9)。

为得到 (10)，还需要随机键下各块方向在热内积中的分离。匹配恒等式与三角不等式给
\(\|\mathsf G_{jk}\|_{L^2(K)}\le \sum_{x,y}a_x^ja_y^k\sqrt{G_\Lambda(x,y)}
\le C h_L^{-1}r^{-p/2}\) 于远块。近块一律由纯四阶矩控制。因此

\[
 \frac1{N^2}E\,{\rm tr}(\mathsf G^2)
                \le C_p\big[(L/n)^3+h_L^{-2}n^{-p}\big].              \tag{13}
\]

低频 Gram 的平方迹至多为同一值。取 \(n=L^3,p=1,h_L\ge cL^{-p'}\)，右侧 \(O(L^{2p'-3})\)。对平方迹用 Markov 不等式，再用
\(\operatorname{rank}(\mathsf G^{\rm low})\ge({\rm tr}\,\mathsf G^{\rm low})^2/{\rm tr}[(\mathsf G^{\rm low})^2]\)，结合 (12) 得 (10)。这些本征值来自许多真实磁化方向。式 (9) 与 (10) 在所选严格记录的有限盒成立，尚未给所有盒长的普适时间指数。式 (7) 中的轨道方差与热偶谱也尚未被同时约束到小于原高斯值。

## 模去整体翻号后仍有的慢混合

在 (9) 的同一自由立方中，只分辨 \(\{\sigma,-\sigma\}\) 两点轨道。单位热浴与整体翻号交换，从而在该商空间上仍是一条真正 Markov 链。其混合时间也满足

\[
 P_K\{t_{\rm mix}^{K,\mathrm{even}}(1/4)\ge n^{2-\epsilon}\}
                              \longrightarrow1 .                        \tag{14}
\]

为证明，在 (9) 使用的每个 \(L\) 格块中选 (8c) 的两个小源，记 \(U_j=X_j Z_j\)。常数可统一选取。对任意固定有界 Lipschitz 函数 \(f\) 作用于 \((X_j,Z_j)\)，改变一枚自旋对该函数的半振幅至多是该站点两个归一化系数之和乘 \({\rm Lip}(f)\)。在相隔 \(r\ge C L\) 的两个块，用纯态的关联不等式将任意这类函数的协方差绝对值上盖于
\(\sum_{x,y}{\rm osc}_x f_j\,{\rm osc}_y f_k\,G_\Lambda(x,y)\le C_f h_L^{-1}r^{-p}\)。
此处可直接把每个函数与其线性振幅包络相加和相减，得到两组单调函数，再用纯 FKG。相邻的块对用有界性支付。故 \(n=L^{1+\alpha}+O(1)\)、\((1+\alpha)p>p'\) 时，该空间平均的纯方差为 \(o(1)\)。把两个自变量都截到固定区间后，这适用于 \(U_j^2\) 和 \((U_j)_-^2\) 的截断。纯八阶以上矩一致有界，先取 \(L\to\infty\)、再撤去截断，给原变量的空间平均减去各自确定期望平均趋零于 \(L^1\)。[纯关联对坐标振幅的协方差界](filtered-force.md)

在匹配表示上，\(gx\) 具有同一个纯态边际。将刚得到的 \(L^1\) 结论条件到整份键轨道 \(J\)。利用 (8c) 及 \(EU_j^2\le C\)，遂有至少 \(1-o(1)\) 的轨道同时满足

\[
  \frac1N\sum_j E_{g,x\mid J}[(U_j)_-^2]\ge c_1/2,\qquad
  \frac1N\sum_j S_{bc,j}^2\le C+1 .
\]

在这样的单一轨道上，对 (8d) 前的 Gram 方差不等式按 \(j\) 平均。令 \(v=N^{-1}\sum_j{\rm tr}(B_j^2)\)，得到 \(c_1/2\le 2\sqrt{(C+1)v}+v\)。因此 \(N^{-1}\sum_jE_{g,x\mid J}V_j(g,x)^2\ge c_2'\)，这里的 \(V_j\) 用该完整格块的正磁源。按 (4) 和平方矩插值，上切至 \(P_L={\bf1}_{(0,\omega_L/L^2]}(H_J)\) 的平均损失，在轨道律中为 \(o(1)\)。这一损失非负，故典型轨道满足

\[
             \frac1N\sum_j E_{g\mid J}\|P_L V_j(g,\cdot)\|_{2,J}^2
                         \ge c_2'/2 .                                  \tag{15}
\]

所有保留函数关于运动自旋 \(x\) 都是偶的，并在 \(\mu_J\) 中严格中心化。(15) 迫使这份固定现场有一个正的偶扇区本征值至多 \(\omega_L/L^2\)。热浴谱及其整体翻号奇偶性均在轨道内保持。以相应商链本征函数作最坏初态检验，再用 (9) 的相同参数，即得 (14)。这个商链结论无须先假设原四点高斯化。

## 接近实际盒尺度的两种慢谱重数

轨道平均仍保留固定现场的全部特征值。利用这点可以改进 (10)、(14)。取固定 \(\alpha>0\)，\(n=\lfloor L^{1+\alpha}\rfloor\)，选定 \(p,p'\) 令 \(\gamma=(1+\alpha)p-p'>0\)。记 \(d_o,d_e\) 分别为同一份随机键上热浴在奇、偶扇区 \((0,\omega_L/L^2]\) 的特征值数，按重数计。对每个固定 \(\zeta>0\)，以趋一概率同时有

\[
 d_o\ge L^{\min(3\alpha,\gamma)-\zeta},\qquad
 d_e\ge L^{\min(3\alpha,2\gamma)-\zeta}.                               \tag{16}
\]

在固定轨道上把 \(L^2(\mu_J)\) 当作模板和运动自旋共同的空间，定义两个对称核 \(T_j^o(g,x)=Y_j(gx)\)、\(T_j^e(g,x)=V_j(g,x)\)。前者是向量 \((\sqrt{a_i^j}\,g_i)_i\) 的 Gram 核。后者是向量
\((\sqrt{a_i^ja_k^j}\,[g_i g_k-\langle g_i g_k\rangle_J])_{ik}\) 的 Gram 核。因此两者均为正半定算子，像空间分别属于奇扇区和中心偶扇区。对任一类记 \(\bar T=N^{-1}\sum_jT_j\)。有

\[
 \begin{split}
 E_J\,{\rm tr}[(\bar T^o)^2]
     &=E_{\mu_\beta}\left(\frac1N\sum_jY_j\right)^2
       \le C[(L/n)^3+h_L^{-1}n^{-p}],\\
 E_J\,{\rm tr}[(\bar T^e)^2]
     &\le{\rm Var}_{\mu_\beta}\left(\frac1N\sum_jY_j^2\right)
       \le C[(L/n)^3+h_L^{-2}n^{-2p}].
 \end{split}                                                            \tag{17}
\]

第一式因为 \(\bar T^o(g,x)\) 只有普通的纯磁化之和，远块间的纯二点至多 \(Ch_L^{-1}r^{-p}\)。第二式对所有 \(W_j\) 取平均后用 (6) 的正交分解，其中退化分量恰是 \(\bar T^e\)。原平方和的纯方差已有 (11)。

对相应奇偶扇区的 \(P_L\)，式 (12) 的证明在再条件到 \(J\) 后，与 (15) 一同给出
\(N^{-1}\sum_j{\rm tr}(P_L T_j^2)\ge c\) 以趋一轨道概率成立。奇扇区使用 (11) 的 \(L^2\) 收缩及高频损失的 \(L^1\) 上盖。于是无需固定一份模板去比较格块间的高次随机相关。由于归一源的纯态固定阶矩一致，\({\rm tr}[(T_j^o)^2]=E_{g,x\mid J}Y_j^2\)、\({\rm tr}[(T_j^e)^2]\le E_{g,x\mid J}Y_j^4\) 均有一致的退火二阶矩。取 \(M=\log(2+L)\)，

\[
 \frac1N\sum_j{\rm tr}(P_LT_j^2)
 \le M\,{\rm tr}(P_L\bar T)+
           \frac1N\sum_{j:\|T_j\|>M}{\rm tr}(T_j^2).
\]

余项均值 \(O(M^{-2})\)，因为 \(\|T_j\|^2\le{\rm tr}(T_j^2)\)。故典型轨道有 \({\rm tr}(P_L\bar T)\ge c/(2M)\)。左侧平方至多 \({\rm rank}(P_L){\rm tr}(\bar T^2)\)。对 (17) 的上界使用 Markov 不等式，付任意小的 \(L\) 幂，把对数吸收便得 (16)。

任给 \(\epsilon>0\)，可先取足够小的固定 \(\alpha>0\)，再将 \(p,p'\) 选在 \(p_{\rm c}\) 附近。由此在一串真实盒长上，存在 \(\delta_\epsilon>0\)，使奇、偶两扇区各有至少 \(n^{\delta_\epsilon}\) 枚正特征值不超过 \(n^{-2+\epsilon}\)，概率趋于一。结论没有使用纯磁化的高斯化假设。它给后验慢模的数目，原纯磁化的 Binder 缺口是否具有固定正下界仍待证明。

## 逐现场优化后仍独立的三阶奇响应

在严格记录上若原磁化 \(D_L\to0\)，存在固定 \(B,c,\eta>0\) 使以下事件对所有充分大记录概率至少为 \(\eta\)。取 \(P={\bf1}_{(0,B/L^2]}(H_K)\)。在同一 \((K,\tau)\) 上，两组真实奇观测

\[
       (Y(\sigma),H_3(Y(\sigma))),\qquad
       (Y(\tau\sigma),H_3(Y(\tau\sigma))),\qquad H_3(y)=y^3-3y
\]

分别在投影 \(P\) 后形成的热 Gram 矩阵，最小特征值同时至少为 \(c\)。记 \(\mathsf L_P(f)={\rm Gram}_{\mu_K}(Pf,PH_3(f))\)，则

\[
 P_{K,\tau}\{\min[
 \lambda_{\min}(\mathsf L_P(Y)),\
 \lambda_{\min}(\mathsf L_P(Y(\tau\,\cdot)))]\ge c\}\ge\eta .           \tag{18}
\]

特别地，在任意给定 \(t=A L^2\) 的两个真实热自相关矩阵也同时有最小特征值至少 \(c e^{-AB}\)。允许每份随机键先按自己的热谱选出磁化与三次之间的最佳回归系数。

证明先取 \(P_L={\bf1}_{(0,\omega_L/L^2]}\)，\(\omega_L\to\infty\) 任意缓慢。在普通时钟下，(4) 及纯偶矩插值给
\(E\|(1-P_L)Y\|_K^2+E\|(1-P_L)H_3(Y)\|_K^2=o(1)\)，因为它们都是奇函数且无零频分量。记

\[
 m_K=\|P_LY\|_K^2,\qquad
 r_K=\inf_b\|P_L[H_3(Y)-bY]\|_K^2 .
\]

令 \(b_K\) 为最优系数，若 \(m_K=0\) 则置零。\(b_K\) 在现场概率中紧。事实上 \(m_K=\langle Y^2\rangle_K-o_{\mathbb P}(1)\)。当 \(\langle Y^2\rangle_K\le\delta\) 时，条件概率 \(\mu_K(|Y|\le 2\sqrt\delta)\ge3/4\)。由于退火 \(Y\) 趋于 \(N(0,1)\)，\(\lim_{\delta\downarrow0}\limsup_L P(m_K\le\delta)=0\)。再用 \(E[m_K b_K^2]\le E\|H_3(Y)\|_K^2\le C\) 即得紧性。

若在子列 \(E r_K\to0\)，先把 \(|b_K|\) 限于固定大数，用高频误差 \(o(1)\) 及低频最佳回归，得到 \(H_3(Y)-b_KY\to0\) 于联合概率。再用 \(b_K\) 紧性撤去限制。高斯极限在零处无原子，故除以 \(Y\) 后有 \(Y^2-(3+b_K)\to0\) 于概率。将 \(3+b_K\) 截至 \([0,M]\) 即为一枚只依赖现场的平方估计量。在 \(Y^2\le M\) 上，其误差依概率消失且有界，在 \(Y^2>M\) 上用纯八阶矩令尾部均方误差一致趋零。先取极限再令 \(M\to\infty\)，遂得 \(E{\rm Var}_K(Y^2)\to0\)，与 (8a) 矛盾。由此不能只靠随现场改变的斜率把整个奇三次低频响应并入磁化。

残差 \(r_K\) 随投影带宽单调不减。若所有固定 \(B\) 的残差平均的下极限均为零，可沿对角子列令 \(B\to\infty\) 任意缓慢而使 \(E r_K\to0\)，与上段矛盾。于是有固定 \(B_0>0\) 使平均残差的下极限严格为正。纯十二阶矩给它一致的二阶矩，故以固定正概率残差至少 \(c_0\)。组件 \(m_K\) 在足够大的固定带宽 \(B\ge B_0\) 下，也可以把 \(P(m_K<c_1)\) 降到前面概率的一半以下。具体先用高斯小球选小 \(c_1\)，再用 (4) 在 \(L^2/B\) 的耗散使投影丢失的平均质量足够小。\(E\|H_3(Y)\|_K^2\) 有界，还可要求迹在一个固定大数以内。在所剩的正常数概率上，Gram 行列式为 \(m_Kr_K\)，故最小特征值有统一正下界。最后在 (1) 条件于轨道，两组 Gram 的好事件分别只由两枚 iid 模板决定，联合好概率至少是单份概率的平方。

所以，若能在无界严格记录上证明这个实际随机键热浴的三阶响应，即使允许逐现场回归，在所有固定扩散频带中仍退化，就与原磁化的高斯化不相容。目前给出的正秩及混合下界本身仍允许该高斯化分支。

对任意高斯化子列，在 \(B/\chi_L\) 的较宽频带中亦有同一结论。此时前述三个读数的 \(O(1/\chi_L)\) 平均能量已足以完成高频截断，只在将总体频率改进至 \(B/L^2\) 时才依赖严格记录。
