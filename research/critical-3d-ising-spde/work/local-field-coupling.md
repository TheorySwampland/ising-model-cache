# 在独立场中局部撤场与宏观磁化方差

2026-11-30，作者推导。沿 \(p_*<3/2\) 的严格记录，施加独立于原自旋的普通外场 \(h_i=\sqrt{tw_i}\,g_i\)，\(t>0\) 固定。观测量始终是原磁化的热方差 \(V(h)=\operatorname{Var}_{\mu_h}Y\)。在 \(t=1\)，若原 Binder 缺口 \(d=D_R\) 充分小，则在一段固定的纵向无序区间中，以至少 \(c d^{9/4}\) 的原 iid 场概率，有 \(V(h)\le 1/2-c'd\)。此估计只读宏观磁化。若在观察整份无序之后挑一座边长 \(o(R)\) 的格盒，将其中的场全部撤去，则 \(V\) 的改变量仍依概率趋零。这条空间限制不需要先假设 \(d\to0\)。

令 \(F_i=(Ga)_i,\ w_i=a_i/F_i,\ X_i=\sqrt{w_i}\sigma_i,\ p_i=\sqrt{a_iF_i}\)，于是 \(Y=p\cdot X,\ \mu Y^2=1,\ K=\mu XX^{\mathsf T},\ Kp=p,\ \|p\|=1\)。记 \(\pi(D)=\sum_{i\in D}p_i^2\)。取题面的无限自由态，在涉及有限图的计算中先固定 \(R\) 再耗尽。所用近邻常数包括 \(\pi_i\le C/R^3,\ F_i\asymp\sqrt{\chi_R/R^3}\)、\(w_i\le C/\chi_R\)，及 \((GWG)_{ii}\le C F_i^2\) 于源支撑一致。末式由严格记录的二点平方壳和直接得到。[严格记录与权重](vertical-response.md)

## 两份真实自旋给出的逐点曲率

给定任意实场 \(h\)。写 \(f_i(h)=\operatorname{Cov}_h(Y,\sigma_i)\)、\(c_i(h)=f_i(h)/F_i\in[0,1]\)，其中用了 FKG 及任意场的二点上界。沿 \(Y\) 加普通偏向 \(s\)，有
\[
 \boxed{\quad
 |\kappa_h(Y,Y,\sigma_i)|
   \le 2F_i\,c_i(h)\sqrt{\log(1/c_i(h))},\qquad
 \sum_iw_i|\kappa_h(Y,Y,\sigma_i)|^2
          \le4 V(h)[1-V(h)].\quad}                                    \tag{1}
\]
在 \(c=0,1\) 取连续值。证明取 \(\mu_h\) 的两份独立物理自旋。给定重叠 \(q_j=\sigma_j^1\sigma_j^2\)，同号域与异号域上的符号独立，水平边在各域内保留 \(2\beta_c\) 的耦合，原场只留在同号域。将
\[
 \tfrac12(Y_1-Y_2)(\sigma_i^1-\sigma_i^2)
 \exp[s(Y_1+Y_2-2\mu_hY)]
\]
先对异号域的符号取期望。指数只用同号域，余下权为 \(2{\bf1}_{q_i=-1}\sum_{j:q_j=-1}a_jG_{\{q=-1\},\,2\beta_c}(i,j)\ge0\)。因此有一枚正测度 \(\xi_i\)，满足
\[
 \int e^{sz}\,d\xi_i(z)
     = f_i(h+sa)\,[\mu_h e^{s(Y-\mu_hY)}]^2
     \le F_i e^{s^2}.
\]
这里场沿 \(a\) 再倾斜后的热方差也至多一。总质量为 \(f_i(h)\)，一次矩为 \(\partial_s f_i(h+sa)|_{s=0}\)。在归一化的 \(\xi_i\) 上用 Jensen，并对两种符号的 \(s\) 优化，即得 (1) 首式。若总质量为零，正测度直接为零。用 \(c^2\log(1/c)\le c(1-c)\)、\(\sum_i\pi_i c_i=V\) 及凹性即得第二式。特别地，\(\arcsin\sqrt{V(\sqrt W z)}\) 在标准场坐标 \(z\) 中为 \(1\)-Lipschitz，可先在 \(0<V<1\) 微分再连续延拓。所用的是原态真实异号连通域，没有改变格点邻接关系。[重叠域的条件律](overlap-relaxation.md) · [任意场下的铁磁二点比较](https://arxiv.org/abs/2107.09243)

## 撤去一座格盒的独立场

允许各格点场的方差是 \(t_i w_i,\ 0\le t_i\le t\)，相互独立。在确定集合 \(D\) 内，先取零场，再以独立布朗运动逐步添至目标强度，\(h_i(s)=\sqrt{w_i t_i/t}\,B_i(s)\)，\(0\le s\le t\)。其余格点的独立场保持不变。这个耦合在终点与将同一份 iid 样本在 \(D\) 清零完全相同。令 \(m_i(h)=\mu_h\sigma_i\)。硬自旋的恒等关系给
\[
 \tfrac12\partial_{h_i}^2 V(h)
       =-f_i(h)^2-m_i(h)\,\kappa_h(Y,Y,\sigma_i).                     \tag{2}
\]
因而在这段布朗插值中，\(V\) 的鞅括号密度至多 \(C\pi(D)\)，漂移为 (2) 乘 \(w_i t_i/t\) 后对 \(D\) 求和。在每个固定插值时刻，\(m_i\) 对标准高斯输入的梯度平方至多 \(t(GWG)_{ii}\le C_tF_i^2\)。其均值由反演对称为零，高斯浓缩给 \(\|m_i\|_{L^k}\le C_tF_i\sqrt k\)。将 (1) 代回漂移，用鞅指数最大界及积分的 Minkowski 不等式，有
\[
 \left\|\sup_{0\le s\le t}|V(h(s))-V(h(0))|\right\|_{L^k}
       \le C_t\sqrt{k\pi(D)},\qquad
 |\mathbb E_g[V(h(t))-V(h(0))]|\le C_t\pi(D),\quad k\ge2.             \tag{3}
\]
鞅项在均值中消失。把两份局部独立场都与同一清零场比较，也得到重抽该区域的 \(L^k\) 界。这里对实际热方差本身作比较，外部自旋及其入块的近邻耦合全部保留。

设 \(\mathcal B_r\) 为一座固定倍数 \(R\) 的体窗内全部轴向格盒，三边均不超过 \(1\le r\le R\)。同一个样本 \(g\) 可用来挑选格盒。写 \(h^{B,0}\) 为在 \(B\) 内清零后所得普通场。全部这些选择满足
\[
 \left\|\sup_{B\in\mathcal B_r}|V(h)-V(h^{B,0})|\right\|_{L^k}
 \le C_t(r/R)^{3/2}
            \big[\sqrt k+\sqrt{\log(eR/r)}\big]\qquad(k\ge2).          \tag{4}
\]
具体地，比较任意两座格盒 \(B,B'\) 时以 \(B\cup B'\) 清零为中间场，(3) 给场函数增量的 \(L^k\) 范数至多 \(C_t\sqrt{k\pi(B\triangle B')}\)。取整数二幂格距 \(r_0\in[r,2r)\)，先把六个端面向外取到最近的格距 \(r_0\)，随后用格距 \(r_0 2^{-j}\) 逐层细化至一。每次移动只改动 \(O(r^3 2^{-j})\) 个格点，乘 \(\max\pi_i\le C/R^3\) 即得相应质量。到第 \(j\) 步，候选端面组的对数至多 \(C[\log(eR/r)+j]\)，这也上盖相邻两层配对数的对数。对每层增量用 (3) 的 \(k+C[\log(eR/r)+j]\) 阶矩上盖最大值的 \(k\) 阶范数，再求可和的 \(2^{-j/2}\) 加权和。在首层直接与不清零的场比较，得到 (4)。统一重抽每座格盒也可使用同一份新的独立高斯数组，在比较两个格盒时先将它们的对称差清零。故即使位置依赖整个无序，任意边长 \(o(R)\) 的格盒亦无法把实际宏观方差改变固定量。

若挑选任意不相连的 \(k_R\) 枚点，可用 (1) 的逐点上界直接对这份实际场积分。因为 \(\max p_i\le C/R^{3/2}\)，对全部这种选点规则，
\[
 \mathbb E_g\sup_{|D|\le k_R}|V(h)-V(h^{D,0})|
       \le C_t\,\frac{k_R}{R^{3/2}}\sqrt{\log(e C R^3/k_R)}.          \tag{5}
\]
这里 \(1\le k_R\le |I|\)。右侧用独立高斯的最大 \(k_R\) 个绝对值之和的期望，可从高斯尾对超阈值部分积分得到。若要靠撤去预选微小区域令纵向方差出现固定变化，需要该区域保有足够多的 Perron 权重，或其形状选择超出 (4)–(5) 已排除的范围。

## 一个正的纵向恒等式

固定任意 \(t>0\)。只在证明中用植入实验 \(y=\sqrt t\,X+g\)，写 \(\mathsf P\) 为其终点律，\(\mathsf W\) 为真正 iid 标准高斯律。给定 \(y\)，由于 \(|X|^2=\sum_iw_i\) 为常数，后验精确等于在普通场 \(\sqrt{tW}\,y\) 中的原自旋。记 \(v=1+t,\ Z=p\cdot y,\ m=\mu_hY\)，\(V=\operatorname{Var}_hY\)。有
\[
 \boxed{\quad
 \mathbb E_{\mathsf P}\, Z^2(v^{-1}-V)
   =\frac{t}{v^2}\,d+
         \mathbb E_{\mathsf P}\,Z^2(m-\sqrt t\,Z/v)^2 .\quad}         \tag{6}
\]
令 \(G_0=p\cdot g\)，\(U=Y-\sqrt t Z/v=(Y-\sqrt t G_0)/v\)。于是 \(EUZ=0,\ EU^2=v^{-1}\)。\(\kappa(U,U,Z,Z)=-td/v^2\)，因为独立的 \(G_0\) 无四阶累积量。由 \(EUZ=0\)，这也等于 \(\operatorname{Cov}(U^2,Z^2)\)。再对 \(y\) 条件化，精确有 \(E(U^2\mid y)=V+(m-\sqrt t Z/v)^2\)，从而证成 (6)。它使均值预测的余项带有确定正号。

更一般地可把 \(Z^2\) 换成一枚局部声源 \(Z_b^2=(b\cdot y)^2\)，其中 \(\|b\|_2=1\)。因为 \(Kp=p\)，仍有 \(E(UZ_b)=0\)，首项换成 \(t[-\kappa_\mu(Y,Y,b\cdot X,b\cdot X)]/v^2\)。若 \(b_i=p_i{\bf1}_{i\in B}/\sqrt{\pi(B)}\)，则这一局部四点系数至多为
\[
     \min\{2\pi(B),\ d/\pi(B)\}.                                     \tag{7}
\]
确实零场的 \(J_{ij}=-\kappa_\mu(Y,Y,X_i,X_j)\) 逐项非负且半正定，\(J_{ii}=2p_i^2\)，故 \(J_{ij}\le2p_i p_j\)。限制到 \(B^2\) 用这个上界或原全和 \(p^{\mathsf T}Jp=d\) 分别得到两项。[零场四点矩阵的正性及重复根预算，式 (1)](localization-bracket.md)

在严格记录上实际植入似然 \(L_t=d\mathsf P/d\mathsf W\) 有一致的 \(1+\epsilon_t\) 阶矩，\(\epsilon_t>0\) 只依赖固定 \(t\)。在 (6) 的左侧保留正部，给为 \(V\le v^{-1}-c_t d\) 的事件 \(A\)。由 \(E_{\mathsf P}Z^2=v\)，取 \(c_t\) 足够小，得 \(E_{\mathsf W}[L_t Z^2{\bf1}_A]\ge c_t'd\)。对 \(L_t Z^2\) 用 Hölder，其某个 \(1+\epsilon_t'\) 阶矩仍有界。因此对每个指定强度，
\[
 \mathsf W\{\,V(\sqrt{tW}g)\le(1+t)^{-1}-c_t d\,\}
                 \ge c_t' d^{q_t}\quad\text{某个 }q_t<\infty .         \tag{8}
\]
这是对未植入场的概率，适用于所有 \(d\)。结合 \(d\to0\) 时的既有上侧比较，正 Binder 上极限等价于对**任一预先选定**的 \(t>0\)，沿子列有固定正概率的固定幅度单侧方差下降。式 (8) 自身的幅度仍是 \(d\)。[真观测似然矩，式 (1)](strong-observation.md) · [普通 iid 场下的标量比较，式 (4)](observation-heat.md)

## 在 \(t=1\) 定位真实场样本

可要求在预先给定的紧纵向区间 \(I_t=[\sqrt{2v},2\sqrt v]\) 中看到这一下降。先只观察 \(Z=\sqrt t\,Y+G_0\)。其密度记为 \(p_Z\)。在每个固定紧集上，包括前两阶导数，
\[
 p_Z(z)=\gamma_v(z)
     \left[1-\frac{t^2d}{24v^2}{\rm He}_4(z/\sqrt v)\right]
                +O_t(d^{3/2}),\qquad d\to0,                          \tag{9}
\]
其中 \(\gamma_v\) 为方差 \(v\) 的高斯密度，\({\rm He}_k\) 为概率论 Hermite 多项式。原正探针的 Lee–Yang 乘积给高于四阶的首个系数 \(O_t(d^{3/2})\)。在 \(|\xi|\le d^{-1/10}\) 展开对数特征函数，六阶及以后余项由 \(C_t d^{3/2}|\xi|^6\) 控制，四次项展开指数的二次误差由 \(C_t d^2|\xi|^8\) 控制。乘原高斯噪声的因子后，以上各项连同两个频率因子可积。其余频段直接用 \(e^{-\xi^2/2}\) 即得 (9)。[加噪原磁化的密度及导数展开](conditional-force.md)

普通高斯平移卷积两次微分给 \(t\operatorname{Var}(Y\mid Z=z)=1+(\log p_Z)''(z)\)。所以在 \(I_t\) 上，
\[
 \operatorname{Var}(Y\mid Z=z)
    =v^{-1}-\frac{td}{2v^3}{\rm He}_2(z/\sqrt v)+O_t(d^{3/2})
    \le v^{-1}-c_t d .
\]
完整观测的 \(E_{\mathsf P}(V\mid Z=z)\) 还要从中扣去 \(\operatorname{Var}(m\mid Z=z)\)。由于 \(V\ge0\)，调小 \(c_t\) 后，\(\mathsf P\{Z\in I_t,\ V\le v^{-1}-c_t d\}\ge c_t'd\)。这里 \(I_t\) 的概率有固定正下界。恰在 \(t=1\)，白噪声下 \(E L_1^2=E_{\mu^{\otimes2}}\exp(\sum_iw_i\sigma_i^1\sigma_i^2)=Z_{\rm vertical}(1)\le C d^{-1/4}\)。将 Cauchy–Schwarz 用于上述事件，得到
\[
 \boxed{\quad
 \mathbb P_g\big\{\,2\le p\cdot g\le2\sqrt2,\
         \operatorname{Var}_{\mu_{\sqrt W g}}Y\le\tfrac12-cd\,\big\}
                  \ge c'd^{9/4}\qquad(0<d\le d_0).\quad}              \tag{10}
\]
对于 \(0<t<1\)，同一似然二阶矩由次临界行列式统一上盖，在 \(I_t\) 内的相应下界为 \(c_t d^2\)。这些估计中的 \(g\) 是和原自旋独立抽取的真实场样本。[临界竖键上界，式 (5)](saturation-pressure.md) · [次临界竖键行列式，式 (1)–(2)](vertical-response.md)

## 将典型更新位置的平方误差传给纵向方差

取同一指定的 \(t>0,\ v=1+t\)，定义完全基于 iid 场和原单层的
\[
 B_t=\mathbb E_{\mathsf W}\sum_i\pi_i(c_i(h)-v^{-1})^2,\qquad
 M(g)=\mu_{\sqrt{tW}g}Y-\sqrt t(p\cdot g)/v .
\]
存在仅依赖 \(t\) 和严格记录常数的正数 \(c_t,C_t,k_t\)，使
\[
 \mathbb E_{\mathsf W}M^2\ge c_t B_t^2,\qquad
 \mathsf W\{V\le v^{-1}-c_t B_t^{\,k_t}\}
                       \ge c_t B_t^{\,C_t}\quad (B_t>0).              \tag{10a}
\]
因此即使不同格点的响应误差有相反符号，只要典型根的均方误差保持固定量，真实纵向热方差在**同一强度**便以固定正概率低于其预测值。

先把 (1) 的正测度证明用于 \(f_{ij}(s)=\operatorname{Cov}_{h+sa}(\sigma_i,\sigma_j)\)。固定重叠及同号域自旋后，两个差自旋的乘积留下 \(2{\bf1}_{q_i=q_j=-1}G_{\{q=-1\},2\beta_c}(i,j)\ge0\)。零场上界此时为 \(G_{ij}\)。同一指数矩法给 \(|\kappa_h(Y,\sigma_i,\sigma_j)|\le C G_{ij}\)，对全部实场一致。于是
\[
 \mathbb E_{\mathsf W}\|\nabla M\|^2=t B_t,\qquad
 \|\nabla^2M\|_{\rm HS}^2\le C_t\operatorname{Tr}K^2\le C_t'.
\]
第一式使用 \(\partial_{g_i}M=\sqrt{t}\,p_i(c_i-v^{-1})\)。若 \(s_n\) 表示 \(M\) 在标准高斯的第 \(n\) 阶 Hermite 子空间中所占的平方范数，则 \(M\) 为奇函数，\(\sum s_n=E M^2,\ \sum n s_n=t B_t,\ \sum n(n-1)s_n\le C_t'\)。对第二项作 Cauchy–Schwarz 即得 (10a) 第一式。这一步排除了更新位置的梯度误差全部藏在越来越高的无序频率中。

给出固定概率的定量传递。\(M\) 关于白噪声统一 Lipschitz 且中心化，故有一致四阶矩。(10a) 第一式与 Paley–Zygmund 给 \(\mathsf W(|M|\ge c_t B_t)\ge c_t' B_t^4\)。真正的白噪声纵向坐标 \(Z=p\cdot g\) 有标准正态密度，再排除 \(|Z|<c_t'' B_t^4\)，仍保留至少一半此概率。对白噪声布朗场似然 \(L_t\)，严格记录给某个 \(q=q_t>0\) 的 \(E_{\mathsf W} L_t^{-q}\le C_t\)。其理由是 \(\log L_t=\int m_s^X\cdot dB_s-\frac12\int|m_s^X|^2ds\)，\(m_s^X\) 为真实自旋 \(X\) 的条件均值。它在白噪声下的平方范数有 \(E|m_s^X|^2\le s\operatorname{Tr}K^2\)、对标准高斯输入为 \(\sqrt s\)-Lipschitz。高斯浓缩及时间 Jensen 给 \(E\exp[c_t\int_0^t|m_s^X|^2ds]\le C_t\)，再取小 \(q\) 用指数鞅即可。因此任一事件有 \(\mathsf P(A)\ge c_t\mathsf W(A)^{1+1/q}\)。用于上述事件，得到 \(\mathbb E_{\mathsf P}Z^2 M^2\ge c_t B_t^{14+4/q}\)。放入 (6) 的正余项，再按 (8) 的正似然矩换回白噪声，就得到 (10a) 的第二式。[原独立场的负似然矩证明](disorder-force.md)

还可只用六邻格的实际更新来读 \(B_t\)。记 \(s_i^h=\tanh(\beta_c\sum_{j\sim i}\sigma_j+h_i)\)。单点热浴回归精确给 \(f_i(h)=\operatorname{Cov}_h(Y,s_i^h)+a_i\mu_h[1-(s_i^h)^2]\)。用 \(\operatorname{Cov}_h(Y,s_i^h)/F_i\) 代替 \(c_i(h)\)，每个位置的误差至多 \(a_i/F_i=w_i\le C/\chi_R\)。所以 (10a) 的固定幅度判据与读取真实更新前六邻条件均值的版本等价。若 \(d\to0\)，既有 \(H_h p\to p/v\) 给 \(B_t\to0\)。反向的 (10a) 说明，不要求各个局域误差预先同号，也能得到宏观 \(p\) 方向本身的一侧偏离。现有 (1)–(5) 没有使 \(B_t\) 获得统一正下界。

## 真实长程迟时热浴的纵向损失

还可以从 (10) 的同一场样本中筛去短腿和早时。给定 \(h\) 令 \(A_h\) 为实际逐点热浴的正生成元，写
\[
 k^h_{ij}(s)=\langle\sigma_i-\mu_h\sigma_i,
                  A_h e^{-sA_h}(\sigma_j-\mu_h\sigma_j)\rangle_h .
\]
其值为 \(\mu_h[v_i^h\partial_i P_s^h\sigma_j]\ge0\)，由单点条件期望和吸引耦合成立。全时积分等于该场中的截断二点。定义只用长度至少 \(\ell\)、年龄至少 \(T\) 的真实面积差
\[
 L_{\ell,T}(h)=\sum_{|i-j|_\infty\ge\ell}a_i a_j
                       \int_T^\infty [k^0_{ij}(s)-k^h_{ij}(s)]\,ds .
\]
在严格记录取二点上包络指数 \(p'<3/2\)。对 \(1\le\ell\le cR\)，所有实场一致有
\[
 |L_{\ell,T}(h)-(1-V(h))|
 \le C(\ell/R)^{3-p'}+
       C R^3\!\left[e^{-c\ell}+e^{-c\ell^2/(1+T)}\right].            \tag{11}
\]
近点的全时损失由 \(0\le G_{ij}-\operatorname{Cov}_h(\sigma_i,\sigma_j)\le G_{ij}\) 及记录行和 \(\chi_\ell/\chi_R\) 支付。对远点，早时积分是 \(\langle\bar\sigma_i,(I-P_T^h)\bar\sigma_j\rangle_h\)。物理热浴的局域传播估计将其按 (11) 的两个指数上盖。其证明只用速率一时钟的有序路径计数、单点自伴投影、可逆半群收缩及读数的二阶矩，对任意固定实场均保有相同常数。乘回两枚正源的 \((\sum a_i)^2\le C R^3\) 即得，单个时刻的两场响应之差无须取固定符号。[原逐点热浴的局域时滞界，式 (1)–(3)](low-frequency-response.md)

严格记录已有 \(d\ge c\,\chi_R/R^3\ge c'R^{-p'}\)，由临界竖键普通磁化方差的两侧限制得到。任取 \(0<\alpha<(3-2p')/(3-p')\)，取 \(\ell_R=\lfloor R^\alpha\rfloor\)、\(T_R=c'\ell_R^2/\log R\)，其中 \(c'\) 足够小。(11) 的误差为 \(o(d)\)，故在 (10) 的同一组实际 iid 场样本上，\(L_{\ell_R,T_R}\ge1/2+c''d\)，其概率仍至少为 \(c d^{9/4}\)。若独立取得固定幅度的纵向偏离，则在该子列还能取 \(\ell=\rho R\)、\(T=c_\rho R^2/\log R\)，其中正的 \(\rho,c_\rho\) 足够小，(11) 使原迟时长腿读到同一固定幅度的正份额。[严格记录的饱和界，式 (9)](random-field-loss.md) · [临界竖键磁化方差下界](vertical-response.md)

典型根的判据 (10a) 也可直接读取晚于 \(u\) 的热浴响应。置 \(c_i^u(h)=\operatorname{Cov}_h(Y,P_u^h\sigma_i)/F_i\)。逐点 \(0\le c_i^u\le c_i\le1\)，故对每个场，
\[
 \sum_i\pi_i|c_i-c_i^u|^2
 \le \sum_i\pi_i(c_i-c_i^u)
 =\langle Y-\mu_hY,(I-P_u^h)(Y-\mu_hY)\rangle_h
 \le C u/\chi_R .
\]
因此在任意 \(u_R=o(\chi_R)\) 的发散实际时间测得的根平方误差，与 (10a) 的 \(B_t\) 相差 \(o(1)\)。另外在每个根弃去 \(\ell_R=o(R)\) 内的目标磁化，归一读数的逐场、逐根误差最多 \(C[(1+\ell_R)/R]^{3-p'}\)，由 \(k^h_{ij}\ge0\) 及真实两点预算得到。于是常量级的根偏差可同时要求长时滞和越过一个介观盒。

当前未得到与 \(d\) 无关的固定幅度。若试图用局部降场制造这样的样本，(4) 要求它超出在整个无序中任意挑选的一座次宏观格盒能改变的范围，而 (7) 给出每枚归一块方向单独可承受的纵向四点质量。
