# 稀疏独立删键与均匀逆温的换算

对三维最近邻各向同性 Ising 模型，固定完整格子的临界逆温 $\beta_c$。每根键独立地以概率 $q$ 完全删去。在每个给定环境 $J$ 中取自己的零场自由态，环境平均写为 $\mathbb E_q$。令 $t=\tanh\beta_c$、$u,v$ 是一对相邻站，$g_0$ 是在完整格子中只删去 $uv$ 后它们的二点。定义
$$
 s_0(q)=\frac{(1-q)t}{1+qtg_0},\qquad
 b(q)=\operatorname{arctanh}s_0(q),\qquad
 \kappa=\frac{t}{1-tG_c(u-v)} .
$$
对于所有足够小的 $q>0$ 和每个有限偶自旋积 $\sigma_A$，有同一对确定温度的比较
$$
 \langle\sigma_A\rangle_{b(q)}
 \le \mathbb E_q\langle\sigma_A\rangle_J
 \le \langle\sigma_A\rangle_{b(q)+C q^{3/2}},
 \qquad \beta_c-b(q)=\kappa q+O(q^2).                                \tag{1}
$$
常数与自旋的数目、位置和观测尺度无关。展开正源的偶磁矩后，(1) 也适用于其配分函数。这里先对每个键环境归一，再作环境平均。

## 对一个未决定的格键作条件平均

在格键 $e=uv$ 缺失时，设 $a=\langle\sigma_A\rangle$、$g=\langle\sigma_u\sigma_v\rangle$、$d=\operatorname{Cov}(\sigma_A,\sigma_u\sigma_v)\ge0$。在这条键上加入耦合 $\operatorname{arctanh}s$，精确读数为
$$
 F(s)=a+\frac{s d}{1+s g}.
$$
给它独立选择 $0,t$，条件平均就是 $F(s(g))$，其中 $s(g)=(1-q)t/(1+qtg)$。GKS 给 $g\le g_0$，故 $s(g)\ge s_0(q)$。为得到均匀的上盖，必须估计以 $d$ 加权的 $g_0-g$。即使 $A$ 与 $e$ 相交，以下证明仍适用。

