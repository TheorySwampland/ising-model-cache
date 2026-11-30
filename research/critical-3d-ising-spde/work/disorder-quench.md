# 未知独立外场撤去后的定向翻转与识别时钟

2026-11-30，作者推导。抽一份普通 iid 高斯外场，在该场平衡抽取原单层自旋。由同一联合制备分别继续持场或在时间零撤场，两边都运行全部格点上的速率一最近邻热浴。即使从头到尾隐藏外场，实际自旋翻转路径在 \(T\asymp\chi_R/R^{3/2}\) 已有正的识别优势，更长时间可使误判趋零。另一方面，两边在任一 \(T=o(\chi_R)\) 的单时全构形仍有趋零的总变差。这两个结论在严格二点记录上无需假设原 Binder 缺口趋零。另在 \(D_R\to0\) 时，撤场瞬间由时间反演读出的逐格点定向力，在加权平方和意义下趋于确定负二次势的导数。

## 场平均与同一条热浴边

用方差一的题面磁化 \(Y=\sum_i a_i\sigma_i\)，\(G_{ij}=\mu(\sigma_i\sigma_j)\)，\(F=Ga\)，\(w_i=a_i/F_i\)，\(X_i=\sqrt{w_i}\sigma_i\)，\(p_i=\sqrt{a_iF_i}\)，\(K=\mu XX^\mathsf T\)，\(Kp=p\)，\(\|p\|=1\)。以下涉及 \(w_i^{-1}\) 的求和只含 \(a_i>0\)。取 \(p_*<3/2\) 的严格记录。\(w_*\le C/\chi_R\)，\(\operatorname{Tr}K^2\le C\)，\(\|K\|=1\)，\(J_R=\chi_R^2/R^3\to\infty\)。正探针内部可固定一个立方 \(I\) 使 \(w_i\asymp1/\chi_R\)，且 \(|I|\asymp R^3\)。于是

\[
  B_I=\sum_{i\in I}w_i^2\asymp
  B=\sum_i w_i^2\asymp J_R^{-1},\qquad
  \sum_i F_i^2\le C\chi_R ,
\]

最后一和亦限于探针支撑。固定 \(t>0\)，抽 \(g\sim\gamma=N(0,I_{\rm mat})\)，实际场 \(h_i=\sqrt{tw_i}\,g_i\)。记 \(\pi(dg,d\sigma)=\gamma(dg)\mu_h(d\sigma)\)、\(\rho=\int\mu_h\,d\gamma\)。已有结果控制 \(\mu_h X\) 的整阵列误差和持场平衡中的单点返回面积。另有布朗观测对运动自旋、冻结自旋的识别时钟。本文直接观察撤场后的真实自旋跳跃，两个协议开始时的整个自旋分布相同。[权重与严格记录](vertical-response.md) · [iid 场阵列 (3)](observation-heat.md) · [真实热浴返回面积](random-field-response.md) · [运动输入的布朗观测](moving-observation.md)

给定除 \(i\) 外的自旋 \(\eta\)，置 \(u_i=\beta_c\sum_{j\sim i}\eta_j\)，\(c_s(u)=(1-s\tanh u)/2\)。在持场实验中，条件于初始全自旋 \((\eta,s)\) 的实际第一翻转强度是

\[
 \bar r_i(s,\eta)=\mathbb E_{\pi}\big[c_s(u_i+h_i)\mid \eta,s\big],
 \qquad
 \ell_i(\eta)=\tfrac12\log\frac{\bar r_i(-,\eta)}{\bar r_i(+,\eta)}-u_i .
 \tag{1}
\]

\(\ell_i\) 也是 \(\rho\) 的单点条件对数优势的一半扣去 \(u_i\)。事实上，条件于 \(\eta,g\) 的均值为 \(M=\tanh(u_i+h_i)\)。记 \(m=\mathbb E_\pi(M\mid\eta)\)，则 \(\rho(s\mid\eta)\bar r_i(s,\eta)=(1-\mathbb E_\pi[M^2\mid\eta])/4\)，与 \(s\) 无关。翻转的两个方向有下列共同的速率损失，统一于全部外部构形与格点，

