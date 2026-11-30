# 随机钉点给原重叠预测的降温上界

令 \(q_x=\sigma_x^1\sigma_x^2\)，两份自旋独立取自原临界无限自由态。以固定非负非零光滑紧支撑密度的格点概率 \(\pi=\pi_R\) 独立抽点，\(\mathcal L_n\) 只公开 \(n\) 个坐标及各处的乘积 \(q\)。记 \(h=h_R\)、\(Y=h^{-1}\sum_x\pi_xq_x\)、\(D_n=\operatorname{Var}E[Y\mid\mathcal L_n]\)。若轴向二点最慢幂次满足

$$
\frac{11-\sqrt{31}}4 < p_* < \frac32 ,
\tag{1}
$$

则存在一条原严格记录子列和一个 \(\varepsilon>0\)，使

$$
\sup_{n\le R^{4p_*/3+\varepsilon}}D_n\longrightarrow0,\qquad
h=R^{-p_*+o(1)},\qquad \operatorname{Var}Y\asymp1 .
\tag{2}
$$

这将该分支原有的 \(o(h^{-4/3})\) 个样本上界提高了一个依赖 \(p_*\) 的正幂。用到的随机穿孔比较还对任意有限自由铁磁图、任意非均匀 Poisson 强度、任意矩阶成立。式 (2) 的样本预算仍小于高斯反设要求的每个固定 \(\theta h^{-2}\)。[此前的样本预算](sparse-channel-obstruction.md) · [高斯反设的稀疏恢复条件](sparse-overlap-reconstruction.md)

## 随机删点与确定性耦合

先取任意有限自由图，最大度至多六。在每点 \(x\) 放独立 Poisson 计数，均值为 \(\lambda_x\)。有报告的点集为 \(P\)。以下的零场 \(G_{G\setminus P}(x,z)\) 只计算保留下来的自旋，报告点的条件影响取零。对每条边 \(e=uv\)，给定 \(k\ge1\) 定义

$$
\tanh J^{(k)}_{uv}
=\exp[-(\lambda_u+\lambda_v)/(6k)]\,\tanh J_{uv}.
$$

每个偶自旋单项（特别是二点）有

$$
\mathbb E_P \big[\langle\sigma_A\rangle_{G\setminus P,0}^{\,k}\big]
\le \langle\sigma_A\rangle_{G,J^{(k)},0}^{\,k}. \tag{3}
$$

若单项的一个真实标签被删除，可在左侧取零；亦可将被删点作为独立公平自旋留在图上。证明时把每点 Poisson 计数独立均分到六个方向，缺少的边方向留空。相应两端计数均为零时保留一条边，这张边图的存活指示互相独立，概率为 \(s_e=\exp[-(\lambda_u+\lambda_v)/6]\)。删点后留下的边全部在独立存活图内，GKS 给逐样本上盖。

