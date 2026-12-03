# 冷却试验的有向熵与边界能量

沿用 [单臂回返 (6)–(8)](arm-scale-return.md)，$R=2^j$，$h_j$ 为边长 $R$ 的立方平均自旋的临界方差，$M_j=b(\lfloor\rho R\rfloor)$，$b(n)=\langle\sigma_0\rangle^+_{Q_n,\beta_c,0}$。在 $p_*=6/5$ 的全高斯反设下，回返稿在短段串的大部分库仑中心要求 $\log_2(M_j^2/h_j)\ge (1-\eta)r(j)$。以下用原边界键保持不变的试验检验这项费用。模型是三维最近邻零场 Ising，记 $G=G_{\beta_c}$、$u_R=\sum_{Q_R}G$、$B_R=\sum_{Q_R}G^2$、$J_R=u_R^2/R^3$。

## 两个温度间边界额外支付的熵

设 $D$ 为有限自由图，$\Gamma$ 以一枚鬼点和全部真实外部正边界键表示普通加边界。用上标 $+$、$\mathrm f$ 区别两种自旋律。内部耦合取仿射路径 $K_s=K_0+s a$、$0\le s\le1$，$a_e\ge0$。$s=0$ 为冷却端，$s=1$ 为原耦合，边界键沿途固定。令 $E_a=\sum_{e=uv}a_e\sigma_u\sigma_v$，并记

$$
 d_e(s)=\langle\sigma_u\sigma_v\rangle_{s}^{+}
            -\langle\sigma_u\sigma_v\rangle_{s}^{\rm f}
       =m_u(s)m_v(s)-[G_s^{\rm f}(u,v)-C_s^+(u,v)]\ge0.            \tag{1}
$$

$C_s^+$ 是加边界测度的连通二点，$G_s^{\rm f}$ 在整个同一内部耦合剖面上计算。GKS 给最后的符号，GHS 给方括号非负。此处存在一个直接的两电流观测

$$
 d_e(s)=G_{\Gamma,s}(u,v)\,
      \mathbf P^{uv,\varnothing}_{\Gamma,D;s}
       \big(u\not\leftrightarrow v\ \text{in}\,
                              ({\bf n}_1+{\bf n}_2)|_{E(D)}\big).     \tag{2}
$$

在 $D$ 共同拥有的边上换源，连通事件的未归一质量从 $(uv,\varnothing)$ 转成 $(\varnothing,uv)$。后者的第二色自身即在 $D$ 中接通。除以两无源配分函数即得 (2)。分离时，第一色的 $uv$ 路在 $\Gamma$ 中必须经过鬼点，两个在内部彼此分离的分量都通到物理边界。

在**冷端相对于原端**的方向上精确有

$$
 \begin{aligned}
 {\cal H}^+&=D_{\rm KL}(\mu_0^+\|\mu_1^+)
       ={\cal H}^{\rm f}
             +\sum_e a_e\left[\int_0^1d_e(s)\,ds-d_e(0)\right],\\
 {\cal H}^{\rm f}&=D_{\rm KL}(\mu_0^{\rm f}\|\mu_1^{\rm f})
                 =\int_0^1(1-s)\operatorname{Var}_{s}^{\rm f}(E_a)\,ds .
 \end{aligned}                                                       \tag{3}
$$

