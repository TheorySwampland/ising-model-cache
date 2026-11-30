# 真实随机场响应在隔层中需要多少访问和扩散时间

2026-11-30，作者推导。在原最近邻格点 Langevin 扩散的一条正磁响应路径上，只计算它在宽 \(L\) 的分离层中的访问。每次访问再独立以概率 \(\lambda\) 杀灭时，剩余的跨层协方差至多为 \(C_s e^{-c_s L\sqrt\lambda}\) 乘两端方差的几何平均。这个空间估计对每一份已经施加的普通实场及每一份已经固定的钉成立。还可以把访问分成实际 \(\operatorname{sech}^2\) 大、小的两类，以弱活动时的实际扩散停留补偿其中一类。

在 \(1<p_*<3/2\) 的严格二点记录上，令层内的公平硬钉密度为 \(1-e^{-t/\chi_R}\)，或施加方差为 \(t/\chi_R\) 的 iid 普通高斯场。对于充分小的固定 \(t>0\)，真实受扰模型的平均跨层协方差有常数下界，而在零场路径每次访问时独立按同率杀灭，所得量趋零。此处已有真实三维模型中的差距，无需假设原 Binder 缺口趋零。

## 行指标的真实时钟

设有限自由盒中两枚非负自旋磁源 \(F_\pm=a_\pm\cdot\sigma\) 的支撑分离。外场 \(h\) 固定，可正可负。若有硬钉，冻结的自旋只在未钉邻居处产生普通外场，沿用原局域提升时也可保留其常漂移并删去该列的 Hessian 插入。写 \(H_h\) 为连续边际的正标量生成元，\(\ell_i=Q_{\cdot i}\)，\(v_i(z)=\operatorname{sech}^2((Q^\mathsf Tz)_i+h_i)\)，这里使用被动坐标。令

$$
 A=H_h I+I-\sum_{i\ {\rm live}}v_i\ell_i\ell_i^\mathsf T,\qquad
 D_\pm=\langle c_\pm,A^{-1}c_\pm\rangle
       =\operatorname{Var}_h F_\pm+|c_\pm|^2 .
$$

格点行上的 \(c_\pm\) 等于 \(a_\pm/s\)，键行上为零，提升 \(s>1\) 固定。一形式型为非负，有限盒中有正谱隙。对两个分离的源，\(\langle c_+,A^{-1}c_-\rangle=\operatorname{Cov}_h(F_-,F_+)\) 是正路径测度 \(\Theta_h^{-+}\) 的总质量。[局域提升](lattice-langevin.md) · [实际访问与时间的正展开 (1)–(2)](langevin-response.md)

在原 Duhamel 路径的每个相邻访问之间保留中间的行索引 \(r\)。访问 \(i\) 时从行 \(r\) 到 \(r'\) 的因子正是 \(v_i(z)\ell_{ir}\ell_{ir'}\)，这里简写 \(\ell_{ir}=(\ell_i)_r\)。两次访问之间保持行不变；将这些行求和便恢复原路径的 \(B_{ij}\) 因子。因此 \(r(u)\) 是在同一正测度上一次有限离散抽样可取得的分段常数行记录，\(z_u\) 始终为原扩散轨迹。总年龄记 \(T_{\rm path}\)。

取分离层 \(S\) 和行上的函数 \(\psi\in[0,L]\)，在两源分别恒为 \(0,L\)。同一列 \(\ell_i\) 内的行的 \(\psi\) 振幅至多一，且 \(\psi\) 有变化的列全部在 \(S\)。宽度为 \(L+O(1)\) 的完整平直隔层或完整立方环壳可取截断的法向距离，留一个固定格距的边沿；有孔或开口时须检查上述分离条件。设 \(S^+\) 为 \(S\) 的列所涉及的行。

给每个层内格点指定可测函数 \(0\le\pi_i(z)\le1\)。定义同一环境中的非负率

$$
 d_r(z)=\sum_{i\in S\ {\rm live}}(1-\pi_i(z))\,v_i(z)\,
                    \ell_{ir}\|\ell_i\|_1 .
