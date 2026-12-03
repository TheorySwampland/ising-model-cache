# 从局部源变换到临界 Ising 的条件二点

YM 原稿中可以移植的一步，是对单个局部变量作精确变换，把测度的变化与同处插入的接触响应配对。对支撑在外部的任意测试，接触精确为零。原稿另用连续规范轨道消掉一阶梯度方向，Ising 的二元单点空间没有这条轨道。下面在三维最近邻 Ising 的真实条件律上移动磁源，得到两种原格二点估计。第一种约束实现给定磁响应的最小方差，第二种把每一层对易感率的贡献写为随机边界下的条件易感率平方。[YM 局部换元与接触消去](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Push/STRESS_FLUX/Haar.lean#L164) · [YM 一阶规范变换](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Progress/CLASSICAL_KIN_RECURSION/Customs.lean#L40)

## 指定磁响应的最小方差

设 $\mu$ 是原临界无限自由态，$\mathcal F_{B^c}$ 是有限点集 $B$ 以外的自旋。写 $m_B=E[\sigma_B\mid\mathcal F_{B^c}]$，$H_B=E[\operatorname{Cov}(\sigma_B\mid\mathcal F_{B^c})]$。零场条件下 $\operatorname{Cov}(\sigma_x,\sigma_y)=G(x-y)$。给 $B$ 上指定一个确定的自旋均值一阶增量 $u$，在整格其余位置要求增量为零。取

$$
 \frac{d\mu_t}{d\mu}=
 \frac{\exp(t h\cdot\sigma_B)}
 {E[\exp(t h\cdot\sigma_B)\mid\mathcal F_{B^c}]},\qquad
 h=H_B^{-1}u,\qquad \Gamma_B(u)=h\cdot(\sigma_B-m_B).
 \tag{1}
$$

所有外部可观测量的联合律在任意 $t$ 精确保持。最近邻条件律使 $\Gamma_B$ 仅依赖 $B$ 及其外邻点，且 $E[\sigma_x\Gamma_B(u)]=u_x$，在 $B$ 外将 $u$ 延拓为零。矩阵可逆来自一致有限能量。给定外部后再固定 $B$ 中的偶子格，奇子格自旋互相独立，其条件方差至少 $\operatorname{sech}^2(6\beta_c)$。交换奇偶、将两个下界平均，得到 $H_B\succeq\frac12\operatorname{sech}^2(6\beta_c)I$。

在所有满足 $E[F\mid\mathcal F_{B^c}]=0$ 及 $E[F\sigma_x]=u_x$ 的平方可积得分中，$\Gamma_B$ 有唯一的最小方差

$$
 J_B(u)=u^\top H_B^{-1}u .
 \tag{2}
$$

确实，$F-\Gamma_B$ 与每个 $\sigma_x-m_{B,x}$ 正交。若 $B\subset D$，同一 $u$ 以零延拓，两组约束的可行集嵌套，正交关系给

$$
 J_B(u)-J_D(u)=\|\Gamma_B(u)-\Gamma_D(u)\|_2^2 .
 \tag{3}
$$

无穷体积的极限为 $J(u)=\int_{\mathbb T^3}|\widehat u(k)|^2/\widehat G(k)\,dk/(2\pi)^3$。这是磁自旋闭线性张成中、与各自旋的协方差恰为 $u$ 的唯一元素 $Z(u)$ 的方差。由原格 $\widehat G$ 的正密度及上述一致下界，可令 $Z(u)$ 的 Fourier 系数函数为 $\widehat u/\widehat G$。下段给出 $\inf_B J_B=J$，因此 (3) 也把全部局域代价 $J_B-J$ 写成任意耗尽链上相邻得分差的平方和。[原格 Fourier 密度和比较](../../critical-3d-ising-lorentzian/work/microscopic-shell-prediction.md)

将 $H_B$ 零延拓为 $\ell^2(\mathbb Z^3)$ 上的 $A_B$。全方差公式给 $A_B\preceq A_D$，因为给定 $B^c$ 后，$D\setminus B$ 中的自旋已经固定。$\sup_B\langle f,A_B f\rangle$ 是平移不变的闭二次型（递增的有界非负型的上确界），在有限支撑 $f$ 上等于 $\langle \sigma(f)^2\rangle$，后者用临界唯一态的尾平凡性和反向鞅收敛。这个稠定闭型的算子由 Fourier 乘子给出，因为其有界预解算子与平移对易。乘子可积，常数三角多项式有有限能量；再由三角多项式上的极化，乘子等于 $\widehat G$。取 $B_n\uparrow\mathbb Z^3$，(2) 的对偶最大元 $f_n=H_{B_n}^{-1}u$ 零延拓后在 $\ell^2$ 中有界。取弱收敛子列 $f_n\rightharpoonup f$。对每个固定 $D$，$\liminf\langle f_n,A_{B_n}f_n\rangle\ge\langle f,A_Df\rangle$。取上确界，得到 $\limsup J_{B_n}\le 2\langle u,f\rangle-\int \widehat G|\widehat f|^2\le J(u)$，积分含相同 Fourier 常数。反向不等式来自把 $\Gamma_{B_n}$ 投影到全体自旋的闭线性张成。[临界磁化连续性及唯一态](https://arxiv.org/abs/1311.1937)

## 两个分离磁源的局域代价

令 $u,v$ 分别支撑在互不相邻的有限块 $B,C$。固定并集外部后，两块条件独立，两枚局部得分的条件均值均为零。因此 $E[\Gamma_B(u)\Gamma_C(v)]=0$。投影到全体自旋的闭线性张成，Cauchy–Schwarz 给

$$
 |J(u,v)|^2\le [J_B(u)-J(u)]\,[J_C(v)-J(v)],
 \qquad J(u,v)=E[Z(u)Z(v)] .
 \tag{4}
$$

若原易感率的一倍率增长失效，沿[三个动量的共同子列](three-momentum.md)有 $R=2^n$，协方差切向谱为 $F(|k|^2)$，逆谱 $P=1/F$ 在归一质量平方区间 $[1/16,16]$ 的份额至少 $0.16$。取固定非负非零 $f\in C_c^\infty$，$g$ 为其不交平移；$u_R(x)=f(x/R)$，$v_R$ 取 $u_R$ 的整格平移逼近 $g$，$B_R,C_R$ 为包住两源、彼此分离的平移块。由原格逆谱的多项式上界及 Fourier 周期化，可在光滑测试上取极限

$$
 \frac{\chi_R}{R^3}J(u_R,v_R)\longrightarrow
 -\iint f(x)g(y)j_P(|x-y|)\,dx\,dy .
$$

这里 $j_P$ 是逆传播子的正跳核，常数与 Laplace 项在分离测试上消失。若两支撑之间最大点距为 $D$，则 $j_P(r)\ge b_D P(1)$ 对 $0<r\le D$ 成立，其中

$$
 b_D=0.16\min_{1/16\le t\le16}\frac{(1+t)t\,e^{-\sqrt t D}}{4\pi D}>0 .
$$

又因 $P(s)\le P(1)\max(1,s)$，同源的极限至多 $P(1)(\|f\|_2^2+\|\nabla f\|_2^2)$。将 (4) 用在平移全等的两块上，两项局域代价相等，从而

$$
 \liminf_R\frac{J_{B_R}(u_R)-J(u_R)}{J(u_R)}
 \ \ge\ \frac{b_D\|f\|_1^2}{\|f\|_2^2+\|\nabla f\|_2^2}>0 .
 \tag{5}
$$

这个必要下界允许直接检验一个构造出来的局部源。若全高斯反设下，对这些入选尺度构造出代价比 (5) 严格便宜的源，便关闭一倍率条件的余支。目前 (3) 只给正的尺度和，在 $R$ 同时趋于无穷时尚缺这个上界；固定 $R$ 增大块得到的收敛不能交换极限。四维自由质量零传播子对应 $P(s)=bs$，分离源的交叉逆协方差为零。[逆谱的正跳核](../../critical-3d-ising-lorentzian/work/positive-shell-jump.md) · [格点逆谱上界](../../critical-3d-ising-lorentzian/work/microscopic-shell-prediction.md)

## 一张反射面恰好付清影像代价

取顶点平面、反射 $\theta$ 和一侧的开半格 $B_+$。给定平面自旋，两半格为条件独立的反射副本。因此在 $x,y\in B_+$ 有

$$
 H_{B_+}(x,y)=G(x-y)-G(x-\theta y),\qquad
 J_{B_+}(u)=\tfrac12 J(u-\theta u)=J(u)-J(u,\theta u).
 \tag{8}
$$

第一式是全协方差公式。也可先在反射对称的有限自由图上证明。对于原无限态，固定任意平面记录后，距所测站 $N$ 以外的边界对其自旋均值的影响由常数倍 $m_+(N-O(1))$ 控制。具体地，将两种远边条件夹在全加、全减之间，用 Ding–Song–Sun 去除由已钉平面产生的有号场，再由 GKS 把删去的站和边补回全盒；零背景场中的正负影响等于二倍加边界均值。临界连续性及单调耦合把该界传至有限集上的条件律，这给出无限平面条件独立。第二式把半格系数作奇延拓，整格卷积 $G$ 保持奇子空间，其上限制正好是第一式的核。半格上的逆二次型随之是整格奇延拓逆二次型的一半。[任意背景场的边界影响比较](https://arxiv.org/abs/2107.09243) · [临界连续性](https://arxiv.org/abs/1311.1937)

在相应的半格镜像对上，(4) 取等号，且 $J(u,\theta u)\le0$，后者亦由 $J_{B_+}(u)\ge J(u)$ 及 (8) 得到。换用一张完整反射面不能把 (5) 的影像项压小。这里精确的局域消去与持续存在的非局域逆谱可以相容。

两张互相垂直的顶点平面则留下可单独测量的非线性量。记两反射为 $\theta_1,\theta_2$，两平面并集为 $S$，$f$ 支撑在一个开象限。令 $X=\sigma(f)$ 和 $Y=(1-\theta_1)(1-\theta_2)X$，则

$$
 E\operatorname{Var}(X\mid S)=
 \tfrac14 E[Y^2]-\tfrac14 E\big[E(Y\mid S)^2\big].
 \tag{9}
$$

给定 $S$ 后四个象限条件独立且平均条件方差相同，故 (9) 成立。对任何 $z\in S$ 有 $E[Y\sigma_z]=0$，因为 $\sigma_z$ 由至少一枚反射固定。写 $M(h,v)$ 为在某象限用同一测试的条件均值，$h_\pm,v_\pm$ 是送回相同坐标后、两张平面各自的两半边界记录，共有交线保持相同。则 (9) 最后一项为真实边界混合增量

$$
 \tfrac14 E\left[
 \big(M(h_+,v_+)-M(h_-,v_+)-M(h_+,v_-)+M(h_-,v_-)\big)^2\right].
$$

此项对单张面的任意可加预测精确消失，保留下来的信号要求两张面配合。它将判别任务定位于原模型对两个边界记录的混合响应。在若干独立高斯自由质量场的叠加例子中，若把各质量分量在两张面上的值全交给条件律，各分量的预测线性，混合项仍为零；仅凭标量磁场的非仿射逆谱，无法给该项正常数下界。

## 顶点分隔与逆磁核的三路支撑

令有限零场图的顶点为 $A\sqcup S\sqcup C$，$S$ 隔开 $A,C$，所有耦合有限。记 $Q=G^{-1}$，$H_A,H_C$ 是给定整个 $S$ 后两侧的平均条件协方差。在 $S$ 的真实边际律中，取奇函数中与 $\{\sigma_s:s\in S\}$ 正交的空间 $\mathcal U$，选取任意正交归一基。令 $(T_A)_{xi}=E[\sigma_x U_i]$、$(T_C)_{yi}=E[\sigma_y U_i]$。将 $S$ 的自旋在原 $G$ 中作线性 Schur 消去，所得矩阵恰为 $\operatorname{diag}(H_A,H_C)+TT^\top$，其中 $T$ 由 $T_A,T_C$ 纵向拼合。这来自真实条件均值的奇函数分解和两侧条件独立。Woodbury 公式给原全图的交叉逆核

$$
 Q_{AC}=-H_A^{-1}T_A
 [I+T_A^\top H_A^{-1}T_A+T_C^\top H_C^{-1}T_C]^{-1}
 T_C^\top H_C^{-1}.
 \tag{10}
$$

因此 $\operatorname{rank}Q_{AC}\le2^{|S|-1}-|S|$ 对非空 $S$ 成立；空分隔集时两侧直接独立。两枚或一枚二元自旋的奇函数全都线性，故 $|S|\le2$ 时 $Q_{AC}=0$，任意耦合强度均成立。对于三或四枚分隔自旋，$\mathcal U$ 全由扣除线性投影的三自旋积张成。一般离散图用增广观测消去分隔集的思想参见 [Loh–Wainwright](https://arxiv.org/abs/1212.0478)。

例如 $S=\{a,b,c\}$，令 $w=(G_{bc},G_{ac},G_{ab})^\top$，$W=\sigma_a\sigma_b\sigma_c-w^\top G_{SS}^{-1}\sigma_S$，$\delta=1-w^\top G_{SS}^{-1}w>0$，$t_z=E[\sigma_zW]$。于是

$$
 Q_{AC}=
 -\frac{(H_A^{-1}t_A)(H_C^{-1}t_C)^\top}
 {\delta+t_A^\top H_A^{-1}t_A+t_C^\top H_C^{-1}t_C}.
 \tag{11}
$$

此式把一个真正的三站通道写成两侧各一枚融合四点，分母无相消。在 $x,a,b,c$ 均分离、六条磁腿均为 $O(h)$ 的配置，$t_x=\kappa_4(x,a,b,c)+O(h^3)$，由 $G_{SS}=I+O(h)$ 直接展开。式 (11) 本身允许这些格点紧邻。

对任意非邻接点 $x,y$，在固定顶点集上将指定边集 $F$ 的其它所有耦合置零，记相应逆核为 $Q_F$。在**实际有限耦合**作边集的布尔展开

$$
 Q_E(x,y)=\sum_{F\subset E} b_F(x,y),\qquad
 b_F=\sum_{D\subset F}(-1)^{|F|-|D|}Q_D.
 \tag{12}
$$

若 $F$ 不含三条内顶点不交的 $x$ 到 $y$ 路，则 Menger 定理给至多两枚分隔站，同一集也隔开每一 $D\subset F$，故 (12) 的相应系数逐个为零。这个选择规则也适用于标记一键的热差分 $Q_{D\cup\{e\}}-Q_D$；若增键后仍无这三条路，差分的 $(x,y)$ 元为零。一般 $b_F$ 带符号，三路的支撑本身尚未给出临界路径权的上界。

## 多站分割面的三次观测与五个入口

在自由有限图上指定一张分割面 $S$，将面上的全部三站积 $Y_T=\prod_{i\in T}\sigma_i$（$T\subset S,\ |T|=3$）列入观测。也可取若干按空间顺序彼此分离的平行面，只收入同一面内的三站积。完整自旋律有全支撑，各单项式线性无关。令 $Q^{[3]}$ 是增广协方差的逆矩阵中原磁自旋的主块，$L$ 是将所有 $Y_T$ 对全图全部磁自旋作最优线性预测的残余 Gram 矩阵，$B=Q\,E[\sigma Y^\top]$。则

$$
 Q^{[3]}-Q=B L^{-1}B^\top\succeq0,\qquad
 B_{x,T}=\sum_z Q_{xz}\,\kappa_4(\sigma_z,\sigma_a,\sigma_b,\sigma_c)
 \quad(x\notin T,\ T=\{a,b,c\}).
 \tag{13}
$$

第二式因每一 Wick 项经过 $QG=I$ 只在对应站上留下接触。将 $S$ 与靠左的一侧归在一起，暂时仅启用面上某些站到右侧的跨面键。若一张面的有效入口集 $U$ 只有至多四站，给定 $\sigma_U$ 后两侧条件独立。另一侧包括三站积在内的任何奇观测的条件均值，都由 $U$ 内单项和三项精确线性表示；这些列全部在增广观测中。将其 Schur 消去，就得到左右无交叉，故 $Q^{[3]}(x,y)=0$ 对位于两侧的磁源成立。把跨面键作为变量作 (12) 的布尔展开，$Q^{[3]}(x,y)$ 的每个有效支撑都必须在每一张指定面具有至少五个实际入口。这里计数的是指定截面上的不同站；仅由这项计数不能断言五条全程内顶点不交路。

有限能量将 (13) 变为不依赖面大小的上界。用原零场自由 Edwards–Sokal 耦合并揭示所有 FK 键。在该键配置 $\omega$ 上，分量颜色为独立对称符号。对一组三站系数 $c_T$，若 $T$ 的三个站在互异分量 $D_1,D_2,D_3$ 中，其贡献为三个颜色之积。其余配置上 $T$ 的贡献退化为唯一奇数次分量的颜色，把这类 $c_T$ 按该分量 $D$ 累加为 $W_c(D)$。记 $A_3$ 为下述真实三分量核，有

$$
 \begin{aligned}
 A_3(T,T')&=\sum_{\pi\in\mathfrak S_3}
  \Pr_{\rm FK}\!\left(a_i\leftrightarrow b_{\pi(i)}\ (1\le i\le3),\
                  C(a_1),C(a_2),C(a_3)\ \text{互异}\right),\\
 c^\top Lc&=c^\top A_3c+
 \inf_{\ell} E_{\rm FK}\sum_D
         \left(W_c(D)-\sum_{z\in D}\ell_z\right)^2 ,
 \qquad T=\{a_i\},\quad T'=\{b_i\}.
 \end{aligned} \tag{14}
$$

第二式按独立颜色的三次、一次正交单项分别求平方均值；$\ell$ 是全图确定系数。固定 $a_1$ 的整份分量后，其余图的条件律是删去该分量后的自由 FK 律。逐个暴露三分量，用删点单调性得

$$
 0\le A_3(T,T')\le\sum_{\pi}\prod_i G(a_i,b_{\pi(i)}),\qquad
 L\succeq A_3\succeq e^{-36\beta_c} I .
 \tag{15}
$$

最后一项是矩阵序。在最大度六、每键耦合至多 $\beta_c$ 的原有限图，三枚指定自旋全为单站 FK 分量的概率至少 $e^{-36\beta_c}$。这是至多十八条相邻键都闭，逐条条件闭概率至少 $e^{-2\beta_c}$。对给定 $\omega$，每个全为单站分量的 $T$ 在三颜色正交平方和中贡献独立的一项 $c_T^2$。取平均即得 (15)。因此 (13) 的三次通道满足

$$
 u^\top(Q^{[3]}-Q)u\le e^{36\beta_c}\sum_T |(B^\top u)_T|^2.
 \tag{16}
$$

若 $u$ 在面外，(16) 右边只含真实四点经一根磁腿截肢的平方。$A_3$ 逐项数的是三条分属不同 FK 分量的物理路径，磁自旋与三次颜色单项正交，故 (13) 的磁耦合 $B$ 只读取 (14) 的碰合部分 $W_c$。三臂上界单独不能支付这一部分，(16) 也尚未处理全尺度三站数目的增长。

该三次平方和在一张面上等于两份原模型的可测热响应。令 $Z=\sum_z(Qu)_z\sigma_z$，$u|_S=0$，撇号标记独立副本，$\eta_a=\sigma_a\sigma'_a$。因 $E[Z\sigma_a]=0$ 对 $a\in S$ 成立，展开立方后重复指标项均为零，故

$$
 \sum_{\substack{T\subset S\\ |T|=3}} |(B^\top u)_T|^2
   =\tfrac16 E\left[ZZ'\left(\sum_{a\in S}\eta_a\right)^3\right].
 \tag{17}
$$

在两份相同格图间，仅在 $S$ 的互为副本的站间添加铁磁键，写 $s=\tanh J$。$E_J[ZZ']$ 是 $\sum_{D\subset S}s^{|D|}E[Z\sigma_D]^2$ 除以 $\sum_{D\subset S}s^{|D|}E[\sigma_D]^2$，因而 (17) 正好是其 $s^3$ 系数。若只启用三站 $T$，该响应严格等于 $s^3 |(B^\top u)_T|^2/(1+s^2\sum_{\{a,b\}\subset T}G_{ab}^2)$。这一真实三键实验不涉及截肢四点的符号抵消。整张面同时启键时，分母含有全部偶子集，需要保留其尺度依赖。

热正性可与 (12) 在同一增键步骤使用。把固定顶点集的各物理键依独立均匀 $[0,1]$ 时钟一次打开到实际耦合，$\omega_p$ 表示响时不超过 $p$ 的键。此处 $\omega_p$ 是插值键集。逐键对 $E[Q_{\omega_p}]$ 求导，若考察非邻接 $x,y$，其第 $e$ 项上可插入事件 $\{\omega_p^{(e)}\cup\{e\}\text{有三条内顶点不交的 }x\text{ 到 }y\text{ 路}\}$，$\omega_p^{(e)}$ 不含该键。由热差分扣去局部项后的半正定性，可以在此事件上对交叉差分取两个对角热费用的几何均值。局部项只支撑在 $e$ 的两端，故对上述非邻接的交叉元无贡献。这个组合保留了两点的热权；插值后段的普通独立键集已经稠密，(15) 则用实际 FK 律，二者之间尚缺热权的比较。[两根固定后的正协方差差](massive-fusion-bias.md#把剩余涨落化成两种固定边界的两点核)

在全高斯反设下取 $1<s<p_*$，可用 $G(x)\le C_s(1+|x|)^{-s}$ 及 $\chi_R\le C_sR^{3-s}$。若将五入口提升为宏观分离点的 $|Q^{[3]}(x,y)|\le C_sR^{-5s}$，则 (5) 的两枚体源上的归一绝对贡献至多 $C_s(\chi_R/R^3)R^6R^{-5s}\le C_sR^{6-6s}\to0$。同样的三根磁腿只给 $O(R^{6-4s})$，停在 $s=3/2$。这给出增强观测要达到的具体幂次；即使五腿估计成立，还要处理 (13) 的三次通道。

两根固定的热正性另能直接推广到任意强度的场。对实场 $h$ 与逐点满足 $g_i\ge |h_i|$ 的 $g$，向零场铁磁图增设两枚自由鬼站，分别与 $i$ 以 $(g_i+h_i)/2$ 和 $(g_i-h_i)/2$ 耦合。在鬼站固定为 $+-$ 和 $++$ 时恰得到原图上两种场。两根的正核比较遂给 $\operatorname{Cov}_h(\sigma)\succeq\operatorname{Cov}_g(\sigma)$，包括带符号测试。对于任意给定的硬边界，可将其正、负钉各自并为一枚鬼站取同一结论，故 (1) 的 $H_B$ 下盖普通全加边界条件的协方差。该比较不依赖边界站数。[固定两根的有限图证明](massive-fusion-bias.md#把剩余涨落化成两种固定边界的两点核)

## 逐层释放分隔面得到正的有限程分解

在 $\mathbb Z^3$ 选一个独立的均匀二进平移 $a$，其模各二幂的均匀余类相容。对 $L=2^j$，令 $S_L=\{x:\exists i,\ x_i=a_i\bmod L\}$。$S_1$ 是整格，$S_{2L}\subset S_L$；给定 $\mathcal F_L=\sigma(a,\sigma|_{S_L})$ 后，各边长 $L-1$ 的内部格块条件独立。写

$$
 H_L(x,y)=E[\operatorname{Cov}(\sigma_x,\sigma_y\mid\mathcal F_L)],\qquad
 K_L=H_{2L}-H_L .
$$

对所有二幂 $L$，$K_L$ 平移不变、半正定、逐点非负，并在 $|x-y|_\infty\ge2L$ 消失。全方差公式给半正定性。逐点正性可由下面的秩一表示直接看出。对任一格点 $x$，$x$ 到 $S_L$ 的距离几乎必然趋于无穷，因为对固定 $r$，距离至多 $r$ 的概率为 $O((r+1)/L)$。由条件期望与全正边界的单调比较及临界无自发磁化，$E[\sigma_x\mid\mathcal F_L]\to0$。故 $G(x-y)=\sum_{L=1,2,\ldots}^{\rm dyadic}K_L(x,y)$。

在一个 $2L$ 粗块内部，条件于 $S_{2L}$ 后逐一揭示 $S_L\setminus S_{2L}$ 的站。可在各块用独立均匀次序。在站 $w$ 揭示之前，用 $\eta$ 表示当前已知的格点值，用 $G^\eta(x,y)$ 表示该条件律的截断二点函数，用 $m^\eta_w$ 表示自旋均值。一枚二元自旋的条件期望必为仿射函数，这次揭示使两测试 $x,y$ 的预测协方差平均增加

$$
 E\!\left[\frac{G^\eta(x,w)G^\eta(w,y)}{1-(m^\eta_w)^2}\right].
 \tag{6}
$$

铁磁 FKG 在任意符号已知自旋下仍给 $G^\eta\ge0$。被固定的点上协方差为零，粗块外亦无贡献。于是精确相加得到 $K_L$，这里次序仅影响各站之间的分摊。令 $s^\eta_w=\sum_xG^\eta(x,w)$，让 $E_{\rm site}$ 表示按各粗块中新揭示的站等权取样，再对真实边界和次序取期望。每个格点成为新揭示站的概率是 $d_L=(1-1/(2L))^3-(1-1/L)^3\asymp L^{-1}$。对 (6) 的两根终点求和再按体积归一，平移不变性给

$$
 a_L:=\sum_y K_L(0,y)
 =d_L E_{\rm site}\!\left[\frac{(s^\eta_w)^2}{1-(m^\eta_w)^2}\right],
 \qquad 0\le\sum_{M\le L}^{\rm dyadic} a_M\le\chi_{2L}.
 \tag{7}
$$

最后一个不等式只用各层的正号与有限程；因此 $E_{\rm site}(s^\eta_w)^2\le C L\chi_{2L}$。这把已知零场二点对一整层有混合边界的条件易感率限制到均方意义。用单站的无场上界再平方只给 $O(\chi_{2L}^2)$。在 $\chi_{2L}\ge L^{3/2-o(1)}$ 的记录上，条件均方根占同窗无场易感率的比例至多 $L^{-1/4+o(1)}$。[混合外场的单站比较](https://arxiv.org/abs/2107.09243) · [三维临界二点下界](https://arxiv.org/abs/2404.05700)

反向使用 (7) 可指定尚需的估计。若某 $\epsilon>0$ 及无穷多个二幂满足 $(E_{\rm site}(s^\eta_w)^2)^{1/2}\ge L^{7/5+\epsilon}$，则 $\chi_{2L}\ge cL^{9/5+2\epsilon}$。MMS 轴比较给 $\limsup_R\log\chi_R/\log R=3-p_*$（上界用轴向最终上包络及径向壳求和，下界用一列轴向下界及内接 $\ell^1$ 球）。于是 $p_*\le 6/5-2\epsilon$，由已有条件证明抵达非高斯子列。这里的三维数字来自 $p_*=6/5$ 的充分门槛和一层面的 $L^{-1}$ 密度。现有无场下界控制磁腿还没有揭示时的相关；(7) 需要对真实符号边界和中途揭示保留足够频率的大响应。任意外场的二点比较给出的是反向不等式。[轴向门槛的条件证明](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md)
