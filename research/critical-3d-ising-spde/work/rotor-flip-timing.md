# 隐去翻号时序后的磁化与根方向

2026-12-01，作者推导。在同一套可逆同步更新中，先等一个固定步长 \(\epsilon\)，只在确实翻号的站点再等步长 \(u\)，报告迟时符号。给远窗的两份磁化平方标记，\(u=0\) 时整套数据都不能辨认根方向。若原 Binder 缺口 \(d=D_R\) 趋零，仅将第二步调至 \(u^2=C d\log(e/d)/(\epsilon J_R)\)，同一掩码的报告就必须具有固定辨认优势。式 (9) 将这种变化写成对真实迟时符号逐一反号所产生的后验均方响应。另可只报两段共翻了几次。恰一次翻号的迟符号对远源始终公平，双翻端点则携带原符号。隐藏两类标签以后，每点的线性信息与双翻率的平方除以总报告率同阶。式 (14) 再用原 FK 孤点的稀疏奇次方程给出完整非线性判决的上盖。[实际同步时钟](rotor-parallel-update.md) · [标出双翻站的原抽样等式](rotor-double-flip.md)

## 两段时钟的逐站似然

取有限零场自由最近邻 Ising 态 \(\mu\)。三个实际构形依次为 \(X^0,q=X^1,X^2\)，首步、迟步的参数分别为 \(\epsilon,u\)，都在同步更新的合法区间内。固定无内部边的站集 \(P\)，可取观察窗的一整个棋盘色。记

\[
 I_i=\mathbf1_{\{X^0_i\ne q_i\}},\qquad I_i'=\mathbf1_{\{X^2_i\ne q_i\}},\qquad
 N_i=I_i+I_i',\qquad H_i=\sum_{j\sim i}J_{ij}q_j,\quad
 k_i=\operatorname{sech}H_i,\quad m_i=\tanh H_i .
\]

给定 \(q\)，在 \(P\) 上两批指标相互独立，两次翻率为 \(\epsilon e^{-q_iH_i}\) 和 \(u e^{-q_iH_i}\)。这里用两段各自的详细平衡，容许步长不同。给棋盘外 \(\eta=q_{P^c}\)，各 \(q_i\) 独立，\(\Pr(q_i=b\mid\eta)=(1+b m_i)/2\)。因而下列各表都逐站相乘，且可以与 \(\eta\) 的任意函数联合使用。首先

\[
\begin{aligned}
 \Pr(N_i=2\mid\eta)&=\epsilon u,\\
 \Pr(N_i=1,X_i^2=b\mid\eta)&=(\epsilon+u)k_i/2-\epsilon u,\\
 \Pr(N_i=0\mid\eta)&=1-(\epsilon+u)k_i+\epsilon u,\\
 \Pr(N_i=2,X_i^2=b\mid\eta)&=\epsilon u(1+b m_i)/2 .
\end{aligned}                                                        \tag{1}
\]

中间一行有号的单翻概率来自两个时序的相加，分别为 \(\epsilon k_i(1-u e^{-bH_i})/2\) 和 \(u k_i(1-\epsilon e^{bH_i})/2\)。仅给各站计数时，其似然只读偶量 \(k_i\)。给全体计数及恰翻一次的全部迟号时，这些迟号是与棋盘外、计数独立的公平币。在 \(\epsilon=u\) 时甚至给定整个 \(q\) 及计数仍公平。乘上另一个独立副本 \(\tau_i\) 后，它们与整个伙伴也独立。故相应数据对远窗的有号磁化、重叠以及正负根方向都没有预测力。若同时报告双翻站迟号，计数已标明其位置，(1) 中的双翻子资料恰是率 \(\epsilon u\) 的独立原态抽样。给所有计数并未要求读出两个时间段的先后。

下文另取两种隐藏单、双标签的原报告，记空位为 \(Z_i=0\)，非空时 \(Z_i=X_i^2\)。两者都有

\[
\begin{array}{c|c|c|c}
 \text{报告条件}&p_i=\Pr(Z_i\ne0\mid\eta)&
 \Pr(Z_i=b\mid\eta)&\kappa\\ \hline
 I_i=1&\epsilon k_i&(p_i+b\kappa m_i)/2&2\epsilon u\\
 N_i\ge1&(\epsilon+u)k_i-\epsilon u&(p_i+b\kappa m_i)/2&\epsilon u .
\end{array}                                                          \tag{2}
\]

