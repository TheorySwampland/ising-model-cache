# 无色 FK 与稀疏真键积的联合恢复

2026-12-01，作者推导。给出同一份临界自旋的完整无色 FK 图，再在独立密度 \(\lambda\) 的最近邻边上报告真键积。令 \(\pi_c\) 为三维独立键渗流阈值，\(t=\tanh\beta_c,\ p=1-e^{-2\beta_c}\)。下文构造显式 \(b_0>t\)。当
\[
                 0<\lambda<1,\qquad b_0+(1-b_0)\lambda>\pi_c ,
                                                                         \tag{1}
\]
固定正探针 \(Y_R^2\) 的最优均方误差是 \(\Theta_{\lambda,\varphi}(1/\chi_R)\)。同一全局翻号下还可以恢复任意有限组磁化，误差的各固定阶矩有界。单独给全部无色 FK 在所有大尺度均留下固定正的平方误差。阈值 (1) 是已证的充分范围。在任意小的固定 \(\lambda>0\) 下仍有一项与真超临界 FK 的割边集比较 (9)，但一般增事件的逐边 Holley 判据遇到长方环的实际反例。[无色 FK 的全尺度平方误差 (3)–(4)](radial-bond-information.md) · [标量模长中的真键报告](scalar-radial-energy.md) · [转子局部二次变差读取相对自旋](rotor-quadratic-variation.md)

## 簇色的精确后验

