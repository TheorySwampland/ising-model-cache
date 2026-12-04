# 磁振幅纪录附近的真实热壳

取三维最近邻单位耦合、精确临界、零场无限自由 Ising 态。令 $u_R=\sum_{Q_R}G$、$h_R=u_R/R^3$、$H_R=u_R/R^{3/2}$、$B_R=\sum_{Q_R}G^2$，$A_R=\max_{1\le s\le R}H_s$。固定 $e=\{0,e_1\}$，记 $C_{\rm b}(n)=\operatorname{Cov}(E_e,E_{e+n e_1})$、$\mathcal E_x=\sum_{y\sim x}\sigma_x\sigma_y$、$K(z)=\operatorname{Cov}(\mathcal E_0,\mathcal E_z)$。同时测一枚轴向键和同一方向的厚壳，令
$$
  W(n)^2=\min\left\{n^3 C_{\rm b}(n),
       \sum_{|z-ne_1|_\infty\le n/4}K(z)\right\}.
$$
存在固定 $c_0,c_1,c_2>0$，$c_1<1/10$，使全部大 $R$ 满足
$$
  \max_{\ c_0 R[H_R/(A_R B_R)]^{2/3}\le n\le c_1 R}W(n)^2
                  \ \ge\ c_2\frac{H_R^4}{A_R^2 B_R^2}.              \tag{1}
$$
在 $H_R\ge A_R/2$ 的振幅纪录附近，(1) 保证在同一个 $c R B_R^{-2/3}\le n\le c_1R$ 上，两种真实热量都至少为 $c H_R^2/B_R^2$。磁振幅在此段中可以反复升降。若全部大 $r$ 只知 $H_r\le C[\log(2+r)]^a$，$a\ge0$，则 $B_R\le C A_R^2\log(2+R)$，由 MMS 的 $q(r)\le C H_r/r^{3/2}$ 按壳求和即得。原磁振幅有无界纪录，因此
$$
    \limsup_{n\to\infty}[\log(2+n)]^{2a+2}W(n)^2>0 .                 \tag{2}