第一行在所有 \(u\) 上共用同一张真实首翻掩码。第二行只要两段中有过翻号就报告，其掩码本身随 \(u\) 改变。若只读取 \(Z_i\tau_i\)，给定 \(\eta,\tau\) 时在 (2) 的有号项再乘 \(\tau_i\)。零位保持为零。在原临界桥的实现里，首、迟两次实际半桥年龄可分别取 \(s_1,s_2\)，每次跑完双侧再重抽中点，此时 \(\epsilon=\tfrac12\tanh(2s_1),\ u=\tfrac12\tanh(2s_2)\)。因而以下小步长门槛可直接改用该动力学的桥年龄，特别有 \(u/s_2\to1\)。[临界桥的局域同步实现 (3)–(5)](rotor-parallel-update.md)

## 整张原报告的线性精度

写 \(\bar p_i=E p_i\)。对单层令 \(Q_i=q_i,T_i=Z_i,K_{ij}=G_{ij}\)，对双层则令 \(Q_i=q_i\tau_i,T_i=Z_i\tau_i,K_{ij}=G_{ij}^2\)。若 \(i,j\in P\) 相异，(2) 给 \(E[T_iT_j]=\kappa^2K_{ij}\)。对任意 \(j\ne i\) 有 \(E[T_iQ_j]=\kappa K_{ij}\)，包括 \(j\notin P\)。因此

\[
 \operatorname{Cov}(T_P)=\kappa^2 K_P+
                         \operatorname{diag}(\bar p_i-\kappa^2).
                                                                    \tag{3}
\]

