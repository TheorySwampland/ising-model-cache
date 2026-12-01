# 临界重叠资料中逐点磁化响应的损失

2026-11-30，作者推导。在三维临界原双副本的真正逐点布朗观测中，任意阶混合时间导数都受同一份资料中最小的一阶坐标响应控制。互补磁化平方的共同响应还有一个逐点非负的损失公式。若它在 \(O(d)\) 的强度内坍缩，普通的两点传递在整个时轴上只付 \(O(\sqrt d)\)。额外损失必须出现在局部两种磁源的对数似然比上。由此得到一次可停止的实际观测，以及从更早的宏观预测同删除报告点本身后的磁源区分之间作出的定量二择。

## 给定双份重叠之和的正系数

记 \(O_i=\sigma_i\tau_i,\ \nu=\mathcal L(O)\)。固定非负磁源，\(Y=a\cdot\sigma,\ \mu Y^2=1,\ d=3-\mu Y^4\)。取居中递增读数 \(f=\mathbb E[(Y_\sigma+Y_\tau)^2/2\mid O]-1,\ g=-f(-O)\)。\(z_i=\operatorname{Cov}_\nu(f,O_i)=\operatorname{Cov}_\nu(g,O_i)=(Ga)_i^2\)，\(Q_{ij}=G_{ij}^2\)。在有限观测集 \(I\) 上，真实后验就是 \(\nu_h=e^{h\cdot O}\nu/Z(h)\)，\(Z(h)=\nu e^{h\cdot O}\)。实际资料的边际始终是从 \(\nu\) 抽信号、再加独立布朗噪声。固定尺度时也可先穷竭自由图，将 \(f,g\) 对有限 \(O_I\) 取条件期望。有限边际仍为 MTP2，这两枚条件读数仍递增。[原互补域、普通场和创新 (1)–(2)](complementary-susceptibility.md)

对任何递增的 \(A,B\)，有逐环境的有限配分式

\[
 N_{A,B}(h):=Z(h)^2\operatorname{Cov}_{\nu_h}(A,B)
                 =\sum_{v\in\{-2,0,2\}^{I}}n_{A,B}(v)e^{h\cdot v},
                 \qquad n_{A,B}(v)\ge0.                              \tag{1}
\]

事实上取两份独立的原重叠 \(O,O'\)，条件于其逐点和 \(v\)。在 \(v_j=0\) 的异号位置，第一份的符号 \(o_j\) 决定第二份的 \(-o_j\)，其余位置两份相同。该取向的权是 \(\nu(o)\nu(v-o)\)。两个因子对异号坐标均对数超模，因为将全部坐标同时反序保留格条件。取向交换两份时对称。\((A(o)-A(v-o))\)、\((B(o)-B(v-o))\) 都递增且均值为零，其乘积的条件均值非负。乘上 \(\nu^{\otimes2}(O+O'=v)/2\) 正好是 (1) 的系数。若 \(B=O_i\)，非零系数只能出现在 \(v_i=0\)。特别地
\[
 a_i(h)=\operatorname{Cov}_{\nu_h}(f,O_i)=N_i^+(h)/Z(h)^2,\qquad
 b_i(h)=\operatorname{Cov}_{\nu_h}(g,O_i)=N_i^-(h)/Z(h)^2,
 \quad N_i^-(h)=N_i^+(-h).                                          \tag{2}
\]
\(a_i,b_i\) 在 \(z_i>0\) 时处处严格正，而 \(N_i^\pm\) 都与 \(h_i\) 完全无关。

在任意实背景场中，(1) 给每个固定阶 \(k\) 的真正热累积量比较
\[
 |\kappa_{\nu_h}(A,B,O_{j_1},\ldots,O_{j_k})|
       \le C^{k+1}k!\operatorname{Cov}_{\nu_h}(A,B).                \tag{3}
\]
允许重复格点。若协方差为零，正系数式使它恒为零。其余情形，对复增量 \(u\) 有 \(|N(h+u)|\le e^{2\|\operatorname{Re}u\|_1}N(h)\)，而 \(|Z(h+u)|\ge e^{-\|\operatorname{Re}u\|_1}\cos(\|\operatorname{Im}u\|_1)Z(h)\) 于该余弦为正的邻域。对 (1) 除以 \(Z^2\) 用多变量 Cauchy 即得。对一个总阶 \(k\) 的多重指标 \(\alpha\)，可把各圆半径定为 \(c\alpha_j/k\)，用 \(k^k\le e^k k!\) 作共同上界。同理，\(\log N,\log Z\) 在绝对常数的复 \(\ell^1\) 邻域都有分支，各正阶对数导数亦有 \(C^{k+1}k!\) 界。特别地全未标记热累积量可对任意两枚标签选作 (3) 的两端，因而受所有点对热协方差的最小值上盖。[真实资料下以零时磁腿支付的有限割界 (13)–(14)](overlap-cycle-filter.md)

