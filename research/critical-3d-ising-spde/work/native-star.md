# 原生分量的星形相遇与首次碰撞分布

2026-11-30。对[独立原生奇边分量](poisson-component.md)的单粒子律，记 \(q(K)=\mathbb P(K'\cap K\ne\varnothing\mid K)\)，\(\theta=\mathbb E q(K)\)。在原三维探针的高斯化假设 \(d=D_R\to0\) 下，三粒子共享一个中心的两次相遇满足 \(\mathbb E q^2\le C d^{3/2}\)。按一次相遇对中心分量加权后，\(q/\sqrt d\) 有统一的正指数矩。在 \(\theta^{-1/2}\) 的采样尺度上，首次相遇时间有 Rayleigh 极限，恰当且仅当 \(\mathbb E q^2=o(\theta^{3/2})\)。余下的小量条件在三维临界模型中仍待证明。

## 一层偶图补全给出的条件比较

先在有限自由铁磁图 \(H\) 取非负探针 \(Y=a\cdot\sigma\)，将 \(V=\mu_H Y^2\) 归一到一。写 \(d=-\kappa_4(Y)\)。令 \(Q\) 先按 \(a_xa_yG_H(x,y)\) 抽有序端点，再取一份 \(x\triangle y\) 有源奇边图中 \(x\) 的完整分量。重复根保留其标记点。令 \(Q'\) 为 \(Q\) 条件于 \(x\ne y\)，\(p=Q(x\ne y)=1-\sum_i a_i^2>0\)。忽略端点次序后 \(Q'\) 正是前稿式 (7) 的单粒子律。以下无下标的 \(q,\theta\) 都用 \(Q'\)。

对确定顶点集 \(A\) 记 \(\ell(A)=1-\mu_{H\setminus A}(a|_{H\setminus A}\cdot\sigma)^2\)，删域取零场自由边界。令 \(\eta\) 是一份独立无源**奇边图**，\(S_\eta(A)\) 为所有碰到 \(A\) 的 \(\eta\) 分量之并，包括孤点。已有的精确避免恒等式为
\[
     q_Q(A):=Q(K'\cap A\ne\varnothing)
               =\mathbb E_\eta\,\ell(S_\eta(A))\ \ge\ \ell(A).         \tag{1}
\]
重构的方法是先固定无源图中碰到 \(A\) 的所有完整分量。对避开 \(A\) 的有源样本，这些分量各自无源且均无奇边跨界；在余图把无源配分和换成两端点加权的有源配分和，恰乘上余图的探针方差。求和得 (1)。[原生空置恒等式与一层偶图补全](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-parity-saturation.md)

固定洞的方向不能颠倒。在立方格的一个方环 \(x,u,z,v,x\) 上给 \(x\) 再接一条叶边 \(xy\)，探针只在 \(x,y\) 取正，所有键的 \(\tanh J=t>0\)。整个方环只通过 \(x\) 接到探针，给定 \(\sigma_x\) 的方环配分函数由自旋翻转而与其符号无关。故删去 \(A=\{z\}\) 不改变探针方差，\(\ell(A)=0\)。而在不同端点律 \(Q'\) 中，两个端点必为 \(x,y\)，其奇图则以 \(t^4/(1+t^4)\) 的概率带有整个方环并命中 \(z\)。

现抽取一份 \(Q\) 的中心 \(K\)，保留产生它的有源整数电流 \(n_1\)。独立再取一份无源整数电流 \(n_0\)，在 (1) **用同一份** \(\eta=\operatorname{odd}(n_0)\)。令 \(C\) 为 \(n_1+n_0\) 的正支撑中包含中心根的完整分量。逐样本有 \(K\subset S_\eta(K)\subset C\)，故 GKS 及 (1) 给
\[
               q_Q(K)\le\mathbb E[\ell(C)\mid K].
\]
这才是六阶删域预算所需的上界。它只对中心使用一个辅助真空；其余独立粒子仍用单电流奇边律。任取递增凸函数 \(\Phi\ge0\)，由 Jensen 及两次不同端点的归一化，
\[
  \mathbb E_{Q'}\Phi\big(p\,q(K)\big)
              \le p^{-1}\mathbb E_{Q^{\rm aug}}\Phi(\ell(C)).          \tag{2}
\]
这里 \(p\,q(K)\le q_Q(K)\)，中心由 \(Q\) 限到不同端点另付 \(p^{-1}\)。原题每个 \(R\) 先穷竭自由盒，盒内探针可用自身方差归一，随后 \(p\to1\) 随 \(R\to\infty\) 成立。

## 六阶预算与较大的命中概率

记 \(\mathcal A_3\ge0\) 为完整双电流六鬼单位活动量。已有的正六阶分解和 Lee–Yang 乘积结合 (2)，给
\[
 \mathbb P(K_2\cap K_1\ne\varnothing,\ K_3\cap K_1\ne\varnothing)
 =\mathbb E_{Q'}q^2
 \le \frac{\kappa_6(Y)-(45/2)\mathcal A_3}{15p^3}
 \le \frac{16}{12^{3/2}p^3}d^{3/2}.                                  \tag{3}
\]
三粒子独立同律。具体地，\(\kappa_6(Y)=15\,\mathbb E_{Q^{\rm aug}}\ell(C)^2+(45/2)\mathcal A_3\)，而 \(\mu e^{zY}=\prod_j(1+b_jz^2)\) 给 \(d=12\sum b_j^2,\ \kappa_6(Y)=240\sum b_j^3\)。[六阶正分解 GG22、Lee–Yang 系数 GG23–GG24](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md)

进一步置 \(b_*=\max_j b_j\le\sqrt{d/12}\)，\(k\ge1\)。将已有的完整删域矩 CD14 用在 (2)，得到独立原生星形相遇的所有阶上界
\[
     \mathbb E_{Q'}q^k
          \le \frac{(2k+1)k!}{6p^2}\,d\left(\frac{b_*}{p}\right)^{k-1}.
                                                                         \tag{4}
\]
CD14 是在虚轴的原态响应式中保留删域方差损失的 \(k\) 次乘积，然后用 Lee–Yang 幂和得到的。有关零场交错累积量的删域单调性可取仓库单独的有限图证明，仅用 (3) 则完全无需全阶单调性。[实际删域损失的相对矩 CD14](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/current-deletion-flow.md) · [有限图标记块归纳 AM12–AM15](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/restart-2026-10-12-0118/all-order-coupling-monotonicity.md)

在已知 \(\theta\asymp d,\ p\to1\) 的原三维探针尺度上，令 \(Q^\star(dK)=q(K)Q'(dK)/\theta\)，即给定两粒相遇时任一端的边际。对固定 \(0<s<1\)，(4) 给
\[
 \mathbb E_{Q^\star}e^{s p q/b_*}
 \le 1+\frac{d}{6p^2\theta}
          \sum_{k\ge1}(2k+3)(k+1)s^k\le C_s .                         \tag{5}
\]
所以碰撞端点下 \(q/\sqrt{\theta}\) 一致可积，其均值正是 \(\mathbb E q^2/\theta^{3/2}\)。在普通单粒子律下，\(q/d\) 的一致可积性要强得多，下面给出具有不同端点的校准。[真实相遇的二点尺度，式 (7)](poisson-component.md)

## 首次碰撞的必要充分条件

令 \(N_m=\sum_{i<j\le m}\mathbf1_{\{K_i\cap K_j\ne\varnothing\}}\)，\(T=\min\{m:N_m>0\}\)。取任一 \(d\to0,\ \theta\asymp d,\ \liminf p>0\) 的序列。下列四个条件等价。

* 在 \(Q^\star\) 下 \(q/\sqrt\theta\to0\) 依概率成立。
* \(\mathbb E q^2=o(\theta^{3/2})\)。
* 对每个固定 \(t>0\)，\(N_{\lfloor t/\sqrt\theta\rfloor}\Rightarrow\operatorname{Pois}(t^2/2)\)。其中一个固定 \(t>0\) 的泊松收敛也足够。
* 对每个固定 \(t>0\)，\(\mathbb P(\sqrt\theta\,T>t)\to e^{-t^2/2}\)。检验所有充分小的 \(t>0\) 也足够。

前两项由 (5) 等价。写 \(\xi=\mathbb E q^2,\ \lambda_m=\binom m2\theta\)。每一碰撞指示量只与共用抽样编号的那些指示量有依赖。Chen–Stein 局部依赖界给
\[
 d_{\rm TV}\big(\mathcal L(N_m),\operatorname{Pois}(\lambda_m)\big)
       \le C\min(1,\lambda_m^{-1})\,m^3(\theta^2+\xi).
                                                                         \tag{6}
\]
因此第二项推出第三、第四项。一个便于检验的充分条件是 \(b_*=o(\sqrt d)\)，等价于 \(\kappa_6(Y)=o(d^{3/2})\)，由三次幂和介于 \(b_*^3\) 与 \(b_*\sum b_j^2\) 之间得到。对任意 \(m\sqrt d\to0\)，一、二阶 Bonferroni 界另给 \(\mathbb P(T\le m)=\lambda_m[1+O(m\sqrt d+m^2d)]\)，不需要小量条件。[Arratia–Goldstein–Gordon，定理 1](https://dornsife.usc.edu/larry-goldstein/wp-content/uploads/sites/221/2023/06/AGG-1.pdf)

为证明反向，设一棵树的顶点标成独立粒子的编号，要求每条树边对应的两粒均相遇。若树有 \(v\ge2\) 个顶点，此概率至多 \(\mathbb E q^{v-1}\)。证明时以 \(Q^\star\) 抽根，每条树边按“给定父粒且与之相遇”的核抽子粒。由碰撞关系对称，每个顶点仍有 \(Q^\star\) 边际，零命中率的点不被抽中。换回独立抽样时，相遇总权等于
\[
   \theta\,\mathbb E_{\rm tree}\prod_i q(K_i)^{\deg(i)-1}
      \le\theta\,\mathbb E_{Q^\star}q^{v-2}
      =\mathbb E_{Q'}q^{v-1}.
\]
不等式使用 Hölder 及 \(\sum_i(\deg(i)-1)=v-2\)；\(v=2\) 是等式。对连通碰撞图取其生成树，对不同连通块用独立性。由 (4)，任意固定 \(v\) 的连通图代价至多 \(C_v\theta^{v/2}\)。因此在 \(m\sqrt\theta=O(1)\) 下，\(N_m\) 的每个固定阶矩一致有界，因为固定顶点数 \(v\) 的标号选择为 \(O(m^v)\)。特别地 \(N_m^2\) 一致可积。精确方差
\[
 \operatorname{Var}N_m=\lambda_m(1-\theta)
              +6\binom m3(\xi-\theta^2)
\]
此时表明，任一固定正 \(t\) 的泊松收敛都要求第二项条件成立。

只给首次碰撞分布也够。对 \(m=\lfloor t/\sqrt\theta\rfloor\)、固定 \(0<t\le1\) 写三阶 Bonferroni 下界。二阶交项中的相邻边对贡献 \(3\binom m3\xi\)。三阶交项在仅用三个顶点时恰为三角形，其概率至多 \(\xi\)；其余三边图有四至六个顶点，以上树界使其总量至多 \(C(t^4+t^5+t^6)\)。舍去二阶交项中不交边对的正贡献，有
\[
 \mathbb P(N_m=0)\ge1-\lambda_m+2\binom m3\xi-Ct^4 .
\]
若沿子列 \(\xi/\theta^{3/2}\ge\epsilon>0\)，先取一个充分小的固定 \(t\)。取尺度极限后，右端比 \(1-t^2/2\) 多出至少 \(c\epsilon t^3-Ct^4\)，与 \(e^{-t^2/2}=1-t^2/2+O(t^4)\) 不相容。证毕。

这个判据还识别了前稿中真实带场奇边分量族的总变差曲线。在原三维探针上，取 \(\theta/d\to\gamma>0\) 的子列并假设上述等价条件成立。以 \(h=t d^{-1/4}\)、\(t>0\) 固定，原生泊松强度 \(\lambda_{\tanh(ha)}\) 与 \(h^2\lambda_a\) 的总质量差为 \(O(h^4\max a_x^2)=o(1)\)，因为二者逐记录有序，且 \(\max a_x^2/d\to0\)。可共用两泊松过程的全部粒子，例外概率为 \(o(1)\)。后者的粒子数围绕 \(h^2p/2\) 作相对 \(o_{\mathbb P}(1)\) 的波动，独立粒子的相遇概率随个数递增。用 \((1\pm\epsilon)h^2p/2\) 夹住该数，再令 \(\epsilon\downarrow0\)，由首次碰撞分布和前稿的精确总变差等式得到
\[
 \left\|\mathcal Q_{\tanh(ha)}-\Pi_{\tanh(ha)}\right\|_{\rm TV}
                 \longrightarrow 1-\exp(-\gamma t^4/8).
\]
[完整奇边图形的总变差恒等式及源系数误差 (2)、(5)](poisson-component.md)

## 具有不同端点的锋利校准

取一条长 \(L=n^2\) 个顶点的链作为基本块，\(\tanh J=1-L^{-3}\)，令 \(V_L\) 为其全链自旋和方差。在 \(1+n^4\) 份互不作用的同样链上，给一条链方差份额 \(w_0=1/n\)，其余 \(n^4\) 条均分 \(1-w_0\)。第 \(i\) 条链上每个顶点取同一探针系数 \(\sqrt{w_i/V_L}\)，总方差为一。已知单链 \(V_L\sim L^2\)、归一化四阶缺口趋向 2，原生奇边分量是两端点之间的区间。给定不同端点，其权重 \(t^{|x-y|}\) 一致趋一，故重标后成为两个独立均匀点给出的无序区间。两区间相遇概率趋向 \(2/3\)；对 \(x\le y\) 的区间，命中概率趋向 \(1-x^2-(1-y)^2\)，其平方在三角形上按密度 2 积分为 \(22/45\)。这些单链事实和使用不均匀方差份额的先例见[原生查询命中概率的异质性](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-saturation-heterogeneity.md)。

各块相同，条件于根不同后其选择概率仍为 \(w_i\)。于是 \(p=1-L/V_L\to1\)、\(\max a_x^2/d\to0\)，并有
\[
 d\sim2n^{-2},\qquad \theta\sim(2/3)n^{-2},\qquad
                  \mathbb E q^2\sim(22/45)n^{-3}.
\]
普通单粒子下 \(q/d\to0\) 依概率成立，而其均值趋向 \(1/3\)。对 \(m=\lfloor sn\rfloor\)，重块入样次数趋向 \(\operatorname{Pois}(s)\)，同一轻块被选两次的概率至多 \(O(m^2/n^4)\)。给定重块有 \(k\) 粒，在 \(2k\) 个连续端点的排序里，全部区间互不相交的概率为 \(2^k k!/(2k)!\)。因此
\[
 \lim_{n\to\infty}\mathbb P(T>\lfloor sn\rfloor)
       = e^{-s}\sum_{k\ge0}\frac{(2s)^k}{(2k)!}
       = e^{-s}\cosh\sqrt{2s}.
\]
同一抽样数的平均碰撞对数趋向 \(s^2/3\)。这里的首次碰撞概率展示了六阶一般界允许的非泊松极限。校准使用变化耦合的有限度二链及非均匀块权；原三维常耦合、固定光滑探针是否满足上述小量条件仍待证明。
