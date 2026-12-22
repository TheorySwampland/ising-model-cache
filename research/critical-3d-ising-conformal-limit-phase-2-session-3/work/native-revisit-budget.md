# 原 native 分量的全重访预算与可预测返回势

日期：2026-10-28，America/Los_Angeles（UTC 为 2026-10-29）。
第九批探索，远端起点
main@7650dbc0ddb3a30da3bbbcfeb27668dcecea7990。
本批完整重读 ENTRY.md。本文为作者推导，不作独立认证或文献
优先权声明。只新增本稿，沿用已发布 HA、SG、CF；采用同批 CO
时读取了其完整有限图证明。

## 1. 本批推进：首次命中以后仍有一个已付预算

HA 只控制原 native 分量第一次碰到实际删除链的归属。第一次
命中以后，该分量不再全部位于当前余图，HA 的 inside 记录支配
不能继续使用。本稿保留原全图 native 分量本身，使用同批
[完整记录 occupation 定理](current-occupation-law.md)，得到
覆盖**每一次命中和重访**的预算。

令原源方差为 \(v_0\)，四阶亏损为 \(K_H\)，
\(B_H=K_H/v_0^2\)。第 \(j\) 次实际删除的方差损失为
\(\Delta_j\)，写 \(\omega_j=\Delta_j/v_0\)。
独立抽取原全图、原源权重的 native 奇边分量 \(S\)。则

\[
 \boxed{\quad
 E\sum_j\omega_j\mathbf1_{\{S\cap C_j\ne\varnothing\}}
   =\theta_H^{\rm na},\qquad
 \frac{B_H}{2}\le\theta_H^{\rm na}
       \le B_H-\frac{B_H^2}{4}.
 \quad}
 \tag{NR1}
\]

这里 \(C_j\) 是真正余图中有源电流加无源电流的完整 marked
分量。右侧是一个原 native 分量和一个独立原全图 augmented
分量的相交概率；所用与原物理双有源电流的比较来自旧 NA，
没有把两个 augmented 分量当成原物理事件。

更强的历史估计控制真正的返回。令
\[
 \Psi_n(S)=\frac{v_n}{v_0}
     Q_{D_n,w}^{\rm aug}(C\cap S\ne\varnothing).
\]
即使从时间零已读取整个独立 \(S\)，\(\Psi_n\) 仍是实际删除
历史上的非负 supermartingale。于是对于路径上至多 \(k\) 个
在抽取下一分量之前决定的候选步骤，

\[
 \boxed{\quad
 P\!\left(\exists\text{ 被选步骤 }J:
 S\cap C_J\ne\varnothing,\ v_{J-1}\ge\varepsilon v_0\right)
 \le\frac{k\theta_H^{\rm na}}{\varepsilon}
 \le\frac{kB_H}{\varepsilon}.
 \quad}
 \tag{NR2}
\]

它允许已经发生过任意多次命中，也允许策略读取 \(S\)；必须
保留“抽之前选”、候选数的路径上界及剩余方差比例
\(\varepsilon>0\)。只有候选数的期望上界时，§4 给另一准确界。

完整历史后的几何后选不满足 NR2。对选择分布 \(\pi_j\)，相对
于同一历史的方差损失选择 \(\omega_j\)，定义
\[
 {\cal I}_\pi
   =E\sum_j\pi_j\log\frac{\pi_j}{\omega_j}.
 \]
若选中分量与原 native 探测分量相交的概率为 \(p\)，则

\[
 \boxed{\quad
 {\cal I}_\pi\ge {\rm kl}(p\Vert\theta_H^{\rm na})
 \ge p\log\frac{p}{B_H}-p.
 \quad}
 \tag{NR3}
\]

这是针对**任何次命中**的选择信息门槛。它不同于 HA 的
首次命中信息量，参考分布及其费用都在 §6 明写。
它不证明几何后选的费用小，也不排除末端余域的强返回。

## 2. 原有限实验、时钟与独立探测分量

固定有限自由铁磁 Ising 图 \(H\)，有限非负耦合及非零非负源
\(w\)。每个诱导余图保留原耦合和受限原源。使用 CO/CD 的
实际零场核
\[
 \rho_j\sim Q^{\rm aug}_{D_{j-1},w},\qquad
 D_j=D_{j-1}\setminus C_j,\qquad
 v_j=V_{D_j}(w),\quad
 \Delta_j=v_{j-1}-v_j .
\]
记录 \(\rho_j\) 保留有序源对、完整并图分量 \(C_j\) 和两色
内部整数电流；没有把被丢弃的外部电流留给下一步。原分量
源权重始终是
\[
 \frac{w_aw_bG_{D_{j-1}}(a,b)}{v_{j-1}}.
\]