## 任意阶的混合布朗强度

用 \(\mathcal L(\boldsymbol t)\) 表示各站分别以原始精度 \(t_j\) 观测后，\(\pi f,\pi g\) 在真实资料下的协方差。对任何 \(k\ge1\)，所有 \(t_j\ge0\)，
\[
 \left|\partial_{i_1}\cdots\partial_{i_k}\mathcal L(\boldsymbol t)\right|
       \le C^k(2k-2)!\min_{1\le l\le k}\partial_{i_l}\mathcal L(\boldsymbol t).
                                                                         \tag{4}
\]
选 \(i=i_1\)，一阶导数为 \(\mathbb E[a_i(h)b_i(h)]\)。从已经给定的数据再沿第 \(j\) 个格点追加真实独立测量，作用在场函数 \(F\) 上的局部生成元为
\[
 \mathscr D_jF=\tfrac12\partial_j^2F+(\nu_hO_j)\partial_jF
                   =Z^{-1}\tfrac12(\partial_j^2-1)(ZF).
\]
最后一步用了 \(O_j^2=1\)。这些生成元可交换，因而混合时间导数只需将 \(k-1\) 个常系数算子作用于 \(Za_i b_i=N_i^+N_i^-/Z^3\)，除回 \(Z\)，再对真实资料作平均。(1) 正系数与上段 Cauchy 在任一实场给全部 \(2k-2\) 阶以内导数的相对上界。展开常系数算子的乘积、再任选一枚 \(i_l\) 作第一标签，就得 (4)。此证明也允许任何两个有序读数，镜像关系只在以下应用中使用。[此前两点的原始强度混合式 (4)–(5)](overlap-complex-response.md)

