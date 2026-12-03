# 体积硬钉给实际亚临界指数长度的下界

记 $u_R=\sum_{Q_R}G_c$，$h_R=u_R/R^3$，$b_R=(R^3u_R)^{-1/2}$。沿一条原临界磁化场的高斯子列，设用 $b_R$ 归一后的协方差切向 $C$ 没有位置接触原子，写作 $C=F(-\Delta)$，$P=1/F$。在固定有界盒内逐点以概率 $1-e^{-t/u_R}$ 报告原自旋及其位置。与这个硬钉实验相联的实际齐次零场 Ising 逆温和轴向指数长度为

$$
 \beta_R(t)=\operatorname{artanh}\!\left(e^{-t/(3u_R)}\tanh\beta_c\right),
 \qquad \xi_R(t)=\xi(\beta_R(t)).
$$

设 $\kappa$ 是完全 Bernstein 函数 $P$ 在 $s/(s+r)$ 表示中的测度。若 $\kappa\ne0$，则对每个固定 $t>0$ 有

$$
 \boxed{\displaystyle
   \liminf_R\frac{\xi_R(t)}R
    \ \ge\ \frac1{\sqrt{\inf\operatorname{supp}\kappa}}.}              \tag{1}
$$

右侧与 $t$ 无关，支撑下端为零时取无穷。证明中的观测盒始终有限。在外面保留精确临界耦合的条件下，盒外恢复的键只须付一根齐次亚临界磁腿和一根临界磁腿。这一步使两种原二点可以在相同的归一化下比较。[有限体窗的高斯子列后验](../../critical-3d-ising-lorentzian/work/volume-mask-prediction.md) · [体积硬钉与确定温移](../../critical-3d-ising-spde/work/pin-dilution.md)

## 在共同的原键上换源

在任意有限零场自由铁磁图上令 $J_2=J_1+K$，$K_e\ge0$。记 $G_i$ 为两点函数，每条无向边的两个方向各取一次。对不同的 $x,y$，

$$
 0\le G_2(x,y)-G_1(x,y)
 \le \sum_{(u,v)}K_{uv}G_1(x,u)G_2(v,y).                          \tag{2}
$$

把 $J_2$ 的每条边拆成 $J_1,K$ 两条平行边，电流分别记 $n_0,n_K$。另一份独立的 $J_1$ 电流记 $m$。令第一份总源为 $xy$，第二份无源。仅在公共图 $n_0+m$ 上换源，得到准确等式

$$
 G_2(x,y)-G_1(x,y)
     =G_2(x,y)\,\mathbb P_{J_2,J_1}^{xy,\varnothing}
                (x\not\leftrightarrow y\text{ in }n_0+m).
$$