写 \(\omega\) 为 Edwards–Sokal 键图，\(S\) 为独立 \({\rm Ber}(\lambda)\) 边集，\(\xi=\omega\cup S\)。所有开放 \(\omega\) 边的真键积为正，故沿 \(\xi\) 的路径可恢复同一分量里任意两点的真自旋积。给定 \(\omega,S\) 和这些报告，在每个 \(\xi\) 分量内部保留已读的相对符号，其共同方向仍为独立公平符号。有限图上它来自给定 \(\omega\) 后各原 FK 簇的独立公平颜色及路径乘积的一致性。无限图取每个分量在一个确定格点枚举中的首点作锚；给定几何，独立簇色到根方向与全部相对方向的变换同样保 Haar 概率。[Edwards–Sokal](https://doi.org/10.1103/PhysRevD.38.2009)

设 \(Y=\sum_i a_i\sigma_i,\ a_i\ge0,\ EY^2=1\)。对原簇 \(K\) 和并图分量 \(A\) 记
\[
       m_K=\sum_{i\in K}a_i,\qquad H_A=\sum_{K\subset A}m_K^2,\qquad
       V=\sum_K m_K^2=E[Y^2\mid\omega].
\]
给定报告后，取定一枚方向的 \(A\) 内磁化 \(z_A\) 可计算。条件方差是 \(4\sum_{A<B}z_A^2z_B^2\)。先对真实颜色平均，\(A\ne B\) 时 \(E[z_A^2z_B^2\mid\omega,S]=H_AH_B\)。因此实际平方风险为
\[
        r_R(\lambda)=4E\sum_{A<B}H_AH_B.                               \tag{2}
\]
对于任何由纯几何选出的单一并图分量 \(A_*\)，其余原簇的质量 \(V_{\rm rem}=\sum_{K\not\subset A_*}m_K^2\) 给 \(r_R(\lambda)\le4E[V V_{\rm rem}]\)。即使 \(A_*\) 的选择借助附加耦合变量，这个对几何量的逐实现上界仍可用于完整资料的 Bayes 风险。选择可测的 \(A_*\) 时，按它的某个方向直接报告其中磁化也可恢复整场。

还可把 (2) 写成给定并图以后的原强键热量。置 \(v=p/(1-p)\)，用 \(\beta_\lambda\) 表示 \(e^{2\beta_\lambda}-1=v/\lambda\)。固定有限图的 \(\xi=F\) 后，原 \(\omega\) 的权在 \(\omega\subset F\) 上正比于 \(2^{k(\omega)}(v/\lambda)^{|\omega|}\)，因此是 \(F\) 上参数 \(\beta_\lambda\) 的真正自由 FK，其在不同 \(F\) 分量间独立。若 \(u_A=\operatorname{Var}_{(A,F|_A),\beta_\lambda}\sum_{i\in A}a_i\sigma_i\)，则有
\[
                   r_R(\lambda)=4E_\xi\sum_{A<B}u_Au_B .              \tag{2a}
\]
同时，给定除 \(e=ij\) 以外的并图边集 \(F\)，未揭示边的开放比值为
\[
 {P(\xi_e=1\mid F)\over P(\xi_e=0\mid F)}
     ={\lambda+\tfrac12v[1+G_{F,\beta_\lambda}(i,j)]\over1-\lambda}.
                                                                         \tag{2b}
\]
这是由于给 \(F\) 加一条 FK 边的配分比为 \(1+(v/\lambda)[1+G_{F,\beta_\lambda}(i,j)]/2\)。另有 Bernoulli 比 \(\lambda/(1-\lambda)\)。GKS 给 (2b) 随其余开放边递增，故并图具有强 FKG 性。它的条件率可以直接用穿孔强耦合 Ising 测量。无限体积的风险公式可先用 (2)，不需指定无限并图上 (2a) 内部热态的边界条件。

## 两轮独立真键报告

先用任一能逐边耦合在 \(\omega\) 下方的独立 \({\rm Ber}(b)\) 网。FK 的最小条件概率给 \(b=t\)，下面还会提高这一常数。将 \(S=S_1\cup S_2\) 分成两套独立边，参数 \(\lambda_1,\lambda_2>0\)，使 \(1-\lambda=(1-\lambda_1)(1-\lambda_2)\)。当 \(b+(1-b)\lambda>\pi_c\)，可取 \(\lambda_1<\lambda\) 使第一轮 \(\omega\cup S_1\) 已含一张参数 \(b+(1-b)\lambda_1>\pi_c\) 的独立 Bernoulli 网 \(\zeta\)。整份耦合与第二轮独立。设 \(I\) 为 \(\zeta\) 的唯一无限簇，\(A_*\) 为最终图中含 \(I\) 的分量。

对任意 \(k<\infty\)，所有 \(n\ge2\) 及格点 \(x\) 均有
\[
 P\{\operatorname{rad}_x K_\omega(x)\ge n,\ x\notin A_*\}
                       \le C_{k,\lambda} n^{-k}.                        \tag{3}
\]
三维超临界 Bernoulli 的表面积大偏差给
\(P(Q_s(z)\cap I=\varnothing)\le C e^{-c s^2}\)。例如用大盒中体积至少 \(c_1 s^3\) 的簇的下偏差以及原点有限簇体积的表面积尾，若该大簇未接无限远，对盒中至多 \(Cs^3\) 个起点求和即可。所需结果适用于全部超临界参数，使用独立键渗流的临界与板临界相等。[Pisztora 的大簇及有限簇表面积尾](https://doi.org/10.1007/BF01198161) · [Grimmett–Marstrand 的板定理](https://doi.org/10.1098/rspa.1990.0100)

取 \(s=\lceil K_k\sqrt{\log(2+n)}\rceil\)。除 \(O_k(n^{-k})\) 概率外，\(Q_{2n}(x)\) 内每个格点到 \(I\) 的 \(\ell^\infty\) 距离至多 \(s\)。揭晓 \(\omega,S_1,\zeta\) 后，若原簇到达第 \(n\) 层，就在一条确定选取的原 FK 开路上每隔 \(8s\) 个径向层取一顶点。它们相距至少 \(8s\)，各自用长至多 \(3s\) 的格路接最近的 \(I\)，格路保持在本点 \(s\) 盒内。第二轮使全部候选连接都失败的概率至多
\[
                (1-\lambda_2^{3s})^{\lfloor n/(8s)\rfloor}
                    \le C_{k,\lambda} n^{-k}.
\]
候选路径只依赖第二轮之前的资料。此证明还对 \(\omega\cup S_1\) 的任意预先选出的长路成立。证明只需一条含 \(I\) 的分量。最终 \(\xi\) 本身平移不变、遍历、有插入和删除的有限能量，因此在整个无限格也有唯一无限分量，可用来选择报告的方向。有限能量来自每边能独立撒开，以及条件于其它全部 \(\omega,S\) 后该边两者均闭的概率仍至少为 \((1-p)(1-\lambda)>0\)。遍历可由三维临界 Ising 唯一态、其独立边硬币的 Edwards–Sokal 构造以及独立 \(S\) 得到。[Burton–Keane 的无限簇唯一性](https://doi.org/10.1007/BF01217735) · [临界 Ising 唯一性](https://arxiv.org/abs/1311.1937)

把 \(L_x=|K_\omega(x)|\mathbf1_{\{x\notin A_*\}}\) 作为原簇的剩余格点数，由 (3) 有 \(\sup_x\|L_x\|_k\le C_{k,\lambda}\)。簇内 Schwarz 给 \(V_{\rm rem}\le\sum_x a_x^2 L_x\)，故 \(\|V_{\rm rem}\|_k\le C_{k,\lambda}\sum a_x^2\)。同时 \(E V^2\le EY^4\le3\)。题面归一有 \(\sum a_x^2\asymp_\varphi1/\chi_R\)，从 (2) 即得 (1) 的上界。对有符号系数 \(a_x(f)\) 同样成立，在簇内改用绝对值作上界即可。给定几何，遗漏磁化是原簇独立公平符号的和。Khintchine 不等式和上述 \(k\) 次矩给遗漏磁化的 \(L^{2k}\) 范数至多 \(C_{k,\lambda}\|a(f)\|_2\)。对共用无限簇锚的有限组读数成立，乘积的 \(L^2\) 误差由 Hölder 及原场各阶矩支付。各个固定偶次多项式的均方误差为 \(O(1/\chi_R)\)。

对每个固定 \(\lambda<1\)，同阶下界来自连真实原键也未报告的孤点。在偶子格收集所有没有任何 \(\omega\) 或 \(S\) 入射边的点 \(I_0\)。给出 \(I_0\) 之外的所有真实自旋及原资料后，\(I_0\) 上仍为独立公平符号。记 \(M=\sum_{x\notin I_0}a_x\sigma_x\)、\(v=\sum_{i\in I_0}a_i^2\)。此时 \(\operatorname{Var}(Y^2\mid{\rm oracle})\ge4M^2v\)，且 \(E M^2v=E Y^2v-Ev^2\)。给定全部原自旋，每个偶点被孤立的概率至少为 \([(1-p)(1-\lambda)]^6\)。故
\[
 r_R(\lambda)\ \ge\ 4[(1-p)(1-\lambda)]^6\sum_{i\ {\rm even}}a_i^2
                             -4\left(\sum_i a_i^2\right)^2.             \tag{4}
\]
偶子格占固定正探针平方和的一半加低阶误差。对于 \(\lambda=1\)，全图相对符号已知，误差恰为零。

## 有限立方体严格提高独立骨架密度

将下角三坐标全偶或全奇的单位立方体全部取出，三维每条格边恰归一只立方体。给定一只立方体以外的所有 FK 边，块内边律由外部诱导的端点连通划分给定，并随机上盖本立方体的自由 FK。逐块耦合，整图可下置彼此独立的自由立方体 FK。可先对任意有限组块做条件耦合，再取一致的随机序或用有限维随机序的紧性。

在一只十二边立方体记 \(\nu\) 为其自由 FK 律，\(\pi_t\) 为同块 Bernoulli 律。指定边 \(e\) 在三条别的边上有一条替代路，故其无条件开放率至少为 \(t+\delta_0\)，\(\delta_0=(p-t)t^3\)。确实两端在其余边连通时条件率为 \(p\)，其余情形为 \(t\)，且指定三边全开的概率至少为 \(t^3\)。给定任何增事件 \(A\)，以 \(e\) 为首边顺次用同一批独立均匀数构造 \(\nu,\pi_t\)，在其余位置始终有 \(\nu\) 条件开放率至少为 \(t\)。若首均匀数落入 \((t,t+\delta_0)\)，且其余独立 Bernoulli 对 \(e\) 枢纽，则只有大构形进入 \(A\)。因此
\[
 \nu(A)-\pi_t(A)\ge\delta_0\max_e I_e(t)
                 \ge{\delta_0\over12}\sum_e I_e(t),
\]
其中 \(I_e(v)\) 是独立 \(\pi_v\) 的枢纽概率。Russo 公式和其余十一边的积权给 \(I_e(v)\le(v/t)^{11}I_e(t)\) 于 \(v\ge t\)。于是可取
\[
 b_0=t+\min\big\{\delta_0/24,\ t(2^{1/11}-1)\big\}>t .                \tag{5}
\]
对每个块增事件均有 \(\nu(A)\ge\pi_{b_0}(A)\)。立方体边不重叠，故 \(b_0\) 的全格独立骨架成立。这个改进在 \(p=\!1-e^{-2\beta_c}\) 的真正物理键上使用。

## 随机热响应与极低查询率

在有限图中，对 \(\lambda\) 微分 (2)。先仅采其余查询键 \(S_{\ne e}\)，记 \(A_u,A_v\) 为边 \(e=uv\) 两端当前的并图分量。增加 \(e\) 的报告在两个不同分量间恰消去两者的交叉项，给
\[
 -r_R'(\lambda)
   =4\sum_{e=uv} E[\mathbf1_{A_u\ne A_v} H_{A_u}H_{A_v}]
   =\sum_e E\!\left[\operatorname{Cov}
       (Y^2,\sigma_u\sigma_v\mid\omega,S_{\ne e},{\rm reports})^2\right].
                                                                         \tag{6}
\]
在末项两个方向不同的分量给公平边积，条件协方差的大小为 \(2|z_{A_u}z_{A_v}|\)；两端已合并时协方差为零。它也是给定实际报告后开启一枚物理边耦合时的温导。在无限格先把允许查询的边限制在有限窗，而完整原 \(\omega\) 保留，(6) 仍是有限次 Bernoulli 微分。扩大该窗时两端的 Bayes 风险收敛，因此用这些有限窗左右差的极限定义积分预算，免于交换不可和的点导数。由 (1)、(2) 和无色 FK 的正误差，对于任意满足 (1) 的固定 \(\lambda_*\)，\(0\le\lambda\le\lambda_*\) 上这份平方温导的积分在一切大尺度均上下为常数阶。

稀释到零时也有全格限制。记原临界自由 FK 单臂概率 \(\alpha(L)=\phi(0\leftrightarrow\partial Q_L)\)，原源 \(h_R=\chi_R/R^3\)，令 \(u=\min\{1,\alpha(\lfloor L/2\rfloor)/h_R\}\)。则
\[
       0\le r_R(0)-r_R(\lambda)
           \le C_\varphi\,[\lambda(1+L)^3+u\log(e/u)].                 \tag{7}
\]
要合并两枚原源簇，该簇至少有一条入射查询。原簇直径小于 \(L\) 时此条件概率至多 \(C\lambda(1+L)^3\)，即使计入不产生合并的内部查询。按 (2) 可消去的质量至多为四倍 \(V\) 乘所有被碰簇的平方质量。对于长簇的这部分平方质量 \(V_{\rm long}\le V\)，逐站用另一磁腿的总系数得 \(E V_{\rm long}\le\|a\|_1^2\alpha(\lfloor L/2\rfloor)\le C_\varphi\alpha(\lfloor L/2\rfloor)/h_R\)。又 \(\|V\|_m\le\|Y^2\|_m\le C m\)，故把 \(V\) 在 \(C\log(e/u)\) 截断给 \(E[V V_{\rm long}]\le C_\varphi u\log(e/u)\)。短簇项由 \(E V^2\le3\) 支付。特别若能选 \(L_R\) 使 \(\alpha(L_R/2)=o(h_R)\)、\(\lambda_RL_R^3=o(1)\)，全格拼接的增益也趋零。\(\alpha(L)\to0\) 保证存在这样的充分小查询率序列。[临界原 FK 的单臂输入及三维现状](https://arxiv.org/abs/2510.23423)

## 小查询率下哪些比较仍成立

不能从 \(\xi=\omega\cup S\) 的逐边 Holley 条件，在任意小固定 \(\lambda\) 下直接获得更高参数的 FK。取任意长的格长方环，将除测试边 \(e\) 以外的环边全观察为 \(\xi\) 开，把环顶点出环的邻边全观察为 \(\xi\) 闭。可取两条长边相隔至少两格、避免内部弦的矩形。环上除 \(e\) 以外共有 \(n\) 条路径边。所有观察到闭的边对 \(\omega\) 也闭，故相应原 FK 只需在该环中计算。除 \(e\) 的原 FK 边际相对一条自由路径上独立 \({\rm Ber}(t)\) 的原边律，仅在路径全开事件上有一个有界因子，来自边 \(e\) 的有限配分比。给定并图路径全开，独立路径参考下原边仍全开的概率为 \([t/(t+(1-t)\lambda)]^n\)。所以真正条件开放率为
\[
  P(\xi_e=1\mid{\rm observed\ rest})\longrightarrow
                       \lambda+(1-\lambda)t .                         \tag{8}
\]
也可在 (2b) 中直接代入自由链两端的 \(G_{F,\beta_\lambda}(i,j)=(\tanh\beta_\lambda)^n\) 得 (8)。若 \(\lambda<p/2\)，(8) 小于 \(p\)。相同外部构形下任何更高 \(p'>p\) 的 FK 测试边条件率恰为 \(p'\)，因为替代路已开。这个反例针对逐边 Holley 充分条件。无限连通仍须独立判定。已有独立 FK 联并比较的普遍方向是联并受某个更高参数 FK 上盖。[Cahen–Severo，定理 2.2](https://arxiv.org/abs/2606.13648)

只规定一组边全部闭合时，可以与真正超临界 FK 得到所需方向，适用于**每个**固定 \(\lambda>0\)。存在 \(\beta'(\lambda)>\beta_c\) 及与 \(\lambda\) 无关的 \(c>0\)，使每个有限自由子图 \(\Gamma\subset\mathbb Z^3\) 及任意确定边集 \(B\) 都满足
\[
  (\phi_{\Gamma,\beta_c}\otimes{\rm Ber}_\lambda)
      ((\omega\cup S)\cap B=\varnothing)
       \ \le\ e^{-c\lambda |B|}
                   \phi_{\Gamma,\beta'(\lambda)}(\omega\cap B=\varnothing).
                                                                         \tag{9}
\]
证明用任意自由子图 \(H\) 中一条现存最近邻边的**无条件**开放率 \(\rho_{H,\beta}=p(\beta)[1+G_{H,\beta}(x,y)]/2\)。随 \(\beta'\downarrow\beta_c\)，\(\rho_{H,\beta'}-\rho_{H,\beta_c}\) 在所有这样的 \(H,e\) 上一致趋零。具体地，截取以 \(e\) 为中心、半径 \(l\) 的格盒。给定外部自旋时任意截域边界对两枚自旋的影响，由各端在全格盒中的正壁磁化的常数倍上盖：用上下全正、全负边界的单调耦合，再用两端差异概率上盖乘积的变化即可。减小铁磁子图或删去朝正壁的边仅降低正壁磁化。临界唯一性使这份磁化随 \(l\to\infty\) 趋零。固定 \(l\) 的内部自由二点及正壁磁化对温度的改变量至多 \(C l^3|\beta'-\beta_c|\)，来自有限个键的有界协方差。故先选 \(l\) 使临界正壁磁化至多 \(c_0\lambda\)，再取 \(\beta'-\beta_c=c_1\lambda/l^3\)，可使所有开放率增量至多 \(\lambda(1-p)/2\)。[临界唯一性](https://arxiv.org/abs/1311.1937)

先暴露 \(B\) 中的任意前缀均为闭边，条件原 FK 恰为删去这些边的自由图 \(H\)，其余查询仍独立。下一条边的并图闭率为 \((1-\lambda)(1-\rho_{H,\beta_c})\)，比 \(1-\rho_{H,\beta'}\) 少至少 \(\lambda(1-p)/2\)。顺序相乘即得 (9)，无限自由态可对每个有限 \(B\) 穷竭。于是预先给定的割面、以及候选族的加权一阶矩，确实承担额外的面积费用。要将 (9) 传给“存在未被查询打通的宏观随机割面”，还须控制同一 FK 记录中互相替代的割面数。当前在 (1) 以下没有证明任意小固定查询率都恢复，也没有证明存在正的恢复阈值。