取严格记录上 \(n\asymp R^3,\ h_R=\chi_R/n,\ J=nh_R^2\)，有 \(\|z\|^2\asymp J\)、\(\|Q\|_{\rm op}\le C J\)。写 \(l(s)=\mathcal L((s/J)\mathbf1_I)\)。若 \(d\to0\)，取固定足够大的 \(K\)，\(S=Kd\)。存在常数 \(c_1,c_2>0\)，对每个 \(2\le k\le c_1d^{-1/3}\)，令 \(E_{k,r}\) 是 \(k\) 个有标号创新坐标中，以间距 \(\le r\) 连边所得图**不连通**的有序元组。若 \((1+r)^3\le c_2J/(k^2d)\)，则
\[
 \int_0^S\frac{(S-s)^{k-1}}{(k-1)!}\frac1{J^k}
    \sum_{(i_1,\ldots,i_k)\in E_{k,r}}
       -\partial_{i_1}\cdots\partial_{i_k}\mathcal L((s/J)\mathbf1_I)\,ds
       \ \ge\ c\,d.                                                    \tag{5}
\]
原模型已有 \(l'(0)\ge c_0>0,\ 0\le l(s)\le d/2,\ |l^{(j)}(0)|\le C^j(j!)^4\)。因此 \(l\) 的 \(k-1\) 阶零时 Taylor 多项式在 \(S\) 比真值至少高 \(c'd\)：当 \(k\le c_1d^{-1/3}\)，从第二项起的绝对值和只需 \(O(S^2)\)。其有符号的精确积分余项给出含全体元组的 (5)。对固定第一个坐标，连通元组至多 \(k^{k-2}[C(1+r)^3]^{k-1}\)，对有标号的生成树依次选邻居即可。这一计数含重复坐标。用 (4) 按第一坐标求和，利用 \(\int_0^S l'(s)\,ds\le d/2\)，连通部分的绝对值至多为 \(Cd[Ck^2d(1+r)^3/J]^{k-1}\)。缩小 \(c_2\) 得 (5)。更一般地，若预定元组族在给定第一坐标后只有 \(B^{k-1}\) 种选择，费用是 \(Cd[Ck d B/J]^{k-1}\)。在分离子格，直接以该子格内邻居数代替 \(C(1+r)^3\)，各时间均用该仪器实际校准的初始斜率及其自身零时余项。[全严格分支的零时任意阶预算 (6c)–(6d)](overlap-marked-chaos.md)

## 两个正响应的共同损失

下面的未缩放热响应 \(a_i,b_i,H_{ij}=\operatorname{Cov}_{\pi_s}(O_i,O_j)\) 都位于同一份实际后验。在统一的 \(s/J\) 观测中，令 \(V_i=\sqrt{a_i b_i}\)、\(r_i=\sqrt{a_i/b_i}\)，只保留 \(z_i>0\) 的锚。空间场梯度 \(\partial_j\) 作用在实际的 \(h_j\) 上。则 \(V_i\) 是正超鞅，其逐点非负损失为
\[
 dV_i=\frac{V_i}{\sqrt J}\nabla\log V_i\cdot dI_s
       -\frac1J\sum_j\left[
        H_{ij}V_j\cosh(\log r_j-\log r_i)
                 +\tfrac12 V_i|\partial_j\log r_i|^2\right]ds .      \tag{6}
\]
其中 \(I_s\) 是原创新。对 \(a_i\) 的漂移是 \(-J^{-1}\sum_j a_jH_{ij}\)，扩散系数是 \(J^{-1/2}\nabla a_i\)，\(b_i\) 同理。对几何平均用 Itô，布朗二次变差恰产生漂移 \(-V_i\|\nabla\log a_i-\nabla\log b_i\|^2/(8J)\)，重写即得 (6)。每个括号的第一项还可写为 \(V_iH_{ij}(a_j/a_i+b_j/b_i)/2\)。若有零响应坐标，则用这项解释并略去零项。

每个括号至多为 \(3 V_i\)。实际上给定 \(O_j\) 后仍 FKG，全协方差给 \(H_{ij}a_j\le(1-(\pi O_j)^2)a_i\)，对 \(b\) 同理。由 (2) 有 \(\partial_j\log r_i=\tfrac12(\mathbb E_{N_i^+,h}v_j-\mathbb E_{N_i^-,h}v_j)\)，两份期望是 (1) 的正系数倾斜，故绝对值至多二。特别 \(\partial_i\log r_i=0\)。这份可观测的对数比只使用 \(i\) 以外的资料。

取先验锚分布 \(p_i=z_i^2/\|z\|^2\)。将 (6) 的损失除以 \(z_i\)，按 \(p_i\) 求和，再对真实资料积分。对于任何 \(S\)，将 \(\cosh\) 中的常数一部分单独积掉，其总量有
\[
 \frac1{J\|z\|^2}\int_0^S\mathbb E\langle Hz,V\rangle\,ds
 \ \le\
 \frac{\sqrt{(z^{\mathsf T}Qz)\,l(S)}}{\|z\|^2}
 \ \le\ C\sqrt d\qquad\text{在严格记录上}.                           \tag{7}
\]
这是两份真实创新等距的 Cauchy–Schwarz。对 \(z\cdot O\) 的均值鞅给 \(\int\mathbb E\|Hz\|^2ds\le Jz^{\mathsf T}Qz\)，而 \(\int\mathbb E\|V\|^2ds=Jl(S)\)。零时的 \(\sum_i p_i V_i/z_i=1\)。在 \(S_*\le C d\) 可取 \(l'(S_*)\le l'(0)/16\)，于是 \(\sum_i p_i\mathbb E V_i(S_*)/z_i\le\sqrt{l'(S_*)/l'(0)}\le1/4\)。因此扣除 (7) 后，(6) 中 \(\cosh-1\) 与对数比的梯度平方要共同支付至少 \(3/4-O(\sqrt d)\)。这两项分别比较两个位置的磁源对数比，或测量该对数比对一份真实报告的敏感度。

还能在正损失中直接指定距离及振幅。每锚最多 \(\Delta\) 个近点从 (6) 的积分取得至多 \(3S_*\Delta/J\)，因为 \(\mathbb EV_i(s)\le z_i\)。取 \(\Delta\le cJ/d\) 可以扣除它们。对其余点再删去所有满足 \(|\log r_j-\log r_i|\le M\) 的 \(\cosh-1\) 项，所失至多为 \(\cosh(M)\,C\sqrt d\)，仍由 (7) 控制。特别 \(M=\tfrac14\log(1/d)\) 也可使用。故有固定量的非负远处损失，来自两锚磁源赔率相差至少 \(d^{-1/4}\) 的传递，或者来自远处坐标上的梯度平方。这两个候选成本都在实际同场中测量。以前的负混合导数积分允许相异位置互相抵消。[二阶有符号的远处损失 (6)–(7)](overlap-complex-response.md)

## 从其余站点判别带标记的响应

令 \(B=z\cdot O/\|z\|^2\)，于是 \(\operatorname{Cov}(f,B)=1,\ \operatorname{Var}B=z^{\mathsf T}Qz/\|z\|^4\le C\)。在真实资料律 \(P_s\) 先以 \(p_i\) 抽锚 \(i\)，再分别以 \(a_i(h)/z_i\)、\(b_i(h)/z_i\) 给联合样本加权，得到两份正的次概率测度 \(P_s^+,P_s^-\)。这些权可由同场两份重叠的逐坐标和及 (1) 的非负条件期望获取。两侧总质量和亲和度有精确控制
\[
 \begin{split}
 m(s)&=P_s^+(1)=P_s^-(1)=\mathbb E\operatorname{Cov}_{\pi_s}(f,B)
     =1-\operatorname{Cov}_{P_s}(\pi_s f,\pi_s B),\\
 \int\sqrt{dP_s^+\,dP_s^-}
    &=\sum_i p_i\,\mathbb E V_i(s)/z_i
     \le\sqrt{l'(s)/l'(0)} .                                         \tag{8}
 \end{split}
\]
总质量的相等使用整体翻转。两份量都非负且 \(m\le1\)。若在 \(0<\delta<1/16\) 取 \(s_*\le C d/\delta\) 使 \(l'(s_*)\le\delta l'(0)\)，则至少有下列一项成立。若 \(m(s_*)<1/2\)，真实资料对 \(B\) 的解释方差至少为 \(1/(4\|f\|_2^2)\)。若 \(m(s_*)\ge1/2\)，归一化的两份锚测度的亲和度至多 \(2\sqrt\delta\)，等先验的最优错误概率至多 \(\sqrt\delta\)。由 (2)，似然比恰为 \(r_i(h)^2=N_i^+(h)/N_i^-(h)\)，删除报告 \(i\) 对这项最优错误概率毫无影响。取 \(\delta\downarrow0\) 可以任意慢，令 \(d/\delta=o(\sqrt d)\) 时该二择仍在此前 \(\sqrt d\) 的预测时钟以前成立。[普通宏观重叠的已知预测时钟](overlap-reconstruction.md)

这项判别允许停止及按历史选择下一份报告。先固定锚 \(i\)，在各站依次或连续取得至多本次 \(s_*/J\) 的原始精度。设总实际揭示精度几乎必然至多 \(H\)。随后补齐未读出的原同份资料。给定任何提前停止的历史，补齐后权 \(a_i\) 的条件均值至多为已读部分的 \(a_i\)，因为每一次增量的漂移非正。\(b_i\) 同理。这也可由条件 FKG 及全协方差得到。故完整锚测度在停止历史上的投影分别被只做部分实验的两个锚测度支配。每份部分测度总质量至多一，而投影后的质量为 \(m(s_*)\)（对 \(i\) 平均）。另一方面，由 (6) 的单点损失至多 \(3V_i\)，在累计原始精度为 \(H'\) 时 \(e^{3H'}V_i\) 是次鞅。因此部分测度的亲和度至少为 \(e^{-3H}\)，即便规则依赖锚和历史。可先在有限决定树上逐次条件化，再对有界时钟的可预测策略作近似。

