# 有限幽灵场的局部磁响应与原六点

在有限零场铁磁图中，取 \(Y=\sum_i a_iq_i,\ a_i\ge0,\ \mu Y^2=1,\ d=3-\mu Y^4\)。加一枚真实公平自旋 \(s\) 与初始键 \(h a_i\)，\(0<h\le H<\infty\)。在原边 \(e=ij\) 上连续观测 \(\sqrt{\lambda_e}(\alpha_i s q_i-\alpha_j s q_j)\)，按当前磁平方热导校准两端。下面给出有限 \(h\) 的全程正预算。即使事后挑出若干边或停止时段，在同一真实后验中加一枚固定磁场后，两端磁增益与原热导的比值之差仍由 \(C_{H,z}d\) 控制。一个四次多项式读数在入口精确消去低阶乘积，其弱场首项只测原六点连通函数。

## 一枚附加实场的整程检验

记 \(x_i=sq_i,\ W=\sum_i a_ix_i=sY,\ K(h)=\log\mu e^{hY},\ m=K'(h)\)。给定报告，\(x\) 恰服从原物理图在当前正磁场 \(g_i\) 和当前铁磁键 \(J_e\) 下的 Gibbs 律 \(\nu_t\)。用 \(M_t=\nu_t W,\ U_{k,t}=\nu_t W^k,\ v=U_{2,t}=K''(h)+m^2\)。在以下各式中 \(T_i=\operatorname{Cov}_{\nu_t}(W^2,x_i)\)，每条主动边取 \(\alpha_i=\sqrt{g_i g_jT_j/T_i}\)，另一端交换 \(i,j\)。可用适应的非负强度与任意停时 \(\tau\)。先将观测局部化到 \(g\ge0,\ T_iT_j>0\)、各信号有界、有限时长的区域。有效观测持续到边界时，按已规定的合法续行和逐段局部化使用下式，积分取单调极限。若存在极大合法时间，所有积分均止于该时间。[原边观测及弱场扩散](rotor-ghost-diffusion.md)

固定 \(z>0\)。在读数时刻的同一物理图上再沿正源加场，记

$$
    \Delta_i(z)=\langle x_i\rangle_{J,g+za}
                       -\langle x_i\rangle_{J,g} .
$$

存在与格点数、各活动边及观察时长无关的常数，使

$$
 E\int_0^\tau\sum_{e=ij}\lambda_e g_i g_jT_iT_j
        \left[{\Delta_i(z)\over T_i}-{\Delta_j(z)\over T_j}\right]^2dt
                  \le C_{H,z}d .                                        \tag{1}
$$

这项检验用两个真实正场下的原磁读数，有限 \(h\) 下保留全部非线性响应。若能在一列原尺度上实测出左边的固定正下界，就得到原 Binder 正子列。

证明从正场 GHS 入手。后验的 \(M_t,U_{3,t}\) 都是真实资料鞅。由于 \(v\) 恒定，

$$
 C_t=3vM_t-U_{3,t}-2M_t^3=-\kappa_{3,\nu_t}(W)\ge0,\qquad
 E C_\tau+6E\int_0^\tau M_t\,d[M]_t=-K'''(h)\le dh .                 \tag{2}
$$

第二式是三次方的 Itô 公式。末界来自原零场 Lee–Yang 乘积。由 \(M_t\ge0\) 及恒等式 \(x^3-m^3-3m^2(x-m)=(x-m)^2(x+2m)\)，还有 \(E[M]_\tau=E(M_\tau-m)^2\le dh/(4m)\le C_Hd\)。最后用 \(m\ge h/(1+dh^2/6)\)。所有常数在 \(h\downarrow0\) 时保持有界。[原幽灵的 GHS 余量与 Lee–Yang 界](rotor-ghost-star.md)

令 \(A_t(z)=\nu_t e^{zW}\)。沿当前场 \(g+ua\) 对 \(u\in[0,z]\) 用 GHS，\(W\) 的方差非增，故

$$
       1\le A_t(z)\le B_z(M_t),\qquad
       B_z(b)=\exp\{zb+z^2(v-b^2)/2\}.
$$

原点 \(A_0(z)=\exp[K(h+z)-K(h)]\)，而 \(0\le\log B_z(m)-\log A_0(z)\le d(hz^3/6+z^4/24)\)，直接积分 \(-K'''(r)\le d r\)。在 \(0\le M_t\le\sqrt v\)、\(v\le1+H^2\) 上，\(B_z\) 的一、二阶导数一致有界。因此 \(E B_z(M_\tau)-B_z(m)=O_{H,z}(d)\)，因为 \(EM_\tau=m\)。鞅 \(A_t\) 的均值恒定，这给 \(E[B_z(M_\tau)-A_\tau(z)]\le C_{H,z}d\)。该差非负且有界，配合 (2) 即得 \(\operatorname{Var} A_\tau(z)\le C_{H,z}d\)。