令 \(m=|\{x:w_x>0\}|\)。每个非墓地步骤移去至少一个正源
顶点；补墓地步骤后，\(v_m=0\)。非墓地步骤有
\(\Delta_j>0\)：至少删除一个正的对角源贡献，其余方差项
也因自由域单调性不增加。置

\[
 \omega_j=\Delta_j/v_0,\quad
 A_n=\sum_{j\le n}\omega_j=1-v_n/v_0,\quad
 I_j=[A_{j-1},A_j),\qquad
 \sum_{j=1}^m\omega_j=1.
 \tag{NR4}
\]

墓地区间为空。这里的时钟只是累计原零场方差损失，不是
物理时间、空间容量或路径长度。

独立探测源可以是任意非零非负 \(g\)。按
\(g_ag_bG_H(a,b)/V_H(g)\) 抽有序源，再抽原有源电流的奇边
图，保留其完整 marked 分量 \(S_g\)。重复源依然带标记；
它的奇边分量可以含偶环，并不一律替换成孤点。全部未标记
奇边背景仍由原法则求和。写其原法则为 \(Q^{\rm odd}_{H,g}\)。

令
\[
 d_H(g,w)=
 \frac{V_H(g)V_H(w)+2\mu_H(X_gX_w)^2
       -\mu_H(X_g^2X_w^2)}
      {2V_H(g)V_H(w)}.
\]
这是两个独立原有源电流的物理相交概率。旧 NA 的有限图定理给

\[
 \theta_H^{\rm na}(g,w)
 :=(Q^{\rm odd}_{H,g}\otimes Q^{\rm aug}_{H,w})
                  (S_g\cap C\ne\varnothing),\qquad
 d_H(g,w)\le\theta_H^{\rm na}(g,w)
          \le2d_H(g,w)-d_H(g,w)^2 .
 \tag{NR5}
\]

本批为使用下界而读取 NA (1)、(4)–(9) 的完整证明。其关键
比值为 \(0<a\le b\le1\)：
\(1-\rho=(1-\ell)E[ab]\)，
\(1-h=(1-\ell)E[a^2]\)。因此逐 native 记录
\(\rho\le h\le2\rho-\rho^2\)，平均后得到 NR5。
对 \(g=w\)，\(d_H(w,w)=B_H/2\)。

删除历史的过滤信息为 \({\cal F}_n\)。为研究返回，使用
\({\cal G}_n={\cal F}_n\vee\sigma(S_g)\)，可再加入独立种子。
因为整个原探测分量独立于删除链，给定 \({\cal G}_n\) 后，
下一分量的核仍是 \(Q^{\rm aug}_{D_n,w}\)。读取探测分量不
改变这一事实；若反过来用探测信息改变删除核，则不属于本稿
的实验。

## 3. 所有返回的精确势与停止完成公式

对一个固定目标集合 \(S\)，定义
\[
 h_D(S)=Q^{\rm aug}_{D,w}(C\cap S\ne\varnothing),\qquad
 \Psi_n(S)=v_n h_{D_n}(S)/v_0 .
\]
当 \(v_n=0\) 时二者取零。这里 \(S\cap D_n\) 可有许多端口
和连通分支；\(h_D(S)\) 就是固定目标被实际余图分量命中的
概率，没有声称 \(S\cap D_n\) 服从余图的两源 native 法则。

CO7 应用于固定完整记录函数
\(F_S(\rho)=\mathbf1_{\{C(\rho)\cap S\ne\varnothing\}}\)，给

\[
 \boxed{\quad
 \Psi_{n-1}(S)-E[\Psi_n(S)\mid{\cal G}_{n-1}]
   =E[\omega_n\mathbf1_{\{C_n\cap S\ne\varnothing\}}
                  \mid{\cal G}_{n-1}].
 \quad}
 \tag{NR6}
\]

因此
\[
 M_n(S)=\Psi_n(S)+
       \sum_{j\le n}\omega_j\mathbf1_{\{C_j\cap S\ne\varnothing\}}
\]
是取值于 \([0,1]\) 的 martingale，\(\Psi_n\) 是非负
supermartingale。其时间零值为 \(h_H(S)\)，而
\(M_m(S)=\sum_j\omega_j\mathbf1_{\{C_j\cap S\ne\varnothing\}}\)。