固定其余耦合，只改一条边的 \(t=\tanh J_e\)。零场偶关联精确为 \(f(t)=(a+bt)/(1+ct)\)，其中 \(a=\langle\sigma_A\rangle_{e=0}\)、\(b=\langle\sigma_A\sigma_u\sigma_v\rangle_{e=0}\)、\(c=\langle\sigma_u\sigma_v\rangle_{e=0}\)。GKS 给 \(a,c,b-ac\ge0\)，故 \(f\) 非负、递增、凹。对 \(t>0\)，\(F(s)=f(s^{1/k})^k\) 在 \(s=t^k\) 的导数是 \(f'(t)[f(t)/t]^{k-1}\)，两因子均非负且递减。\(F\) 在闭区间连续，因而凹。对每个独立键逐次用 Jensen 即得 (3)。对同一删点集上的至多 \(k\) 个二点的乘积，也可用 Hölder 和各项的 (3)。这里平均的是逐图已归一化的 Gibbs 关联。独立随机键的第一矩比较已有经典结果。[Falk–Gehring，1975](https://doi.org/10.1088/0022-3719/8/13/005)

对全格均匀强度 \(\lambda\)，(3) 直接给 \(\sum_z\mathbb E G_{G\setminus P}(x,z)\le\chi(\operatorname{arctanh}(e^{-\lambda/3}\tanh\beta_c))\)。用 \(k=2\) 后，平方和由温度位移 \(\asymp\lambda\) 的亚临界 bubble 上盖。窗内有正密度、窗外仍临界时，下文在窗内直接使用自由子图的 Simon–Lieb 迭代。各比较可在固定窗大小及报告数下先作自由耗尽。[亚临界磁化率与 bubble 的幂上界 (3)–(7)](critical-field-alternative.md)

## 单副本逐步揭示留下的双点项

对实际独立样本表 \(S=(z_1,\ldots,z_n)\)，记 \(S_{i-1}=\{z_1,\ldots,z_{i-1}\}\)。给定这些位置的一份原自旋符号后，余下是穿孔图上的 Ising 测度，邻钉点产生任意正负外场。Ding–Song–Sun 将下一枚符号的最大影响上盖于**同一穿孔图**的零场影响。因此

$$
v_x(S):=E[E(\sigma_x\mid\sigma|_S)^2]
\le \sum_{i=1}^n u_i(x),\qquad
u_i(x)=G_{G\setminus S_{i-1}}(x,z_i)^2.
\tag{4}
$$

已钉的目标或已报的新点对应的实际增量为零。这是固定位置表的上界，适用于无限自由态中任意有限次揭示。[Ding–Song–Sun，定理 1.1](https://arxiv.org/abs/2107.09243)

给两份原符号是只报乘积的加强实验，单点解释方差在加强实验中恰为 \(v_x(S)^2\)。令 \(P_n=E\sum_x\pi_x E(q_x\mid\mathcal L_n)^2\)，\(B=\sum_{x,z}\pi_x\pi_zG(x,z)^4\)。平方 (4) 的同下标项由未删图上盖，恰好只收 \(nB\)，其系数为一。对不同 \(i<j\)，在 \(u_i\) 仅保留第 \(i\) 次以前偶编号的钉点，在 \(u_j\) 仅保留第 \(j\) 次以前奇编号的钉点并略去编号 \(i\)。两组过往索引和 \(i,j\) 两个新索引彼此不相交，所以这些随机表独立。令

$$
a_m(x)=\mathbb E_{S_m}\sum_z\pi_zG_{G\setminus S_m}(x,z)^2,\qquad
m_i=\max\{0,\lfloor i/2\rfloor-2\}.
$$

两组分别至少有 \(m_i,m_j\) 个过往点。GKS 和独立性给 \(E[u_i(x)u_j(x)]\le a_{m_i}(x)a_{m_j}(x)\)，从而

$$
P_n\le nB+\sum_x\pi_x\left(\sum_{i\le n}a_{m_i}(x)\right)^2. \tag{5}
$$

在此步才将固定 \(m\) 与 Poisson 化联系起来。以同一 iid 序列及独立 \(N\sim\operatorname{Pois}(m/2)\) 耦合；当 \(N\le m\) 时，前 \(N\) 个点的穿孔关联上盖前 \(m\) 个。因 \(\Pr(N\le m)\ge1/2\)，\(a_m(x)\) 至多为 Poisson 版本的两倍，后者在 (3) 中取 \(\lambda_z=m\pi_z/2\)、\(k=2\)。这个常数只进入异下标项。

## 在原严格记录上控制穿孔二点

固定 \(p_*<p'<3/2\)，选择 \((1+n)^{p'}q(n)\) 的无界记录使 \(h=R^{-p_*+o(1)}\)。可先取 \(q(k_j)=k_j^{-p_*+o(1)}\) 的序列，再于 \(0\le n\le k_j\) 取记录最大点 \(n_j\)，令 \(R=\lfloor n_j/16\rfloor\)。因 \(p'>p_*\)，\(n_j\to\infty\)，且 \((1+n_j)^{p'}q(n_j)\ge k_j^{p'-p_*+o(1)}\ge n_j^{p'-p_*-o(1)}\)。定义中全尺度的单侧上幂给另一侧。记录包络给全窗 \(\sup_x\sum_z\pi_zG(x,z)^2\le Ch^2\)；在 \(|x-z|\le \ell\le R\) 的部分至多 \(C h^2[(\ell+1)/R]^{3-2p'}\)。三维红外界使 \(G^4\) 可求和，故 \(B\le C R^{-3}\)。[严格记录与局部平方核](overlap-square-screen.md)

取 \(5/4<p<p_*\)。已有冷侧估计在全格 \(G_{\beta_c}(x)\le C_p(1+|x|)^{-p}\) 下给 \(L(\beta_c-t)\le C_p t^{-1/u}\)，其中 \(u=2p/(5-2p)\)。因此 (1) 恰允许选 \(p<p_*\) 充分接近 \(p_*\)，使 \(3-u<4p_*/3\)。若只采用本单元[临界外场笔记 (7)](critical-field-alternative.md)，用较小的 \(u=p^2/(3-p)\) 也可独立完成证明，分支改为 \(p_*>(21-\sqrt{333})/2\)。[冷侧锐长度及其适用的空间包络](visited-ball-mass.md)

固定 \(3-u<a<4p_*/3\)，再取 \(0<t<\gamma\) 充分小，使 \((3-a+t)/u<1-2\gamma\)。称 \(R^3\pi_x\ge R^{-t}\) 的目标点为内点。其余点的总 \(\pi\) 质量至多 \(C R^{-t}\)，因为支撑内只有 \(O(R^3)\) 个格点。由于原密度光滑，\(R^3|\pi_x-\pi_y|\le C|x-y|/R\)。在内点周围半径 \(\ell=\lfloor R^{1-\gamma}\rfloor\) 的盒内，\(R^3\pi_y\ge R^{-t}/2\) 于充分大 \(R\) 成立。

当 \(m\ge cR^a\) 时，这个盒中 (3) 的确定性键耦合至多 \(\beta_c-c'R^{a-3-t}\)。对应齐次模型的锐长度至多 \(C R^{(3-a+t)/u}\le R^{1-2\gamma}\)。任意 \(|x-z|\ge\ell\)，只用盒内的射出键迭代 Simon–Lieb 至少 \(c''R^\gamma\) 次，每步射出和小于 \(1/4\)。剩余相关上盖为一，窗外仍可取原临界耦合。窗内温度若不均匀，先用 GKS 将盒内键增至上述齐次值。在 \(|x-z|<\ell\) 直接用临界平方核。这样，在所有上述内点，

$$
a_m(x)\le C h^2R^{-\gamma(3-2p')}+C e^{-cR^\gamma}
\qquad(m\ge cR^a). \tag{6}
$$

其余点及任意较早步数一律有 \(a_m(x)\le Ch^2\)。用 (6) 分开 (5) 的前 \(O(R^a)\) 步，得某个固定 \(\lambda>0\)（可取 \(\min\{t,2\gamma(3-2p')\}\)）使

$$
P_n-nB\le C h^4\big(R^{2a}+n^2 R^{-\lambda}\big).
\tag{7}
$$

## 回到只报乘积的观测

令 \(K_j=\operatorname{Cov}(q_x,q_z\mid\mathcal L_j)\) 作 \(L^2(\pi)\) 的核，\(K_0(x,z)=G(x,z)^2\)。此前的条件协方差恒等式给

$$
\sum_{j<n}E\|K_j-K_0\|_{\rm HS}^2
\le P_n-nB+2\|K_0\|_{\rm op}\sum_{j<n}P_j,\qquad
\|K_0\|_{\rm op}\le Ch^2 .
$$

末项可仅用 \(P_j\le jB+Cj^2h^4\)。结合 (7)、二元揭示的定向增量估计及 \(EY^4\le C\)，得到

$$
D_n\le C n h^2
+C n^{3/2}h^2
\left(\frac{R^a}{n}+R^{-\lambda/2}
+\sqrt{B/h^2}+\sqrt{n h^2}\right)
\qquad(nh^2\le1). \tag{8}
$$

具体地，条件方差 \(V_j=\operatorname{Var}(Y\mid\mathcal L_j)\) 的二阶矩至多 \(EY^4\)。第 \(j+1\) 个报告的平均增量至多 \(C E[V_j\|K_j\|_{\rm op}]\)，由有限能与正半定 Cauchy–Schwarz 得到。将 \(\|K_j\|_{\rm op}\) 上盖于 \(\|K_0\|_{\rm op}+\|K_j-K_0\|_{\rm HS}\)，对 \(j\) 求和即为 (8)。[后验算子与有限能的完整推导](sparse-channel-obstruction.md)

取 \(n=\lfloor R^{4p_*/3+\varepsilon}\rfloor\)。此时 \(n^{3/2}h^2=R^{3\varepsilon/2+o(1)}\)，而 \(4p_*/3-a>0\)、\(\lambda>0\)、\(B/h^2\le R^{-(3-2p_*)+o(1)}\)。在 \(\varepsilon=0\) 的幂次记账中，(8) 括号四项已有严格负幂，\(nh^2\) 也有严格负幂。选足够小的固定正 \(\varepsilon\) 即得 \(D_n\to0\)，较小 \(n\) 用解释方差的单调性。至此得 (2)。

两个副本的单层符号若分别公开，\(n\asymp h^{-1}\) 时来自不同位置的两份符号交叉乘积已有宏观信息。(5)–(7) 保留早期步骤的交叉项，新的抑制来自 \(R^a\) 步以后真实穿孔图的单层条件影响。最后的 (8) 用了只报乘积的原后验协方差账本。现有估计仍容许在 \(R^{4p_*/3+\varepsilon}\ll n\ll h^{-2}\) 之间恢复宏观重叠。[分别公开两份符号时的下界](sparse-reflection-oracle.md)