真实后验任一固定读数 \(P(W)\) 的创新在边 \(ij\) 上为

$$
 \sqrt{\lambda_e g_i g_jT_iT_j}
 \left[{\operatorname{Cov}_{\nu_t}(P(W),x_i)\over T_i}
       -{\operatorname{Cov}_{\nu_t}(P(W),x_j)\over T_j}\right]dI_e.
                                                                            \tag{3}
$$

这些创新布朗运动彼此正交。当 \(P=e^{zW}\) 时，分子是 \(A_t(z)\Delta_i(z)\)，且 \(A_t(z)\ge1\)。对 (3) 用等距即证 (1)，并给所有停止前的 \(E\sup_{t\le\tau}|A_t(z)-A_0(z)|^2\le4C_{H,z}d\)。

这也比较整份报告在两个不同真实制备下的律。保持同一反馈程序，将初始幽灵场从 \(h a\) 调至 \((h+z)a\)，则完整停止资料相对原资料的密度为 \(A_\tau(z)/A_0(z)\)。其 \(\chi^2\) 散度至多为 \(C_{H,z}d\)。反馈仍按同一设计历史取值。它在较强初态中无需再次保方差。

若 \(d\to0\)，对任意这类停止序列，整个条件磁读数 \(W\) 在任一固定 Wasserstein 距离中依概率趋近 \(N(h,1)\)，\(h\) 可在 \((0,H]\) 中变化。确实，原 Lee–Yang 界使 \(A_0(z)-e^{hz+z^2/2}\to0\)。在增广零场的每一后验中，对正磁源用 GHS 得 \(\nu_t e^{L|W|}\le 2 e^{L^2 v/2}\)，因为 \(|W|=|Y|\)。从可数稠密的正 \(z\) 取子列，指数尾给紧性和各阶矩的一致可积性，正实矩母函数唯一确定极限。任取停止序列也排除了整段中以正概率出现固定距离的偏差。

## 单独提取原六点的边读数

本节仍在真实有限 \(h\) 上控制 (3)，再在入口取系数。记 \(D_t=3v^2-U_{4,t}\)。增广零场铁磁图上，矩阵核 \(\mathcal K(B,C)=-\kappa_4(Y,Y,B,C)\) 对任意线性磁源半正定。事实上沿任意实磁场 \(uB\)，正磁源 \(Y\) 的方差由零场逐项上盖，在 \(u=0\) 的二阶导数非正。给两枚测试 \(s,Y\) 作 Cauchy–Schwarz，\(\mathcal K(s,s)=2M_t^2\)、\(\mathcal K(s,Y)=2M_t^3+C_t\)，遂有