同站的 \(c_i=E[T_iQ_i]\) 在首翻报告中是 \(\epsilon E k_i-2\epsilon u\)，在曾翻报告中是 \((\epsilon-u)E k_i-\epsilon u\)。前者由 \(I_i(1-2I_i')\) 得到，后者由 \(\mathbf1_{\{N_i\ge1\}}-2I_i'\) 得到。对 \(\kappa>0\) 和任意实系数，在同一条轨迹上有精确误差

\[
 E\left|\kappa^{-1}\sum_{i\in P}a_i T_i-\sum_{i\in P}a_i Q_i\right|^2
     =\sum_{i\in P} a_i^2\left(\bar p_i/\kappa^2+1-2c_i/\kappa\right).
                                                                    \tag{4}
\]

例如两步同为 \(\epsilon\)，曾翻报告的括号恰为 \((2\epsilon E k_i-\epsilon^2)/\epsilon^4+3\)。标出双翻的相应括号是 \(\epsilon^{-2}+3\)。用 (4) 时可在同一轨迹上分别估两种棋盘色，再用三角不等式合起。故原平滑磁化、原平滑重叠分别在 \(\epsilon^3\chi_R\to\infty\)、\(\epsilon^3J_R\to\infty\) 时均方恢复。一般首翻报告将这里的 \(\epsilon^3\) 换成 \(\epsilon u^2\)，曾翻报告则换成 \((\epsilon u)^2/(\epsilon+u)\)。取 \(\epsilon,u\) 在固定小的合法区间，双侧比较常数仅依赖局部耦合。

这个尺度对原报告的最佳线性预测也有下盖与上盖。三维严格记录上写 \(n\asymp R^3,\ h=\chi_R/R^3,\ J=J_R=\chi_R^2/R^3\)。令正磁源 \(Y=a\cdot q,\ \mu Y^2=1,\ F=Ga\)，观测棋盘 \(P\) 在与源分开的正质量体窗中，\(|P|\asymp n,\ F_i^2\asymp h\)。对原远磁化用 \(T=Z\)，对两源积 \(W=Y(q)Y(\tau)\) 用 \(T=Z\tau\)。它们和 \(T_i\) 的协方差分别是 \(\kappa F_i,\kappa F_i^2\)。令 \(\gamma=\kappa^2/\max_{i\in P}\bar p_i\)，有限能量使各 \(\bar p_i\) 相差至多固定倍。记 \(V_{\rm lin}\) 为线性回归的解释方差，则

\[
 c\,\frac{\gamma L}{1+\gamma L}\le V_{\rm lin}\le C\min(1,\gamma L),
 \qquad L=\chi_R\ \text{于磁化},\quad L=J\ \text{于 }W .                \tag{5}
\]

事实上单层、双层的 \(K_P\) 算子范数分别至多 \(C\chi_R,CJ\)。用 (3) 的对角下界与算子范数上界夹住回归二次型即可。这也适用于远窗重叠 \(\Psi=\chi_R^{-1}\sum_j f_jQ_j\)，只须其真实协方差腿 \(\chi_R^{-1}\sum_j f_jG_{ij}^2\) 在正比例的观测点上至少 \(c h\) 且处处至多 \(C h\)。线性加上任意单站的空位指示没有改进，因为空位是偶的，与各有号报告和有号目标正交。

## 填入公平币后的原态与磁标记

在 (2) 的每个空位补独立公平币，忘掉哪些位原来是空的。给 \(\eta\) 后全部符号相互独立，均值恰是 \(\kappa m_i\)。所以完整数据等律于从 \(\mu(\cdot\mid\eta)\) 新抽棋盘符号 \(\tilde q_P\)，再将它们逐个通过保真系数 \(\kappa\) 的独立二元对称通道。给伙伴乘积时，潜在原态就是 \(\tilde q_i\tau_i\)。这对任意依赖 \(\eta,\tau\) 的标记精确。特别包括与棋盘分开的两份磁源。若目标读同一真实中间态，可在同一概率空间上完成上述条件重抽。给 \(\eta,\tau\) 后，原棋盘和重抽棋盘的各自条件方差都按站相加，条件均值相同。因此

\[
  \left\|\sum_{i\in P}a_i(q_i-\tilde q_i)\tau_i\right\|_2
                  \le 2\left(\sum_{i\in P}a_i^2\right)^{1/2}.          \tag{6}
\]

单层时去掉 \(\tau_i\) 即可。这里两种棋盘在给定实际报告后可有关联。构造时先为第一层及其尚未乘伙伴的报告作条件耦合，再独立抽取 \(\tau\)。

对填空后的单层远磁化，所有非线性预测在 \(\kappa^2\chi_R\to0\) 时也失效。逐站给二元报告的条件均值鞅，用任意实场二点上界得解释方差至多 \(\kappa^2\sum_{i\in P}F_i^2\)。在非零强度方向，(5) 用填空后的 \(\bar p_i=1\) 给对应线性下界。若目标含被测站，(6) 至多增加 \(2\|a_P\|_2\) 的均方根误差。强信号下直接除以 \(\kappa\) 估计棋盘目标。在严格记录的固定光滑磁窗或重叠窗中，双倍单棋盘和与整窗和的均方差亦趋零。协方差核 \(G/h\) 在有界窗沿子列强收敛于 \(L^2\)。其平方便强收敛于 \(L^1\)。两个空间变量各乘一个零均值棋盘振荡因子后，对极限可积核的积分趋零，先对积函数验证再稠密逼近即可。[真实逐站磁鞅费用 (3)](overlap-interface-filter.md) · [严格记录的协方差紧性](continuum-white.md)

对根方向取归一概率权 \(A_\pm=(Y(q)\pm Y(\tau))^2/2\)，以 \(\mathcal T\) 表示原迟时重叠报告及空位。填空报告也是 \(\mathcal T\) 的随机后处理。令 \(A(d)=d\log(e/d)\) 于 \(0<d\le1/2\)。存在只依赖严格记录窗与磁源的 \(c,C>0\)，使

\[
 \gamma J\ge C A(d)
 \quad\Longrightarrow\quad
 \operatorname{Var}E(W\mid\mathcal T)\ge c,\qquad
 \|P_{\mathcal T}^+-P_{\mathcal T}^-\|_{\rm TV}\ge c .                 \tag{7}
\]

先说明独立弱符号的原格点估计。具体地，令 \(f(O)=E[A_+\mid O]-1,\ g(O)=1-E[A_-\mid O]\)，\(O_i=\tilde q_i\tau_i\)。两者递增且 \(\operatorname{Cov}(f,g)=d/2\)。固定站集 \(S\) 上接保真系数 \(r\) 的铁磁叶 \(L_i\)，由单调量的一阶系数估计，\(r^2\sum_{i\in S}\phi_i(S-i)^2\le C A(d)\)，其中 \(\phi_i(B)=E\operatorname{Cov}(f,O_i\mid L_B)\ge0\)，随 \(B\) 增大而下降。若各点独立以率 \(p\) 选入公开的 \(S\subset P\)，平均该式给 \(p r^2\sum_{i\in P}E\phi_i(S-i)^2\le C A(d)\)。因此对 \(B_P=\chi_R^{-1}\sum_{i\in P}O_i\) 有 \(E\operatorname{Cov}(f,B_P\mid S,L_S)\le C\sqrt{A(d)/(p r^2J)}\)。原 \(\operatorname{Cov}(f,B_P)=\chi_R^{-1}\sum_{i\in P}F_i^2\ge c_0\)。反演使 \(g\) 与 \(f\) 在奇读数上的配对相同，\((f+g)/2=E(W\mid O)\)，而 \(E B_P^2\le C\)。全协方差与 Schwarz 给 \(W\) 的正解释方差。最后两标记的总变差等于 \(E|E(W\mid\mathcal T)|\)，由一致四矩和插值亦有正下界。(7) 在下面的逐点比较中取 \(p=1,r^2=c_1\gamma\)。[单调量的定量界与远磁标记 (7)、(13)–(14)](complementary-susceptibility.md)

从这份独立弱符号转回真正的匿名报告时，可以保住一次完整的报告率。把 \(\eta,\tau\) 当作潜在变量，记 \(v_i=m_i\tau_i\)，单层时 \(v_i=m_i\)。对任意现场先验、任意平方可积的现场目标 \(H\)，记 \(c_v=\operatorname{Cov}(H,v_i)\)。在原三值报告上，\(\operatorname{Cov}(H,T_i)=\kappa c_v,\ \operatorname{Var}T_i\le E p_i\le C\max_j\bar p_j\)。所以只用 \(T_i\) 的线性回归，这一站对条件均值的方差增量便至少为 \(c_2\gamma c_v^2\)。独立二元叶若给定现场后均值为 \(r v_i\)，则方差增量准确是 \(r^2 c_v^2/[1-r^2(E v_i)^2]\)。取 \(r^2=c_1\gamma\)，其中 \(c_1>0\) 足够小，原报告对每个先验都支配这枚叶。条件在其余站点的所有报告上逐个替换，给定现场时的独立性保证每一步仍可用相同的比较。因此任一依赖 \(\eta,\tau\) 的目标，在原完整匿名实验下的解释方差至少为整棋盘独立弱叶下的解释方差。这些弱叶恰等律于对 \(\tilde q_i\tau_i\) 做可靠度 \(r\) 的独立误码。用这个比较证明 (7)，无需将匿名原数据逐站改造成弱叶。若只保留补齐后的符号，(6) 所给的可靠度则为 \(\kappa\)。

同一估计还可用于原宏观重叠的均方恢复。取任意支撑于观测窗内部的固定光滑 \(\psi\)，\(\Psi=\chi_R^{-1}\sum_i\psi(i/R)q_i\tau_i\)。先在 \(p r^2J/A(d)\to\infty,\ d\to0\) 的公开稀疏二元叶上证明恢复。在上面的证明中把 \(B_P\) 换为棋盘上带 \(\psi\) 的和，用 \(\|\psi(\cdot/R)\|_2/\chi_R\le C_\psi/\sqrt J\)。对每个固定正小磁源 \(a'\)，原截断四点逐项非正给 \(d_{a'}\le C_{a'}d\)。所得 \(E\operatorname{Cov}(Y_{\tilde q}(a')Y_\tau(a'),B_P\mid S,L_S)=o(1)\) 对有限个这样的源同时成立。双倍 \(B_P\) 与整窗和趋同，再用空间平滑把整窗和在 \(L^2\) 中逼近为若干上述磁化乘积的线性组合，便得条件方差趋零。取窗内相反棋盘上的双倍重叠和为目标。它属于 \(\eta,\tau\)，也与整窗实际 \(\Psi\) 的均方差趋零。逐站比较遂给

\[
 d\to0,\qquad \frac{\gamma J}{d\log(e/d)}\longrightarrow\infty
 \quad\Longrightarrow\quad
         E\operatorname{Var}(\Psi\mid\mathcal T)\longrightarrow0 .      \tag{7a}
\]

这使用 (2) 各自的完整匿名报告。若只读忘了掩码的填空资料，同一论证将 \(\gamma\) 换为 \(\kappa^2\)，并可用 (6) 直接送回原实际中间态。[磁化乘积逼近宏观重叠的证明](overlap-reconstruction.md)

## 真实迟时响应的上盖与零点

给 (2) 的两源积再增添 \(\eta\) 与原非空位集合 \(M\)。源与 \(P\) 分开，故 \(Y(q)\) 此时已知，伙伴仍为独立原态。在 \(i\in M\) 给伙伴的报告是保真系数 \(\kappa m_i/p_i\) 的二元通道，负系数可翻转报告。用同一个逐点磁鞅上界，再平均 \(\eta,M\)，得

\[
 \operatorname{Var}E(W\mid\mathcal T)
 \le \sum_{i\in P}F_i^2 E\!\left[Y(q)^2\,\frac{\kappa^2m_i^2}{p_i}\right]
 \le C\gamma\sum_{i\in P}F_i^2\le C\gamma\chi_R .
                                                                    \tag{8}
\]

零点按极限解释。因而首翻报告在 \(\epsilon u^2\chi_R\to0\) 时，连完整非线性根判决也消失。曾翻报告相应使用 \((\epsilon u)^2\chi_R/(\epsilon+u)\)。这项结论保留同一掩码上全部实际有号数据。若计数已标出双翻，单翻报告给伙伴独立公平，其余每个双翻站至多花一枚硬报告，费率改成 \(\epsilon u\)。

对首翻协议令 \(M=\{i:I_i=1\},\ z=(X_i^2\tau_i)_{i\in M}\)，
\(\widehat W_u(M,z)=E(W\mid M,z),\ V(u)=E\widehat W_u^2\)。固定 \(0<u_1\le u_2\)，将 \(u_2\) 的每个非空符号独立通过保真系数 \(u_1/u_2\) 的通道，就精确得到 \(u_1\) 的联合远源实验。原因是给 \(\eta,\tau,M\) 后各枚符号的均值为 \(2u\sinh H_i\,\tau_i\)，掩码律与 \(u\) 无关。以 \(z^i\) 表示只反一枚已经报告的符号。在有限观察窗内，

\[
 \frac{dV}{d(u^2)}
     =\frac1{4u^2}E\sum_{i\in M}
           [\widehat W_u(M,z^i)-\widehat W_u(M,z)]^2,\qquad V(0)=0.      \tag{9}
\]

为证，固定 \(M\)，在其公平符号底上记资料密度为 \(p\)，有源密度为 \(p\widehat W\)。以 \(s=-\log(u/u_2)\) 为加噪时间，两者均受 \(L=\tfrac12\sum_{i\in M}(\mathrm{flip}_i-I)\) 演化。对 \(\int(p\widehat W)^2/p\) 求导，由 \(L\) 对称，得 \(-\tfrac12E\sum_{i\in M}(\widehat W(z^i)-\widehat W(z))^2\)，换元即得 (9)。在零迟时公布全部 \(M,z\) 后伙伴的源均值仍为零。其右导数精确为

\[
 \left.\frac{dV(\sqrt t)}{dt}\right|_{t=0+}
      =4\sum_{i\in P}F_i^2 E\!\left[
                       I_i\,E(Y(q)\sinh H_i\mid M)^2\right].           \tag{10}
\]

这是将给 \(\eta,\tau,M\) 的似然 \(\prod_{i\in M}(1+2u z_i\tau_i\sinh H_i)\) 在零展开，再对公平的 \(z_i\) 用正交性。由于 \(E[I_iY(q)\sinh H_i]=\epsilon E[Y(q)m_i]=\epsilon F_i\)，Schwarz 给 (10) 至少 \(c\epsilon\sum F_i^4\)，亦至多 \(C\epsilon\sum F_i^2\)。这保留整张真实掩码提供的偶热信息。

取 \(u_*^2=C A(d)/(\epsilon J)\) 不超过合法固定小步。由 (7)、(9)，必有 \(0<u\le u_*\) 使 (9) 右边至少为 \(c\epsilon J/A(d)\)。固定 \(\epsilon>0\) 且 \(d\to0\) 时，原报告在线性强度 \(\gamma J=O(A(d))\) 处已必须辨认根方向，而 (5) 给全部线性读数的解释方差趋零。特别地，令两步同长并满足 \(\epsilon^3J=C A(d)\)，匿名晚报也辨认远源，而其全部线性解释方差趋零。若在一串严格记录上把 (10) 控制在 \(O(\epsilon J)\)，则上述大的响应须在正迟时形成。若能将 (9) 的右边在整个短窗统一控制在 \(O_\epsilon(J)\)，(7) 便排除该串的高斯化。

## 公开一次独立的探测机会

取固定合法首步 \(e_0>0\)，各站独立以率 \(p\) 写入机会表 \(K\)。只在 \(K\) 中查真实首翻并作迟时报告。忘掉 \(K\) 后，包含所有空位的完整报告，在任意 \(\eta,\tau\) 下与首步 \(\epsilon=p e_0\) 的原第一行完全同律。若保留 \(K\)，只在其中的空位填公平币并忘掉原翻号标签，得到公开 Bernoulli 采样后保真系数 \(r=2e_0u\) 的独立二元原态报告。因此 (7) 的根优势在

\[
                  4p e_0^2u^2 J\ge C A(d)                              \tag{11}
\]

已经成立。机会表本身独立于原热自旋及根方向。给定 \(\eta\) 及原报告，在非空位上 \(K_i=1\)。其余各站的机会标志条件独立，且

\[
           \Pr(K_i=1\mid \eta,\mathcal T,\tau)
                    =\frac{p(1-e_0 k_i)}{1-p e_0 k_i}\qquad(i\notin M).
                                                                    \tag{12}
\]

机会表新增了未翻处的偶热信息。其对任意现场目标能增加的解释方差，可由同一匿名实验把首步放大一个固定倍数上盖。事实上把 (2) 两行均写作 \(p_i=\alpha k_i+\beta\)，首翻报告有 \((\alpha,\beta)=(\epsilon,0)\)，曾翻报告有 \((\alpha,\beta)=(\epsilon+u,-\epsilon u)\)。对任意现场先验写 \(c_k=\operatorname{Cov}(H,k_i)\)，\(c_v=\operatorname{Cov}(H,v_i)\)，\(a=E p_i,\ b=\kappa E v_i\)。一次三值读数的方差增量为

\[
 \frac{\alpha^2c_k^2}{1-a}
 +\frac{(\alpha c_k+\kappa c_v)^2}{2(a+b)}
 +\frac{(\alpha c_k-\kappa c_v)^2}{2(a-b)}
 \asymp \alpha c_k^2+\frac{\kappa^2}{\alpha}c_v^2 .                    \tag{12a}
\]

这是把每个输出对条件均值的贡献按其真实概率求和。对所有充分小的合法步，\(c\alpha\le a\le C\alpha,\ |b|\le a/2\) 于任意先验，故比较常数一致。首步 \(e_0\) 的资料在机会表中只以独立概率 \(p\) 取得，告知机会表后的单站方差增量就是 \(p\) 乘原增量。由 (12a)，它与首步 \(\epsilon=p e_0\) 的匿名资料具有同阶的两项费用。取常数 \(C_2\) 足够大而 \(C_2\epsilon\) 仍合法，首步 \(C_2\epsilon\)、迟步 \(u\) 的匿名资料即对每一先验支配公开机会表。逐站替换遂把整个公开实验夹在首步 \(\epsilon\) 与 \(C_2\epsilon\) 的两套匿名实验之间，适用于每个现场目标的解释方差。特别是对于固定小的 \(e_0\)，(7) 在机会表隐去后已达到 (11) 的同阶强度。

同一式给两种原匿名协议的全资料比较。取 \(v=\epsilon u/[2(\epsilon+u)]\)。对每个现场目标，曾翻报告的解释方差夹在两个首翻协议之间，后者的迟步同为 \(v\)，首步分别为 \(c_3(\epsilon+u)\) 和 \(C_3(\epsilon+u)\)。因为这两个协议在 (12a) 中同时把 \(\alpha,\kappa\) 缩放了相同的常数倍。只须原步足够小以容纳上侧比较。于是下面首翻 FK 几何的全资料上盖，也可按这个标尺用于曾翻协议。

还能把这套原实验同分开读取磁与热的一套仪器比较。每站独立公平指定一种仪器，将种类公开。热仪器报告条件成功率为 \(t k_i\) 的一次掷币，磁仪器给条件均值为 \(r v_i\) 的二元签。单站增益恰为 \(\tfrac12[t c_k^2/(E k_i(1-t E k_i))+r^2c_v^2/(1-r^2(E v_i)^2)]\)。取 \((t,r^2)\) 分别为 \((\alpha,\kappa^2/\alpha)\) 的小固定倍和大固定倍，(12a) 便把原匿名资料对每个现场目标的完整解释方差夹在两套分开观测的实验之间。热仪器可用给定棋盘外独立重填中点后的一次首翻标志实现，磁仪器可从条件重抽的真正棋盘符号加独立误码生成。

对于曾翻即报告的同一条物理轨迹，若另告诉每站共翻几次，磁费用有精确变化。令 \(\delta=\epsilon u,\ \alpha=\epsilon+u,\ a_0=1-\alpha E k_i+\delta,\ a_1=\alpha E k_i-2\delta\)。由 (1)，逐站的完整平方增益为

\[
          \alpha^2 c_k^2(1/a_0+1/a_1)
                     +\frac{\delta c_v^2}{1-(E v_i)^2}.                \tag{12b}
\]

两个步长均为正时 \(a_0,a_1>0\)。零步取极限。若只报告计数和单翻迟号，则只剩首项。若报告所有迟号而合并单、双标签，则是 (12a)。因此在相同的任意现场先验下，标出双翻使磁项从量级 \(\delta^2/\alpha\) 增至 \(\delta\)，两种热项仍为 \(\alpha c_k^2\) 量级。保留标签时 \(\delta J\ge C A(d)\) 已强迫固定根优势，因为率 \(\delta\) 的真正硬样本属于这份资料。相等两步下的强迫强度分别是 \(\epsilon^2J\) 与 \(\epsilon^3J\)。这里两种估计均保持整份物理掩码。

若要求直接用 \(0,+,-\) 的逐站随机操作来生成与 \(\eta\) 独立的固定占率 \(p'\)，则有另一项精确限制。设原输入有号、空白时的新非空概率为 \(a,b\)。可对称化正负号，故占率等于 \(b+(a-b)p_i\)。在原立方星上 \(k_i\) 有至少两个可能值，必有 \(a=b=p'\)。有号项最多保留系数 \(a\kappa\)，因此新非空位对原符号的保真系数至多 \(\kappa\)。取整棋盘填空恰达到这个可靠度。(7)、(12a) 通过比较所有现场先验下的平方预测风险，才把原匿名报告中的全部弱磁响应保留下来。

相反，当热场模长恒定时，匿名的物理掩码本身能达到 (5) 的强度。可在任意零场连通有界度铁磁核心的一组站上各接一枚单键叶，只在叶子接收。求和叶自旋不改变核心边际。在每枚叶 \(H_i=J q_{\mathrm{core}(i)}\)，故 \(k_i=\operatorname{sech}J\) 恒定。实际首翻掩码遂独立以率 \(\epsilon\operatorname{sech}J\) 抽样，给核心符号的迟时可靠度恰为 \(2u\sinh J\)。对核心磁化，磁鞅上盖与线性下盖在 \(\epsilon u^2\chi_{\rm core}\) 同阶。真正三维齐次窗口有可变的 \(k_i\)。其匿名原报告在 (7) 与 (8) 之间的完整非线性阈值，以及 (9) 在原尺度上的统一上盖，仍待确定。

## 首翻孤点上的真实奇次方程

为原第一层抽 Edwards–Sokal 自由 FK 图 \(\omega\)，给原第二层独立抽 \(\omega'\)。两图各簇取独立公平色。设 \(s_i=\sum_{j\sim i}J_{ij}\)。给定 \(q\)，\(\omega\) 中 \(i\) 孤立的概率是 \(e^{-s_i-q_iH_i}\)，因为与同号邻居之间的边均须关闭。\(P\) 上各星边集互不相交。故将每个真正孤点独立按 \(\epsilon e^{s_i}\) 保留，恰好生成原首翻掩码 \(M\) 与 \(q\) 的联合律。合法首步保证这个稀释概率至多为一。给定 \(\omega,M\)，原第一层簇色仍全独立公平，且每个被测中心是一个单点簇。[FK 孤点与旋子速度](rotor-fk-enhancement.md) · [Edwards–Sokal 联合模型](https://doi.org/10.1103/PhysRevD.38.2009)

记 \(C(j)\) 为 \(j\) 的第一层簇，\(D(i)\) 为 \(i\) 的第二层簇，色分别为 \(\xi_C,\zeta_D\)。先积分每个被测中心自己的独立公平旧色。在其余簇色给定时，此处迟时报告相互独立，均值为 \(2u\zeta_{D(i)}\sinh H_i\)。对 \(i\in M,\ s_i>0\)，独立抽非空奇基数邻点集 \(S_i\)，各集合的质量正比于 \(\prod_{j\in S_i}\tanh J_{ij}\)。展开 \(\sinh H_i\) 给出原报告的精确生成方式。将

\[
        \zeta_{D(i)}\prod_{j\in S_i}\xi_{C(j)}
       \quad\text{送过保真系数}\quad r_i=2u\sinh s_i
       \quad\text{的二元对称通道}.                                    \tag{13}
\]

孤立的图站 \(s_i=0\) 只报公平币。合法迟步与 \(u\le e^{-s_i}\) 保证 \(r_i\le1\)。相同第一层簇出现偶数次即相消。此表示在第一层源与 \(P\) 分开时，与真实 \(Y(q),Y(\tau)\) 联合精确。

令 \(w_C=\sum_{x\in C}a_x,\ v_D=\sum_{y\in D}a_y\)。给出两图、\(M,S_i\) 后，将 (13) 的各条真方程独立以率 \(r_i^2\) 激活，激活就报告无误的奇偶。记 \(\mathcal L\) 为激活的行向量 \(e_{D(i)}+\sum_{j\in S_i} e_{C(j)}\) 在 \(\mathbb F_2\) 上的张成空间。对原完整匿名晚报有

\[
       \operatorname{Var}E(W\mid\mathcal T)
          \le E\sum_{C,D}w_C^2 v_D^2\,
                             \mathbf1_{\{e_C+e_D\in\mathcal L\}} .     \tag{14}
\]

为证，对任意给定其它通道的先验，令某条真正的二值奇偶均值为 \(z\)，它与目标的条件协方差为 \(c\)。软报告的条件均值方差增量为 \(r_i^2c^2/(1-r_i^2 z^2)\)。以率 \(r_i^2\) 硬揭示该奇偶所给的增量为 \(r_i^2c^2/(1-z^2)\)，确定奇偶时两者同为零。逐条替换只增加解释方差。给所有硬方程后，原独立公平簇色均匀分布在方程指定的仿射解集中，字符 \(\xi_C\zeta_D\) 的条件均值恰为该字符乘以 (14) 的指示。不同 \((C,D)\) 的字符无条件于颜色两两正交，图、位置、奇集和激活独立于这些颜色，故所得解释方差就是 (14) 的右边。

给定两图，只有第一层真正孤立的 \(i\) 能提供行。这些位独立以 \(\epsilon e^{s_i}(2u\sinh s_i)^2\) 选中，再独立选奇集。因而 (7) 使 (14) 的几何期望在指定的短迟时上至少为固定正数。每个可认出的源对在下述二部图上一定相连。把每条激活行的第二层端点接到它的全部第一层邻簇，重复且已相消的簇可略去。每一行在其连通分量上的总奇偶均为零，所以两个不同分量上的单根不可能由这些行相加产生。保留行空间条件还会检查同一连通分量内部的额外奇偶约束。

只测第一层迟号时在 (13)–(14) 中去掉所有第二层色，测试 \(e_C\) 是否属于行空间。源簇若没有接触任何被抽取的邻点，便不能认出其颜色。取一枚定标磁源 \(\bar a\) 覆盖原源以及观测窗的一格扩大，在此窗上 \(\bar a_j\ge c/\sqrt{n\chi_R}\)，且 \(\bar a\ge a\)。其簇质量记作 \(\bar w_C\)。有

\[
 \begin{aligned}
 \sum_{i\in P}\sum_{j\sim i}E w_{C(j)}^2
 &\le C\sqrt{n\chi_R}\,E\sum_C\bar w_C^3\le C'\sqrt{n\chi_R},\\
 \operatorname{Var}E(Y(q)\mid M,(X_i^2)_{i\in M})
 &\le C\epsilon u^2\sqrt{n\chi_R},\\
 \left.\frac{dV(\sqrt t)}{dt}\right|_{t=0+}
 &\le C\epsilon\chi_R\sqrt h .
 \end{aligned}                                                         \tag{15}
\]

首式用 \(E\sum_C\bar w_C^3\le E(\sum_C\bar w_C^2)^{3/2}\le E|\bar a\cdot q|^3\le C\)。第二式以站点率 \(C\epsilon u^2\) 对每个可能认出单簇的行作并集界。末式直接改进 (10)。给 \(\omega,M\) 对 \(\sinh H_i\) 作 (13) 的正奇集展开，每一项与 \(Y(q)\) 的配对至多为 \(\sum_{j\sim i}w_{C(j)}\)。条件 Jensen 及孤点稀释使 (10) 至多为 \(C\epsilon(\sup_{i\in P}F_i^2)\sum_{i,j\sim i}E w_{C(j)}^2\)。严格记录有 \(\sup F_i^2\le Ch\) 及 \(h\sqrt{n\chi_R}=\chi_R\sqrt h\)，即得末式。相对于只给整层自旋的上盖，这里保留了首翻前的真实簇色不确定性。要从 (14) 推出尺度一致的 Binder 下界，仍需控制这些稀疏奇次方程在真实临界 FK 几何上的跨窗秩。

在同一观察窗内取原重叠，令 \(b_{CD}=2\chi_R^{-1}\sum_{x\in P^{\rm opp}\cap C\cap D}\psi(x/R)\)，其中 \(P^{\rm opp}\) 是窗内另一棋盘色，\(\psi\) 紧支于窗内。目标 \(B=\sum b_{CD}\xi_C\zeta_D\) 只读这些真实未测中心。由 (6) 后的棋盘估计，它与整窗 \(\Psi\) 的均方差趋零。给硬方程的残余方差平均值恰为未入行空间的字符平方和，所以

\[
 E\operatorname{Var}(B\mid\mathcal T)\ \ge\
 E\sum_{C,D} b_{CD}^2\mathbf1_{\{e_C+e_D\notin\mathcal L\}} .           \tag{16}
\]

若 \(d\to0,\ \epsilon u^2J/A(d)\to\infty\)，(7) 后的均方恢复迫使 (16) 的右端趋零。可只测两图上一项更简单的必要量。记 \(l_C\) 为 \(P\) 中第一层真正孤立且至少有一个邻点在 \(C\) 的中心数，\(l_D\) 为 \(P\cap D\) 里第一层真正孤立的中心数。每个合格中心独立以不超过 \(C_0\epsilon u^2\) 的率生成一行。对任意固定 \(L<\infty\)，若 \(\epsilon u^2\min(l_C,l_D)\le L\)，则至少有一枚源簇未接任何行的条件概率至少 \(e^{-C_1 L}\)，其中步长在固定充分小的合法区间。这样的源对一定未入行空间。于是同一高斯化假设强迫

\[
       E\sum_{C,D} b_{CD}^2
             \mathbf1_{\{\epsilon u^2\min(l_C,l_D)\le L\}}\longrightarrow0 .
                                                                    \tag{17}
\]

式 (17) 只涉及两份独立原 FK 几何与实际可以首翻的孤点。若在上述强度和一串记录上测得左端保持正下界，原缺口便不能趋零。
