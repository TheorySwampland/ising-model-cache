# 用有限热样本选键的链实验

2026-11-30，作者推导。[保方差的局域比较](rotor-forest-step.md)使用两个真实热导的比。在较大自由盒里，可先用不依赖热导的选键规则，或者用独立热样本估计比值，继续把原态精确分解成铁磁链。牺牲的是各枝的磁方差相等，这项代价可在已生成的链中直接扣除。这里给出精确的无偏读数和有限训练精度下的总体方差预算。

## 任意选键规则的真四矩

仍记 \(X=q_iq_j,\ Z=q_iq_k\)，选择任意 \(c\in(0,1)\)，\(c'=1-c\)，\(S=cX-c'Z\)。已知两条当前键 \(J_e,J_f>0\) 就可计算两个到达删边端点的概率。写
\[
 A_f=c'\coth(2J_f)+\sqrt{c^2+c'^2\,\operatorname{csch}^2(2J_f)},\qquad
 A_e=c \coth(2J_e)+\sqrt{c'^2+c^2\,\operatorname{csch}^2(2J_e)} .
\]
则 \(t_+=1/A_f,\ t_-=-1/A_e\)，真现场的正向报告几率为
\[
                        \Pr(+\mid q)={A_f+S(q)\over A_f+A_e}.             \tag{1}
\]
例如将原二星的因子 \((1+uX)(1+wZ)\) 乘以 \(1+tS\)，其中 \(u=\tanh J_e,\ w=\tanh J_f\)。其在 \(1,X,Z,XZ\) 的系数记为 \(a_0,a_X,a_Z,a_{XZ}\)。删掉 \(f\) 的条件 \(a_0a_Z-a_Xa_{XZ}=0\) 化为 \(w-c'(1+w^2)t+w(c'^2-c^2)t^2=0\)，取合规的正根得 (1)。另一方向交换两键。全部仍是原构形及边币的正实验。规则可依赖此前记录、当前键及**另取的**训练资料；它对真构形的依赖须经已公开或计入后验的报告。