\[
 1-\bar r_i(+,\eta)-\bar r_i(-,\eta)
 =\frac{\operatorname{Var}_\pi(M\mid\eta)}{1-m^2}
 =t w_i\operatorname{sech}^2u_i+O_t(w_i^{3/2}),\qquad
 |\ell_i|\le C_t w_i .                                               \tag{2}
\]

给定 \(\sigma\) 时，\(g\) 相对 \(\gamma\) 的对数密度在第 \(i\) 坐标的导数为 \(\sqrt t[X_i-\mu_h X_i]\)，绝对值至多 \(2\sqrt{tw_i}\)。只给定 \(\eta\) 时相同界成立，由对被消去变量的条件平均即得。单坐标条件律因此按随机序夹在 \(N(-2\sqrt{tw_i},1)\) 和 \(N(2\sqrt{tw_i},1)\) 之间，用高斯似然比的单调性即可验证。特别地，首矩为 \(O_t(\sqrt{w_i})\)、方差为 \(1+O_t(\sqrt{w_i})\)，四阶矩一致有界。Taylor 展开 \(\tanh(u_i+h_i)\)，其方差等于 \(tw_i\operatorname{sech}^4u_i+O_t(w_i^{3/2})\)，其均值等于 \(\tanh u_i+O_t(w_i)\)。因 \(|u_i|\le6\beta_c\)，(2) 随即得到；两种符号的条件概率与 \(\bar r_i\) 也均有统一正下界。

## 定向对数率比的反向二次势

记 \(C_t=K(I+tK)^{-1}\)，\(A=(I+tK)(I+2tK)^{-1}\)，\(D=t^2K(I+2tK)^{-1}=t(I-A)\)，以及

\[
 e(g)=\mu_h X-\sqrt t\,C_tg,\qquad E_t=\mathbb E_\gamma\|e(g)\|^2 .
\]