若其它有限条格键从 $I$ 增到 $I'\ge I$，有
$$
                  d(I)\le \exp\!\left(2\sum_f(I'_f-I_f)\right)d(I').     \tag{2}
$$
在有限图写随机电流交换公式。$d$ 的分子是源为 $A\mathbin\triangle\{u,v\}$ 与空集的两份电流的非负权之和，只保留 $u,v$ 在并流中不连通的事件。对每一份电流固定其占据数，权随耦合不减，事件本身相同。分母是两份无源电流配分函数之积，每份的对数增量至多为总耦合增量，因为对应的能量读数至多为一。遂得 (2)；取自由态耗尽即得无限体结论。当再对一个随机键 $f\ne e$ 取条件平均时，这给
$$
      \mathbb E_q[d\,\mathbf1_{\{f\,{\rm deleted}\}}]
              \le e^{2\beta_c}\frac{q}{1-q}\,\mathbb E_q d.              \tag{3}
$$
这一步保留了删键可能改变所测能量响应的相关性。

考虑混合图：部分键已经替换为某个确定值 $s\in[s_0(q),t]$，余下键仍按原删键律取样。在以 $e$ 为中心、半边长 $K$ 的自由盒中，两相邻站的原腔二点同无限体 $g_0$ 相差至多 $C/K$。这是[带任意盒内弱键的六面镜像估计](finite-square-screen.md)与临界红外上界的直接应用，两图在盒内都令 $e$ 缺失。实际腔二点至少为其在该盒中的自由值。按键积分 Lebowitz 上界，每条内部键 $f$ 的单位耦合变化所能造成的腔二点损失至多为 $C/(1+\mathrm{dist}(e,f))^2$，两条长二点都可由对应完整临界二点上盖。确定替换的耦合缺口至多 $Cq$。对随机键用 (3)，在三维盒内求和得到
$$
 \mathbb E_q[d(g_0-g)]\le C(K^{-1}+qK)\mathbb E_q d
                      \le C'\sqrt q\,\mathbb E_q d,\qquad K\asymp q^{-1/2}.       \tag{4}
$$
证明允许被替换键的集合任意选定，因此常数对逐次替换的顺序统一。

选 $s_+=s_0(q)+C_1q^{3/2}<t$。由 $0\le s(g)-s_0(q)\le Cq(g_0-g)$，以及 $1\le(1+sg)(1+s'g)\le(1+t)^2$，(4) 给
$$
 \mathbb E_q[F(s(g))-F(s_+)]
 =\mathbb E_q\frac{d[s(g)-s_+]}{(1+s(g)g)(1+s_+g)}\le0
$$
于充分大的固定 $C_1$ 成立。下替换直接采用 $s_0(q)$。把格键枚举，依次分别作上、下替换。固定 $q$ 时两个确定目标逆温都小于 $\beta_c$。对每个环境的混合态序列，任一局部极限满足该齐次目标的 Gibbs 规格，因为每个有限集及其邻边终会全部替换；该亚临界规格唯一。因此每个有限自旋读数都趋于相应无限体值，最后作有界收敛。用 $G_c(e)=(g_0+t)/(1+tg_0)$ 展开 $b(q)$，即得 (1)。

## 环境波动与多份自旋观测

设 $X_R(f)=b_R\sum_x f(x/R)\sigma_x$ 沿用完整临界场的磁窗规范，$f$ 为固定的非负光滑紧支测试，$V_J=E_J[X_R(f)^2]$、$P_J=\log E_J e^{X_R(f)}$。写 $T=q\chi_R^c/R$、$a_R=\chi_R^c/R^2$、$v_R=\chi_R^c/R^3$。有
$$
 \|V_J\|_{L^m(\mathbb P_q)}\le \frac{C_f}{1+T/m}\quad(m\in\mathbb N),\qquad
 \operatorname{Var}_{\mathbb P_q} P_J\le C_f\min\{T a_R,(1+T)^{-2}\}.    \tag{5}
$$

第一式来自共享同一删键环境的 $m$ 份独立自旋。对任意 $m$ 个非负偶自旋期望，分别在同一键上写 $F_i(t)=a_i+\Delta_i$，$a_i,\Delta_i\ge0$。由前节分式有 $F_i(wt)\ge a_i+w\Delta_i$。取 $w=(1-q)^{1/m}$，乘积展开中每个非恒定项的系数 $w^j$ 都至少为 $1-q$。共享同一随机键的条件乘积平均至多为 $\prod_iF_i(wt)$。逐键替换、按前节方法取极限，得到
$$
 \mathbb E_q\prod_{i=1}^m\langle\sigma_{A_i}\rangle_J
             \le\prod_{i=1}^m\langle\sigma_{A_i}\rangle_{\beta_m},\qquad
 \tanh\beta_m=(1-q)^{1/m}t .
$$
在 $q=0,1$ 各自直接成立。展开 $V_J^m$，使用 $\beta_c-\beta_m\ge c q/m$ 与[原格逐点热响应](pointwise-thermal-response.md)即得 (5) 第一式。同一招适用于任何一个给定的宏观格点对，以其原临界二点归一。特别地，适当选取整数 $m$，对任何固定小 $\epsilon>0$ 有 $\mathbb P_q(V_J>\epsilon)\le C_f e^{-c_f\epsilon T}$。

对第二式，把正源写成原格磁场 $h_x=b_R f(x/R)$。改变一根键的连续参数，压力导数为带场和零场的键能差。它由 GKS 非负；GHS 使两点截断协方差在正场中不超过零场值。因此
$$
 0\le\partial_{J_{uv}}P_J\le m_h(u)m_h(v)\le B_R(u)B_R(v),\qquad
 B_R(u)=\sum_x h_xG_c(x-u).
$$
最后一步沿正场射线积分一阶磁化响应。由临界壳比较，在支撑的固定倍邻域内 $B_R(u)\le C_f b_R\chi_R^c\asymp C_f\sqrt{v_R}$，外部另有因子 $C_f R/|u|$。对所有格键的差分上盖平方求和至多为 $C_f R^3v_R^2$，Efron–Stein 加上单键删留不同的概率便给 $C_f T a_R$。可先在自由盒内证再耗尽；上盖均用整格二点。另一方面 $0\le P_J\le V_J/2$，故 (5) 第一式在 $m=2$ 给剩余上盖。对全部 $q$ 一致，第二式右端至多为 $C_f a_R^{2/3}$。

## 同一份环境上的完整磁源流

采用仓内原体胞的[伸缩红外上界](../../critical-3d-ising-lorentzian/work/stretched-infrared-bound.md)给出的 $a_R\to0$ 时，对所有 $q\in[0,1]$，给定环境的全场律与环境平均的自旋混合律在弱收敛距离中依概率靠近。此全剂量结论继承所引振幅消失的证明状态。对 $T\to\infty$ 或 $T a_R\to0$ 的序列，(5) 自身已足够。

还可将所有剂量取在**同一套**独立均匀键标记 $U_e$ 上，$U_e\le q$ 时删去 $e$。此时上述距离的 $q$ 上确界依概率趋零。为见此，对固定正测试的压力 $P_R(q)$，样本曲线与环境平均都是单调的，处于共同有限区间。平均曲线对 $q$ 连续：有限盒平均为连续函数；由局部补全比较，正磁窗在任意补全与其大自由盒截断间有一致的均方根逼近，连同共同指数矩界即给压力的一致逼近。按平均压力值等间隔选有限测试剂量，对每一格两端使用 (5)，并以单调性夹住整个格内的曲线。于是 $\sup_q|P_R(q)-\mathbb EP_R(q)|\to0$ 依概率成立。压力一致有界也使 $|\log\mathbb E e^{P_R(q)}-\mathbb E P_R(q)|\to0$ 对 $q$ 一致。所有这些场律均紧，因零场矩可由完整临界态的正包络上盖。在该紧族上，可由有限枚正光滑磁源的 Laplace 读数一致逼近弱收敛距离的判别：各个有限组正测试的联合变换在正开锥上确定它们的整份联合律，带号测试可写成两枚正测试的差。对有限表同时使用刚得的估计，即得整场断言。

最后，取任意 $s_R\downarrow0$，考察删键率 $q=\lambda s_R$，$\lambda>0$。在任一原宽子列上，可以同步抽取确定的均匀热场 $\beta=\beta_c-\kappa\lambda s_R$ 对可数个决定律的正磁源的极限响应。每个读数对 $\lambda$ 单调，由 Helly 选取，其不连续点的总并至多可数。在其余每个 $\lambda$，式 (1) 两端对应的有效剂量都趋于 $\lambda$，故环境平均场与确定热场有相同的源响应及场律极限。在任一闭的紧剂量区间上，若这些响应都连续，有限读数的比较由单调性升级到一致收敛。结合前述环境波动上盖，单份标记环境的自旋律也在这些连续剂量处依概率趋于同一极限。在 $\lambda=0$ 两态本就相等。这个换算确定了原格均匀热流与稀疏删键流的首阶剂量；精确临界的全实宽唯一性仍待决定。