对任意有界 \({\cal G}_n\) 停止时刻 \(T\)，重新从真实
\(D_T\) 运行 CO3，或者停止 \(M_n\)，得到

\[
 \begin{split}
 E\!\left[\sum_{j>T}\omega_j
       \mathbf1_{\{C_j\cap S\ne\varnothing\}}
               \,\middle|\,{\cal G}_T\right]&=\Psi_T(S),\\
 E\!\left[\sum_{j\le T}\omega_j
       \mathbf1_{\{C_j\cap S\ne\varnothing\}}+\Psi_T(S)\right]
       &=E h_H(S).
 \end{split}
 \tag{NR7}
\]

这是一个已闭合的实际返回势。可令 \(T\) 为第一次、第二次
或任意已发生命中的时刻。条件右侧仍有真正的自由余图核和
剩余源方差；没有用全图相关替换它们。

令
\[
 {\cal A}(S)=\bigcup_{\{j:C_j\cap S\ne\varnothing\}}I_j,\qquad
 L(S)=|{\cal A}(S)|.
\]
NR7 在 \(T=m\) 给
\[
 E L(S_g)=E h_H(S_g)=\theta_H^{\rm na}(g,w).
\]
这也可直接由 CO3 先条件于独立 \(S_g\) 得出。取 \(g=w\)
及 NR5，得到 NR1。

若 \(\tau_r\) 是第 \(r\) 次命中，未发生时记为 \(\infty\)，
那么有精确的总预算
\[
 \boxed{\quad
 \sum_{r\ge1}E[\omega_{\tau_r};\tau_r\le m]
       =\theta_H^{\rm na}(g,w),\qquad
 E\#\{j:C_j\cap S_g\ne\varnothing,\ \omega_j\ge a\}
       \le\frac{\theta_H^{\rm na}(g,w)}a .
 \quad}
 \tag{NR8}
\]