每种边界下的熵都等于 $\log Z_1-\log Z_0-\langle E_a\rangle_0$。两式相减证明 (3)，其中边界修正可以为负。热扰动的空间支持改变时只需改动 $a$。若测自旋均值，可直接使用 (3) 的自旋熵。临界 FK 触壁质量与相同自旋和具有相同均值，两者已分别有中心化次高斯界。式 (3) 本身只比较自旋律。[有外场的边能协方差 BT5–BT6](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/bond-score-concentration.md) · [触壁质量浓缩 WM2](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/wired-mass.md) · [边能增量和磁化乘积，引理 3.3](https://arxiv.org/html/2510.23423v2#S3.SS3)

## 自由内部热费用的小量

设有限原格盒中的所有内部耦合介于 $\beta_c-\Delta_R$ 与 $\beta_c$，$\Delta_R\to0$，活动边至真实外边界的最小距离趋无穷。在 $p_*\ge6/5$ 分支，对每个 $\varepsilon>0$，在充分大的 $R$ 上有

$$
 \operatorname{Var}^{\rm f}(E_a)
 \le \varepsilon\sum_{\substack{e=uv,\,e'=xy}} a_ea_{e'}
             [G(u-x)G(v-y)+G(u-y)G(v-x)]
                      +C_\varepsilon\sum_e a_e^2 .                  \tag{4}
$$

常数适用于上述全部非负活动剖面和整段近临界路径。自由图中边能协方差等于两种交叉配对的磁腿积各乘其有源并图中 $u,v$ 分离的概率。固定第一个根 $u,v$ 周围的小盒键集 $F$，以两根在 $F$ 内未接通的柱事件上盖全局分离。对于其中每一色，任意非负局部报告 $X$ 有未归一比较

$$
 G_{D,K}(A)\mathbf E_{D,K}^A X\le
 e^{L_{\infty,c}(F)-L_{D,K}(F)}\,
 G_c(A)\mathbf E_{\infty,c}^A X,\quad
 L_{D,K}(F)=\log\frac{Z_{D,K}^{\varnothing}}{Z_{D-F,K}^{\varnothing}}.
$$

固定 $F$ 的局部电流重数后，权重逐键受临界权重上盖，删去 $F$ 后的剩余偶关联由 GKS 上盖到全格临界的相同删键图。这个逐局部配置的比较也可用于两色的联合报告。对固定 $F$，最近边界距离趋无穷以及 $\Delta_R\to0$ 保证指数因子一致趋一。确实 $e^{-L_{D,K}(F)}$ 是原自旋态中 $e^{-\sum_{e\in F}K_e\sigma_e}$ 的期望，展开后的有限偶关联夹在任意固定原点内盒的 $\beta_c-\Delta_R$ 值与全格临界值之间。按先固定 $F$、再选足够远的外端的次序，相邻根两份临界 IIC 的有限接通见证使远端项系数至多 $\varepsilon$。近端配对在每条活动边周围只涉及固定多个键，$2a_ea_{e'}\le a_e^2+a_{e'}^2$ 支付第二项。这证明 (4)。特别地，对半径 $O(R)$ 的内盒一致冷却 $\Delta_R$，即使 $\Delta_R u_R$ 发散，(3) 仍给 $\mathcal H^{\rm f}=o(\Delta_R^2 R^3 B_R)$，因为 $B_R\to\infty$。加边界态承担的是 (1)–(3) 中另列的项。[近根接通与局部电流比较 (3)](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md) · [齐次自由热观测的平方和小量](../../critical-3d-ising-lorentzian/work/thermal-operator-weight.md)

## 其余尺度比可控的冷端

取 $n=\lfloor\rho R/6\rfloor$，物理加边界盒 $D=Q_{4n}$，只冷却 $Q_{2n}$ 的内部边，观测 $A=Q_n$、$F=\sum_{x\in A}\sigma_x$。写 $N=|A|$、$V=\operatorname{Var}_{\mu_c^{\rm f,\infty}}F\asymp N^2h_j$、$m_1=\mu_1^+F$、$U=m_1/\sqrt V$。常数可依赖固定 $\rho$。由 $D\subset x+Q_{5n}$ 对 $x\in A$ 成立，$m_1\ge N b(5n)\ge N M_j$。活动区内及其一格邻域的临界单站均值至多 $b(n)$。令 $K_j=b(n)/b(5n)$。对任意前缀有

$$
 \limsup_{N_0\to\infty}N_0^{-1}
       \#\{j\le N_0:K_j>K\}\ \le C/\log K,\qquad K>1.              \tag{5}
$$

确实，$5n_j\le n_{j+3}$ 在充分大时成立。对 $\log b(n_j)-\log b(n_{j+3})$ 望远镜求和，使用 $b(r)\ge c/r$ 即得。后一个下界也可由 $m_c(h)\ge c h^{1/3}$、$m_c(h)\le b(r)+h u_r$、$u_r\le Cr^2$，在 $h=\epsilon r^{-3}$ 取得。固定充分大的 $K$ 只消耗任意小的前缀比例。[临界单臂的平均场下界，§3.1](https://arxiv.org/html/2510.23423v2#S3.SS1)

写 $\tau$ 为相对 $\beta_c$ 的温差，原端为零，冷端为 $\Delta>0$。令 $L_\tau$ 是齐次 $\beta_c-\tau$ 在阈值 $1/2$ 的锐长度。沿整个混合盒的实际磁化满足

$$
 m_\tau(x)\le C b(n)
       \exp[-c\,\operatorname{dist}(x,Q_{2n}^{\,c})/(1+L_\tau)]
               \qquad (x\in Q_{2n}).                                \tag{6}
$$

固定齐次见证 $S$ 的直径 $\le C(1+L_\tau)$。在距冷却区边缘超过此量一个充分大常数倍的点，零场的带边界 Simon–Lieb 引理把磁化上盖于平移见证外邻点的最大磁化乘 $1/2$，因同一混合图取自由边界的均值为零。每步移动至多 $C(1+L_\tau)$。迭代至边缘缓冲带，以实际 $b(n)$ 作终值。若 $L_\tau$ 大于固定比例的 $n$，普通盒比较已经给 (6)。因而可在 $K_j\le K$ 的中心取一个实际温差满足

$$
 1+L_\Delta\le cn/\log(CK)
     \quad\Longrightarrow\quad  m_0=\mu_0^+F\le m_1/2 .             \tag{7}
$$

这里 $m_0$ 下标指 $s=0$ 的冷端。固定 $K$ 后只须在改变的温度上构造相对衰减。在 (7) 中选任一趋零的合格温差，写 $t=\Delta u_R$。例如可以用 DCP 的反射界在 $k\asymp_K n$ 及实际 $\chi(\beta)=c_K k^{3/2}/(1+P_k)$ 取得见证，$P_k=k^{-1/2}\sum_{i\le k}(i+2)G(ie_1)$。这一步只用原临界 $P_k$、足够小的 $c_K$ 及 $\chi(\beta)\to\infty$。三维红外界保证所选 $\chi(\beta)\to\infty$。此温差是否足够便宜需另行估计。[见证的有限尺度推导 (7)](boundary-marginal.md#见证温度的尺度上盖) · [带边界 Simon–Lieb，引理 2.10](https://arxiv.org/html/2510.23423v2#S2.SS1)

## 回返尺度上可以直接检验的预算

在原物理加边界自旋律，Ding–Song–Sun 给 $F-m_1$ 两侧的方差代理 $V$。对冷却试验的自旋律用相对熵变分式，得到 $(m_1-m_0)^2\le2V\mathcal H^+$。记 $\overline d(\tau)$ 为活动边上 (1) 的算术平均，$N_E$ 为这些边的数目，定义有号漂移

$$
 L_\partial=N_E\Delta
              \left[\Delta^{-1}\int_0^\Delta\overline d(\tau)d\tau
                         -\overline d(\Delta)\right].
$$

在 (7) 的中心有

$$
 \frac18 U^2\le {\cal H}^{\rm f}+L_\partial,\quad
 {\cal H}^{\rm f}=o(t^2 B_R/J_R),\qquad
 L_\partial=c_j \frac{t}{h_j}
       \left[\Delta^{-1}\int_0^\Delta\overline d(\tau)d\tau
                              -\overline d(\Delta)\right],           \tag{8}
$$

其中 $c_j=N_Eh_j/u_R\asymp_\rho1$。$\overline d$ 可以只从两种内部相同、边界不同的真实边能或从 (2) 检验。若在正比例的指定库仑中心、同尺度上 $t^2 B_R/J_R\lesssim 2^{(1-\eta)r(j)}$，且 $[L_\partial]_+\lesssim 2^{(1-\eta)r(j)}$，即有 $M_j^2/h_j\lesssim 2^{(1-\eta)r(j)}$。当 $r(j)\to\infty$，常数可把 $\eta$ 减半吸收，应用回返稿 (6)。所有 $r(j)$ 有界的短串尾部在长回返截断 $m\to\infty$ 时占比为零。另一可测条件允许 $L_\partial\le U^2/16+C2^{(1-\eta)r(j)}$。若采用后一条件，在 $K_j\le K$ 时只需 $\Delta^{-1}\int\overline d-\overline d(\Delta)\le c_{\rho,K} b(n)^2/t+C_\rho h_j2^{(1-\eta)r(j)}/t$。共同时间比例和极限次序仍按回返稿。式 (8) 给出了在原场接合处热温差、亚临界端和两个边界能量的具体门槛。[Ding–Song–Sun，推论 1.3](https://arxiv.org/html/2107.09243v3)

同一检验还能降为三个离散温度。以 $F^b(\tau)=\log Z^b(K_{\beta_c-\tau})$ 表示只改变指定内盒的对数配分函数，$P_\partial(\tau)=F^+(\tau)-F^{\rm f}(\tau)$，$\mathscr D_\Delta F=F(0)-2F(\Delta)+F(2\Delta)$。在 (7) 下，

$$
 \frac{U^2}{8}\le {\cal H}^+\le\mathscr D_\Delta F^+
 =\mathscr D_\Delta P_\partial+\mathscr D_\Delta F^{\rm f},
 \qquad 0\le\mathscr D_\Delta F^{\rm f}=o(t^2B_R/J_R).              \tag{8a}
$$

确实 $\mathcal H^+=F^+(0)-F^+(\Delta)+\Delta(F^+)'(\Delta)$，凸性以从 $\Delta$ 到 $2\Delta$ 的割线支付导数。自由项以三角权积分真实自由边能方差，将 (4) 用于 $0\le\tau\le2\Delta$ 即得。若 $b_x^\partial$ 为原外邻点加在各站的实际边界场，各个 $P_\partial(\tau)$ 就是同温自由盒中 $\log\langle\exp(\sum_x b_x^\partial\sigma_x)\rangle^{\rm f}_{K_{\beta_c-\tau}}$。可以直接检验 $\mathscr D_\Delta F^+\lesssim2^{(1-\eta)r(j)}$；也可以分别检验 $t^2B_R/J_R$ 和有号的 $\mathscr D_\Delta P_\partial$ 在该预算内。反之，在全高斯要求 $U^2\gtrsim 2^{(1-\eta)r(j)}$ 的中心，只要真实自由项是后者的小量，(8a) 迫使这个同尺度的边界配分比二阶差有相应的正下界。这里没有预设边界额外配分函数的曲率符号。

## 只用锐长度空间剖面所能支付的费用

还可在边能方差界里使用 (6) 两次。令 $\ell_\tau=\min(n,1+L_\tau)$，令

$$
 \Gamma_n=\frac{n}{u_n}\sum_{\substack{k\ {\rm dyadic}\\1\le k\le 16n}}
                                u_k/k .
$$

在固定向内严格增长 $u_k/u_n\lesssim(k/n)^{1+\gamma}$ 的记录上有 $\Gamma_n=O_\gamma(1)$，一般尺度可保留实际值。对非负边重的对称邻接矩阵记作 $\mathscr A$，此处每条活跃边权一。采用 (6) 及原稿 BT6 的一腿项，在任意路径温度有

$$
 (\mathscr A m_\tau)^T C_\tau^+(\mathscr A m_\tau)
       \le C b(n)^2 n^2\ell_\tau^2
                         \sum_{k\ {\rm dyadic}\le16n}u_k/k .        \tag{9}
$$

证明中只在连通核 $C_\tau^+$ 上使用 $C_\tau^+\le G$。距冷却盒面 $O(\ell_\tau)$ 的层有 $O(n^2\ell_\tau)$ 个站，对更深平行层，(6) 按层数指数折扣。对任意根，以二幂 $k$ 分解位移；$k$ 壳与宽 $\ell_\tau$ 的一层相交至多 $Ck^2\min(k,\ell_\tau)$ 个站，$G$ 在壳上至多 $C u_k/k^3$。所以带指数权的磁行和至多 $C\ell_\tau\sum u_k/k$。外根的权求和再付 $Cn^2\ell_\tau$。常数吸收立方的六面及一格平移，得到 (9)。

在冷端相对于原端的熵中，(9) 的一腿上盖除以 $U^2$，至多

$$
          C_{\rho}K^2\Gamma_n
         \int_0^t z\,
         \min\left(1,\frac{1+L_{z/u_R}}{n}\right)^2\,dz .           \tag{10}
$$

这保留了冷却后活跃区只剩薄层时的平方节省。仅用锐长度判定空间剖面仍有实质限制。取可保证 $u_{\lfloor c_0 n\rfloor}\le u_R/4$ 的库仑中心，其中 $c_0$ 是固定充分小的常数；固定倍率协方差接近库仑即可验证。对于每个固定 $T$，原热窗刚性在 $0\le z\le T$ 给 $\chi_R(\beta_c-z/u_R)=(1-o(1))u_R$。若该处有 $L_{z/u_R}\le c_0 n/4$，则存在 $S\subset Q_{\lfloor c_0 n\rfloor}$、$\varphi\le1/2$，齐次 Simon–Lieb 求和会给 $\chi(\beta_c-z/u_R)\le 2u_{\lfloor c_0 n\rfloor}$。故在这条带中 $L_{z/u_R}\ge c n$。若选择 (7) 的见证足够深，使其长度低于这个固定分数，则 $t\to\infty$，(10) 右端的积分亦趋无穷。这是对所写上盖的限制。式 (1) 的连通扣除和 (3) 的冷端扣除都可能减低真实有向熵。[实际原两点热窗](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md)

空间上再减薄一个均匀降温层也须计算其本身的见证尺度。若宽 $w$ 的层依靠一个藏在 $Q_{Cw}$、阈值为 $1/2$ 的齐次见证来衰减，则 $\chi(\beta)\le2u_{\lceil Cw\rceil}$，而 $\chi(\beta)\ge1/(6\Delta)$。因此 $\Delta u_R(w/R)\gtrsim (w/R)u_R/u_{\lceil Cw\rceil}$。若该段的真实历史满足 $u_{\lceil Cw\rceil}/u_R\lesssim(w/R)^{1+\gamma}$，这个削薄后的一腿尺度至少为 $c(R/w)^\gamma$。两边的尺度条件都可由原两点检查。只用层体积减少来抵销温差，遗漏了这笔局部见证费用。

任意非均匀试验也可保留各点的传递。令 $S$ 为全部活动边的端点，$\mathscr A_a$ 为含实际降温量 $a_e$ 的对称邻接矩阵，$H_s=G_{D,K_s}^{\rm f}\mathscr A_a$。GHS 逐站给 $m'_s\le H_s m_s$，后者的乘法只读 $S$ 上的输入。记 $T_s$ 为有限矩阵方程 $T_s'=(H_s)_{SS}T_s$、$T_0=I$ 的解。所有矩阵非负，迭代积分给

$$
 m_{1,S}\le T_1 m_{0,S},\qquad
 f^T m_1\le f^T m_0+
       \int_0^1 f^T(H_s)_{\cdot S}\,T_s m_{0,S}\,ds\quad(f\ge0).   \tag{11}
$$

当试验能独立上盖冷端向量时，(11) 允许完全用同剖面的真实自由二点传播该上盖。对于上述内盒，(6) 给出可代入的空间权，代价带有 $b(n)$，因而需要 (5) 的相对比较或另一项独立的端点估计。用一个最大行和替换整个传播会失去层到核心的距离。

在 (8) 中尚未从原模型证明一份正比例中心的边界能量漂移与实际温差同时达标。式 (2) 给出了与正边界均值的平方有关但可独立测量的两个内部臂，(4) 已使纯自由热费小于原泡图量级。冷却的空间和温度分辨率都可以跨中心选择，结论所需的是同一批回返窗口上的联合上盖。
