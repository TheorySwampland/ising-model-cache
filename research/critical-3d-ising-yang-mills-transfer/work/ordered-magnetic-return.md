# 有序纯相在原临界磁化窗内必须保留的截断响应

令 $c=\beta_c$，$\beta_o=c+\delta$，$\delta>0$。记有序正相的自发磁化为 $m$，其零场截断两点、易感率和轴向指数长度为 $G_o^{\rm T}(x)$、$\chi_+$、$\xi_+$。有序零场无限自由态是正负纯相的等权混合，故 $G_o^{\rm T}(x)=G_{\beta_o}^{\rm f}(0,x)-m^2$，并且 $\chi_+,\xi_+$ 在每个 $\delta>0$ 有限。写 $u_L=\sum_{Q_L}G_c$，$h_L=u_L/L^3$，$J_L=u_L^2/L^3$。$d_L$ 为原临界零场同一固定光滑非负宽窗、用其自身方差归一的负四阶累积量。以下的物理温度、场和半径均在三维最近邻单位耦合格上选取。[有序侧的原判据 (16)–(21)](thermal-field-amplitude.md#从低温有序侧的自发磁化接回临界窗) · [平移不变相分解](https://arxiv.org/abs/math/0409079) · [纯相截断关联的指数衰减](https://arxiv.org/abs/1808.00439)

## 一枚纯相在每个距离缺了多少临界磁权

对所有 $\beta_o>c$、所有 $L\ge1$ 有
$$
   \sum_{x\in Q_L}[G_c(0,x)-G_o^{\rm T}(x)]_+
       \le C_f u_L\left(d_L\,\frac{m^2}{h_L}\right)^{1/3}.            \tag{1}
$$
因此若选 $s$ 使 $h_s\asymp m^2$，某个固定正比例的临界磁权在 $Q_s$ 中从有序纯相的截断二点消失，就直接有原临界非高斯子列。这样的 $s$ 总可由 $h_{2^j}$ 的首次越阈值取到，一步向下的比值不小于 $1/8$。

固定有限非负磁源 $X=\sum a_x\sigma_x,\ Y=\sum b_x\sigma_x$，$W_X=\sum a_x$。只在 $Y$ 开场 $t\ge0$。临界混合 Lee–Yang 的三次下盖与正相的 GKS、GHS 给
$$
 tG_c(X,Y)-\frac{t^3}6D_c(X,Y,Y,Y)
       \le E_{c,tb}X \le E^+_{\beta_o,tb}X
       \le mW_X+tG_o^{\rm T}(X,Y).
$$
中间的比较可先给全图一枚严格正的均匀背景场，再增耦并撤去背景；有限的源留在原位。把正相最后一项的局部场从零积至 $t$，GHS 使其导数至多为起始正相截断二点。优化 $t$ 得
$$
 [G_c(X,Y)-G_o^{\rm T}(X,Y)]_+^3
        \le \tfrac98 m^2 W_X^2 D_c(X,Y,Y,Y).                         \tag{2}
$$
取 $X=\sigma_0$，$0\le b\le\mathbf1_{Q_L}$。将 $X,Y$ 一同平移 $Q_L$ 中的每个格距，在每个平移处用一枚固定宽包络上盖其后三槽，然后对首槽求和。原四点逐坐标非负，包络由有限枚原宽窗的平移借四槽 Hölder 覆盖，于是 $D_c(\sigma_0,Y,Y,Y)\le C d_L L^3u_L^2$。令 $b$ 取 $Q_L$ 中正差的指示，便得 (1)。此处和中允许逐站选正差。[混合正实场下盖 MR2–MR3](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md) · [单个尖端的共同平移估计](cold-magnetic-phase-space.md#在振幅新高的单个半径定位边界簇)

这同样给一项只读一个有序温度的热力学检验。令 $x=3m/2<1$，$H_\beta(x)$ 为真实等温线上达到磁化 $x$ 的场。单侧 GHS 与增耦给 $H_c(x)\ge H_{\beta_o}(x)\ge(x-m)/\chi_+$，故
$$
 K(H_c(x))=\frac{x^3}{H_c(x)}\le\tfrac{27}{4}m^2\chi_+ .
$$
在这个场按临界割线匹配零场半径，即有 $d_R\gtrsim J_R/(m^2\chi_+)$。还可以完全用 $\chi_+$ 选半径。取 $R$ 为 $V_R/(8W_R)\ge 2\chi_+$ 的首个二幂半径，此时 $u_R\asymp \chi_+$。在 $t=m/\chi_+$ 有 $m_c(t)\le m_{\beta_o}(t)\le2m$，故临界原窗在真实 $t$ 场的割线磁响应至多 $V_R/8$。由同窗的真实零点展开，对任意合计承担不超过方差一半的零点指标集 $I$ 有
$$
 3\sum_{j\notin I}p_j^2\ \ge\
        \frac{c_f}{V_Rt^2}\ \asymp_f\
        \frac{J_R}{m^2\chi_+},\qquad
 p_j=\frac{2}{V_Ry_j(R)^2}.                                          \tag{3}
$$
事实上 $y_j(R)\ge t$ 的项仍保留至少半数的原方差份额，因此这批项总方差至多 $1/4$。在 $I$ 外且 $y_j(R)<t$ 仍有至少 $1/4$ 的方差，各该 $p_j$ 又大于 $2/(V_R t^2)$。趋近 $c$ 时 $\chi_+\to\infty$，由 $\chi_+\ge[m_c(t)-m]/t$ 先固定 $t>0$ 再令 $t\downarrow0$。所以 (3) 把任何这样一列有序温度送往无穷远的原半径。若 $q_c(r)\asymp r^{-3/2}(\log r)^\alpha$、$\alpha>0$，一列有 $m^2\chi_+\lesssim(\log(1/\delta))^{2\alpha}$ 的温度已给非高斯子列。这里在端点 $m=\delta^{1/2+o(1)}$，且 $m^2\chi_+\ge c$ 由均匀场的平均场下盖与上式给出，足以保证在待检验的温度上 $\log R\asymp\log(1/\delta)$。[同窗磁量与余谱 (8b)](thermal-field-amplitude.md#在等温线记录上逐枚剔除承担四阶的零点) · [有序侧的幂次 (18)](thermal-field-amplitude.md#从低温有序侧的自发磁化接回临界窗)

## 已经扣去自发磁化的大距离磁腿

以下假定仍开放的双侧包络
$$
        G_c(0,re_1)\asymp r^{-3/2}(\log r)^\alpha,\qquad \alpha>0.    \tag{4}
$$
不要求两点与该包络的比收敛。按上节取 $h_s\asymp m^2$。可选择一个 $L\asymp s d_s^{-2/9}$，在所有充分小的温差均有
$$
 \sum_{L/2<|x|_\infty\le L}G_o^{\rm T}(x)\ge c_\alpha u_L,\qquad
 u_L\asymp u_s d_s^{-1/3},\qquad
 \chi_+\ \ge\ c_\alpha u_s d_s^{-1/3}
           \exp\!\left(\frac{c_\alpha s d_s^{-2/9}}{\xi_+}\right).
                                                                         \tag{5}
$$
为证，临界四槽覆盖、$V_t\asymp t^3u_t$ 给 $d_{A s}\le C A^3d_s$ 对 $1\le A\le(\log s)^{O(1)}$ 成立。原反泡下盖 $d_s\gtrsim J_s/B_s\gtrsim1/\log s$，故可取 $A=c_1d_s^{-2/9}$，$c_1$ 先固定充分小。在 $A\ge1$ 时，$h_s/h_{As}\asymp A^{3/2}$，由 (1) 在 $L=\lfloor As\rfloor$ 的正差总和至多 $C u_L (A^{9/2}d_s)^{1/3}$。在此真环有至少 $c_2 u_L$ 的临界磁量，取 $c_1$ 使误差小于它的一半。若 $d_s$ 有固定正下界，可改取 $L=c_3s$，$c_3>0$ 充分小使环内 $G_c\ge2m^2$。此时 $G_o^{\rm T}\ge G_c-m^2$ 已足够。可调固定常数使两处估计覆盖所有 $s$。[原反泡下盖 (2)](bubble-four-point-bound.md)

减去轴向正转移测度在 $1$ 处质量 $m^2$ 的原子后，$q_o^{\rm T}(n)=G_o^{\rm T}(ne_1)$ 仍是非负测度的矩。其谱支撑上端是 $e^{-1/\xi_+}$。MMS 从未截断两点两侧同时减 $m^2$ 后仍适用。在距离大于 $L/2$ 的格壳用 $q_o^{\rm T}(n)\le e^{-\lfloor n/2\rfloor/\xi_+}q_o^{\rm T}(\lceil n/2\rceil)$，较短一腿的全部壳和按另侧 MMS 由 $C\chi_+$ 支付，故该尾至多 $C e^{-c L/\xi_+}\chi_+$。与刚才的真环结合得 (5)。其每个站的截断磁权等于正相 Edwards–Sokal 图中两项之和，
$$
 \Pr(0\leftrightarrow x,\ |C_0|<\infty)+
 \operatorname{Cov}\big(\mathbf1_{\{0\leftrightarrow\infty\}},
                        \mathbf1_{\{x\leftrightarrow\infty\}}\big).
$$
两项均非负，因此 (5) 由远处的有限簇连通与无限簇密度波动支付，均匀自发磁化造成的常数已精确扣去。[轴向正转移及格点两侧比较](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md#不需要指数的长度比较)

有序长度还有一个不含 $\chi_+$ 的下界，
$$
             \xi_+\ \ge\
     \frac{c_\alpha s\,d_s^{-2/9}}{1+\log\log s}.                    \tag{6}
$$
取 $\lambda>4\alpha/3$，$l=\lfloor s/(\log s)^\lambda\rfloor$。尖锐性给 $\delta\le C m^2$，故 $\delta u_l\le C(\log s)^{2\alpha-3\lambda/2}=o(1)$。先在 $D=Q_{4l}$ 的普通自由盒内把临界键加强到 $\beta_o$。对于 $z,w\in D$，
$$
   \sum_{\substack{v,v'\in D\\v\sim v'}}G_c(z,v)G_c(v',w)
          \le C_\alpha u_l G_c(z,w).
$$
在每项总有一腿格距至少 $(|z-w|_\infty-1)/2$，其磁权由 (4) 和双侧 MMS 上盖于 $C G_c(z,w)$，另一腿的和至多 $C u_l$。因此局部增键的正预解级数逐项求和给 $G_{D,\beta_o}^{\rm f}(z,w)\le C G_c(z,w)$。所用正预解含整个自由宿主的近邻加键矩阵。[有限增键的原二点输运](positive-coupling-transport.md#有限图的四阶输运)

在 $D$ 的外层自旋固定为正。写 $m_t(v)$ 为内键处于 $c+t$ 的磁化，$t\in[0,\delta]$。取 $\gamma=9\alpha/2+2$，$w(k)=(1+k)^{-3/4}[\log(2+k)]^\gamma$，$k(v)$ 为到固定层的格距。临界普通加边界上盖给 $m_0(v)\le Cw(k(v))$。GHS 与刚证的自由两点上盖给 $\partial_t m_t(v)\le C \sum_{z\sim z'\in D}G_c(v,z)m_t(z')$；固定站对应的源项仍保留，固定站自身的导数为零。此正核的行和至多 $C u_l$，在 $w(k(\cdot))$ 上的全部行又至多为 $C u_l w(l)$。后一个上盖可按距 $v$ 的二幂壳证明：任一边长 $n\le C l$ 的盒与每个指定边距层只交 $O(n^2)$ 站，且只交 $O(n)$ 个相邻距离的层，因此 $w$ 在该盒的总和至多 $C n^{9/4}[\log(2+n)]^\gamma$。乘临界壳上盖 $C n^{-3/2}\log^\alpha(2+n)$ 再求和，得到 $C l^{3/4}\log^{\alpha+\gamma}(2+l)$。迭代正热微分给 $m_\delta(v)\le C[w(k(v))+\delta u_l w(l)e^{C\delta u_l}]$。因而 $0,le_1$ 的正边界磁化均至多 $Cw(l)$。[普通临界正壁中心上盖 (1)](boundary-marginal.md)

在齐次有序自由态将 $D$ 外层固定为正，GKS 使两点增大。盒内的截断部分由 GHS 受自由二点上盖，遂有 $q_o^{\rm T}(l)\le C[h_l+w(l)^2]\le C h_l(\log l)^{8\alpha+4}$。另一方面 (5) 的环磁量及 MMS 给 $q_o^{\rm T}(\lfloor L/2\rfloor)\ge c h_L$。$L/l$ 至多是 $\log s$ 的固定次幂，且 $L/l\to\infty$。将两式代入轴向指数长度的不等式 $q_o^{\rm T}(\lfloor L/2\rfloor)\le q_o^{\rm T}(l)\exp[-(\lfloor L/2\rfloor-l)/\xi_+]$，即证 (6)。

例如若一列实际有序温度在上述原半径有 $d_s\lesssim(\log s)^{-\zeta}$、$\zeta>0$，则 $\xi_+/s\gtrsim(\log s)^{2\zeta/9}/(1+\log\log s)$。这排除了该列 $\xi_+=O(s)$ 的有序热历程。更一般地，若原模型在无界列上有 $\xi_+\le C s/(1+\log\log s)$，(6) 已直接给同列常数四阶缺口。全高斯的正对数幂端点仍可能有足够长的有序截断磁腿。