证明只是把同一有限和按命中次序重排，并逐路径用
\(a\,\#\{\text{这些命中}\}\le L(S_g)\)。
特别地，\(g=w\) 时
\[
 P(\exists\text{ 任意次命中且 }\omega_j\ge a)\le B_H/a .
\]
若 \(B_H\to0\)，\(a_H\to0\) 且 \(B_H/a_H\to0\)，则以趋于
一的原联合概率，**所有**命中分量的时钟区间都短于 \(a_H\)。
此处并未界定命中次数；许多极小区间仍可被命中。

## 4. 真正重访的预测候选界

### 4.1 全历史返回势不会无代价变大

Doob 的非负 supermartingale 最大不等式作用于 NR6 给
\[
 \boxed{\quad
 P\!\left(\sup_{0\le n\le m}\Psi_n(S_g)\ge a\right)
       \le\frac{\theta_H^{\rm na}(g,w)}a,
 \qquad
 P\!\left(\exists n:\frac{v_n}{v_0}\ge\varepsilon,\
                 h_{D_n}(S_g)\ge q\right)
       \le\frac{\theta_H^{\rm na}(g,w)}{\varepsilon q}.
 \quad}
 \tag{NR9}
\]

这个概率对原 native 探测分量和实际删除历史共同平均。
它覆盖此前已经碰过删除并集的 \(S_g\)。代价是保留
\(v_n/v_0\)；在接近源耗尽时，归一化的 \(h_{D_n}(S_g)\)
可能大，并不与 NR9 冲突。

### 4.2 路径上至多 \(k\) 个候选

候选 \(J\) 的决定在抽取第 \(J\) 个分量前作出，即
\(\{J=j\}\in{\cal G}_{j-1}\)。于是
\(\{J-1\le n\}=\{J\le n+1\}\in{\cal G}_n\)，所以
\((J-1)\wedge m\) 是 enlarged filtration 的停止时刻。
未选任何步骤的分支取停止时刻 \(m\)，此时 \(\Psi_m=0\)。
对 NR6 作可选停止，得到
\[
 E[\Psi_{J-1}(S_g);J\le m]\le E\Psi_0(S_g)
     =\theta_H^{\rm na}(g,w).
\]

再条件于抽之前的信息：
\[
 \begin{split}
 &P(J\le m,\ C_J\cap S_g\ne\varnothing,\
                      v_{J-1}\ge\varepsilon v_0)\\
 &\qquad=E[\mathbf1_{\{J\le m,\ v_{J-1}\ge\varepsilon v_0\}}
                      h_{D_{J-1}}(S_g)]
 \le\theta_H^{\rm na}(g,w)/\varepsilon .
 \end{split}
 \tag{NR10}
\]

按顺序列出至多 \(k\) 个这种候选，分别应用 NR10 并作并集界，
即得 NR2 的一般源版本
\(k\theta_H^{\rm na}(g,w)/\varepsilon\)。
策略可以查看完整 \(S_g\)、其源对和之前的所有删除记录；
它不能先看第 \(j\) 个已抽分量，再把 \(j\) 算作预测候选。
候选数的路径上界在这里不能直接换成期望上界。

### 4.3 只有期望候选数时

现在允许任意预测候选族，期望候选数至多 \(\bar k\)。
给定 \(q>0\)，在 \(\Psi_{j-1}\le\varepsilon q\) 且
\(v_{j-1}\ge\varepsilon v_0\) 时，下一分量的命中概率至多
\(q\)。对这些候选求和，并把
\(\sup_n\Psi_n>\varepsilon q\) 作为失败事件，由 NR9 得

\[
 \boxed{\quad
 P(\exists\text{ 所选命中且 }v_{j-1}\ge\varepsilon v_0)
 \le \min\left\{1,\inf_{q>0}
      \left(\bar k q+
             \frac{\theta_H^{\rm na}(g,w)}{\varepsilon q}\right)\right\}
 \le\min\left\{1,2\sqrt{\frac{\bar k\theta_H^{\rm na}(g,w)}
                                      {\varepsilon}}\right\}.
 \quad}
 \tag{NR11}
\]

所有被乘的候选指示及 \(\Psi_{j-1}\) 都在抽之前可测。
证明没有在“整个未来都好”的条件下改变下一步核。

对首次命中，另有已付的末端逃逸控制。令
\(T_\varepsilon=\inf\{n:v_n\le\varepsilon v_0\}\)，对全源
\(g=w\)，HA3 的 vacancy 下界给
\(P(\tau_1>T_\varepsilon)\le\varepsilon\)。
因而 NR10 可推出
\[
 P(\tau_1\text{ 被至多 }k\text{ 个预测候选捕获})
       \le k\theta_H^{\rm na}/\varepsilon+\varepsilon .
 \tag{NR12}
\]
优化得到旧 HA 同一平方根量级；此处额外允许读取整个独立
探测分量，但使用候选数的路径上界。本稿的新重点是 NR9–NR11
对**后续命中**的有效性。后续命中没有相同的
\(\varepsilon\) 逃逸界，不能用 NR12 删除其末端例外。

## 5. 首次命中的累计时钟位置

这一节只取 \(g=w\)。所有正源点最终被删除，所以
\(\tau_1\le m\) 几乎处处。令首次命中区间的左端为
\(Z=A_{\tau_1-1}\)，并写 \(F_H(t)=P(Z\le t)\)，\(0\le t<1\)。
定义实际删除历史停止时刻
\[
 T(t)=\min\{j:A_j>t\},\qquad
 e(t)=A_{T(t)}-t .
\]
所有非墓地区间均有正长度，因此
\(\{Z\le t\}=\{\tau_1\le T(t)\}\)，包括恰好位于区间端点的
情形。HA3 应用于这个只读删除历史的停止时刻，给
\[
 t\le E A_{T(t)}\le F_H(t)
       \le\min\{1,\,2t+2E e(t)\}.
\]
CF9–CF11 的已付预算为
\[
 E\sum_j\omega_j^2\le 2B_H/3.
\]
逐路径 \(e(t)\le\max_j\omega_j\)，所以

\[
 \boxed{\quad
 t\le F_H(t)\le
       \min\{1,\,2t+2\sqrt{2B_H/3}\}.
 \quad}
 \tag{NR13}
\]

还可支付更小的积分误差。每个历史的区间分割给
\(\int_0^1 e(t)\,dt=\frac12\sum_j\omega_j^2\)，故

\[
 \boxed{\qquad
 \int_0^1(F_H(t)-2t)_+\,dt\le 2B_H/3.
 \qquad}
 \tag{NR14}
\]

NR13–NR14 只是累计分布比较。它们不声明密度有界，也不排除
极限在中间时刻出现原子。与 NR1 合并时，准确结论是：
首次命中有上述累计位置限制，而所有命中区间的总长度均值
为 \(\Theta(B_H)\)。不能把这翻译成空间维数、容量或命中
次数的结论。

## 6. 完整历史后的选择：真正 all-hit 的信息费用

### 6.1 两个共同参考实验

在“实际完整删除历史、独立原 native 探测分量、一个步骤
标签”的空间上，定义
\[
 {\mathsf R}(d{\cal H},dS,j)
       =P(d{\cal H})Q^{\rm odd}_{H,w}(dS)\,\omega_j({\cal H}).
\]
CO3 或 CO9 说明，投影到 \((S,\rho_j)\) 后，这恰是
\(Q^{\rm odd}_{H,w}\otimes Q^{\rm aug}_{H,w}\)。

令 \(\pi_j=\pi_j({\cal H},S)\) 为任意归一化选择核，
\(\sum_j\pi_j=1\)。定义 \({\mathsf P}_\pi\) 为把同一参考实验
中的 \(\omega_j\) 替成 \(\pi_j\)。若几何选择不读取探测
分量，则 \(\pi_j=\pi_j({\cal H})\)；若读取了它，也可以用本
节的公式，但相应泄露必须计入整个联合选择费用。

两种实验的未选历史及探测分量边缘相同。相对熵链式法则给

\[
 D({\mathsf P}_\pi\Vert{\mathsf R})
  =E\sum_j\pi_j\log\frac{\pi_j}{\omega_j}
  =:{\cal I}_\pi.
 \tag{NR15}
\]

在 \(\omega_j=0\) 上放正选择质量时费用为无穷；
\(0\log0=0\)。通常只选择非墓地步骤。
这不是 HA24 的逐次信息增量，而是相对于实际方差损失选择
的完整条件 KL。

以事件 \(E=\{S\cap C_j\ne\varnothing\}\) 作数据处理。
在 \({\mathsf R}\) 下其概率为
\(\theta_H^{\rm na}\)，在 \({\mathsf P}_\pi\) 下为 \(p\)。于是
\[
 \boxed{\quad
 {\cal I}_\pi\ge {\rm kl}(p\Vert\theta_H^{\rm na})
 \ge p\log\frac{p}{\theta_H^{\rm na}}-p .
 \quad}
 \tag{NR16}
\]
第二步用
\((1-p)\log((1-p)/(1-\theta))\ge-p\)。
NR5 便给 NR3。特别地，\(B_H\to0\)、\(p\ge p_*>0\) 时，
\({\cal I}_\pi\ge p_*\log(1/B_H)-O_{p_*}(1)\)。
若 \(p=1\)，精确二元 KL 给更直接的
\({\cal I}_\pi\ge\log(1/\theta_H^{\rm na})\)。

### 6.2 一个有限候选列表

看完历史后选择一个非空列表 \({\cal L}\)，其大小至多 \(k\)，
再在列表中均匀选择一个步骤。允许列表读取探测分量，但此时
NR15 也对该探测信息平均。设探测分量命中列表中至少一个
分量的概率为 \(p_{\cal L}\)。均匀抽中分量的命中概率至少
\(p_{\cal L}/k\)。由 NR16，

\[
 \boxed{\quad
 k{\cal I}_{\rm unif({\cal L})}
 \ge p_{\cal L}\log\frac{p_{\cal L}}
                  {k\theta_H^{\rm na}}-p_{\cal L}.
 \quad}
 \tag{NR17}
\]

当 \(p_{\cal L}/k\ge\theta_H^{\rm na}\) 时，使用
\(x\log(x/\theta)-x\) 在 \(x\ge\theta\) 上递增；
另一分支右侧为负，非负 KL 已足够。由此，对于固定 \(k\)
的正捕获比例，整个列表的这个信息费用仍至少按
\(\log(1/B_H)\) 发散。该结论不从“列表小”推出费用小。

还有容易直接使用的密度版本。如果逐历史
\(\pi_j\le L\omega_j\)，则

\[
 \boxed{\qquad
 p\le L\theta_H^{\rm na}\le LB_H,\qquad
 p_{\cal L}\le kL\theta_H^{\rm na}
 \quad\text{（均匀列表满足同一密度上界时）}.
 \qquad}
 \tag{NR18}
\]

这里 \(L\) 是确定上界。没有把一个与命中相关的随机密度
上界替成它的无条件均值。后选分量即使只有一个，也可能落在
非常短的方差区间，使该密度比和 KL 很大。

## 7. 原源中观盒、局部屏蔽与末端例外

### 7.1 原条件源的正确分母

取 SG/HA 中两两不交的源盒 \(A_\lambda\)，
\(g_\lambda=w\mathbf1_{A_\lambda}\)，并写
\[
 A_0=\sum_\lambda V_H(g_\lambda),\qquad
 p_{\cal B}=A_0/v_0.
\]
先按 \(V_H(g_\lambda)/A_0\) 抽盒标签，再按
\(Q^{\rm odd}_{H,g_\lambda}\) 抽探测分量。
这恰是原全局源对条件于
\({\cal B}=\bigcup_\lambda\{a,b\in A_\lambda\}\) 的法则。

令 \(\theta_{\cal B}\) 为这种探测分量与独立原 augmented
分量的命中概率。非负源和 \(-U_4\ge0\) 给
\[
 \begin{split}
 \theta_{\cal B}
 &\le\sum_\lambda\frac{V_H(g_\lambda)}{A_0}
                      2d_H(g_\lambda,w)\\
 &=\frac{\sum_\lambda[-\kappa_H(X_{g_\lambda},
                   X_{g_\lambda},X_w,X_w)]}{A_0v_0}
 \le\frac{K_H}{A_0v_0}.
 \end{split}
\]
最后一步使用
\(\sum_\lambda g_\lambda(x)g_\lambda(y)\le w_xw_y\)，保留所有
重复源项。因而

\[
 \boxed{\quad
 E_{\cal B}L(S)=\theta_{\cal B}\le B_H/p_{\cal B}.
 \quad}
 \tag{NR19}
\]

NR6–NR11 对这种源混合原样成立，把初始平均
\(\theta_H^{\rm na}\) 换成 \(\theta_{\cal B}\)。
选择策略可以知道盒标签，甚至知道整个探测分量；本节依赖
的是路径上候选预算或明确的 KL，不能无代价转成 HA 的
期望候选数量结论。

### 7.2 局部命中不能由少数尚未耗尽阶段的预测分量解释

用 SG 的局部窗 \(B_\lambda\) 和实际停止步数 \(N_R\)。
已付的局部事件可取为：两源仍未删除，原 native 分量包含在
对应窗 \(B_\lambda\)，并已在该窗内命中删除并集。HA31/SG
给其条件概率至少
\(1-e_{M_0}-C\eta_R/p_\ell\)，其中
\(e_{M_0}\le1/16\)，\(p_\ell\asymp\chi_\ell/\chi_R\)。
用 NR8 和 NR19 剥离任何较长的接触区间，得到

\[
 \boxed{\quad
 P_{\cal B}\!\left(
 \begin{array}{c}
 \text{上述原局部命中事件成立，且}\\
 \text{整条历史中每个被命中分量均有 }\omega_j<a
 \end{array}\right)
 \ge1-e_{M_0}-C\eta_R/p_\ell-\frac{CB_R}{a p_\ell}.
 \quad}
 \tag{NR20}
\]

外部有限盒先耗尽的常数及误差按 SG/HA 的顺序处理。这里的
“每个”覆盖首次以后所有重访，不只覆盖最初局部接触。

对路径上至多 \(k\) 个预测候选，NR10 同时给

\[
 \boxed{\quad
 P_{\cal B}(\exists\text{ 所选任意次命中且 }
                 v_{J-1}\ge\varepsilon v_0)
       \le\frac{CkB_R}{\varepsilon p_\ell}.
 \quad}
 \tag{NR21}
\]

没有额外的盒数因子 \(J\)：盒标签及探测分量被放入初始独立
信息，然后对同一个返回势做可选停止。代价是保留
\(\varepsilon\) 及路径上候选数，不能借此宣称 HA23 的不同
预算无须标签费用。

在可能的 \(B_R\to0\) 分支，可具体选择
\[
 h_R=\max\{\eta_R^\alpha,B_R^\beta\},\qquad
 \ell_R=\lceil Rh_R\rceil,\qquad
 0<\alpha<1/2,\quad0<\beta<1/2.
\]
已有滑动红外比较及磁化下界给
\[
 p_\ell\ge c h_R^2,\quad
 \eta_R/p_\ell\to0,\quad
 B_R/p_\ell\le C B_R^{\,1-2\beta}\to0,\quad
 \ell_R\to\infty,\quad\ell_R/R\to0.
\]
最后的 \(\ell_R\to\infty\) 使用已付的
\(\eta_R\ge cR^{-5/6}\)，不是假定磁化衰减缓慢。

例如取
\[
 \varepsilon_R=
       \max\{\sqrt{\eta_R},\sqrt{B_R/p_\ell}\}.
 \tag{NR22}
\]
则 \(\varepsilon_R\to0\)，NR21 对每个固定 \(k\) 趋零。
同时 CD 的 \(E(v_{N_R}/v_0)\le C\eta_R\) 给
\(P(v_{N_R}>\varepsilon_Rv_0)\to0\)。
所以真正的局部屏蔽已经发生，但若少数预测分量希望捕获这些
**任意次**接触，其正质量贡献必须来自
\(v_{J-1}<\varepsilon_Rv_0\) 的末端。现有结果没有排除一个
末端分量碰到许多已于较早时间第一次命中过的探测分量。

### 7.3 已知盒标签的事后选择费用

把盒标签一起纳入 NR15 的参考空间，并保留其原概率
\(V_H(g_\lambda)/A_0\)。CO 的方差选择仍恢复原 augmented
记录，独立于该标签和探测分量，所以参考命中概率就是
\(\theta_{\cal B}\)。因此，任意单分量后选满足

\[
 \boxed{\quad
 {\cal I}_{\pi,{\cal B}}
       \ge {\rm kl}(p\Vert\theta_{\cal B})
       \ge p\log\frac{p\,p_{\cal B}}{B_H}-p .
 \quad}
 \tag{NR23}
\]

费用对标签、原条件探测分量及删除历史共同平均。
不读探测分量的几何策略也包含在内；读取标签不需要在此
KL 公式外另乘盒数。对 NR22 所用尺度，固定正捕获比例至少
需要
\(p_*(1-2\beta)\log(1/B_R)-O_{p_*}(1)\) 的信息费用。
列表版本由 NR17 同样替换参考概率得到。

## 8. 部分探索路线为何没有被当成免费的原余域替换

本批完整读取 peer session8 的
[quartic-exploration-compression][QEC]，尤其 QEC4、
QEC17–QEC24 及整 FK 簇补图结论；也读取
[full-mean-color-projection][FC]。它们属于固定 quartic 模型，
没有在这里被当成硬自旋的普适性输入。

QEC 提醒了一种合法压缩。在本硬自旋模型，从源 \(a\) 沿
确定次序测试未揭示边的奇偶，直到首次到达 \(b\)，令终端
奇偶历史为 \(\mathfrak p=(F,O)\)，其中 \(F\) 是测试边、
\(O\subset F\) 是奇边，\(D=E(H)\setminus F\)。
由于 \(\partial O=\{a\}\mathbin\triangle\{b\}\)，未测试奇边
恰服从删边图 \(D\) 上的无源偶边界法则。原源平均下历史质量
为
\[
 Q(a,b,\mathfrak p)
   =\frac{g_ag_b\,t^O Z_{\rm ev}(D)}
          {V_H(g)Z_{\rm ev}(H)}.
 \tag{NR24}
\]
这是直接的高温展开和真实源分母相消；硬自旋没有 quartic
振幅倾斜。重复源可以取空 trail 并保留其标记点。

但整个 native 分量仍是 trail 顶点集 \(T\) 与所有附着于
\(T\) 的无源奇边分量的并。它们不能在探索后丢掉。给定这种
终端历史，对与 \(T\) 不交且未依赖未揭示奇边选择的目标
\(A\)，标准 switching 只给上界
\[
 P(S_g\cap A\ne\varnothing\mid\mathfrak p,a,b)
       \le\sum_{u\in T,\ x\in A}G_D(u,x)^2 .
 \tag{NR25}
\]
确实，单无源奇边连接包含于两个独立无源整数电流的连接，
后者概率是 \(G_D(u,x)^2\)。这里增加无源电流只用于这一
上界。NR25 的实际删边核、trail 大小和源历史分布全都保留；
没有得到尺度一致的附着返回下界或廉价总根数。

若在首次目标入口就停止，源 trail 尚未结束，余边界一般
不是空；若揭示更多分支，则还可能出现真实多端口源。
NR24 不允许把这些部分历史也替成无源法则。完整外部揭示的
归一化费用仍受 CB 的面积级阻碍。CO/NR 的支付采用另一种
顺序：先固定独立的整个 native 目标，再在真正删除链上平均
完整 augmented 记录，完全不声称 native 剩余片段重新服从
两源法则。正是这个区别使 NR6–NR11 不需要抹掉多端口分母。

## 9. 极限范围、未付部分与来源

上述恒等式和不等式先在有限自由图成立。对实际临界
\(\mathbb Z^3\) 源族，固定 \(R\) 与原无限态归一化，再令外部
自由盒耗尽。原一条 native 与一条 augmented 完整记录的
局域化给 NR5 的原碰撞极限，故 NR1 的损失加权占据极限由
CO3 直接识别。NR20–NR23 按 SG/HA 已付的有限实验和原源盒
分母取极限。

关于整条历史的 NR6–NR14，亦可始终作为外部盒上的有限实验
使用，其常数不依赖外部盒。本文没有仅凭局部弱收敛构造一个
唯一无限域删除链，或未经完整记录紧性传递任意历史后选事件。
选择策略随外部盒变化时，上述有限不等式仍逐盒成立。

本批的实际推进是：

- NR7–NR9 对所有返回给精确实际余域势与总方差时钟预算；
- NR10–NR11 在保有方差的阶段排除了有界复杂度的预测命中
  压缩，即使策略可读取原探测分量；
- NR16–NR18、NR23 对任意次命中的真正后选明确支付信息
  偏差；NR20–NR22 将它们接到已付的临界局部屏蔽。

它们仍没有证明 \(B_R\) 的正下界。尚未解决的是：接近
方差耗尽时，少数实际余域分量能否集中捕获此前已首触的
许多原 native 分量；或者是否存在信息偏差可控的空间后选。
原 augmented 记录的高命中概率是否有强于本稿一阶预算的
二阶矩控制，也未证明。没有假设逐固定目标的命中概率受
其方差删除量支配；悬挂偶环和重复源已经说明这种替换不合法。

### 来源账本

1. 同批 [current-occupation-law.md](current-occupation-law.md)，
   CO1–CO9，完整有限证明已读。CO3 是 NR1/NR8 的已付输入，
   CO7–CO8 给 NR6，CO4 给停止完成。其继承的正 activity
   exchange 来源和新完整 record 推进由 CO 单独记账；本文
   不重复认领这个定理。
2. Phase 1 [native-augmented-collision.md][NA]，冻结提交
   ad44e35149b82033b1705c47aabe30227b469c73，blob
   2054dd3117b45bc616415c53e01df5fb7f92c416。为本批下界重新
   读取其所用完整有限比值证明，采用 (1)、(4)–(9)；不采用
   其后另外假设的两侧纯幂结果。
3. 已发布
   [native-hit-attribution.md](native-hit-attribution.md)，
   HA3/HA13 的停止首次命中比较与 HA31 的原局部事件；
   [cascade-field-stability.md](cascade-field-stability.md)，
   CF9–CF11 的全历史平方损失预算；
   [native-screening-geometry.md](native-screening-geometry.md)
   和 [current-deletion-flow.md](current-deletion-flow.md)
   的原源局部屏蔽及末端方差预算。未追加旧稿独立复核。
4. [QEC][QEC] 与 [FC][FC] 完整读取，冻结在
   632e6fe8f9c0d4ae3abbbc6af4b4994145f82820；
   QEC blob 53d0e1218fb2f3858ecf3a7225551e593a992045，
   FC blob 4ef80a1b987b6fba996d49a4f471bb0471f43abd。
   用来辨别部分探索与不同补图的费用；本稿不依赖 quartic
   结论向硬自旋的未证传递。
5. Aizenman–Duminil-Copin [primary 随机电流文献][ADC]，
   本批浏览 §3.1–§3.2 的 switching 公式 (3.6)–(3.11)。
   NR25 只用其标准两无源电流连接恒等式。NR24 的奇偶
   历史因子化也沿用 NE 的真实 greedy trail 规则，未宣称
   为新的 backbone 表示。

没有以数值例子替代证明。新支付只在以上源法则、停止信息、
方差归一化和有限外部盒顺序内成立。

[NA]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md
[QEC]: https://github.com/TheorySwampland/ising-model-cache/blob/632e6fe8f9c0d4ae3abbbc6af4b4994145f82820/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-exploration-compression.md
[FC]: https://github.com/TheorySwampland/ising-model-cache/blob/632e6fe8f9c0d4ae3abbbc6af4b4994145f82820/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/full-mean-color-projection.md
[ADC]: https://arxiv.org/html/1912.07973v4