任意两份质量均至多一的次概率，重叠积分 \(\int\min(dP,dQ)\) 至少为其亲和度平方的一半，由 Cauchy–Schwarz 及 \(\int\max(dP,dQ)\le2\) 得到。从部分锚测度到完整锚的历史投影至多损失 \(2[1-m(s_*)]\) 的重叠积分。于是任何仅用该停止记录的判别，在两份归一化完整锚实验间的等先验错误满足
\[
 {\rm err}\ \ge\
 \frac{[\tfrac12 e^{-6H}-2(1-m(s_*))]_+}{2m(s_*)}.                 \tag{9}
\]
特别在 \(\operatorname{Var}(\pi_{s_*}B)\to0\) 时必有 \(m(s_*)\to1\)。想达到完整资料的 \(O(\sqrt\delta)\) 错误，需要的总原始精度至少为 \(\tfrac16\log[1/(C\sqrt\delta+C(1-m))]\)。若每站只读统一一次，则站数还须乘 \(J/s_*\)。这项停止时限制针对两份带点磁源的真实实验，保留了两者共同的后验分母。

式 (5) 排除了空间上集中于少量相邻创新的任意阶短时余项。式 (7) 排除了不含磁源似然差的普通两点成本。当前的临界缺口是对许多远处坐标中 \(r_i\) 的共同变化取得界，或者排除 (8) 的更早宏观预测。现有估计还没有证明原 Binder 缺口有正下极限。

## 去掉两种传递耗损后的真实停止历史