$$
这里对 $H$ 只作单侧假设。对每个纪录，(1) 允许两种热量中较小者随距离改变。两式约束原模型本身。[固定键的 Gram 表示及反射估计 (3)–(10)](critical-energy-correlation.md#从整个磁窗选出同侧的两个外端) · [原振幅的无界纪录 (5)](adaptive-bubble-doubling.md)

## 相邻的易感率环

置 $p_r=u_r^{-2}\operatorname{Cov}(E_e,M_{Q_r}^2)$。固定键热导给 $p_r\ge c/B_r$，单位 Gram 向量给 $p_r\le C$。同时，实际首次命中的逐键四次幂给 $p_r\le C(d_r/H_r^2)^{1/4}$，$d_r$ 采用有平台的固定宽光滑体窗。[深平台热导及首次命中上盖 (3)、(11)](critical-energy-correlation.md#让近端由它自己的热响应付费)

固定充分大的常数 $D$、$C_0$，置 $r_0=R$。$j\ge1$ 时取 $r_j$ 为 $u_r$ 首次达到 $D^{-j}u_R$ 的整数半径。只使用 $r_j$ 仍大的下标。由 MMS，$u_{r+1}/u_r\le 1+C/r$，故 $u_{r_j}/u_R\asymp D^{-j}$。令 $L_j=Q_{r_j}\setminus Q_{r_{j+1}}$、$n_j=\lfloor r_{j+2}/C_0\rfloor$。对任意 $k\ge1$，只要 $r_{k+1}\ge2C_0$ 且各易感率阈值已经达到，便有常数与 $k,R$ 无关的
$$
 p_R\le C_D\left[D^{-k}p_{r_k}+
       \sum_{j=0}^{k-1}D^{-j}\frac{W(n_j)}{n_j^{3/2}h_{r_j}}\right]. \tag{3}
$$

具体取 $\rho(x)=[G(0,x)+G(e_1,x)]/2$，在 $Q_r$ 内将它归一为 $\pi_r$。其总质量和 $u_r$ 一致可比。原单位向量 $v_x$ 满足 $\operatorname{Cov}(E_e,\sigma_x\sigma_y)=\rho(x)\rho(y)\|v_x-v_y\|^2$，故 $p_r$ 与 $\operatorname{Var}_{\pi_r}v$ 可比。以 $m_j$ 记 $L_j$ 上的条件均值。在 $Q_{r_j}$ 内，$L_j$ 和 $L_{j+1}$ 的 $\pi_{r_j}$ 质量分别至少为 $c$、$c/D$，两环都包含在六个 $H_\nu=\{x\in Q_{r_j}:x\cdot\nu\ge3n_j\}$ 的并集内。每对正交半空间的交区均有正常数质量，因为 $u_{C_0 n_j}\le u_{r_{j+2}}\le C D^{-2}u_{r_j}$。这里用 MMS 将半径 $l$ 的壳压到 $\lfloor l/12\rfloor$ 壳的指定八分体。沿交区比较条件均值，整个半空间并集的未归一方差至多为 $C$ 倍六笔半空间内的向量距离平方和。这些均是原 Gram 表示中的正热权。[六个半空间交区的质量与均值比较 (4)–(6)](critical-energy-correlation.md#从整个磁窗选出同侧的两个外端)

每笔半空间热权除以 $u_{r_j}^2$ 后至多为 $C\sqrt{C_{\rm b}(n_j)}/h_{r_j}$，由法距 $n_j$ 的坐标反射和两处固定小盒的方向比较给出。还可在同一距离改用整壳。记 $n=n_j$，将热键和半空间磁端同步平移 $x\in P=Q_{\lfloor n/16\rfloor}$，各磁端都由同一较宽同侧正源 $Y$ 支配。于是 $|P|$ 倍原热权至多为 $\operatorname{Cov}(\sum_{x\in P}\mathcal E_x,Y^2)$。关于镜面 $x\cdot\nu=n/2$ 反射，右端平方至多为 $C(r_j^3u_{r_j})^2\sum_{x,y\in P}K(\theta y-x)$。每个位移至多出现 $|P|$ 次，全部位移落在法向 $n\nu$ 的 $n/4$ 壳中。立方对称对六个方向给同一壳量。故写 $X_j=W(n_j)/(n_j^{3/2}h_{r_j})$，得到
$$
            \operatorname{Var}_{L_j}v+\|m_j-m_{j+1}\|^2\le C_D X_j.
$$
这里 $\operatorname{Var}_{L_j}$ 使用此环自己的条件概率。[真实空间反射及整壳计数 (7)–(8)](critical-energy-correlation.md#在固定法向距离同时反射热源和磁平方)

估 $p_R$ 时，以 $m_0$ 为统一中心。内核 $Q_{r_k}$ 相对 $m_k$ 的均方误差最多 $C p_{r_k}$，因为 $L_k$ 在内核中占固定比例。其余环使用刚证的方差和相邻均值差。对 $b_i=\|m_{i+1}-m_i\|$，有
$$
     \sum_{j=1}^k D^{-j}\left(\sum_{i<j}b_i\right)^2
              \le\left(\sum_{l\ge1}D^{-l/2}\right)^2
                                     \sum_{i=0}^{k-1}D^{-i}b_i^2 .
$$
这是对序列 $D^{-i/2}b_i$ 与 $D^{-l/2}\mathbf1_{l>0}$ 使用卷积的 $\ell^2$ 上盖。依各环的真实质量加权，立即得到 (3)。

由滑动红外界 $u_R/u_r\le C(R/r)^2$ 得 $H_{r_j}\ge cD^{-j/4}H_R$。又因 $u_{r_j}/u_{r_{j+2}}\asymp D^2$，有
$$
   \frac1{n_j^{3/2}h_{r_j}}\le C_D\frac{H_{r_{j+2}}}{H_{r_j}^2}
                      \le C_D D^{j/2}\frac{A_R}{H_R^2} .
$$
故 (3) 中各热壳求和只花 $\sum D^{-j/2}$。取 $k$ 为首次使 $D^{-k}\le\eta/B_R$ 的下标，$\eta>0$ 固定充分小。由 $p_{r_k}\le C$ 可将内核项吸收进 $p_R$ 的下盖。所有 $n_j$ 均至少为 $c r_{k+1}\ge c R[H_R/(A_R B_R)]^{2/3}$，最后用 $r_{k+1}/R=[(u_{r_{k+1}}/u_R)(H_R/H_{r_{k+1}})]^{2/3}$。所写内径等于 $c[u_R/(A_R B_R)]^{2/3}$，由 $u_R/B_R\gtrsim R^{3/5}$ 及红外界 $A_R\lesssim R^{1/2}$ 确实趋于无穷。这证明 (1)。[滑动红外定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6) · [原临界 $u_R/B_R$ 的无条件下盖](critical-energy-correlation.md#在固定法向距离同时反射热源和磁平方)

## 窄热窗中的原四点

给定 $1\ll s<R$、$u_s\le u_R/(2D)$，选择 $k$ 使 $r_k\le s<r_{k-1}$。此时 $u_{r_k}\asymp_D u_s$，热导各项非负给 $p_{r_k}\le C_D p_s$。记整数区间
$$
 I(s,R)=\left[c_3 R\left(\frac{u_sH_R}{u_RA_R}\right)^{2/3},
                                                \ c_1R\right]\cap\mathbb N.
$$
可选充分小的固定 $c_3>0$ 使全部 $n_j\in I(s,R)$，与 (1) 同样按 $r_{k+1}$ 求下界。于是 (3) 同时给出
$$
 \frac{c_4}{B_R}\le \frac{A_R}{H_R^2}\max_{n\in I(s,R)}W(n)
                       +\frac{u_s}{u_R}\left(\frac{d_s}{H_s^2}\right)^{1/4}.
                                                                         \tag{4}
$$
原四点可以由两点独立选半径。取 $s=s(R)$ 为 $u_s/\sqrt{H_s}=s^{3/4}\sqrt{u_s}$ 首次达到 $u_R/B_R$ 的整数半径。这个函数单调，每步相对增量 $O(1/s)$。因 $H_s\le C\sqrt{B_s}$、$B_R\to\infty$ 及 $u_R/B_R\to\infty$，必有 $s\to\infty$、$s<R$、$u_s/u_R\to0$。若一列 $R$ 在其两点指定的窗内满足
$$
                \max_{n\in I(s,R)}W(n)
                    \le \frac{c_4H_R^2}{2A_R B_R},                   \tag{5}
$$
则 (4) 直接强制对应原半径的 $d_s\ge c>0$，取得非高斯子列。

例如 $q(r)\asymp r^{-3/2}[\log(2+r)]^a$、$a>0$ 时，写 $g=\log(2+R)$。此时 $H_R\asymp A_R\asymp g^a$、$B_R\asymp g^{2a+1}$，两点选出的 $s\asymp R g^{-a-2/3}$；$I(s,R)$ 的下端也与 $s$ 同阶。因而只要在一列这样的短窗 $[c R g^{-a-2/3},c_1R]$ 内，$W(n)^2$ 一致为 $o(g^{-2a-2})$，原模型便有非高斯子列。无条件 (1) 的短窗从 $cR g^{-(4a+2)/3}$ 起，上述检验少读了一个 $g^{a/3}$ 的半径倍率，并允许在其它任意尺度上有大的实际热相关。这段热上盖在一般三维原模型中仍待确定。

在此正对数分支也可以改测 $A(x)=\sigma_x(\sigma_{x+e_1}-\sigma_{x+e_2})$。固定键方向的比较和横向奇反射谱给 $C_A(ne_3)\ge c g^{-4a/3} C_{\rm b}(n)^{5/3}$，所用 $n$ 与 $R$ 隔至多一个对数幂。故若在上述较窄的热窗内有
$$
       \max_{c R g^{-a-2/3}\le n\le c_1 R} n^5 C_A(ne_3)
                                      =o\big(g^{-(14a+10)/3}\big),   \tag{6}
$$
同样得到 $d_s\ge c>0$。这一列有限窗可以不相交。[同一站两枚正向键及热导数的反射谱 (8)–(9)](anisotropic-bond-channel.md#正向键的奇反射分量给出两幂的反向下盖)

## 真实正场温段中的标量热尾

在任一均匀 $h\ge0$ 取 $m=m_\beta(h)$，$\Gamma(z)=\operatorname{Cov}(\sigma_0,\sigma_z)$，$Q(r)=\Gamma(\lfloor c_5r\rfloor e_1)$，$c_5>0$ 固定充分小。这里 $h=0$ 时取对称自由态。写 $E_i(x)=\sigma_x(\sigma_{x+e_i}+\sigma_{x-e_i})/2$，$S=\sum_i E_i/3$，$D_{ij}=E_i-E_j$。在格点距离 $r=|z|_\infty\ge4$，有
$$
 \begin{aligned}
 |\operatorname{Cov}(D_{ij}(0),D_{kl}(z))|
                      &\le C r^{-2}[Q(r)^2+m^2Q(r)],\\
 |\operatorname{Cov}(S(0),D_{ij}(z))|
                      &\le C r^{-1}[Q(r)^2+m^2Q(r)].
 \end{aligned}                                                       \tag{7}
$$
在交换两坐标的镜面折叠中，相等符号的站带 $2h$ 场，反号站的场抵消，镜面留 $h$。正型子图带场的配分关于顶点集仍对数超模，由非负场 GKS 的混合增键与增场不等式得到。所以镜面上未截断磁腿与反号腿的折叠比较在本场保持。反号腿由磁两点差给出，可从每个两点减去同一个 $m^2$。法向正转移的二阶格差于是用中心化磁腿，付 $Cr^{-2}Q(r)$。镜面上原磁腿由 $C[Q(r)+m^2]$ 上盖。随后的三组镜面反射在均匀场同样有效，遂得 (7) 第一行。标量的反射自配对用正场真键的两腿比较，至少有一腿截断，故至多 $C[Q(r)^2+m^2Q(r)]$。与第一行的自配对作反射 Cauchy–Schwarz 即得第二行。[折叠与三方向反射 (4)–(6)](anisotropic-bond-channel.md#在面对角镜面同时折叠两个磁因子) · [同温正场真键上盖 (16)](critical-energy-correlation.md#一个无序温度的真实场控制两侧能量差)

沿 $e_1$ 测法距。在正场定义 $A^{>s}(X)=\sum_{|z_1|>s}\operatorname{Cov}(X(0),X(z))$。切向正键 $E_2^+(x)=\sigma_x\sigma_{x+e_2}$ 与 $E_2$ 的每一整层投影完全相同，因为切向平移在绝对可和的整层和中消去。若 $\beta\le\beta_c$ 且临界 $q$ 具上述正对数包络，则对 $s\ge2$，
$$
 |A^{>s}(E_2^+)-A^{>s}(S)|
          \le \frac{C_a}{s}\big([\log(2+s)]^{2a}+m^2\chi_{\beta,h}\big).
                                                                         \tag{8}
$$
事实上 $E_2-S$ 是有限个 $D_{ij}$ 的线性组合，(7) 将差的绝对值上盖于 $C\sum_{r>s}r[Q(r)^2+m^2Q(r)]$。第一项用 GHS 与零场增温比较得 $Q(r)\le q_c(c_5r)\le C r^{-3/2}[\log(2+r)]^a$。第二项由 $\sum_{r\ge1}r^2 Q(r)\le C\chi_{\beta,h}$ 得到，这使用了同温 MMS 及缩小固定倍率的三维格壳。

取磁割线试验的 $h=b/\sqrt{\operatorname{Var}_{c,0}F_R}$，$T=(\beta_c-\beta_w)u_R$。在 $m_\beta(h)/h\le K u_R$ 期间，$m^2\chi_{\beta,h}\le C_K H_R^2$，因为 $\chi_{\beta,h}\le m_\beta(h)/h$。只要 $T^2\ll s\ll R/T$ 且 $s\to\infty$，(8) 使
$$
 R^{3/2}\!\int_{\beta_w}^{\beta_{\mathrm{stop}}}
   \left|\sqrt{A^{>s}(E_2^+)}-\sqrt{A^{>s}(S)}\right|d\beta
                         \le C_K T/\sqrt{s}=o(1).                   \tag{9}
$$
其中 $\beta_{\mathrm{stop}}$ 是割线首次达到 $K u_R$ 的温度，若始终未达到则取 $\beta_c$。两项均为非负真键热尾。$T$ 至多为 $\log R$ 的固定幂，故有这样的 $s$。因而用每站的真实标量能量 $S$ 取代原正场检验中的切向热键，只付 (9) 的误差；整个短距离热容可以保留。所得远尾积分的有界性在一般三维仍开放。[正场热尾的停止时检验 (3)–(5)](field-thermal-shell.md#由临界两点选场和截止距离)
