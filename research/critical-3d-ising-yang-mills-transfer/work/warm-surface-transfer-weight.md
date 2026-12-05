# 无序侧自由壁与正壁在原磁谱顶的权重

取 $0<\beta<\beta_c$，$m=\xi_{\rm ax}(\beta)^{-1}$，$\rho=e^{-m}$。记 $A(j)=\sum_{y\in\Pi_j}G_\beta(0,y)$，其中 $\Pi_j=\mathbb Z^2\times\{j\}$。全格零横动量转移谱在 $\rho$ 的原子质量为 $Z=\lim_j \rho^{-j}A(j)\ge1$。在真自由半空间 $\mathbb H$ 的第零层 $\Pi$ 施匀面场 $t\ge0$，其余位点无场，设
$$
 T_t(j)=\sum_{y\in\Pi_j}\operatorname{Cov}^{\mathbb H}_{\beta,t\mathbf1_\Pi}
                    (\sigma_0,\sigma_y),\qquad T(j)=T_0(j).
$$
每个固定无序温度、每个固定有限 $t$，以下普通极限都存在
$$
 \gamma_\beta(t)=\lim_{j\to\infty}\frac{T_t(j)}{A(j)},\qquad
 \lim_{j\to\infty}\frac{p_\beta^{\rm pl}(j)}{A(j)}
                         =e^m\int_0^\beta\gamma_\beta(t)\,dt .        \tag{1}
$$
$p_\beta^{\rm pl}(j)$ 是零层全钉正后第 $j$ 层一站的磁化。$\gamma_\beta$ 非负非增，且 $e^{-m}/[\beta A(0)]\le\gamma_\beta(0)\le1$。两个边界振幅都可由全格同一个自旋的真实谱顶投影得到。另一项在 $a=\lceil\xi\rceil$ 有用的量为 $w_\beta=\inf_{j\ge0}e^{mj}T(j)/Z$。式 (1) 给 $w_\beta\le\gamma_\beta(0)$，二者的等号未在以下使用。[实际暖边界振幅的临界下盖 (6)–(8)](warm-arm-amplitude.md) · [原整层谱及半空间的 Simon–Lieb 比较 (5)–(6)](thermal-aperture-length.md)

## 将整张自由切口收到原格上的有限片

先在原全格只删 $((z,-1),(z,0))$ 中 $|z|_\infty\le L$ 的法向键，所得图记 $D_L$。其对应层和为 $T_L^{\rm cut}(j)$。再将片外法向键逐一撤去。逐键 Lebowitz 上盖为两种交叉磁腿之和，各腿都可升回全格。对远端所在的整张 $\Pi_j$ 求和，后腿恰为 $A(j)$ 或 $A(j+1)\le A(j)$。所以所有 $j\ge0$ 同时满足
$$
 0\le\frac{T_L^{\rm cut}(j)-T(j)}{A(j)}
 \le C\sum_{z:\,|z|_\infty>L}q_\beta(|z|_\infty),\qquad
 q_\beta(n)=G_\beta(ne_1).                                         \tag{2}
$$
对固定 $\beta$，右侧随 $L$ 趋零。若 $\beta\in[\beta_c/2,\beta_c)$、$a=\lceil\xi\rceil$ 足够大，$q_\beta(n)\le e^{-mn}$，故 $L=C_M a\log(2+a)$ 即给 $O_M(a^{-M})$。

对每个固定 $L$，插入局部偶因子 $D(\sigma)=\exp[-\beta\sum_{|z|\le L}\sigma_{z,-1}\sigma_{z,0}]$ 即能在未改格上实现 $D_L$。相应层和是把有限个局部奇观测 $D(\sigma)\sigma_0/\langle D\rangle$ 对远层的相关相加。对任一支撑在有限个过去层内的局部奇观测 $F$，有
$$
 \lim_{j\to\infty}\frac{\sum_{y\in\Pi_j}\langle F\sigma_y\rangle_\beta}{A(j)}
      =\frac{\langle [F],P_{\{\rho\}}[\sigma_0]\rangle_\perp}{Z}.  \tag{3}