在 (8) 的锚联合样本上令 \(a_i^+=a_i,\ a_i^-=b_i\)，并记两份累计耗损、对数比和共同对数权的平方梯度为
\[
 \begin{split}
 D_i^\pm(s)&=\frac1J\int_0^s\sum_jH_{ij}\frac{a_j^\pm}{a_i^\pm}\,du,\qquad
 M_i^\pm(s)=e^{D_i^\pm(s)}a_i^\pm(s)/z_i,\\
 U_i(s)&=\frac1J\int_0^s\|\nabla\log r_i\|^2du,\qquad
 C_i(s)=\frac1J\int_0^s\|\nabla\log V_i\|^2du .
 \end{split}                                                         \tag{10}
\]
\(M_i^\pm\) 是初值一的真正概率密度鞅，由 Itô 可知它们的布朗对数得分分别为 \(\nabla\log a_i^\pm/\sqrt J\)。每格得分有界，所以每个有限窗、有限时间的随机指数均可积。令 \(M_i^0\) 是以共同得分 \(\nabla\log V_i/\sqrt J\) 作成的概率密度鞅，则
\[
 \sqrt{M_i^+M_i^-}=M_i^0e^{-U_i/2},\qquad
 V_i/z_i=M_i^0e^{-(D_i^++D_i^-+U_i)/2}.
\]
设 \(S=s_*,\ \epsilon=1-m(S),\ \tau_D=\inf\{s:D_i^+(s)\vee D_i^-(s)\ge1\}\)。在到达 \(\tau_D\) 前，单独的**两源区分 Fisher 信息**有如下无符号下界，期望含原先的 \(p_i\) 随机锚和真正未加权的植入资料，
\[
 \frac1{2J}\int_0^S
   \mathbb E\!\left[\frac{V_i}{z_i}\|\nabla\log r_i\|^2
                         \mathbf1_{\{s<\tau_D\}}\right]ds
 \ \ge\ e^{-1}\left(1-2\sqrt{\frac{\epsilon}{1-e^{-1}}}\right)
                  -\sqrt{\delta}.                                    \tag{11}
\]
确实以 \(M_i^\pm\) 为密度时，
\(\mathbb P^\pm(D_i^\pm(S)\ge1)\le\epsilon/(1-e^{-1})\)，由 \(\mathbb E^\pm e^{-D_i^\pm(S)}=m(S)\) 得到。将这两种概率限制到停止历史，Cauchy–Schwarz 给 \(\sqrt{M_i^+M_i^-}\) 在 \(\tau_D\le S\) 的停止样本上的质量至多 \(2\sqrt{\epsilon/(1-e^{-1})}\)。未停时 \(\sqrt{M_i^+M_i^-}\le eV_i/z_i\)，到 \(S\) 的剩余期望至多 \(e\sqrt\delta\)。共同 Hellinger 密度的漂移是它本身乘 \(-\|\nabla\log r_i\|^2/(2J)\)，至 \(\tau_D\wedge S\) 积分就得 (11)。所以只要宏观预测的解释方差很小、从而 \(\epsilon\) 很小，式 (6) 中跨位置传递再大也不能替代 (11) 的单独成本。

还能把异常改用**没有 \(V_i/z_i\) 权重**的原始历史来测量。取 \(0<c_0<1\)，记 \(\tau_U,\tau_C\) 分别为 \(U_i\) 达到一、\(C_i\) 达到 \(c_0\) 的首时。原植入资料与独立先验锚满足
\[
 \mathbb P\{\tau_U\wedge\tau_C\le S\wedge\tau_D\}
 \ \ge\ 1-e^{3/2}\sqrt\delta
       -2e^{1/2}\sqrt{\frac{\epsilon}{1-e^{-1}}}
       -\frac{\sqrt{c_0}}2 .                                        \tag{12}
\]
在 \(M_i^0\) 的概率下，至 \(S\) 均未到达 \(\tau_U,\tau_D\) 的质量至多 \(e^{3/2}\sqrt\delta\)，因为这时 \(V_i/z_i\ge e^{-3/2}M_i^0\)。若先到 \(\tau_D\)，到达时有 \(M_i^0\le e^{1/2}\sqrt{M_i^+M_i^-}\)，可用 (11) 中已付过的两份停止事件上界。因此在共倾斜概率下，\(\tau_U\le S\wedge\tau_D\) 的概率已有所示前两笔误差。加上 \(\tau_C\) 只扩大要测的事件。在 \(\tau_U\wedge\tau_C\wedge\tau_D\wedge S\) 停止时，共倾斜相对于原植入律的相对熵至多 \(c_0/2\)，由高斯漂移的熵公式。Pinsker 给最后一笔误差。