$$

对 \(0<\lambda\le1\) 有统一估计

$$
 \int
 \prod_{j:i_j\in S}\big[1-\lambda\pi_{i_j}(z_{u_j})\big]\,
 \exp\!\left[-\lambda\int_0^{T_{\rm path}} d_{r(u)}(z_u)\,du\right]\,
 d\Theta_h^{-+}
 \ \le\ \sqrt{2D_-D_+}\,e^{-c_s L\sqrt\lambda}.
 \tag{1}
$$

证明。将 \(A\) 加上乘法算子

$$
 \lambda(B_\pi+B_d),\qquad
 B_\pi=\sum_{i\in S\ {\rm live}}\pi_i v_i\,\ell_i\ell_i^\mathsf T,
 \qquad B_d=\operatorname{diag}_r d_r .
$$

所得 \(A_\lambda\) 非负，且非对角传播仍为非负核。其预解式的两源配对等于 (1) 左边：Duhamel 展开使每次层内插入乘 \(1-\lambda\pi_i\)，每段未换行的传播则由标量 Feynman–Kac 给出所示时间积分。对角零次项不连接两个根。

令 \(u=A_\lambda^{-1}c_-\ge0\)，\(w=e^{k\psi}u\)。将方程与 \(e^{2k\psi}u\) 配对。标量梯度能量与所有行对角势都与此行权交换。对称化后，从方程到 \(\langle w,A_\lambda w\rangle\) 的额外项只有原吸引耦合各项乘 \(\cosh(k(\psi_r-\psi_{r'}))-1\)。对 \(0<k\le1\)，它们非负，总和至多

$$
 Ck^2\sum_{i\in S}\mathbb E_{\rho_h}\,v_i(\ell_i\cdot w)^2
 \ \le\ C k^2\langle w,(B_\pi+B_d)w\rangle .
$$

第一步使用 \(w_r\ge0\) 及只有层内列出现空间变化；第二步对 \(1-\pi_i\) 部分用 \((\ell_i\cdot w)^2\le\|\ell_i\|_1\sum_r\ell_{ir}w_r^2\)。而 \(A_\lambda\succeq\lambda(B_\pi+B_d)\)。取 \(k=c_s\sqrt\lambda\) 后吸收半数能量，得到 \(\langle w,A_\lambda w\rangle\le2\langle c_-,u\rangle\le2D_-\)。再以 \(c_+\) 作型的 Cauchy–Schwarz，在其支撑提出 \(e^{-kL}\)，并用 \(\langle c_+,A_\lambda^{-1}c_+\rangle\le D_+\)，即得 (1)。所有算子可先加同一正质量，再撤去；这个估计与盒的谱隙无关。

## 层内的计数、年龄与实际局域活动

令 \(N_S\) 为层内全部访问数，重复访问逐次计。式 (1) 取 \(\pi_i=1\) 给 \(d_r=0\) 和 \(\Theta_h^{-+}[(1-\lambda)^{N_S}]\le \sqrt{2D_-D_+}e^{-c_sL\sqrt\lambda}\)。若取 \(\pi_i=0\)，则得到对纯连续时间的估计，且 \(d_r\le C_s{\bf1}_{S^+}(r)\)。令 \(\ell_S=\int_0^{T_{\rm path}}{\bf1}_{S^+}(r(u))\,du\)。两种短穿过事件均有上界

$$
 \Theta_h^{-+}(N_S\le m)+\Theta_h^{-+}(\ell_S\le m)
  \ \le\ C_s\sqrt{D_-D_+}\exp[-c_s\min\{L,L^2/(1+m)\}] .       \tag{2}
$$

实际上可预定 \(0<\epsilon<1\)，只计算 \(v_i(z_{u_j})\ge\epsilon\) 的实际访问 \(N_{S,\epsilon}\)。式 (1) 对应选取这些指示函数，并有 \(d_r\le C_s\epsilon{\bf1}_{S^+}(r)\)。故 (2) 同一右端也上盖

$$
          \Theta_h^{-+}\!\left(N_{S,\epsilon}+\epsilon\ell_S\le m\right).
 \tag{3}
$$

调整常数即可。具体地，在事件内，(1) 权至少为 \(e^{-C_s\lambda m}\)（取 \(\lambda\le1/2\)），优化 \(\sqrt\lambda\) 至 \(c_s\min(1,L/(1+m))\)。这些结论允许按物理外场实现再平均，完全保留该场对标记、轨迹和环境的共同选择。

例如 \(L\asymp R\)、\(D_\pm\le C\)。如果某强度 \(t\ge1\) 下实际平均跨层协方差至少为 \(c(1+t)^{-2}\)，则对充分大的 \(R\) 和够小的固定 \(c'>0\)，至少半数平均跨层质量须满足 \(N_{S,\epsilon}+\epsilon\ell_S\ge c'R^2/\log(2+t)\)。结论也适用于固定 \(t\) 后先取 \(R\) 极限的正下界。于是，若强访问不足，就必须在被扰动层内付出至少 \(c'R^2/[\epsilon\log(2+t)]\) 的实际扩散时间。早先的[分开端点传播界](crossed-noise.md)约束总年龄，此处外部游程再长也无法支付 (2)–(3) 的层内读数。

## 公平硬钉和普通 iid 场上的逐次杀灭检验

取 \(1<p_*<3/2\) 的严格二点记录。选两个固定正磁化及围住一侧的完整立方壳，源与壳的两边界皆相距 \(cR\)，所有位置放在记录的二点下界窗口内。用题面方差归一化，有 \(\operatorname{Cov}_0(F_-,F_+)\ge c_0>0\)，两自方差有一致上界。记 \(F_i^\pm=\operatorname{Cov}_0(F_\pm,\sigma_i)\)。在壳内 \(F_i^\pm\le C\sqrt{\chi_R/R^3}\)，且 \(K=(G_{ij}/\chi_R)_{i,j\in S}\) 有 \(\operatorname{Tr}K^2\le C\)。后者用严格点态包络的平方在三维可积。有限自由盒可在每个 \(R\) 先取到使跨源下界保留，再行穷竭。[严格二点记录](interior-response.md) · [两枚分离端点与真实响应路径](response-intersection.md)

以下简记一项小强度输入。对所有够小的固定 \(t>0\)，分别有

$$
 \mathbb E_{\rm iid\ Gaussian}\operatorname{Cov}_{h}(F_-,F_+)\ge c,\qquad
 \mathbb E_{\rm iid\ fair\ pin}\operatorname{Cov}_{A,\xi}(F_-,F_+)\ge c .
 \tag{4}
$$

先抽原自旋，再观察壳内自旋的高斯信道，信息强度在每点按 \(dt/\chi_R\) 增加。后验交叉协方差对数据平均的下降率为 \(\sum_{i\in S}\mathbb E[C_{-,i}C_{+,i}]/\chi_R\)，其中 \(C_{\pm,i}\) 是当前后验协方差。这由条件均值鞅的括号得到，两个条件均值的协方差增长量正好补偿热协方差。任意普通场的二点比较给 \(0\le C_{\pm,i}\le F_i^\pm\)，故下降率至多为常数。对硬钉，按每点 \(1/\chi_R\) 的独立指数时钟揭示原始符号，已钉点跳过。每次揭示使后验平均交叉协方差下降 \(C_{-,i}C_{+,i}/\operatorname{Var}(\sigma_i\mid\text{已有数据})\)。活点的分母由单点有限能量至少为 \(\operatorname{sech}^2(6\beta_c)\)，分子同受零场控制。两个植入实验的平均热协方差因此均至少为 \(c_0-Ct\)。[高斯观测鞅](strong-observation.md) · [硬钉的单点回归](shell-relaxation.md) · [任意实场二点比较](https://arxiv.org/abs/2107.09243)

用 \(L\) 表示植入数据对独立底测度的似然。高斯情形 \(\mathbb E_{\rm iid}L^2=\mu^{\otimes2}\exp[(t/\chi_R)\sum_{i\in S}\sigma_i\sigma'_i]\)。硬钉底测度每点独立保留的概率为 \(p=1-e^{-t/\chi_R}\)，符号独立公平；给定集合的似然为 \(\mu\prod_{i\in A}(1+\xi_i\sigma_i)\)。因此其二矩为 \(\mu^{\otimes2}\prod_{i\in S}(1+p\sigma_i\sigma'_i)\le\mu^{\otimes2}\exp[p\sum_i\sigma_i\sigma'_i]\)。这两项对小 \(t\) 一致有界。展开偶阶矩，用原零场 Ising 的 Wick 矩上盖逐项换成两份独立同协方差高斯，得到上界 \(\det(I-t^2K^2)^{-1/2}\)，硬钉用 \(p\chi_R\le t\)。严格平方和界支付该行列式。由于热交叉协方差 \(C_{\rm cross}\) 本身在 \([0,C]\)，Cauchy–Schwarz 给 \((\mathbb E_{\rm iid}L C_{\rm cross})^2\le C\mathbb E_{\rm iid}L^2\,\mathbb E_{\rm iid} C_{\rm cross}\)。这证明 (4)，也给两种实际 iid 实验中固定正概率的跨层读数。[原自旋重叠矩与高斯比较](vertical-response.md)

现在在未扰动真实路径上，每次层内访问都独立以概率 \(p\) 杀灭。由 (1) 其跨层质量至多为

$$
                  C\exp[-cR\sqrt{t/\chi_R}]=o(1).                 \tag{5}
$$

这里 \(\chi_R/R^2\to0\) 已由 \(p_*>1\) 的点态定义与 MMS 保证。即使在 (4) 的两种真实受扰环境中继续对其**自己的**路径施加同率逐次杀灭，(5) 亦成立。故固定小强度时，至少常数量级的实际跨程来自那些在层内躲过既有空间硬钉、却会被逐次新抽的同率杀灭删除的记录；普通 iid 场的真实穿越也抵达相同层内时间规模。

## 在同一零场路径上积掉真正的钉

仅使用隔层内的一类棋盘格也保留 (1)–(5)。取偶格作 \(S\)。把每条键行的 \(\psi\) 赋为其唯一奇端点的空间权。于是奇格列所含的行具有相同权，所有空间变化都由偶格列支付。偶格列的振幅至多二，缩放常数并在隔层两边留两步余量即可。此选择还保证 \(\ell_i\cdot\ell_j=0\) 对不同的 \(i,j\in S\) 成立。

在同一零场实际 Langevin 轨迹上记 \(P_i(u)=\ell_i\cdot z_u\)，\(m_i(u)=\tanh P_i(u)\)。对 \(\epsilon=\pm1\)，定义

$$
 \begin{aligned}
 E_{i,\epsilon}(T)&=
 \exp\!\left\{\frac1{\sqrt2}\int_0^T(\epsilon-m_i)\,\ell_i\cdot dW_u
       -\frac{|\ell_i|^2}{4}\int_0^T(\epsilon-m_i)^2\,du\right\},\\
 f_{i,\epsilon}(T)&=\tfrac12(1+\epsilon m_i(0))E_{i,\epsilon}(T),
       \qquad f_i(T)=f_{i,+}(T)+f_{i,-}(T).
 \end{aligned}                                                     \tag{6}
$$

每个 \(f_i\) 在普通零场扩散上是初值为一的正鞅；固定有限年龄时的指数可积性由被积过程有界给出。下文沿响应记录取 \(T=T_{\rm path}\)，此时仍保留整条原轨迹对这些量的偏置。

给定棋盘钉集 \(A\)，将真钉符号依其原边际 \(\mu(\sigma_A=\xi)\) 抽取时，跨响应对符号平均精确等于

$$
 \int {\bf1}_{A\cap\mathcal R=\varnothing}\prod_{i\in A} f_i(T)\,d\Theta_0^{-+},
 \qquad \mathcal R=\{i\in S:\text{路径至少访问 }i\text{ 一次}\}.
$$

证明为一次有限时 Girsanov 变换。在被动坐标，固定 \(\sigma_A=\xi\) 的初态密度比为 \(\prod_{i\in A}(1+\xi_i m_i(0))/(2^{|A|}\mu(\sigma_A=\xi))\)，这用到给定 \(z_0\) 时自旋独立。真实漂移增加 \(\sum_{i\in A}(\xi_i-m_i)\ell_i\)。各列正交，故布朗指数恰为 \(\prod_i E_{i,\xi_i}\)。同一 \(z\) 的未钉列 Hessian 插入完全相同，钉列被删除。先对固定年龄的正级数逐项变换，再用 Tonelli 积分；全时间质量由有限盒平稳协方差给出。最后依原边际平均 \(\xi\) 正好消去初态分母。这个论证没有把远处格点的环境当作独立。

若每点以概率 \(p\) 独立选中，进一步平均给

$$
 \overline C_{\rm planted}
   =\int (1-p)^{|\mathcal R|}
       \prod_{i\in S\setminus\mathcal R}[1+p(f_i(T)-1)]\,d\Theta_0^{-+}.
 \tag{7}
$$

所以单独用实际路径上不同格点的个数，遗漏的正随机乘子只取自从未访问过的候选格点。对**独立公平符号**也有精确版本。在固定 \(A\) 的上式被积函数中，再乘

$$
 \mathbb E_{\otimes b_i}\!\left[
     \{2^{|A|}\mu(\sigma_A=\xi)\}^{-1}\right],
 \qquad b_i(\epsilon)=f_{i,\epsilon}(T)/f_i(T),
 \tag{8}
$$

再平均独立掩码即可。这是每份记录内对独立局域符号作的一次静态似然校正。对全格 iid 掩码，严格记录上出现任意相邻双钉的概率至多 \(C R^3p^2=o(1)\) 于每个固定 \(t\)，因为 \(\chi_R\ge c_\zeta R^{3-p_*-\zeta}\)。这些异常掩码对真实平均跨协方差的贡献为 \(o(1)\)，其余掩码对固定 \(A\) 的 (6)–(8) 仍成立。对完整棋盘候选集，(7) 则是逐尺度的等式。

式 (7) 给定量二择。固定 (4) 中够小的 \(t>0\)，选择 \(b>0\) 使 \(\overline C_{\rm planted}\ge b\)。设 \(C_0\) 上盖零场跨路径总质量，取固定 \(M\) 使 \(C_0e^{-M}<b/8\)。再由 (2) 取固定小 \(c_1>0\) 使 \(\Theta_0^{-+}(N_S<c_1R^2)<b/8\)。则至少一个结论成立，

* 真零场跨路径在 \(N_S\ge c_1R^2\)、\(|\mathcal R|\le M/p\) 上的质量至少为 \(b/4\)。在这些实际记录中，每个不同层内格点的平均访问次数至少为 \(cR^2/\chi_R\to\infty\)。
* 从未访问的层内候选格点提供的**带符号**补偿有常数下界，

$$
 \int(1-p)^{|\mathcal R|}
       \left\{\prod_{i\notin\mathcal R,\ i\in S}[1+p(f_i(T)-1)]-1\right\}
               d\Theta_0^{-+}\ \ge b/2 .
 \tag{9}
$$

确实，若第一项不成立，将独立按不同格点杀灭所得的基准质量分成上述两个异常集和 \(|\mathcal R|>M/p\)，其总和小于 \(b/2\)。用 (7) 即得 (9)。对单点钉还可校准该补偿，\(\int_{{i\notin\mathcal R}}(f_i-1)d\Theta_0^{-+}=\Theta_0^{-+}(i\in\mathcal R)-F_i^-F_i^+\)，因为单点真符号的平均回归恰使静态交叉协方差下降 \(F_i^-F_i^+\)。

## 普通场的局部路径积分

同一棋盘层允许把每一个普通高斯场坐标只积分一次，同时保留原路径对该点的全部回访。令 \(\Gamma_i=N(0,q_i)\) 相互独立，\(M(h)=\mu e^{h\cdot\sigma}\)，\(b_i(h,u)=\tanh(P_i(u)+h)-m_i(u)\)。给定零场路径记录定义

$$
 \begin{aligned}
 D_i(h)&=
 \frac{\cosh(P_i(0)+h)}{\cosh P_i(0)}
 \exp\!\left\{\frac1{\sqrt2}\int_0^T b_i(h,u)\ell_i\cdot dW_u
             -\frac{|\ell_i|^2}{4}\int_0^T b_i(h,u)^2du\right\}
 \prod_{j:i_j=i}\frac{\operatorname{sech}^2(P_i(u_j)+h)}
                         {\operatorname{sech}^2P_i(u_j)},\\
 I_i&=\int D_i(h)\,d\Gamma_i(h),\qquad
 d\widehat\Gamma_i(h)=D_i(h)d\Gamma_i(h)/I_i .
 \end{aligned}
$$

对每个有限访问记录，一维积分几乎处处有限且为正。这由固定有限年龄下指数鞅的一致矩界、固定有限次插入和高斯场尾得到，或先在 \(|h|\le n\) 截断，再以 Tonelli 取极限。对真正未植入的 iid 普通场，其平均跨程精确为

$$
 \mathbb E_{\Gamma}\operatorname{Cov}_h(F_-,F_+)
 =\int \left(\prod_{i\in S}I_i\right)
       \mathbb E_{\otimes\widehat\Gamma_i}\big[M(h)^{-1}\big]\,d\Theta_0^{-+}.
 \tag{10}
$$

证明仍用 (6) 的布朗换律。初态在每点产生所示 \(\cosh\) 比，归一化只产生一份 \(M(h)^{-1}\)；实际 Hessian 路径在访问该点的各年龄分别产生所示 \(\operatorname{sech}^2\) 比。若使用植入场，只需将 (10) 中的最后期望换成 \(e^{-\sum_iq_i/2}\)。

## 长程记录局部识别所处的环境

上述环境似然在真正承担穿越的长年龄上可以与零场极端分离。取隔层内 \(n\) 个候选格点，不限棋盘类别。每个点可有已实现的普通场 \(h_i\)，或已钉为正、负；后者记 \(h_i=\pm\infty\)。写 \(b_i=\min(1,|h_i|^2)\)，\(J_h=\sum_i b_i\)。保留所有原站点行，硬钉产生的漂移在该站点行是已钉的常数项。只读取候选区上的如下统计量，

$$
 Z_i(T)=\frac{z_{i,{\rm site}}(T)-z_{i,{\rm site}}(0)
       +\int_0^T[z_{i,{\rm site}}(u)-s\tanh P_i(u)]du}{sT},
 \qquad \mathcal D(T)=\sum_i Z_i(T)^2 .                            \tag{11}
$$

它使用局部磁场坐标和年龄，并不需要样本中的外场值、钉的位置或符号。存在只依赖提升的 \(c,C,\gamma>0\) 使得，对任何确定的 \(j\le J_h\)，若 \(j\ge C\)、\(jT_0\ge Cn\)，则

$$
 \begin{aligned}
 &\Theta_0^{-+}(T_{\rm path}\ge T_0,\ \mathcal D(T_{\rm path})\ge\gamma j)
  +\Theta_h^{-+}(T_{\rm path}\ge T_0,\ \mathcal D(T_{\rm path})<\gamma j)\\
 &\hspace{25mm}\le
       C\|c_-\|\,\|c_+\|\, j^{-1}e^{-cjT_0}.                       \tag{12}
 \end{aligned}
$$

先固定普通扩散时间 \(T\)。在零场，\(Z_i=\sqrt2\,W_{i,{\rm site}}(T)/(sT)\) 是独立高斯。在真场，另有 \(T^{-1}\int_0^T[\tanh(P_i+h_i)-\tanh P_i]du\)，其中硬钉的第一个 \(\tanh\) 读作指定符号。这段被积量符号恒定，在 \(|P_i|\le M\) 上绝对值至少为 \(c_M\sqrt{b_i}\)。

对充分大的固定 \(M\)，真实平稳扩散满足

$$
 \mathbb P_h\left(\int_0^T\sum_i b_i{\bf1}_{|P_i(u)|>M}du
                    \ge TJ_h/2\right)\le e^{-c TJ_h}.              \tag{13}
$$

事实上 \(P\) 满足线性回复项 \(-P\)，其附加漂移是 \(B m^h\)，每坐标绝对值至多 \(b=\sup_i\sum_j|B_{ij}|\)，混合符号硬钉也如此。平衡初态给定自旋后 \(P(0)=B\sigma+N(0,B)\)。用 OU 积分因子，沿样本 \(P_i(u)\) 与一枚中心平稳向量 OU 的差至多 \(2b\)。该 OU 的协方差为 \(B_{ij}e^{-|u-v|}\)，由初始独立高斯和原布朗运动构造。以 \(\sqrt{b_i}\) 加权后，时空 \(L^2([0,T]\times S)\) 协方差算子范数至多 \(2b\)，迹至多 \(bTJ_h\)。取小的固定 \(\theta>0\)，其平方范数的指数 \(\theta\) 矩至多 \(e^{C\theta TJ_h}\)，由高斯行列式给出。事件 (13) 要求平方范数至少为 \((M-2b)^2TJ_h/2\)，选定 \(M\) 遂得 (13)。

在互补事件，加权 Cauchy–Schwarz 给出上述漂移时间平均向量的平方范数至少为 \(c_M^2J_h/4\)。站点布朗误差虽可与该向量相关，它自身的平方范数服从 \(2\chi_n^2/(s^2T)\)。当 \(jT\ge Cn\) 时，取小的固定 \(\gamma\)，在两种普通路径律下，(11) 错分各自环境的概率均至多 \(Ce^{-cjT}\)。要转到真正的响应测度，固定 \(T\) 和环境轨迹后，总路径权是 \(c_+^\mathsf T J_T c_-\)，由原导数微分方程至多为 \(\|c_+\|\|c_-\|e^{(b-1)T}\)。这笔重加权与 \(n\) 无关。取 \(j\ge C\) 后积分 \(T\ge T_0\) 即得 (12)。该论证也适用于掩码内不存在钉的零场对照一侧。

在 (4) 的两种随机实验中 \(n\asymp R^3\)，对每个固定小 \(t>0\)，以趋一概率有 \(J_h\ge j=c_1t n/\chi_R\)。硬钉用独立二项计数，高斯场只需计算 \(|h_i|\) 在 \(\sqrt{t/\chi_R}\) 到其两倍之间的点数。取 \(T_0=c_2R^2\) 且 \(c_2\) 小而固定，(2) 使较短年龄的跨质量一致小于 (4) 下界的四分之一。并且 \(jT_0/n\to\infty\)。所以对典型场能量，(12) 的错分质量至多为 \(C\|c_-\|\|c_+\|\exp[-c tR^5/\chi_R]\)；对其中正概率的一组真实场，两种待辨认的长年龄跨响应均有常数量级的质量。这个指数是给定典型场能量后的界；对所有掩码平均还需计入异常掩码的概率。

即使小固定 \(t\) 保留宏观穿越，(11) 已能在同样的实际年龄识别驱动它的局部环境。把典型零场驱动轨迹原样交给受扰模型会遗漏这份响应。此辨别涉及大量格点的时间观测，它与单个宏观热协方差的高斯预测可以共存。(7) 的回访和环境补偿，以及 (10) 在大强度时的路径平均，仍须进一步控制才能排除真实 quenched 跨程的 \(t^{-2}\) 尾。