$$
这里 $[F]$ 取在切向零动量的反射内积中，朝向选成 $\langle [F],Q^j[\sigma_0]\rangle_\perp=\sum_{y\in\Pi_j}\langle F\sigma_y\rangle$，$Q$ 为向时间内平移一层的自伴正收缩。可先把局部观测的全部切向平移在大方片求和、除以面积平方根，然后取反射内积的极限。每项固定的奇自旋积与另一奇积之间至少有一根跨区磁腿，Ising 的偶矩配对上界及亚临界指数衰减给切向绝对可和性。反射正性和一步层转移的正性传至该内积。$[\sigma_0]$ 的轴向谱支撑于 $[0,\rho]$，原子质量为 $Z$。由谱定理，$\rho^{-j}Q^j[\sigma_0]\to P_{\{\rho\}}[\sigma_0]$ 强收敛。此式只使用自旋向量的谱测度。

将 (3) 用于每个 $L$；(2) 对 $j$ 一致，遂得 (1) 在 $t=0$ 的极限。只切掉壁根正下方的一枚键，(3) 的比值可显式读为
$$
       \frac{1-\tanh(\beta)\,\rho}
                 {1-\tanh(\beta)\,G_\beta(e_3)}.
$$
这是对 $1-\tanh(\beta)\sigma_0\sigma_{-e_3}$ 展开，后一磁腿的层和为 $A(j+1)$。增加切口时这些首态矩逐项非增。所得极限保留从体磁源向真实自由壁根转移的一侧。

## 固定真面场时局域化同一个截断磁根