事实上在 $x,y$ 公共连通的事件上，换源后 $m$ 的源为 $xy$，因而该事件自动成立。拆色的 $n_K$ 在换源中固定。坏事件上，第一份总流连通两源，所以必有一条正重数 $K$ 边从含 $x$ 的公共分量走出。在各有向边上用 $n_K(uv){\bf1}_{\{x\leftrightarrow u\text{ in }n_0+m\}}$ 求和上盖该事件。拔掉一单位 $n_K(uv)$ 支付 $K_{uv}$；公共图未变，再在其中换 $x,u$，使 $m$ 的源变为 $xu$，另一份总源变为 $vy$。丢掉事件并除以原配分函数乘积即得 (2)。相等端点以空源解释。该式使用真实不同温度的两根磁腿。[有限图换源引理](https://arxiv.org/html/2510.23423v2#S5.SS1)

## 在固定观测盒里消去绕外传播

固定两枚非负光滑紧支撑源 $f,g$，其支撑在 $Q_A\subset\mathbb R^3$ 内且相互分离。取 $M\ge4(A+1)$，只在 $Q_{MR}$ 内设硬钉。给定这张钉图和真实钉号，Ding–Song–Sun 的实场不等式对每一份钉号都用零场自由穿孔图上盖真实协方差。对独立的方向删键平均以后，得到确定混合图 $J_2$ 的两点上盖，其中 $Q_{MR-1}$ 内各键均为 $\beta=\beta_R(t)$，其余耦合不超过 $\beta_c$ 且不低于 $\beta$。这一步允许外面仍为无限临界图。令 $J_1$ 处处为 $\beta$，$\delta=\beta_c-\beta$，$v=\chi(\beta)$。对 $x,y\in Q_{AR}$，(2) 给

$$
 0\le G_{J_2}(x,y)-G_\beta(x-y)
 \le C\,h_R\,\frac{\delta v}{M}
            \exp\!\left[-\frac{cMR}{1+\xi(\beta)}\right].           \tag{3}
$$

在确有温差的有向边上，两端离源均至少 $MR/2$（固定 $M$ 后取大 $R$）。第二根腿由 GKS、MMS 和滑动红外上盖为 $G_c(v'-y)\le C h_R/M$，其中 $v'$ 是有向边的末端。第一根腿的外尾满足 $\sum_{|z|_\infty\ge N}G_\beta(z)\le C v\exp[-cN/(1+\xi)]$。为见其振幅，轴向正转移给 $q_\beta(n+m)\le e^{-m/\xi}q_\beta(n)$；取 $n=\lceil\xi\rceil$，用 $n^3q_\beta(n)\le C v$ 并逐壳求和，小 $N$ 直接用总质量。有限自由外盒中先用无限齐次二点上盖两根腿，再使外盒耗尽即得 (3)。并未使用混合温度图的反射正性。[轴向转移与盒磁化率](near-critical-length-amplitude.md) · [滑动红外，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6)

取进一步子列使 $s=\lim \xi_R(t)/R<\infty$。齐次尾界及滑动红外给 $v\le C u_{\lceil\xi\rceil}\le C(1+s)^2u_R$，右式在该子列晚期取一个稍大的常数。又 $\delta u_R\to\lambda t$，$\lambda=\sinh(2\beta_c)/6$。所以 (3) 除以 $h_R$ 的费用随 $M\to\infty$ 趋零。即便指数长度之比未知，只要 $v/u_R$ 有界，用 (3) 中的 $1/M$ 也足够。

对每个固定 $M,t$，两正源及其和的有限强度后验定理，经极化给出平均后验协方差极限 $C_{t,Q_M}(f,g)$。均匀加入全空间质量得到 $C_t=(P(-\Delta)+t)^{-1}$；Feynman–Kac 正核给 $C_t(f,g)\le C_{t,Q_M}(f,g)$。在原格应用 (3)，先取 $R$ 的下极限，再取 $M\to\infty$，得到

$$
 C_t(f,g)\ \le\ \liminf_R b_R^2\sum_{x,y}
             f(x/R)G_{\beta_R(t)}(x-y)g(y/R).                         \tag{4}
$$

式 (4) 在上述 $\xi_R(t)/R$ 或 $v/u_R$ 有界的子列上成立。两源及其间距在送 $M$ 至无穷时固定；没有把随 $R$ 增长的掩膜塞进固定窗的高斯识别。一般带符号源不使用此逐项上盖。[正核的局部质量预解式](../../critical-3d-ising-lorentzian/work/positive-shell-jump.md)

## 整张原格稀疏图的后验

设 $\xi_R(t)\le S R$，$S$ 固定，此节的局部性估计无需高斯切向。令 $U_R=b_R\sum_x f(x/R)\sigma_x$，$f\ge0$ 如上。记 $\mathcal Z_M$ 和 $\mathcal Z_\infty$ 为相同独立硬钉实验在 $Q_{MR}$ 和全空间的三值报告。存在 $C_{f,t,S},c_S>0$，使充分大的 $R$、$M\ge4(A+1)$ 满足

$$
 E\left| E[U_R\mid\mathcal Z_\infty]
          - E[U_R\mid\mathcal Z_M]\right|^2
                \le C_{f,t,S} e^{-c_S M}.                              \tag{4a}
$$

从 $Q_{MR}$ 向外按整壳依次报告，每层内顺序任意。设轮到点 $z$，$r=|z|_\infty$，$\mathcal H$ 为此前数据，$m_z=E(\sigma_z\mid\mathcal H)$，$p=1-e^{-t/u_R}$。二值自旋上的条件回归给此步投影的平方增量期望为

$$
 p\,E\!\left[\frac{\operatorname{Cov}(U_R,\sigma_z\mid\mathcal H)^2}
                         {1-m_z^2}\right].
$$

$|m_z|\le\tanh(6\beta_c)$ 来自只隔一层的有限能。实场 FKG 与 DSS 使方形的一因子介于零及 $b_R\sum_x f(x/R)G_c(x-z)\le C_f\sqrt{h_R}$ 之间。对另一因子先用各自无场穿孔图上盖，保留 $Q_{r-1}$ 中的硬钉、恢复其余被删站点。该内盒的钉位在联合实验中的边缘律恰为独立 Bernoulli。与 (3) 相同的方向删键比较给其期望以上述混合图的 $G_{J_2}(x,z)$ 上盖，但此处 $z$ 紧贴盒面。

置 $k=r/R\ge M$。按外加键末端距 $z$ 是否小于 $r/2$ 来分 (2)。近 $z$ 部分，冷首腿逐点 $\le C h_R e^{-c r/(1+\xi)}$，温末腿的和 $\le C u_r\le C k^2 u_R$。远 $z$ 部分，末腿 $\le C h_R/k$，冷首腿之和 $\le C v e^{-c r/(1+\xi)}$。再加齐次冷二点本身，利用 $\delta u_R\le C t$、$v\le C(1+S)^2u_R$ 得

$$
 E\operatorname{Cov}(U_R,\sigma_z\mid\mathcal H)
    \le C_f\sqrt{h_R}\,[1+t(k^2+(1+S)^2)]e^{-c_S k}.
$$

相乘并对所有 $z$ 求和。在厚度 $R$ 的第 $j$ 壳中至多 $C R^3(j+1)^2$ 个格点，而 $pR^3h_R\le t$，所以整个外尾受 $C_{f,t,S}e^{-c'_S M}$ 上盖。互异查询的投影增量正交，有限总和后使用 $L^2$ 鞅收敛即得 (4a)。这用的是实际条件协方差的一次退火估计和一次逐历史上界，未把同一张随机钉图拆成独立副本。

故在零接触高斯子列且 $\xi_R(t)/R$ 有界时，全空间的实际平均后验协方差确实趋于 $C_t(f,g)$。先应用 (4a)，再用固定 $M$ 的识别，最后令 $M\to\infty$，高斯有限盒预解式由递增势收敛至 $C_t$。同样，全数据的真实后验均值到全部原三值读数所张闭线性空间的均方距离趋零，因为固定盒已有渐近精确的线性预测，(4a) 控制放大到全空间所能得到的额外收益。

## 跳跃质量和真实轴向质量

取相同非负小球源 $f,g_a=f(\cdot-ae_1)$，球半径固定，$a\to\infty$。对每个固定 $a$ 单独使用 (4)。若 $0<s<\infty$，则实轴向转移、MMS 及滑动红外给对每个 $0<\epsilon<1/2$，

$$
 C_t(f,g_a)\le \frac{C_{f,\epsilon}}{a}
                 \exp\!\left[-\frac{(1-\epsilon)a-O_f(1)}s\right]
                  \quad (a\text{ 充分大}).                           \tag{5}
$$

具体用 $q_\beta(n)\le q_c(\lfloor\epsilon aR\rfloor)\exp[-(n-\lfloor\epsilon aR\rfloor)/\xi]$，$n\ge(a-O_f(1))R$。若 $s=0$，同一界使任何充分分离的定距配对为零。式 (5) 先取格点极限再取大间距。

只要 $[r_0,r_1]\Subset(0,\infty)$ 承担正的 $\kappa$ 质量，精度算子的跳核在两个小球间从下支配 $c e^{-\sqrt{r_1}a}/a$。这是三维 Yukawa 核 $J(z)=\int r e^{-\sqrt r|z|}\kappa(dr)/(4\pi|z|)$。把有质量过程限制于这两个球内，Duhamel 展开只保留一次从左球到右球的跳。每个球内从源出发的杀灭半群在充分短时间内保留固定比例的 $L^1$ 质量；均匀质量 $t$ 只多付 $e^{-t\tau}$，不依赖两球间距。因此 $C_t(f,g_a)\ge c_{f,t,r_0,r_1} e^{-\sqrt{r_1}a}/a$。与 (5) 比指数，令 $\epsilon\downarrow0$，得 $s\ge1/\sqrt{r_1}$。让质量带逼近支撑下端，便证 (1)。此处有限质量带仅需其指数尾，支撑下端为零才得发散。[双球的一次真实跳核下界](../../critical-3d-ising-lorentzian/work/positive-shell-jump.md)

## 端点温窗

对 $\ell>0$ 定义纯模型的温差 $d_R(\ell)=\sup\{d\in(0,\beta_c):\xi(\beta_c-d)\ge\ell R\}$。若 (1) 的右侧严格大于 $\ell$，则

$$
                         u_Rd_R(\ell)\longrightarrow\infty .          \tag{6}
$$

因为任一固定 $t$ 都使 $d_R(\ell)\ge\beta_c-\beta_R(t)$ 于充分大 $R$，而 $(\beta_c-\beta_R(t))u_R\to\lambda t$。$t$ 的大强度极限在这里最后才取。反过来，若在一条无接触协方差记录上有适当的 $\ell$ 和 $u_R d_R(\ell)$ 有界子列，且该记录的每个候选跳核质量支撑下端小于 $\ell^{-2}$，这条子列不能全有高斯场极限。

特别地，若临界 $q_c(r)=r^{-3/2}L(r)$ 正则变化，则协方差切向是 $F(s)=c s^{-3/4}$，$P(s)=c^{-1}s^{3/4}$ 的 $\kappa$ 支撑逼近零。所以在该支上若全部场切向高斯，对每一个固定 $t>0$ 均有 $\xi(\beta_R(t))/R\to\infty$，(6) 对每个固定 $\ell>0$ 成立。另由既有近临界上界，对每个 $m>4$，$\xi(\beta_c-B_R^m/u_R)/R\to0$，$B_R=\sum_{Q_R}G_c^2$。合起来把固定相关长度的实际温窗夹在

$$
                   1\ll u_Rd_R(\ell)\le B_R^m\qquad(m>4) .           \tag{7}
$$

更一般地，若无接触切向的全空间磁化率无穷且无零质量 Coulomb 谱权，则也有 $\inf\operatorname{supp}\kappa=0$。前一条件给 $P(0)=0$。若 $\kappa$ 在原点有隙，则 $0<P'(0+)=b+\int r^{-1}\kappa(dr)<\infty$，故 $\lim_{s\downarrow0}sF(s)>0$，与无 Coulomb 权矛盾。单一 Coulomb 核自身则给 $P(s)=bs$，$C_t$ 的指数质量为 $\sqrt{t/b}$，(4) 只要求 $\liminf\xi_R(t)/R\ge\sqrt{b/t}$。[正则端点协方差](../../critical-3d-ising-lorentzian/work/endpoint-axial-window.md) · [近临界温窗上缘，式 (7)](near-critical-length-amplitude.md)

三维 $B_R\to\infty$，所以 (7) 容许真实温窗相对 $1/u_R$ 缓慢展宽。控制 $u_Rd_R(\ell)$ 的有界记录，或使后验比较在与该展宽匹配的增长强度下仍有效，才能以此得到原磁化场非高斯子列。
