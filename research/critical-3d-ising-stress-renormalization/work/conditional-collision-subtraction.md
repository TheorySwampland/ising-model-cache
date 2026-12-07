# 原格条件得分对两个磁源碰撞的精确减除

[微观剪切](microscopic-shear.md)的非零两源分布可以包含一个磁源与应力重合时的导数接触，而平移电荷可以把应变支撑放在两个磁窗以外单独测量。下面在同一原律、同一场强下分开测量这两部分。减除对两个都在块外的磁源逐格保持原响应，对反射分离的两个应力也逐格保持其原 Gram 配对。原律的有限条件概率是构造所需的唯一模型输入。

## 有限块的代数

设 $I$ 为包含原局部观测 $O$ 支撑的一块有限格点，$\mathcal F_{\rm out}$ 是其补集，$p_I(\xi\mid\partial I)$ 是原最近邻 Gibbs 态的块条件律。各构形概率均正。对 $S\subset I$ 写 $\sigma_S=\prod_{y\in S}\sigma_y$，空集乘积为一。允许 $O$ 带张量指标或实系数。下式是原自旋上的局部函数：
$$
 O_S=\frac{2^{-|I|}\sigma_S}{p_I(\sigma_I\mid\partial I)}
          \mathbb E[O\sigma_S\mid\mathcal F_{\rm out}],\qquad
 O=\sum_{S\subset I}O_S .
 \tag{1}
$$
第二式来自有限立方体上 $p_I O$ 的 Walsh 展开。对任意原磁自旋乘积及任意外部因子，块内出现奇数次的格点集合为 $Q$ 时，只有 $O_Q$ 有响应，其条件响应和原 $O$ 相同。这包括任意重叠磁窗中的重复指标。特别地，换成 $O_\varnothing$ 后，所有块外观测与它的混合矩保持原值，$Q\ne\varnothing$ 的原磁单项式响应严格为零。所有 $O_S$ 仅依赖 $I\cup\partial I$。这是显式减除算符，不需重新抽样磁背景。

若只需至多 $q$ 个不同块内格点的磁腿，可以避免 $1/p_I$ 的体积指数代价。对 $S\ne\varnothing$ 定义原格单点或多点得分
$$
 e_S=\frac{2^{-|S|}\sigma_S}{p_S(\sigma_S\mid\sigma_{S^c})},\qquad
 m_Q=\mathbb E[\sigma_Q\mid\partial I],\quad o_Q=\mathbb E[O\sigma_Q\mid\partial I].
$$
对任意 $Q\subset I$，在 $\mathcal F_{\rm out}$ 下 $\mathbb E[e_S\sigma_Q\mid\mathcal F_{\rm out}]$ 等于 $\mathbf1_{S\subset Q}m_{Q\setminus S}$。给定位置权 $w_y\in[0,1]$，递推
$$
 c_Q=\Big(\prod_{y\in Q}w_y-1\Big)o_Q
       -\sum_{\emptyset\ne S\subsetneq Q}c_S m_{Q\setminus S},\qquad
 O^{w,q}=O+\sum_{1\le |S|\le q}c_S e_S .
 \tag{2}
$$
系数均为边界函数。若 $|Q|\le q$，上式将 $o_Q$ 精确乘以 $\prod_{y\in Q}w_y$，并保留任意外部因子。$Q=\varnothing$ 时条件均值保持。取全零内权即得到 (1) 的空集项在这些磁阶上的作用。零场最近邻临界态的单点有限能量下界 $p_*>0$ 给 $p_S\ge p_*^{|S|}$，由逐点条件分解及全条件的下界可知。递推给 $|c_S|\le C_q\|O\|_\infty$，从而 $\|O^{w,q}\|_\infty\le C_{q,\beta}(1+|I|^q)\|O\|_\infty$。两源阶只需原单点及两点条件得分。对不要求这个普通范数的任意阶混合分布，也可在 (1) 中直接以 $\prod_{y\in S}w_y$ 乘 $O_S$，同一算符适用所有固定阶。

对中心化的 $O_x$ 和两个格点磁源，在 $I=I_x$ 内取 $w=0$，设 $\widetilde O_x=O^{w,2}_x$。精确得到
$$
 \mathbb E[\widetilde O_x\sigma_y\sigma_z]
   =\mathbf1_{y,z\notin I_x}\ \mathbb E[O_x\sigma_y\sigma_z].
 \tag{3}