只在 $B_L=\Pi\cap Q_L$ 施场 $t$，仍在完整自由半空间测 $T_{t,L}(j)$。当 $0\le t\le\beta_c$，对 $a=\lceil\xi\rceil$ 足够大，有绝对常数 $b_0,C,C'$ 使
$$
 0\le\frac{T_{t,L}(j)-T_t(j)}{A(j)}
       \le C t(1+a)^{b_0} e^{-L/(C'a)}
       \qquad(j\ge0).                                               \tag{4}
$$
证明先在有限宿主进行。对壁根 $0$ 与远站 $y$，在零场两源加真空中记完整磁分量为 $K$。一般非负场有 $\Gamma_h(0,y)=G_{\mathbb H,\beta}(0,y)E\exp[-2\Phi_K(h)]$，其中 $\Phi_K$ 是全图与删 $K$ 余图的对数磁配分增量之差。固定 $K$ 后，对壁站 $w$ 的场导数满足
$$
 0\le\partial_{h_w}\Phi_K(h)\le
 {\bf1}_{w\in K}+\beta\sum_{u\in K}\sum_{z\sim u}G_\beta(w,z).
$$
若 $w\notin K$，先给定 $K$ 内全部原自旋；外部只新增与 $K$ 相邻的实单站场，每条跨边的场变化绝对值至多 $\beta$。沿这组可能带号的场积分，Ding–Song–Sun 将响应上盖为余图零场二点，再增域至全格。非负导数由非负原场下的 GKS 得到。[有场截断腿的零场删根式 (4)](film-surface-field.md) · [任意有号外场的截断两点比较](https://arxiv.org/abs/2107.09243)

只开 $B_L$ 之外的面场，用 $1-e^{-2v}\le2v$。完整根的一访恒等式为 $G_{\mathbb H}(0,y)\Pr(u\in K)=G_{\mathbb H}(0,u)G_{\mathbb H}(u,y)$。先对 $y\in\Pi_j$ 求和，再以全格上盖，得到 (4) 左侧至多
$$
 C t A(0)\sum_{w\in\Pi\setminus B_L}\sum_{u\in\mathbb H}
        G_\beta(0,u)e^{m u_3}
                 \sum_{z:\,|z-u|_1\le1}G_\beta(w,z).
$$
确实 $A(|j-u_3|)/A(j)\le A(0)e^{mu_3}$，由 $e^{-mj}\le A(j)\le A(0)e^{-mj}$。又 $G_\beta(x,y)\le e^{-m|x-y|_\infty}$，$A(0)\le C(1+a)^2$。在 $w_3=0$ 时，$|u|_\infty+|w-u|_\infty-u_3\ge(|w|_\infty+|u|_\infty)/4$。两个指数格和即给 (4)。同一论证对每个固定 $t>0$ 成立。有限图中先用全格的可和上盖后耗尽即可。

尚需把 $T_{t,L}$ 实现在 (3) 的局部观测中。在有限个 $B_L$ 站用强度 $t$ 的键接一枚自由鬼 $g$，条件于鬼为正还原正场。其截断两点准确为增广零场图的 $G(0,y)-G(0,g)G(g,y)$。先只在半宽 $L'>L$ 的界面片删法向键，这一增广及切口都是有限改动。对鬼号求和后，每一项的远层行和由 (3) 给出普通极限。继续删除 $L'$ 外的法向键，逐键 Lebowitz 仍可使用。为见误差对 $j$ 一致，含鬼全图中一枚局部端 $x=0,g$ 到片外远站 $w$ 的腿至多 $C_{L,t}\sum_{i\in B_L\cup\{0\}}G_\beta(i,w)$。两枚体端 $w,y$ 的腿至多
$$
 C_{L,t}\!\left[G_\beta(w,y)+
   \sum_{i,k\in B_L}G_\beta(w,i)G_\beta(k,y)\right].
$$
将有限枚鬼键按 $\tanh t$ 展开，分母至少一，对全格各个有限偶矩依次从 $w,y$ 的磁端作配对上盖即证；可取 $C_{L,t}\le \exp[C(1+|B_L|)\log(2+|B_L|)]$。因所有余切图都在该增广全图内，GKS 给同样上盖。局部的 $G(0,g)$ 自身的增域误差也以两条远腿指数求和。除以 $A(j)$，得到 $C_{L,t}(1+a)^{O(1)}e^{-(L'-L)/(Ca)}$ 型上盖，按需增大 $C_{L,t}$ 即可。

于是固定 $L,t$ 的补片极限先在 $L'\to\infty$ 成立，(4) 再给整面的 $\gamma_\beta(t)$。给定 $M$，可取 $L=C_M a\log(2+a)$、$L'=C'_M a^3[\log(2+a)]^3$，两次截断的绝对误差均为 $O_M(a^{-M})$，对 $0\le t\le\beta_c$ 和 $j$ 一致。这里两次截断的误差可以预定；(3) 在每个固定 $\beta,L,L'$ 上先送远层到无穷，未给其取极限速度。

逐层 GHS 给 $0\le T_t(j)/A(j)\le1$。硬正底层移开一格恰留下单键强度 $\beta$ 的面场，故 $p_\beta^{\rm pl}(j+1)=\int_0^\beta T_t(j)\,dt$。支配收敛给 (1)。单层位移的两侧比较对每个 $\beta\in[\beta_c/2,\beta_c)$ 使用原来的临界证明，所有局域常数一致有界，且 $\lim_j A(j+1)/A(j)=\rho$。遂有
$$
 \gamma_\beta(\beta)\asymp (1-\rho)\int_0^\beta\gamma_\beta(t)\,dt,
 \qquad \frac{\gamma_\beta(\beta)}{\gamma_\beta(0)}\le C(1-\rho).
                                                                         \tag{5}
$$
这将硬正壁的远层振幅夹在一个物理强度的面场截断磁腿的两侧。由立方全正外壁的六面比较和 $w_\beta\le\gamma_\beta(0)$，[暖振幅下盖 (6)](warm-arm-amplitude.md)特别强迫 $a^3\sqrt{h_a}\,Z\,\gamma_\beta(0)\gamma_\beta(\beta)\gtrsim \lambda^{-1/2}/[\log(e/\lambda)]^2$。均匀场端点 $\beta$ 与无场面在同一个原体顶态上定标。[两次正壁位移及固定强度的局部场传递 (1)](positive-wall-displacement.md)

## 真实质量倍增段中的反向上盖

以 $I_R=[\beta_R,\beta_{2R}]$ 记真实轴质量从 $1/R$ 降至 $1/(2R)$ 的温段，$\Delta\beta_R$ 是其宽度，$R$ 足够大。可在每个质量首次达到阈值时取端点。$m(\beta)$ 在紧无序温区绝对连续。令 $\lambda_R$ 一致上盖所有 $\lceil\xi\rceil\in[R,2R+1]$ 的原胞首零点份额，可取 $\lambda_R=C\sqrt{d_{C'R}}$，取一个覆盖这些胞的固定宽窗并使用固定倍径方差比较。记 $F_R=\lambda_R^{-1/2}/[\log(e/\lambda_R)]^2$，取 $\lambda_R\le1$。则有
$$
 \begin{split}
 F_R&\le C R^3\sqrt{h_R}\int_{I_R}
 b_\beta^\circ\,p_\beta^+(R)\min_{0\le j\le R}T_\beta(j)\,d\beta\\
 &\le C R^3\sqrt{h_R}\,\Delta\beta_R\,
                p_{\beta_{2R}}^+(R)T_{\beta_{2R}}(0).               \tag{6}
 \end{split}
$$
$b_\beta^\circ\in[0,1]$ 为正倾斜趋于真实极点时，两枚原近邻根的温度平均分离率。原零场热微分给 $-m'_\beta=(4+2\cosh m)Z_\beta b_\beta^\circ$ 于几乎处处。将 [暖振幅下盖 (6)](warm-arm-amplitude.md) 乘 $Z_\beta$，在下确界中试取 $l=R$、$0\le j\le R$，所得为 $F_R Z_\beta\le C R^2\sqrt{h_R}p_\beta^+(R)\min_{j\le R}T_\beta(j)$。乘 $b_\beta^\circ$ 后积 $I_R$ 并用 $\int_{I_R}(-m'_\beta)=1/(2R)$；第二行用剩余量的 GKS 温度单调性。这里 $T_\beta(j)$ 都指零面场。[原格磁极点处的真实温度导数 (3)–(5)](../../critical-3d-ising-free-tangent/work/massive-pole-weight.md)

具体地，按概率 $2R(-m'_\beta)d\beta$ 抽取实际温度，至少一半质量取样的温度，其 (6) 原目标积 $a^2\sqrt{h_a}(\inf_l e^{ml}p_\beta^+(l))w_\beta$ 不超过本页 (6) 第一行不含 $F_R$ 的右侧的一个固定倍数。这由相同的热微分、试取这两个深度和 Markov 不等式直接得到。若本页 (6) 任一上盖在一列 $R$ 有界，则原临界标度场有非高斯子列。这个判据使用同一质量区间内的原磁量；单独测得 $m_\beta\asymp R^{-1}$ 时，没有给出该区间的实际温宽。

## 谱顶保有暖磁量时自由壁深度的允许范围

记 $X_\beta=T_\beta(0)$，$u_a$ 是真临界体行和，$h_a=u_a/a^3$。在任何真实无序温列，假定 $\chi(\beta)\ge c_0 u_a$ 且其谱顶保有固定的易感率份额 $Z_\beta\coth(m/2)/\chi(\beta)\ge c_0$。再假定 $X_\beta\le C_0$ 以及临界两点横层历史满足 $\sum_{j\le a}(j+2)q_c(j)\le C_0u_a/a$。最后一项在 $q_c(r)\asymp r^{-3/2}\ell(r)$、$\ell$ 正慢变时成立。这些条件给
$$
 Z_\beta\asymp \frac{u_a}{a},\qquad
 w_\beta\asymp\frac{a}{u_a},\qquad
 a^2\sqrt{h_a}\left(\inf_l e^{ml}p_\beta^+(l)\right)w_\beta
           \asymp \frac{\inf_l e^{ml}p_\beta^+(l)}{\sqrt{h_a}} .     \tag{7}
$$
确实 $\chi(\beta)\le C u_a$；极点在 $\chi$ 内的贡献为 $Z_\beta\coth(m/2)$，遂得第一项。平面中半宽 $a$ 以内按切向壳求和，外尾用 $q_\beta(n)\le e^{-m(n-\lfloor a/2\rfloor)}q_c(\lfloor a/2\rfloor)$，故 $A(0)\le C u_a/a$。同一零场半空间的 Simon–Lieb 反切与在 $j=0$ 取值给
$$
                \frac{\rho}{\beta A(0)}\le w_\beta\le X_\beta/Z_\beta,
$$
从两方向即得 (7)。沿这些温度，自由壁深度优化所能省下的整个振幅已确定，独立需上盖的是有线饱和臂。宏观协方差弱收敛到单质量时，靠近谱顶的多枚质量也可聚成同一极限原子；(7) 用到的是每个实际温度在其精确谱顶的份额。一般情形可保留 (2)–(6) 的真实有限切口读数。[没有正则性要求的暖磁总量上盖 (1)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

## 有限横截面上两种边界权的乘积

固定一个连通有限横环面 $\Gamma$，$N=|\Gamma|$，在法向无限的原柱作对称转移。令 $Q$ 为除以 Perron 值的转移，$\Omega$ 为单位正基态，$v(\eta)=\exp[\beta\sum_{i\sim k\ {\rm 横}}\eta_i\eta_k/2]$ 为自由端向量，$\delta_+$ 为硬正端向量。记 $M=N^{-1/2}\sum_{i\in\Gamma}\sigma_i$，$\rho_\Gamma$ 为奇扇区的最大转移值。令 $U_\Gamma(j)$ 是上下端距 $j$ 的原有限膜中，只将上端全钉正时一枚下自由面站的磁化。此时有精确式
$$
 \lim_{j\to\infty}\rho_\Gamma^{-j} U_\Gamma(j)
  =
 \left(\lim_{j\to\infty}\rho_\Gamma^{-j}p_{\beta,\Gamma}^{\rm pl}(j)\right)
 \left(\lim_{j\to\infty}\frac{T_{\beta,\Gamma}(j)}{A_{\beta,\Gamma}(j)}\right).
                                                                         \tag{8}
$$
三个边界的实验分别是有限膜、从硬正端向内无限的半柱和从自由端向内无限的半柱，均在同一横截面。$A_\Gamma$ 在平稳无限柱中读取。

对称转移左右各乘 $v$，中间的逐格纵键矩阵在 Walsh 基底中对角且严格正。乘法算符 $v$ 在该基底的矩阵为非负；任意两个同奇偶度的格点子集之对称差可在连通横图以某组边的奇端实现，故其对应的矩阵元严格正。每个扇区分别有简单 Perron 顶态，奇顶态记 $s_1$，其所有奇 Walsh 系数严格为正。$M\Omega,Mv$ 与 $\delta_+$ 的奇部分均与之有正内积。直接展开
$$
 A_\Gamma(j)=\langle M\Omega,Q^j M\Omega\rangle,\qquad
 T_{\beta,\Gamma}(j)=\frac{\langle Mv,Q^j M\Omega\rangle}{\langle v,\Omega\rangle},
$$
$$
 p_{\beta,\Gamma}^{\rm pl}(j)
    =\frac{\langle\delta_+,Q^j M\Omega\rangle}
           {\sqrt N\langle\delta_+,\Omega\rangle},\qquad
 U_\Gamma(j)=\frac{\langle Mv,Q^j\delta_+\rangle}
                  {\sqrt N\langle v,Q^j\delta_+\rangle}.
$$
取首奇态后 $\langle s_1,M\Omega\rangle$ 在乘积中准确约去，即得 (8)。有限横截面时两种权可用同一真实硬正对自由膜测量。该式先固定 $\Gamma$ 取 $j\to\infty$；(1) 的无限横格结论另用局部切口逼近，因此均未交换这两个极限。要把有限膜式 (8) 独自用作无限原模型的上盖，仍要对其中的横宽和质量极限给一致控制。