\(E_t\le C_t'\) 是无条件界。事实上 \(g\mapsto\mu_h X\) 关于 \(g\) 的 Jacobian 为 \(\sqrt t\,\operatorname{Cov}_{\mu_h}X\)，各项由 \(K\) 的对应项上盖，向量均值由翻转对称为零，Gaussian Poincaré 给其二阶矩至多 \(t\operatorname{Tr}K^2\)。若 \(d=D_R\to0\)，则 \(E_t\to0\)，在固定包络上已有正幂率。[原随机场的高斯预测](observation-heat.md) · [指定强度的幂率与矩界](observation-extrapolation.md)

考虑负二次自旋律 \(\rho^-\propto e^{-X^\mathsf T D X/2}\mu\)，其在 \(i\) 处额外条件场为

\[
 b_i(\eta)=-\sqrt{w_i}\sum_{j\ne i}D_{ij}X_j .
\]

这个预测还成立于逐点翻转的加权得分。具体地，在每个有限图上及原盒极限均有

\[
 \boxed{\quad
 \sum_i w_i^{-1}\mathbb E_\rho |\ell_i-b_i|^2\ \le\ C_t E_t .
 \quad}                                                            \tag{3}
\]

证明从实际的 \(g\mid\sigma\) 起步，与高斯 \(\kappa_\sigma=N(\sqrt t\,A X,A)\) 比较。二者对数密度之比的梯度精确等于 \(-\sqrt t\, e(g)\)。用 \(\kappa_\sigma\) 给 (1) 中的条件率积分，记所得为 \(r_i^-(s,\eta)\)。此时 \(h_i\) 是均值 \(b_i+\theta_i s\)、方差 \(\theta_i=tw_i A_{ii}\) 的高斯，故

\[
 r_i^-(s,\eta)=c_s(u_i+b_i)\,
 e^{-\theta_i/2}\cosh(u_i+b_i)
       \mathbb E\,\operatorname{sech}(u_i+b_i+\sqrt{\theta_i}Z).
 \tag{4}
\]

这由 \(N(\theta_i s,\theta_i)\) 的密度对 \(N(0,\theta_i)\) 配方得到，因子与当前符号 \(s\) 无关。故其定向率比给的额外条件场恰为 \(b_i\)。\(|b_i|\le C_t\sqrt{w_*\operatorname{Tr}K}+C_t w_*=o(1)\)，结合 (2)，两种率的对数在所需取值范围均一致 Lipschitz。

对单坐标函数 \(G_i(x)=c_s(u_i+\sqrt{tw_i}x)\) 使用 \(N((\sqrt t AX)_i,A_{ii})\) 的一维 Gaussian Stein 方程。若其解满足
\(A_{ii}\phi'-(x-(\sqrt t AX)_i)\phi=G_i-\kappa_\sigma G_i\)，则 \(\|\phi\|_\infty\le\|G_i'\|_\infty\le C_t\sqrt{w_i}\)，可由一维 OU 半群沿时间积分其导数得到。对真正 \(g\mid\sigma\) 分部积分，协方差矩阵为 \(A\) 的高斯部分消去，剩余

\[
 |\bar r_i-r_i^-|
 \le C_t\sqrt{w_i}\,
          \mathbb E_{\pi}\big[|(A e(g))_i|\mid\sigma\big].
\]

取平方、对 \(\rho\) 平均并按 \(w_i^{-1}\) 求和，右端至多 \(C_t E_t\)。\(\rho(s\mid\eta)\) 对两个符号均有统一正下界，所以可在同一 \(\eta\) 分别比较正、负方向，再由 (1)、(4) 比较它们的对数比。这证明 (3)。该证明在每次求导时仍保留完整原外场的归一化配分函数。

作为真实时间反演读数，在初态 \(\rho\) 的零场撤场链上，时刻 \(0+\) 的反演极限强度满足

\[
 \frac{r_i^{\rm rev}(\sigma)}{c_{\sigma_i}(u_i)}
 =\frac{\rho(\sigma^i)c_{-\sigma_i}(u_i)}
        {\rho(\sigma)c_{\sigma_i}(u_i)}
 =e^{-2\sigma_i\ell_i}.
 \tag{5}
\]

沿 \(d\to0\)，(3) 给 \(\sum_i F_i\ell_i+t^2 Y/(1+2t)\to0\) 于 \(L^2(\rho)\)。这里 \(F_i=p_i/\sqrt{w_i}\)，\(Dp=t^2p/(1+2t)\)，被删去的对角向量范数至多 \(t^2w_*\sqrt{\operatorname{Tr}K}=o(1)\)。既有 iid 场均值、方差预测给 \(\mathbb E_\rho Y^2\to(1+2t)/(1+t)^2\)，故此定向投影的均方极限为 \(t^4/[(1+2t)(1+t)^2]\)。

写 \(P_T^0\) 为实际零场热浴半群。撤场瞬间的真实相对熵耗散为

\[
 -\left.\frac d{dT}{\rm KL}(\rho P_T^0\Vert\mu)\right|_{T=0}
 =\tfrac12\sum_i\mathbb E_\rho
    \!\left[c_{\sigma_i}(u_i)(1-e^{-2\sigma_i\ell_i})\,2\sigma_i\ell_i\right]
 \asymp\sum_i\mathbb E_\rho\ell_i^2\le C_t/\chi_R .
 \tag{6}
\]

等号来自实际可逆翻转边的熵 Dirichlet 型与 (5)。上界不要求 \(d\to0\)：\(\mathbb E_\rho\|DX\|^2\le C_t\)，因为给定 \(g\) 的协方差算子至多 \(I_{\rm mat}\)，\(\operatorname{Tr}D^2\le C_t\)，\(\mathbb E_\gamma\|\mu_hX\|^2\le C_t\)。在 (3) 中用这些界及 \(w_*\le C/\chi_R\) 即得。若 \(d\to0\)，上段的顶模正均方与 \(\sum_i F_i^2\le C\chi_R\) 又给 (6) 的匹配下界 \(c_t/\chi_R\)。

此外，对由单点真实条件律 \(c_s(u_i+\ell_i)\) 产生的 \(\rho\)-可逆参照更新，和从相同 \(\rho\) 启动的零场真实热浴，两条路径的相对熵取参照为第一方后至多 \(C T\sum_i\mathbb E_\rho\ell_i^2\)。这是有界正强度的跳过程熵公式，平稳性只用于参照一方。因此

\[
 \|\rho P_T^0-\rho\|_{\rm TV}\le C_t \sqrt{T/\chi_R}.
 \tag{7}
\]

持场实际过程在每个固定 \(g\) 下平稳，它在任一时刻的自旋边际均为 \(\rho\)。由 (3) 同一论证还给，从相同 \(\rho\) 起步的参照更新与负二次场热浴 \(c_s(u_i+b_i)\) 的路径熵至多 \(C_t T w_* E_t\)。这项更精细的比较涉及两种按各自单点条件律构造的更新。

## 全部真实翻转识别隐藏外场的时长

记 \(\mathbb Q_T,\mathbb P_T\) 为上述持场、撤场的实际**自旋路径**律，含初始构形、实际翻转的位置与时间。两份初态都按 \(\pi\) 准备，只向观察者给自旋。令 \(T_* = B^{-1/2}\asymp\chi_R/R^{3/2}\)。则

\[
 \begin{array}{ll}
 T/T_*\to0 & \|\mathbb Q_T-\mathbb P_T\|_{\rm TV}\to0,\\
 0<\liminf T/T_*\le \limsup T/T_*<\infty
 &0<\liminf\|\mathbb Q_T-\mathbb P_T\|_{\rm TV}
 \le\limsup\|\mathbb Q_T-\mathbb P_T\|_{\rm TV}<1,\\
 T/T_*\to\infty &\|\mathbb Q_T-\mathbb P_T\|_{\rm TV}\to1 .
 \end{array}                                                       \tag{8}
\]

全部格点持续按原时钟更新。对上界可额外记录速率一的尝试时刻与输出符号，对下界只用实际翻转。

**上界。** 先用中间实验保持相同初始自旋，重新独立抽一份 iid 高斯场并保持至 \(T\)。将真实的 \(g\mid\sigma\) 逐坐标用条件分位数从独立标准高斯 \(\xi_i\) 生成。即使给定此前生成的坐标，关于 \(g_i\) 的对数高斯倾斜导数仍由 \(2\sqrt{tw_i}\) 上盖，因为余下坐标可直接积分。前述高斯随机序给出逐样本 \(|g_i-\xi_i|\le2\sqrt{tw_i}\)。在这份耦合与两份相同的速率一时钟下，两种驱动的条件 Bernoulli 更新 KL 每次至多为 \(C_t w_i^2\)，来自 \((\log\cosh)''\le1\)，允许邻居依赖全部过去。链式熵与投影给真正持场路径到中间实验的 TV 至多 \(C_t\sqrt{T B}\)。

在中间实验，给定整个既往自旋与尝试记录，独立初始 \(h_i\sim N(0,tw_i)\) 的后验按 \(i\) 分解。每次尝试的似然只添加 \(h_i S-\log(2\cosh(u_i+h_i))\)，其中当时邻居已知。令 \(\widehat h_i\) 为时间 \(s\) 的条件均值，\(N_i(s)\) 为迄今的尝试数。后验负对数密度的二阶导数至多 \((tw_i)^{-1}+N_i(s)\)。一维得分的分部积分与 Cauchy–Schwarz 给后验方差至少是该数的倒数。全方差分解遂给

\[
 \mathbb E\widehat h_i^2
 \le (tw_i)^2\,\mathbb E N_i(s)=(tw_i)^2s .
\]

对下一次尝试的预测均值展开 \(\tanh(u_i+h_i)\)，与零场的差至多 \(C(|\widehat h_i|+\mathbb E[h_i^2\mid{\rm past}])\)。零场的两个符号概率均有固定正下界，两者预测的 Bernoulli KL 由该差的平方乘常数上盖。用 \(\mathbb E h_i^4=3(tw_i)^2\) 再沿真实时间积分，中间实验到撤场路径的 KL 至多 \(C_t(T+T^2)B\)。这给 (8) 第一行。在第二行，该 KL 有界，故其 TV 严格离一；例如用 \({\rm Aff}\ge e^{-{\rm KL}/2}\)、\({\rm TV}\le\sqrt{1-{\rm Aff}^2}\)。真正持场与中间实验的 TV 在此仍趋零。

**下界。** 在观察区 \(I\) 的每格用实际翻转计数 \(N_i^{\rm flip}\)。把时段分成两个相邻的长度 \(k=T/2\) 的区间 \(J_1,J_2\)，读出

\[
 Z_i^b=\frac1k\int_{J_b}
       \frac{dN_i^{\rm flip}(s)-c_{\sigma_i(s-)}(u_i(s-))\,ds}
            {c'_{\sigma_i(s-)}(u_i(s-))},\quad
 A_I=\frac1{B_I}\sum_{i\in I} w_i Z_i^1Z_i^2 .                       \tag{9}
\]

\(c_s'(u)=-s\operatorname{sech}^2(u)/2\) 记录翻转的方向，绝对值在零场最近邻区间有固定正下界。只需知道 \(I\) 及其最近邻的自旋跳跃。给定潜在 \(h\)、初态及过去，每格翻转在持场时的实际瞬时强度是 \(c_{\sigma_i}(u_i+h_i)\)。Taylor 公式给

\[
 Z_i^b=h_i+M_i^b+r_i^b,\qquad |r_i^b|\le C h_i^2 .
\]

\(M_i^b\) 是除以 \(k\) 的补偿跳鞅增量，不同格点的可预见交叉变差为零。条件于该段开始时的历史和场，任意该时已知的实系数 \(a_i'\) 满足 \(\mathbb E(\sum a_i'M_i^b)^2\le Ck^{-1}\sum (a_i')^2\)。撤场时同式取 \(h_i=0,\ r_i^b=0\)。因而撤场下 \(\mathbb E A_I=0,\ \mathbb E A_I^2\le C/(k^2 B_I)\)。持场时，直接对两段的鞅先后条件化，得到

\[
 \left\|A_I-\frac1{B_I}\sum_{i\in I}w_i h_i^2\right\|_2
 \le C_t\left\{\frac1{k\sqrt{B_I}}
 +\sqrt{\frac{w_*}{k B_I}}+\frac1{\sqrt k}+\sqrt{w_*}+w_*\right\}.
 \tag{10}
\]

第一项来自两鞅乘积，第二项来自以已知 \(h_i\) 对单段鞅加权。含 \(r_i^b\) 的项分别用 \(\|h_i^3\|_2\le C_t w_i^{3/2}\)、\(\|h_i^4\|_2\le C_t w_i^2\)、\(\|h_i^2 M_i^a\|_2\le C_t w_i/\sqrt k\) 后以三角不等式求和。持场边际的 \(g_i\) 仍独立标准高斯，故 (10) 中被扣读数的均值恰为 \(t\)，标准差至多 \(C_t w_*/\sqrt{B_I}=O(R^{-3/2})\)。当 \(k\sqrt{B_I}\to\infty\)，(9) 在撤场下趋零、在持场下趋 \(t\)，均为均方收敛，用阈值 \(t/2\) 即得 (8) 的第三行。

在临界窗口 \(k\sqrt{B_I}\asymp1\)，两边的二阶矩有界。两段鞅的同点乘积以及带 \(h_i\) 的单鞅项均有精确零期望，含 \(r_i^b\) 的误差仍为 \(o(1)\)，因 \(k\to\infty,w_*\to0\)。故持场与撤场的期望差趋 \(t\)。由 \(|\mathbb E_Q A-\mathbb E_P A|^2\le2\|Q-P\|_{\rm TV}(\mathbb E_Q A^2+\mathbb E_P A^2)\) 得到 (8) 中间一行的严格正下界。

## 临界识别窗口的可达误判率

可令 (9) 的报告在临界窗口具有显式极限律。取固定

\[
 v_*>\max_{s=\pm1,\ |u|\le6\beta_c}c_s(u)/c_s'(u)^2 .
\]

给每个 \(Z_i^b\) 加一个额外的中心高斯。给定已观察到的真实路径后，这些高斯独立，其方差取

\[
 k^{-2}\int_{J_b}\left(v_*-\frac{c_{\sigma_i}(u_i)}
                                    {c'_{\sigma_i}(u_i)^2}\right)ds .
\]

把所得读数按 (9) 求和，记为 \(\widetilde A_I\)。若 \(k\sqrt{B_I}\to\alpha\in(0,\infty)\)，则

\[
 \widetilde A_I\ \Longrightarrow\
 \begin{cases}
 N(0,v_*^2/\alpha^2),&\text{撤场},\\
 N(t,v_*^2/\alpha^2),&\text{持场}.
 \end{cases}                                                        \tag{11}
\]

该随机化可在取得整份实际跳跃记录后进行。采用阈值 \(t/2\) 时两种误判概率均趋于 \(\Phi[-t\alpha/(2v_*)]\)，\(\Phi\) 为标准高斯分布函数。

证明时以各点独立布朗运动的随机积分生成同样的附加高斯，记补充后的跳鞅增量为 \(\widetilde M_i^b\)。在一个时段内其可预见二次变差率为 \(k^{-2}[v_*+O(|h_i|)]\)，撤场时恰为 \(v_*/k^2\)。持场的 \(\max_{i\in I}|h_i|=o_{\mathbb P}(1)\)，因为 \(w_*\log(2+|I|)\to0\)。两种情形在每格的括号率都有统一 \(C/k^2\) 上界，跳幅至多 \(C/k\)，故 \(k\ge1\) 时有 \(\mathbb E|\widetilde M_i^b|^4\le C/k^2\)。各格的平方鞅 \((\widetilde M_i^b)^2-\langle\widetilde M_i^b\rangle\) 两两正交，因为各格真实翻转没有同时跳跃，布朗驱动也正交。由第一段的这些平方鞅与 \(\sum_i w_i^4/B_I^2\to0\)，得

\[
 \frac{k}{B_I}\sum_{i\in I}w_i^2(\widetilde M_i^1)^2
                \ \longrightarrow\ v_* \quad\text{依概率}.
\]

于是第二段正交鞅 \(B_I^{-1}\sum_i w_i\widetilde M_i^1\widetilde M_i^2\) 的末端可预见二次变差趋于 \(v_*^2/\alpha^2\)。这一段的每次跳幅至多 \(C\max_i|w_i\widetilde M_i^1|/(k B_I)=o_{\mathbb P}(1)\)；用第一段四阶矩求和，其四次期望上界为 \(Cw_*^2/(k^6B_I^3)\to0\)。故鞅中心极限定理适用。将有界括号和四阶矩用于 (10) 的各余项，除两段鞅乘积外，它们在该窗口均趋零；被扣的 \(B_I^{-1}\sum w_i h_i^2\) 分别趋于 \(0,t\)。这证明 (11)。

特别在 \(\chi_R/R^{3/2}\ll T\ll\chi_R\)，完整实际翻转路径的最优识别成功率趋一，(7) 却使每个单时全构形的识别优势趋零。同一实验里的微观时间记忆足以支付 (8)，取得非高斯子列仍需三维原模型对 (3) 所预测定向力的固定幅度偏离。所有比较可在有限自由盒先做，在每个固定 \(R,T\) 时再耗尽外盒。两种实际强度仅在有限外场支撑上改变，图形构造的有限时有序传播、局部标记点过程似然和原无限自由态的条件核也直接给同一组界。