例如先固定足够小的 \(\delta,c_0\)，此时 \(S=O(d)\)。若 \(B\) 的解释方差未达到某个固定小常数，则 (8) 的 Cauchy 使 \(\epsilon\) 小到 (12) 的右侧有固定正下界。两种现场对数得分的逐格绝对值分别至多二和四。故每个锚至多 \(cJ/S\) 枚预定近点对 \(U_i\) 或 \(C_i\) 的贡献均小于 \(c_0/2\)，取小的 \(c\) 即可。于是在一份真正未加权的历史中，有正概率在两个 \(D_i^\pm\) 尚未超过一时，远处坐标的对数得分平方在某一时刻合计至少 \(c'J/d\)。对于原体窗可把距锚 \(c''(J/d)^{1/3}\) 以内的所有点一并舍去。这是近、远观测坐标的真实场微分，\(s\) 仅为报告时钟。

## 每一枚实际锚的初始得分

取上文记录正平台内任一确定锚，其 \(z_i=F_i^2\asymp h_R\)。对任意固定整数 \(k\ge1\)，两个得分函数的零时空间导数均满足
\[
 J^{-k/2}\|\partial_h^{\otimes k}\log a_i^\pm(0)\|_{\rm HS}
       \le C^k(k!)^2 .                                                \tag{13}
\]
在原开链估计中，一阶到高阶 \(\partial_h^{\otimes k} a_i^\pm(0)\) 的每项是一条通过 \(i,j_1,\ldots,j_k\) 的 \(G\) 开链，端部各一枚 \(F\)。两端之积至多 \(C h_R\)，由固定窗上界给出。把 \(i\) 固定后，沿链两向由叶到根求平方和，每个待求站点只付 \(\sup_j\sum_lG_{jl}^2\le C J\)。原组合系数总权至多 \(C^{k+1}(k+1)!(k+3)!\)。除以 \(z_i\) 后即可吸收入 \(C^k(k!)^2\)。对 \(\log a_i^\pm\) 再作普通分割展开。一个分割的 Hilbert–Schmidt 范数至多是分块范数之积，因为各块占不同指标。总计 \(\sum_\pi(|\pi|-1)!\prod_{B\in\pi}|B|!^2\le2^k(k!)^2\)，按有序块大小先求和即得。这证明 (13)，常数在所有正平台锚处统一。[原双副本全阶开链与显式组合权 (3)–(4)](overlap-marked-chaos.md)

在场原点，\(\nabla\log V_i=0\)，\(\|\nabla\log r_i\|^2/J\le C\)，\(J^{-1}\sum_j H_{ij}a_j^\pm/a_i^\pm\le C\)。共同得分的初始增长率也有
\[
 \left.\frac{d}{ds}J^{-1}\mathbb E
      \|\nabla\log V_i(h_s)\|^2\right|_{s=0}
            =J^{-2}\|\partial_h^{\otimes2}\log V_i(0)\|_{\rm HS}^2\le C .
\]
因为初值为零，Itô 漂移中只有平方变差保留。式 (12) 要求的是相对于这些尺度一致零时量的真正远处、正时增大。式 (13) 单独仍未控制从原点抵达相应停止历史的概率。

## 临界处任意宏观方向的全时双标记累积量

在同一三维严格记录上，取 \(k\) 枚预定方向 \(B_j=J^{-1/2}u_j\cdot O,\ \|u_j\|_2\le1\)。方向可以带符号、可随尺度变化。写
\[
              c_s=\mathbb E\,\operatorname{Cov}_{\pi_s}(f,g)=d/2-l(s).
\]
则对任何观测时刻、任何固定 \(k\ge1\)，有维数一致的原后验上界
\[
 \mathbb E\left|\kappa_{\pi_s}(f,g,B_1,\ldots,B_k)\right|
       \le c_s\, C^k k!\,
                 [\,k+\log(C(k+1)^2/c_s)\,]^k .                     \tag{14}
\]
在 \(c_s=0\) 时右边取零。这控制带两种原磁化平方标记的热响应的绝对值，随后才平均真正资料，允许无界平方标记。在 \(s=O(d)\) 及全部以后时刻，两枚任意确定可变方向所测的双标记 Hessian 都至多 \(C d\log^2(C/d)\)。

为证 (14)，从 \(\pi_s\) 再条件独立地抽两份重叠，记逐点和为 \(S'\)。令
\[
 K(S')=\tfrac12\,\mathbb E[(f(O)-f(O'))(g(O)-g(O'))\mid S',h].
\]
(1) 说明 \(K\ge0\)，且给定 \(S'\) 后的取向律与 \(h\) 无关。对真实资料与热样本的联合分布有 \(\mathbb E K=c_s,\ \mathbb E K^2\le C\)。第二式由条件 Jensen 和 Hölder，因为每一份报告后的热样本再平均资料，边际仍是原先验。\(f,g\) 的固定阶矩由原磁化的 Wick 界支付。对任一上列方向，同一真实原律都有 \(\nu\exp(c|B_j|)\le C\)：两独立热层的 Wick 配对给 \(\|u\cdot O\|_p\le C p (|u|^{\mathsf T}Q|u|)^{1/2}\)，严格记录有 \(\|Q\|\le CJ\)。任何一份后验样本都保留这个**无条件**指数尾。[两原副本线性重叠的统一矩界 (3)](overlap-monotone-receiver.md)

给定 \(h\)，加入确定源 \(\sum_j\lambda_j B_j\) 后的协方差恰为
\[
 \frac{\mathbb E_{\pi_s^{\otimes2}}
           [K(S')\, e^{\sum_j\lambda_j[B_j(O)+B_j(O')]}]}
      {(\pi_s e^{\sum_j\lambda_j B_j})^2}.
\]
在原点各对一枚 \(\lambda_j\) 求导，就得到 (14) 左侧的条件累积量。分母的两个倒数只需在原点取有限阶微分，展开项都是同一份资料下热矩的乘积。用另外至多 \(k\) 份条件独立后验样本实现这些矩，每个分项成为一枚非负 \(K\) 乘 \(k\) 个宏观读数，绝对系数的和至多 \(C^k k!\)。例如一个倒数第 \(m\) 阶的分拆权是各有序集合分拆，总数至多 \(C^m m!\)，乘积用 Leibniz 即得。各读数可能共用同一份热样本，也可在上界中把分子里的和展开成两个选择。在真实联合律中，这里所有绝对读数最大值 \(M\) 满足 \(\mathbb E[K\mathbf1_{M>x}]\le\min\{c_s,C(k+1)e^{-cx}\}\)，只用并集界、\(K\) 的二阶矩及每份样本的原指数尾。对尾积分给 \(\mathbb E KM^k\le c_s[C(k+\log(C(k+1)^2/c_s))]^k\)。全过程保留 \(K\) 的真实小质量，证明 (14)。

同一正权还控制**非零实宏观源**。取单枚 \(B\) 和 \(|\lambda|\le c_*\)，\(c_*>0\) 足够小，便有
\[
 c_s\exp[-C|\lambda|\log(C/c_s)]
 \le\mathbb E\,\operatorname{Cov}_{\pi_{h+\lambda B}}(f,g)
 \le c_s\exp[C|\lambda|\log(C/c_s)].                                \tag{15}
\]
这里 \(h+\lambda B\) 代表在原实际环境中额外乘以 \(e^{\lambda B(O)}\)，资料律始终取未加这枚源的真实植入律。写 \(M_\lambda=\pi_h e^{\lambda B}\)。对 \(\lambda\ne0\)，\(|\log M_\lambda|/|\lambda|\) 在资料下有一致指数尾。上尾用 \(\mathbb E M_\lambda^{c/|\lambda|}\le\nu e^{c\,\operatorname{sgn}(\lambda)B}\le C\)，下尾用 Jensen 的 \(\log M_\lambda\ge\lambda\pi_h B\)。在以 \(K/c_s\) 加权的联合概率下，\(|B(O)+B(O')|+2|\log M_\lambda|/|\lambda|\) 的尾至多为 \(\min\{1,(C/c_s)e^{-c x}\}\)。将它在 \(C'\log(C/c_s)\) 处截开，Jensen 给 (15) 左端，积分指数尾给右端。因而 \(|\lambda|\log(C/c_s)\to0\) 时，平均剩余协方差与未加源值的比趋一。

例如对秩 \(m\) 的确定欧氏投影 \(P\)，令 \(K_{fg}(\pi_s)_{ij}=\kappa_{\pi_s}(f,g,O_i/\sqrt J,O_j/\sqrt J)\)。(14) 沿任一正交基求和给 \(\mathbb E|\operatorname{tr}(P K_{fg}(\pi_s))|\le C m c_s\log^2(C/c_s)\)。这项真正临界的方向估计足以控制缓慢增加的确定测量秩。将其换成事后随整份数据挑选的方向或原全体格点迹，还需补足空间代价。

## 整张格点张量只加一段普通磁传播

令 \(X=O_I/\sqrt J,\ K=Q_I/J,\ A=G_I/\chi_R\)。对每个固定 \(k\ge1\)，上述双标记的**全体微观坐标**满足
\[
 \boxed{\quad
 \mathbb E\left\|\kappa_{\pi_s}\big(f,g,(AX)^{\otimes k}\big)\right\|_{\rm proj}
 \le c_s C^k k![k+\log(C(k+1)^2/c_s)]^k,\qquad s\ge0 .
 \quad}                                                              \tag{16}
\]
这里使用欧氏空间的投影张量范数，即把张量分为秩一项之后取各项因子范数乘积之和的下确界，\(k=2\) 时就是矩阵迹范数。因此每个方向只接一段原单层二点函数后，整个有源 Hessian 的迹范数都至多 \(C c_s\log^2(C/c_s)\)。界允许看完整份资料再选择算子范数至多一的测试，无需预先限制其秩。

事实上 \((G_I^2)_{ij}\le C J\) 由平方行和的 Cauchy 得到，且 \(\sum_{ij}G_{ij}^2\le C nJ\)。故
\[
        \operatorname{tr}(A K A)\le C nJ/\chi_R^2\le C.
\]
因 \(A\) 逐项非负，分别对各行应用两层 Wick，随后对坐标平方和用 Minkowski，得 \(\|\|AX\|_2\|_{L^p(\nu)}\le Cp\sqrt{\operatorname{tr}(AKA)}\le C'p\)，\(p\ge2\)。这是真正零场下整个阵列欧氏范数的一致指数尾。在 (14) 的证明中改让每个 \(B_j\) 取值于此欧氏空间。有限次分拆的每项是正锚 \(K(S')\) 乘若干后验样本所给的秩一张量。它的投影范数正是所有因子欧氏范数的乘积。每份样本的 \(\|AX\|_2\) 在整体资料平均后都有刚证的尾界，所以同一尾积分逐项支付，给 (16)。

亦能直接保留重叠自身的多段核。若 \(M=\sum_a v_a v_a^{\mathsf T}\) 各 \(v_a\) 逐项非负，则 \(\mathbb E|\operatorname{tr}(M K_{fg}(\pi_s))|\le C c_s\log^2(C/c_s)\operatorname{tr}(MK)\)，因每方向在 (14) 可取自己的 Wick 方差尺度 \((v_a^{\mathsf T}Kv_a)^{1/2}\)。\(K\) 本身具有这样的分解。取两份独立零场 FK 分量划分，其公共细分的分块常一矩阵之期望即为 \(Q_I\)。各正整数幂也保留这类分解。在 \(G_{ij}\le C h_R[R/(1+|i-j|)]^p,\ p<3/2\) 的记录上，每个整数 \(q>3/(3-2p)\) 都有 \(\operatorname{tr}K^q\le C_{p,q}\)。用 \(b(x)=C R^{2p-3}(1+|x|)^{-2p}\mathbf1_{|x|\le C'R}\) 逐边上盖，得到 \(\operatorname{tr}K^q\le C n(b^{*q})(0)\le C n\|b\|_{q/(q-1)}^q\le C_{p,q}\)，末步是壳求和。因此 \(M=K^{q-1}\) 的整网迹同样受到真正的全时小量控制。式 (16) 只需平方行和，以单层磁腿获得全部阶数和整个张量的比较。未平滑的原格点时间导数仍涉及许多共数据的高频腿。

还可在布朗漂移中辨认这个空间截断。写 \(c_f=\operatorname{Cov}_{\pi_s}(f,X)\)、\(c_g=\operatorname{Cov}_{\pi_s}(g,X)\)，并令 \(v_{fg}=\kappa_{\pi_s}(f,g,X)\)、\(m=\pi_s X\)。上述任意完全正矩阵 \(M\) 满足
\[
 \begin{split}
 D_M&=\tfrac12\operatorname{tr}(M K_{fg})+ m^{\mathsf T}M v_{fg}
      =\tfrac12\kappa_{\pi_s}(f,g,X^{\mathsf T}MX)-c_f^{\mathsf T}M c_g,\\
 \mathbb E|D_M|&\le C c_s\log^2(C/c_s)\operatorname{tr}(MK).         \tag{17}
 \end{split}
\]
第一行将 \(X^{\mathsf T}MX\) 看作一枚整体观测来取三阶累积量，按二次组拆分即得。对第二项 \(m^{\mathsf T}Mv_{fg}\)，沿 \(v_a\) 展开，在 (14) 的一次标记证明里额外插入一份独立条件样本的 \(v_a\cdot X\)。同一真实尾积分付两项宏观磁腿，得到 (17)。实际对角时钟用 \(M=I\)，此时 \(|X|^2=|I|/J\) 确定，所以 \(D_I=-c_f\cdot c_g\)，\(-\mathbb E D_I=l'(s)\)。

以边长 \(\ell\) 的格盒常数投影 \(P_\ell\) 为例，固定体窗取完整规则盒或具有同阶边长的边缘分块。对每块其归一常向量的 \(K\) 二次型至多 \(C(\ell/R)^{3-2p}\)，块数为 \(O((R/\ell)^3)\)，故 \(\operatorname{tr}(P_\ell K)\le C(R/\ell)^{2p}\)。因 \(c_s\le d/2\)，当 \(\ell/R\gg[d\log^2(C/d)]^{1/(2p)}\) 时，整个考察时间里均有 \(\mathbb E|D_{P_\ell}|=o(1)\)。相比之下原零时的 \(-D_I=l'(0)\ge c\)。方块内的真实剩余漂移 \(D_{I-P_\ell}=D_I-D_{P_\ell}\) 由 (17) 的线性公式精确定义。它量化了剩余待控的空间尺度，仍允许与收缩时窗同时移动。
