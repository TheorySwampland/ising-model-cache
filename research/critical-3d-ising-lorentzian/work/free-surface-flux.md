# 自由半空间的出界通量与折叠电流切面

在本单元的强端点分支设 \(G(x)\le C(1+|x|_\infty)^{-3/2}\)，其中 \(G\) 是精确临界无限自由态二点。Duminil-Copin–Panis 的点态定理随即给同幂的常数倍下界，原体源方差归一化为 \(b_R\asymp R^{-9/4}\)。本文在这个分支得到两项结论。[强端点的原格推导](critical-field-alternative.md)

* 对确定的自由半空间，把深度 \(R/2\) 至 \(2R\) 的表面至体二点作平均，横向仅取衰减权 \((1+|u|/R)^{-\alpha}\)，\(1/2<\alpha<3/4\)。如果这个量沿无界子列有界，就能排除该子列上的高斯场。结合缓存中已证的强端点四阶消失定理，这个逐尺度有限的加权通量必须趋于无穷。单独 \(p_*=3/2\) 不提供这里使用的常数倍包络。
* 在同一原格上能选择与待观测自旋独立的 Duminil-Copin–Panis 折叠电流切面，使总出界通量的期望有界。以固定正概率，距物理盒面仍有固定比例距离的内部孔洞必须承担一份宏观通量。把这些孔洞也算入稀疏切片观测时，现有逆概率抽样的方差费用已有下界。

## 确定平面的加权通量

令 \(H=\mathbb Z^2\times\{1,2,\ldots\}\) 取自由边界，\(g_k(u)=G_H((0,k),(u,1))\)。定义

$$
W_R(\alpha)=\frac1R\sum_{R/2\le k\le2R}\sum_{u\in\mathbb Z^2}
    (1+|u|_\infty/R)^{-\alpha}g_k(u).
$$

GKS 与强端点全格包络给 \(W_R(\alpha)\le C_\alpha R^{1/2}<\infty\)，这里远壳求和使用 \(\alpha>1/2\)。固定 \(k\)，切向坐标反射及切向对角反射给 \(g_k(u)\le g_k(v)\) 对 \(|v|_1\le |u|_\infty\) 成立。确实，先将 \(u\) 以符号和置换移至 \((r,s)\)，\(r\ge s\ge0\)，再由轴面反射将 \(s\) 移至零。从 \((r,0)\) 移至 \((a+b,0)\) 后，沿 \(u_1-u_2=a\) 反射至 \((a,b)\)。各次反射中源点的切向坐标为零且在近侧，半空间在切向反射下不变。其余两个法向坐标 \(k,1\) 可以不同。比较也可在反射配对的有限自由图上对大侧与小侧自旋作和差展开，再耗尽。[有限图镜面比较的推导](critical-near-contact.md)

于是 \(g_k(v)\le C(1+r)^{-2}\sum_{|w|\le r}g_k(w)\)，其中 \(r=|v|_\infty\)。取一枚正时间侧的非负光滑原归一化体源 \(A=\sum_{x,k}a_{x,k}\sigma_{(x,k)}\)，固定紧支撑使 \(R/2\le k\le2R\)、\(|x|\le c_0R\)、\(a_{x,k}\le C b_R\)。[整平面预测](plane-prediction-bound.md)中的证明使用 \(K(u)=\beta_c\sum_{x,k}a_{x,k}g_k(u-x)\)。在 \(|u|\le 2(c_0+1)R\) 上对 \(x\) 求和可直接用 \(W_R\)。在外面，\(|u-x|\asymp |u|\) 且可用上述横向面积比较，对 \(x\) 再付 \(O(R^2)\) 个格点。故

$$
K(u)\le C R^{-5/4} W_R(\alpha)\,(1+|u|/R)^{-2+\alpha}. \tag{1}
$$

若 \(W_R(\alpha)\le L\) 沿无界子列成立，则 \(\sum_u K(u)^2\le C L^2 R^{-1/2}\)，因为 \(\alpha<1\)。在 \(|u|\asymp qR\) 的横向壳上，\(K\) 的总质量至多 \(C L R^{3/4}q^\alpha\)。两枚相邻壳的 \(G(u-v)\) 能量至多 \(CL^2q^{2\alpha-3/2}\)，用 (1) 对一壳取上确界并用 \(\sum_{|v|\le C qR}G(v,0)\le C(qR)^{1/2}\)。相隔至少两壳时，外壳半径为 \(qR\)，跨壳二点至多 \(C(qR)^{-3/2}\)；所有内壳的质量合计至多 \(CL R^{3/4}q^\alpha\)。取 \(q=M,2M,\ldots\) 并求和，得到