$$
若 $y=z$，两边均为零。对分支测量也可用平滑的径向 $w$，在外部置一；不同格点时右侧因子改为 $w_yw_z$。对称格点球及径向权保留立方张量结构，规范定向的四字符仍可用于 (3)。若 $I_x$ 只包住 $O_x$ 随微观尺度增长的支撑，仍逐块成立。分隔开的两个应力块满足 $\mathbb E[\widetilde O_x\widetilde O_{x'}]=\mathbb E[O_x O_{x'}]$：两个修正均对包围自己的块外条件均值为零且对方算符是外部函数。这个等式同样允许在各块外再乘任意公共观测。原块内含磁源的反射范数则按 (2) 改变。

## 保留原场强的碰撞分解

在固定微观模板和 [两侧纪录尺度](microscopic-shear.md) 上令 $I_x=\{|y-x|\le b_R\}$。此处用未修改的 $D(R)$ 和同一个磁矩子列。对每类法向镜面、每类允许的两个源字符，先将磁根投到第一象限的轨道代表。若一个字符在第 $i$ 面为奇，光滑磁测试的该字符分量可精确提取一个法向坐标 $q_i=(y-x)\cdot n_i/R$，商为可光滑延拓的函数，由反射差的积分公式得到。对联合测试逐磁坐标作这一操作。余下的响应在提取的各 $q_i\ge0$ 以及固定规范号下，是原正测度；把 $D(R)$ 及应力中心求和的 $R^{-3}$ 单位计入。由纪录尺度的 $D(LR)/D(R)$ 界，这些有限种正测度在每个紧集上的质量统一有界。可局部模糊收敛到测度 $\mu_\ell$，$\ell$ 逐一标记镜面与磁字符通道。原分布为它们对上述光滑商的配对。中点坐标一起保留在测度内，故允许一般联合测试。

对固定 $\epsilon>0$，(3) 在这些测度上精确乘以
$\mathbf1_{|y-u|>\epsilon,\ |z-u|>\epsilon}$，格点圆整用实际物理半径。先在可数紧集上避开各极限测度的半径原子，再取 $\epsilon_j\downarrow0$。按正测度的弱收敛及局部支配，对应原磁子列上可选一个共同的缓慢台阶 $b_R/R\to0$、$b_R\to\infty$，使新张量的极限正测度为
$$
 \mu_\ell^{\rm out}=\mathbf1_{y\ne u,\ z\ne u}\mu_\ell,\qquad
 \mu_\ell^{\rm coll}=\mathbf1_{\{y=u\}\cup\{z=u\}}\mu_\ell.
 \tag{4}
$$
第二项由 $O-\widetilde O$ 原格实现，重合处只计一次。证明可在可数稠密连续测试和紧集上作慢对角，继而用原有统一正质量界处理全部光滑磁测试。它不假定两处碰撞的幂次渐近，也不要求一个预先规定的 $b_R$ 足够慢。两种张量用同一标定，支撑至多增加至 $(b_R+1)/R$。式 (4) 在提取奇坐标后的正测度上陈述；原磁空间中，面上质量可以作用于磁测试的导数。减除后仍可有由面附近密度产生的主值奇性，外磁源对角 $y=z\ne u$ 也尚未由此式删去。

在 $R^2D(R)/\chi_R$ 有界且 $K$ 有非零 Yukawa 部分的子列上，[原格局部添腿](microscopic-shear.md)已给一个完全可分辨的损失。取 $f_\tau(y)=y_2\eta(y/\tau)$ 及 $g(z)=z_1\psi(|z|)$，首窗在中心收缩，第二窗在固定远环内，两者随中心移动。在相应正字符测量中，先取切线再令 $\tau\downarrow0$，$\widetilde O$ 贡献趋零（正测度在 $y=u$ 无质量），$O-\widetilde O$ 的极限下界为
$$
 c\liminf_R\frac{\chi_R}{R^2D(R)}
       \int (-\partial_1 k(z))\,z_1\psi(|z|)\,dz>0
$$
（单位积分的非负中心测试）。由此显式实现了原律中需要减去的一项。另一方面，对于只移动第一磁窗、在第二窗恒零、应变和两窗有固定距离的检验，$O$ 与 $\widetilde O$ 的完整有限格点响应在大 $R$ **完全一样**。若 (4) 的外部部分在这种分离构形上消失，上述所有碰撞反项都无法修补该非零电荷。若外部部分留下，(3) 使它可独立接受同一电荷检验。这里没有从原来的单腿远离见证推断两条外腿都远离时仍非零。