$$
        D_t\ge 2M_t^4,\qquad
        E(D_\tau-2M_\tau^4)\le D_0-2m^4
                =-4mK'''(h)-K^{(4)}(h)\le C_Hd .                       \tag{4}
$$

在 \(M_t=0\) 用 \(D_t\ge0\)。各零点对四阶导数的贡献一致由常数倍的零场四阶绝对值支付，因此 \(|K^{(4)}(h)|\le C d\)。式 (2)、(4) 中的余量非负，在 \(v\) 有界时也逐环境有界，由正磁源的零场偶矩界可见。故 \(\operatorname{Var} U_{3,\tau}+\operatorname{Var} U_{4,\tau}\le C_H d\)。与 \(M_\tau\) 和常数 \(U_{2,\tau}\) 合用，任意预定系数有界的四次多项式 \(P\) 在 (3) 中的全程平方积分至多 \(C_{H,P}d\)。[实场二点比较](https://arxiv.org/abs/2107.09243) · [四阶核的半正定性](spatial-field-screen.md)

取由**初始**正场指定的四次 Appell 多项式 \(P_{4,h}(w)=\partial_z^4[e^{zw}Z_h/Z_{h+z}]_{z=0}\)，在随后的整个过程中冻结其系数。写 \(r_i(h)=\langle q_i\rangle_{ha}\)，则入口恰有

$$
  \operatorname{Cov}_0(P_{4,h}(W),x_i)=r_i^{(4)}(h),\qquad
  T_i(0)=r_i''(h)+2K'(h)r_i'(h).
$$

左边下标零指观测时刻，右边的 \(h\) 仍是实际场强。在原零场写 \(\Theta_i=\operatorname{Cov}_{\mu}(Y^2,Yq_i)\)，\(S_i=\kappa_{\mu}(q_i,Y,Y,Y,Y,Y)\)。对固定原图、\(\Theta_i\Theta_j>0\) 的边，(3) 的入口方差率 \(\Gamma_{e,0}\) 满足

$$
 \lim_{h\downarrow0} h^{-4}\Gamma_{e,0}(P_{4,h})
 =\lambda_e(0)a_i a_j\Theta_i\Theta_j
                  \left({S_i\over\Theta_i}-{S_j\over\Theta_j}\right)^2 .\tag{5}
$$

这里固定入口时钟，使用 \(T_i(0)/h\to\Theta_i\) 和 \(r_i^{(4)}(h)/h\to S_i\)。例如只看 \(W^4\) 的原始响应，入口的对应分子会是 \(S_i+10\kappa_\mu(q_i,Y,Y,Y)+(12-4d)F_i\)，其中 \(F_i=\mu(q_iY)\)。Appell 读数在有限场先扣掉全部低阶项。(5) 是固定图的初时系数，(1)、(3)–(4) 所给的实际有限强度积分界才是尺度一致的原 Binder 判据。

原单站 Lee–Yang 正谱还能定量比较 (5) 与有限 \(h\)。写
\(r_i(h)=h F_i\int(1+u h^2)^{-1}\rho_i(du)\)，\(\rho_i\) 为概率测度，\(0\le u\le\sqrt{d/12}\)。于是 \(-\kappa(q_i,Y,Y,Y)=6F_i\int u\,d\rho_i\)，\(S_i=120F_i\int u^2\,d\rho_i\)。对 \(0<h\le H\) 及充分小的 \(d\)，在全部正源站上一致有

$$
     r_i^{(4)}(h)=h S_i[1+O_H(\sqrt d)],\qquad
     T_i(0)=h\Theta_i[1+O_H(\sqrt d)],\qquad \Theta_i\asymp F_i .
$$

前一式直接将 \(h/(1+u h^2)\) 的四阶导数写成 \(120h u^2[1+O_H(u)]\)，后一式结合 \(r_i''+2mr_i'\) 与 \(m=h+O(dh^3)\)。令 \(\pi_i=a_iF_i\)。由 \(0\le S_i/F_i\le C d\) 与 \(\sum_i a_i S_i=\kappa_6(Y)\le C d^{3/2}\)，原边上的初始总率满足

$$
  \sum_e\Gamma_{e,0}(P_{4,h})
       \le C_H h^4 d^{5/2}
                   \max_j\sum_{i\sim j}\lambda_{ij}(0)\pi_i .          \tag{5a}
$$

六阶标量界由 Lee–Yang 乘积的三次零点权和得到。对 (5a)，在每条边用两端平方和上盖差平方，再用 \(\sum\pi_i(S_i/F_i)^2\le C d^{5/2}\)。严格记录的固定光滑体源有 \(\max\pi_i=O(R^{-3})\)。故每条原边时钟速率有界时，入口中的纯六点总率也有这一体积因子。若实测累计费用达到常数，需要保留随时间改变的真实后验。[单站正谱及其支持](spatial-zero.md)

也可在**每个时刻**直接测该正场下的连通局部响应。对固定 \(r\ge1\) 写 \(H_{i,r}(t)=\partial_z^r\langle x_i\rangle_{J,g+za}|_{z=0}\)，即包含 \(x_i\) 和 \(r\) 枚 \(W\) 的联合累积量。在 (1) 的左侧用 \(H_{i,r}(t)\) 代替 \(\Delta_i(z)\)，则 \(r\le4\) 的右界为 \(C_{H,r}d\)。证明在每个已到达的状态形成该后验自身的 Appell 多项式，它与 \(x_i\) 的协方差恰是 \(H_{i,r}\)。其系数由后验在零场扩展上的偶矩界一致控制。对 (3) 中 \(W,\ldots,W^r\) 的创新作有界的适应线性组合，Cauchy–Schwarz 与 (2)、(4) 即得。这里测的是当前的累积量，无需给随时间变动的多项式另求鞅导数。

对任意固定 \(r\) 及 \(\epsilon>0\)，同一剩余量的平方积分至多为 \(C_{H,r,\epsilon}d^{1-\epsilon}\)（\(0<\epsilon<1\)）。为见此，对随机函数 \(A_\tau(z)-A_0(z)\) 在 \(z=0,\delta,\ldots,N\delta\) 用对次数 \(N\) 精确的前向差分取第 \(r\) 阶导数。由 (1) 的证明，端点函数的 \(L^2\) 误差至多 \(C_H\sqrt d\)，在 \(0\le z\le1\) 上一致。任意固定高阶导数又由前述逐环境指数尾一致控制。故第 \(r\) 阶导数的 \(L^2\) 范数至多为 \(C_{H,N}(\delta^{-r}\sqrt d+\delta^{N+1-r})\)。取 \(\delta=d^{1/[2(N+1)]}/(N+1)\)、\(N+1\ge r/\epsilon\)，得到 \(W^r\) 条件矩的方差界，再用当前时刻的 Appell 组合即得。该结论对每个有限阶成立，常数可随阶数增长。

## 任意已到达状态的下一阶反馈

在一份已到达的记录上写 \(g_i=h b_i,\ J_e=J_e^0+h^2 k_e\)，其中
\(k_e=\int\lambda_e b_i b_j\,dt\)。令 \(B=\sum_i b_iq_i,\ V=\sum_e k_e q_iq_j\)。以下将这一份 \(b,k\) 固定，沿原零场的真实倾斜 \(\exp(zB+z^2V)\) 求导。所求是反馈系数在当前物理图上的展开，免去对整个自适应历史求导。写

$$
 A_i=\kappa_\mu(Y^2,q_i,B),\qquad
 Q_i=\kappa_\mu(Y^2,q_i,B,V)
                  +\tfrac16\kappa_\mu(Y^2,q_i,B,B,B).
$$

由零场反演与累积量微分，

$$
 {T_i\over h}=A_i+h^2 Q_i+O(h^4),\qquad
 {\alpha_i\over h}=\sqrt{b_i b_j A_j/A_i}
       \left[1+\tfrac12 h^2\left({Q_j\over A_j}-{Q_i\over A_i}\right)+O(h^4)\right].
                                                                            \tag{6}
$$

第一项 \(Q_i\) 保留此前全部**实际增加的原边**，另一项保留幽灵场的三次响应。两项都至多涉及原六枚自旋。最初 \(B=Y,V=0\)，(6) 给 \(A_i=2F_i+\kappa_\mu(q_i,Y,Y,Y)\) 与 \(Q_i=S_i/6+\kappa_\mu(q_i,Y,Y,Y)-d F_i/3\)。归一臂 \(b_i\) 在真实创新下的漂移首次出现在 \(h^2\) 阶。令 \(b_{ij}^0=\sqrt{b_i b_j A_j/A_i}\)，该边对 \(db_i\) 的漂移为

$$
   h^2\lambda_e b_{ij}^0
       [\,b_{ij}^0\mu(q_iB)- b_{ji}^0\mu(q_jB)\,]dt+O(h^4)\,dt .
$$

这是普通观测漂移 \(\sqrt{\lambda_e}(\alpha_i\nu_t x_i-\alpha_j\nu_t x_j)\) 直接代回所致。在固定有限图、\(b,k\) 有界且所用 \(A_i,A_j\) 离零的紧集内，以上余项一致，故可按这些可测条件停止。若活跃热导趋零或累计热改变量无界，固定图 Taylor 余项并不提供尺度一致的长期误差。有限场判据 (1) 保留了这两种量的真实值。