$$
\sum_{|u|,|v|>MR} K(u)G(u-v,0)K(v)
\le C_\alpha L^2 M^{2\alpha-3/2}. \tag{2}
$$

沿任何假定高斯的上述子列，以原来强度 \(p=1-e^{-t/\sqrt R}\) 在 \(MR\) 窗内采样。由原钉扎回归定理、(1)、(2)，[平面预测式 (1)–(2)](plane-prediction-bound.md)的回归均方误差上极限至多 \(C_\alpha L^2[t^{-1}+M^{2\alpha-3/2}]\)。先选大但固定的 \(M,t\)，由该文的线性回归紧性把估计器变为固定光滑的宏观切片读数，这与[协方差谱宽留下的正残差](plane-markov-spectrum.md)矛盾。这样只需加权的深度平均通量有界，连全平面的未加权总和都可为无穷。

进一步，缓存中边际电流相交的条件推论在 \(G(x)\asymp(1+|x|)^{-3/2}\) 下使每个固定正体源的 \(R^{-9/4}\) 归一化负四阶累积量趋零。该推论的证明在强端点分支直接进行，独立于压力幂假设及此处的表面估计。由于 \(b_R\asymp R^{-9/4}\)，原归一化紧性、矩收敛及 Ising 四阶高斯判据使这时所有场聚点均为高斯。上段遂给严格的条件结论

$$
 G(x)\le C(1+|x|)^{-3/2}
 \quad\Longrightarrow\quad
 W_R(\alpha)\longrightarrow\infty
 \qquad (1/2<\alpha<3/4). \tag{3}
$$

式 (3) 通过反证排除了有界子列；没有给发散速率，也未断定每个单独深度 \(k\) 的未加权通量有限。[边际相交，CP2、CP27 及 Gaussian 推论](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/current-pressure.md)

## 原图上总通量有界的随机切面