设 \(v_j=E(Y^2\mid\mathcal F_j)\)，\(v_0=1\)。终端链内可直接计算 \(v_L\) 和 \(d_L=3v_L^2-E_LY^4\)，无需另抽链色。无论规则怎样选，
\[
  d=E[d_L-3(v_L-1)^2],\qquad
  3\operatorname{Var}v_L=3E\sum_j\lambda_j\big(c_jT_e-c'_j T_f\big)^2,
  \quad T_e=\operatorname{Cov}_{\mu_j}(Y^2,X).                            \tag{2}
\]
第二式的 \(\lambda_j\) 是[报告方差 (1)](rotor-forest-response.md)。第一式来自四矩的全期望和 \(E v_L=1\)。每份净读数等于 \(6v_L-3-E_LY^4\)，亦即将 \(6Y^2-3-Y^4\) 条件平均。故对任意政策其方差至多为原读数的方差，由正源 Wick 八阶界得到体积一致上界。即使不估计热导，只要能抽原态，(1)–(2) 就是在较大盒内研究磁簇、近邻穿越与方差抵消的实验。若只取 \(E d_L\) 会把三倍的真实方差波动一并算入。

## 用采样误差给方差费用定标

在每一步，从当时的铁磁后验独立取若干原硬磁构形，且训练样本给定此前记录后与被观测的现场独立。设每步使用 \(O(N)\) 份，\(N\ge2\)，策略本身的深度上界为 \(m\le(n-1)(n-2)/2\)。有一种逐步策略满足
\[
 \operatorname{Var}v_L\ \le\
             \exp\!\big[Cm\,\log^2(2N)/N\big]-1 .                         \tag{3}
\]
常数独立于原体积、填边的强弱、两键热导的大小。这里计的是独立平衡训练样本数，其原格或条件图的生成时间另外计算。(3) 给定容许的磁方差费用后，允许显式分配热样本；它是保守的充分界。

给定当前图，记 \(v=E Y^2\)、\(U=(X,Z)\)、\(\Sigma=\operatorname{Cov} U\)、\(T=\operatorname{Cov}(Y^2,U)\)。下标 \(z\) 的一次报告给 \(v_z-v=\xi_z\,\operatorname{Cov}(Y^2,S)\)。因条件期望是平方投影，\(\lambda\operatorname{Var}(S)\le1\)。只需令训练后平均的 \(\operatorname{Cov}(Y^2,S)^2/\operatorname{Var}S\) 小。使用一组独立样本把 \(v\) 估到因子二内：取 \(N\) 份的 \(Y^2\) 平均 \(\bar v\)，原后验的零场正源满足 \(E e^{hY}\le e^{vh^2/2}\)，故失败概率至多 \(2e^{-cN}\)。即使估计失败，任一新报告给 \(v\) 支付的方差至多为 \(\operatorname{Var}(Y^2)\le2v^2\)。

在成功时，把训练响应截断为 \(H=\min(Y^2,C_0\bar v\log(2N))\)，再抽 \(N\) 对独立构形，估计
\[
  \widehat T={1\over 2N}\sum_{r=1}^N
          [H(q_r)-H(q'_r)][U(q_r)-U(q'_r)] .
\]
令 \(\Sigma^{\dagger/2}\) 为 Moore–Penrose 逆的正平方根。给定 \(\bar v\)，
\[
 E\|\Sigma^{\dagger/2}(\widehat T-T)\|^2
              \le C v^2\,\log^2(2N)/N .                                  \tag{4}
\]
首先，截断偏差的平方不超过 \(\operatorname{Var}(Y^2-H)\)，由次高斯尾和足够大的 \(C_0\) 至多 \(C v^2/N\)。这是将 \(Y^2-H\) 向两个中心键的线性张成空间投影的界。其次，独立二样本估计无偏于截断协方差，且 \(E\|\Sigma^{\dagger/2}(U-U')\|^2=2\operatorname{rank}\Sigma\le4\)；乘上截断值的平方及 \(1/N\) 得其抽样方差。这样在极稀的键符号组合上也不必除以微小的经验热导。

若两个经验坐标同为正，取 \(\hat c=\widehat T_f/(\widehat T_e+\widehat T_f)\)。若其一非正，就取该坐标本身作为方向，即对 \(e\) 取 \(\hat c=1\)、对 \(f\) 取 \(\hat c=0\)。真实 \(T_e,T_f\ge0\)，故在上述任一情形，对 \(u=(\hat c,-(1-\hat c))\) 有 \(|u\cdot T|\le|u\cdot(\widehat T-T)|\)。右边不超过 \(\sqrt{u^\top\Sigma u}\|\Sigma^{\dagger/2}(\widehat T-T)\|\)。

最后可不用无限强的枝键来实施边界方向。记 \(B_*\) 为当前碰到 \(i,j,k\) 任一站的全部键作用之和。对这三站给定外部构形，\((X,Z)\) 的每种取值概率至少为 \(e^{-2B_*}/4\)。故对所有 \(0\le c\le1\)，\(\operatorname{Var}(cX-(1-c)Z)\ge\rho=e^{-2B_*}/2\)。取 \(\eta=\sqrt\rho/(8\sqrt N)\)、\(c=\eta+(1-2\eta)\hat c\)。方向变化的中心 \(L^2\) 范数至多 \(2\eta\)，使标准差之比至多 \(1+2\eta/\sqrt\rho\)，且协方差额外改变至多 \(2\eta\sqrt{\operatorname{Var}Y^2}\)。所以 (4) 给当步的均方费用 \(E[(v_{j+1}-v_j)^2\mid\mathcal F_j]\le C v_j^2\log^2(2N)/N\)。这里将训练样本及其取向作为本步的新资料，独立训练本身不改变 \(v_j\)。对 \(E(v_{j+1}^2\mid\mathcal F_j)\) 迭代并减一，即为 (3)。高维近临界后验的实际独立采样成本及何种政策最能限制空间来回，仍是应用该界的两项开销。