记 \(\Lambda_R=[-R,R]^3\cap\mathbb Z^3\)。独立于实际待测自旋，抽取一份临界无源电流。对 \(\Lambda_R\) 的六个面分别将远半图反射至近半图，取原电流近半图与反射电流之和。\(S_R\) 是在六张相应折叠图中均不能到达本面且位于盒内的顶点集合。它包含在 \(\Lambda_{R-1}\)。任意 \(a\in\Lambda_{R/4}\) 满足 \(\Pr(a\notin S_R)\le C R^{-3/2}\)，每个面击中的概率由反射换源及 \(G(a-\vartheta a)\) 上盖。[Duminil-Copin–Panis，§2.2 和引理 2.4](https://arxiv.org/html/2404.05700v2#S2.SS2)

对 \(a\in S_R\) 写 \(\varphi^a(S_R)=\beta_c\sum_{x\in S_R,y\sim x,\ y\notin S_R}G_{S_R}(a,x)\)，对 \(a\notin S_R\) 记零。每个候选有向边的期望通量至多常数乘

$$
\sum_{\text{面 }i}
    [G(a-x)-G(a-\vartheta_i x)]G(y-\vartheta_i y),
    \qquad x,y\in\Lambda_R,\quad x\sim y. \tag{4}
$$

为说明 (4) 的根可移动，对每个 \(y\notin S_R\) 先分配给每个它实际击中的面，在该方向把域扩大为未连至该面的全未访问区域与其反射。给内侧两源 \(a,x\) 换源，再揭示含 \(a\) 的折叠分量。余图中 \(y\) 连到面的权重由反射换源给 \(G_{\rm rem}(y,\vartheta_i y)\le G(y-\vartheta_i y)\)。带源分量避面部分的总权为 \(G(a-x)-G(a-\vartheta_i x)\)。这正是点态引理的证明，仅需 \(a,x\) 位于该面的内侧，按六面分别在对称盒中证明并取自由极限。[Duminil-Copin–Panis，式 (2.18)–(2.28)](https://arxiv.org/html/2404.05700v2#S2.SS2)

固定一面，以 \(l\) 记 \(y\) 至该面的格距。对 \(l\le R/4\)，从 \(x\) 走到其像点的整段离 \(a\) 至少 \(cR\)。强端点包络及原梯度界给 (4) 中相应项至多 \(C R^{-5/2}(1+l)^{-1/2}\)。每个 \(l\) 有 \(O(R^2)\) 条候选边，求和花费 \(O(1)\)。在 \(l>R/4\) 时，上界为 \(C G(a-x)R^{-3/2}\)，总花费亦为 \(O(1)\)。因此

$$
\sup_{R,a\in\Lambda_{R/4}}\mathbb E\varphi^a(S_R)\le C. \tag{5}
$$

对 \(0<\epsilon<1/8\)，再只计 \(y\) 距离物理立方体任一面至多 \(\epsilon R\) 的通量。对给定的击中面，在 \(l\le\epsilon R\) 花费 \(C(\epsilon+R^{-1})^{1/2}\)。若 \(\epsilon R<l\le R/4\)，\(y\) 须靠近另一个侧面，每个 \(l\) 最多 \(C(\epsilon R+1)R\) 条候选键。若 \(l>R/4\)，\(a\) 与该外皮仍相距 \(cR\)，每条键的费用至多 \(CR^{-3}\)。因此外皮期望费用至多 \(C(\epsilon+R^{-1})^{1/2}\)。同样只计 \(|x-a|\le\epsilon R\) 的根附近通量时，所有六个击中面都远，求和至多 \(C R^{-3/2}\sum_{|x-a|\le\epsilon R}G(a-x)\le C(\epsilon+R^{-1})^{3/2}\)。[原格梯度及适用距离](sharp-time-trace.md)

## 宏观内孔的实际费用

固定光滑非负非零体源 \(f\) 支撑于半宽 \(1/4\) 的中心盒。写 \(\pi_a=f(a/R)/\sum_x f(x/R)\)，\(m_R=b_R\sum_x f(x/R)\asymp R^{3/4}\)。对随机切面的实际外邻点 \(y\) 定义

$$
K_R(y)=m_R\beta_c\sum_a\pi_a{\bf1}_{a\in S_R}
  \sum_{x\sim y,\,x\in S_R}G_{S_R}(a,x),\qquad y\notin S_R .
$$

临界有限体积判据逐记录给每个 \(a\in S_R\) 的 \(\varphi^a(S_R)\ge1/2\)。未纳入的源比例期望是 \(O(R^{-3/2})\)，而总通量除以 \(m_R\) 的期望由 (5) 控制。在远离外盒面的区域，某点作为外邻必须在一张折叠图中击中一个宏观远的面。故距每个物理面至少 \(\epsilon R\) 的所有外邻点数 \(N_{\rm deep}\) 满足 \(E N_{\rm deep}\le C_\epsilon R^{3/2}\)。

先固定充分小的 \(\epsilon\)，使上节两项局部费用的期望均远小于 \(1/2\)。对被拒源份额、各局部费用、总通量及深部外邻数分别用 Markov 不等式，可取固定 \(C_1,C_2,c>0\)，使以下事件对全部大 \(R\) 有至少 \(1/2\) 的概率。总通量不超过 \(C_1m_R\)，深部点数不超过 \(C_2R^{3/2}\)，且深部点承担至少 \(c m_R\) 的通量，甚至可只计到实际对应根 \(a\) 还相距 \(\ge\epsilon R\) 的那些键。因而

$$
\sum_{\rm deep}K_R(y)^2
\ \ge\ \frac{(c m_R)^2}{C_2R^{3/2}}\ \ge c'>0. \tag{6}
$$

若在给定曲面后再独立地以概率 \(p_y\) 读各深部点，\(K_R(y)\le C R^{-3/4}\)（用全格二点、固定体源及六个邻点）。所以 \(\sum_{\rm deep}p_y=o(R^{3/2})\) 时，那些 \(p_y>1/2\) 的点共担的通量为 \(o(m_R)\)。在 \(p_y\le1/2\) 的其余点用 Cauchy–Schwarz，逆概率估计线性包络的条件掩码噪声至少

$$
\sum_{\rm deep}\frac{1-p_y}{p_y}K_R(y)^2
\ \ge\ \frac{c m_R^2}{\sum_{\rm deep}p_y}\ \longrightarrow\infty
$$

于上述好事件且预算界一致时成立。正权点的 \(p_y=0\) 时逆概率估计本身无定义。式 (6) 是实际出界通量的约束，此噪声公式针对已有线性包络估计器。一般的后验预测可以另用条件场信息。把这些随机内孔解释为固定宏观平面仍需要新的论证。

公开文献中，van Engelenburg 等人的临界好集合定理对 \(d\ge4\) 给相应的集合上界，注 2.18 单列确定立方盒的猜想。Panis–Schapira 的半空间二点定理及逆 Simon–Lieb 定理处理高维 Bernoulli 渗流。Camia–Jiang–Newman 的自由盒反射比较给内部二点的误差控制，三个结果均未直接给出此处的三维平面通量上界。[临界好集合与立方盒猜想](https://arxiv.org/html/2510.23423v2#S2.SS3) · [高维渗流半空间二点](https://arxiv.org/abs/2512.13624) · [逆 Simon–Lieb](https://arxiv.org/abs/2605.30299) · [自由盒的镜面比较](https://arxiv.org/abs/2011.02814)
