# 自由面磁通与领圈中的跨层占据

沿用[真实自由盒的镜面费用 (10)–(13)](magnetic-flux.md)和[原磁化率的半径平均 (6)–(8)](susceptibility-record.md)。以下的跨层估计适用于每个实际有限盒。它不要求窗口内的整数半径分别落在易感率记录上。

## 从一层磁腿投到一个表面方块

记 $D=\mathbb Z_{\ge0}\times\mathbb Z^2$ 为临界自由半空间，$H(z)=G_D((0,0),(0,z))$，$q(r)=G_c(re_1)$。对深度 $i\ge0$ 定义
$$
 A_i=\sum_{|z|_\infty\le 8(i+1)}q(|z|_\infty),\quad
 \Phi_i=\sum_{|z|_\infty\le i}G_D((i,0),(0,z)),\quad W_i=A_i/\Phi_i .
$$
$\Phi_0=1$，其余 $\Phi_i\ge c>0$ 来自半宽 $i$ 的临界自由立方体面磁通。在第 $i$ 层取边长 $i+1$ 的横向方形 $U$。 $P$ 是它在自由面上的投影再向四侧各扩 $i$ 格。对任一非负磁源 $v$，有
$$
                     G_D(v,U)\le C W_i\,G_D(v,P).                 \tag{1}
$$
这是磁腿行和的比较。设 $f(w)=G_D(w,P)$，在 $U$ 内 $f(w)\ge\Phi_i$。按 $2^a\Phi_i\le f<2^{a+1}\Phi_i$，$a\ge0$，将 $U$ 分为 $U_a$。令 $g(w)=G_D(v,w)$。平移不需要保持磁源 $v$。两访不等式给
$$
 (\sum_{U_a}gf)^2\le2G_D(v,P)\sum_{w,w'\in U_a} g(w)G_D(w,w')f(w')
                     \le4 G_D(v,P)A_i\sum_{U_a}gf .
$$
$A_i$ 上盖同层方块的行和，来自全格耦合单调及 MMS。消掉一份正和，再除以 $2^a\Phi_i$，对 $a$ 求和得到 (1)。对每个标记方块，此处支付几何级数，水平数增长不引入对数。有限图完全相同，将 $\Phi_i$ 换成该方块中 $G(w,P)$ 的实际下盖即可。[一访和两访的原换源公式](../../critical-3d-ising-lorentzian/work/interior-point-correlation.md#带两点源的中间访问) · [自由面磁通及原面磁腿的下界](../../critical-3d-ising-free-tangent/work/defect-plane-propagator.md)

记 $T_H(r,N)=\sum_{r\le |z|_\infty\le N}H(z)$，取实数端点时只在格点计数。以大小分别为 $j+1,i+1$ 的方块先后铺盖，(1) 给出对任意 $i,j\le m$、$C_0(m+1)\le r\le N$ 的实际半空间行估计
$$
 \sum_{r\le |z|_\infty\le N}G_D((i,0),(j,z))
       \le C W_iW_j T_H(r/2,2N).                                   \tag{2}
$$
先将第 $j$ 层内相交的方形全部投到表面。扩宽后的板有统一重叠数，横距只移动 $C(j+1)$。再将 $G_D((i,0),(0,z))$ 以半空间切向平移和交换两槽写为 $G_D((0,0),(i,-z))$，对 $i$ 层重做一次。选定大的绝对常数 $C_0$ 后，第二次扩宽仍留在右侧的壳内。也可只投一次。例如写 $\Psi_i(N)=\sum_{|z|_\infty\le N}G_D((i,0),(0,z))$，则对 $N\ge1$ 有
$$
       \Psi_i(N)\le C[\Phi_i+W_i T_H(i+1,C(N+i+1))].              \tag{3}
$$
在 $C_0(i+1)$ 内的面磁势总和至多 $C\Phi_i$。对此可逐个切向坐标以格站镜面把远点向原点收回，原侧两点减去像点关联等于条件于镜面后的平均非负协方差；两种格点奇偶性必要时以一格近邻 GKS 比较。余下的远壳只投一次，适当调整 $C_0$ 即使内半径至少为 $i+1$。$i=0$ 由 $H(0)=1$ 直接成立。

## 在原避孔通量中相对删去一整段浅层

在半宽 $n$ 的真实自由立方体 $S_n$ 中，令 $C_m$ 为至终端面的法向距离至多 $m$ 的全部格点，$0\le m\le n/4$。其内的最大二点行和 $D_{C_m}$ 满足
$$
 D_{C_m}\le C\Big[(m+1) A_r+
       (\max_{0\le i\le m}W_i)(\sum_{j=0}^m W_j)T_H(r/2,Cn)\Big],       \tag{4}
$$
其中取任一 $C_0(m+1)\le r\le Cn$，记 $A_r=A_{\lceil r\rceil}$。若 $r$ 已盖住横窗，仅第一项就足够。先用 GKS 放大到 $D$。将横距 $<r$ 的站逐层按全格二点与 MMS 计价，每层至多 $A_r$，其余用 (2)。也有 $D_{C_m}\le C(\max_{i\le m}W_i)(\sum_{j\le m}W_j)\sum_{|z|\le Cn}H(z)$，由两次铺盖全盘得到。

设 $p=p_*\in[6/5,3/2]$。每个 $\eta>0$ 都有 $A_i\le C_\eta(1+i)^{2-p+\eta}$。因此在真实 $s_H=\sum_zH(z)<\infty$ 分支，只要 $h\gtrsim L^\delta$，任取
$$
                        \kappa<\frac{\delta p}{5-2p},                  \tag{5}
$$
就可在[相对传输 (10)](magnetic-flux.md#中央面平均通量的相对误差)里**同时**剔除全横窗 $m=\lfloor n^\kappa\rfloor$ 层。这里仍取 $m\le n/4$。具体地 $D_{C_m}\le C_\eta s_H(1+m)^{5-2p+2\eta}$，而骨架在预定集合的高概率占时上盖为 $C_M D_{C_m}\log n$，坏事件的未归一磁权为 $O_M(n^{-M})$。乘 $\ell(h)\lesssim q(2h)$ 后为 $o(1)$，条件披露便只花 $e^{-o(1)}$。因 $D_R(h)=h\chi_R/R^2\ge R^{-2}$，在同一组 $n\in I_L$ 上的加性余项相对阈值也消失。$p=3/2,\delta=2/5$ 时可剔任何 $\kappa<3/10$；此前同一分支为 $\kappa<3/25$。全套上盖亦可用于次临界盒的剔除，其行和、孔率由此处的精确临界量支付。

(4) 容许使用表面测量的更细余量。例如若大 $i$ 上 $\Phi_i\ge i^{f-o(1)}$、$T_H(i,\infty)\le i^{-s+o(1)}$，其中 $f,s\ge0$，则选 $r=C_0(m+1)$ 和 $f\le2-p$，可将 (5) 的分母换为 $\max\{3-p,5-2p-2f-s\}$。当 $p=3/2$ 且 $2f+s=1/2$ 时，整片浅层可与原随机端点球一样取任意 $\kappa<2/5$。该额外假设并非已知的表面幂律。[自由面长腿的必要供给 (1)](../../critical-3d-ising-free-tangent/work/defect-plane-propagator.md#横向分离的自由面二点下界)在其记录上给 $\Phi_i^2\lesssim (\chi_i/i)T_H(ci,Ci)$，故两类面的幂不能按独立余量任意选取。$s_H=\infty$ 时仍可在 (4) 只使用 $T_H(r/2,Cn)$，不作无限尾比较。

## 单层占据与所有半径的相对阈值

置 $g_n(w)=G_{S_n}(0,w)$、$s_n^\circ(w)=G_{S_n}(w,F_n^\circ)$。对 $1\le i\le n/4$，令 $b_{n,i}$ 为中央半宽横窗的所有第 $i$ 层站 $w$ 到自身正下方半宽 $i$ 面方形的**有限盒磁通最小值**，$b_{n,0}=1$。有 $b_{n,i}\ge Z_i\ge c$，这里 $Z_i$ 是半宽 $i$ 的自由小立方完整单面磁通。中央站对应的小立方都嵌在 $S_n$ 内。横向逐坐标反射将整层的 $g_n$ 和上盖于其中央半窗的常数倍。在该窗应用有限图的 (1)，扩宽面板全部在物理端面内且重叠有界，$G_{S_n}(0,F_n)\le C Z_n^\circ$。因此
$$
 \frac{\sum_{w:\,n-w_1=i}g_n(w)}{Z_n^\circ}\le C A_i/b_{n,i},\qquad
 \frac{\sum_{w:\,n-w_1=i}g_n(w)s_n^\circ(w)}{Z_n^\circ}
                   \le C (A_i/b_{n,i})\Psi_i(Cn).                     \tag{6}
$$
第二式只将端口槽放大至真实自由半空间。$i=0$ 时同样成立。端点掩码删去的所有非负项可继续舍去；若第 $i$ 层已由 (4) 整片剔除，后续费用在这层为零。[中央横窗反射与 $Z_n^\circ$ 比较](magnetic-flux.md#以终端面自身的占时控制薄层)

在 $i^2q(\lfloor cn\rfloor)=o(\Phi_i)$ 的区间还可用 $b_{n,i}\ge(1-o(1))\Phi_i$。给出这个有限盒比较的细节。把 $S_n$ 以终端面为底放进 $D$。中央站 $w$ 和它下方半宽 $i\le n/4$ 的每个面站 $z$ 与新剪下的其余五面都有切向或法向 $\ge cn$ 的裕量。自由边界骨架的镜像比较给
$$
  0\le G_D(w,z)-G_{S_n}(w,z)\le \sum_{a=1}^5 G_c(z-w^{(a)})
                                    \le C q(\lfloor cn\rfloor).      \tag{7}
$$
具体地，从表面 $z$ 起始，将逃出 $S_n$ 的骨架按首达这五面之一的前缀分解，真自由面不计在停止集内。沿横侧面反射时 $D$ 本身对称，前缀删除的键在近侧；沿与真面相对的底面反射时，$D$ 相对于全格缺失的所有键也在同一近侧。对每段余图，近侧被删键的镜像比较给端点换为 $w^{(a)}$ 后磁腿只增，按首达前缀重新相加再放大至全格即得 (7)。这使用原论文证明中逐面的缺键比较，维数和近远幂律在该步均未使用。[Camia–Jiang–Newman，命题 2 与式 (38)–(58)](https://arxiv.org/html/2011.02814#S3) 对 $O((i+1)^2)$ 枚面站求和，给上述 $b_{n,i}$ 比较。因而对 $i\le n^{p/2-\eta}$、任一固定 $\eta>0$，在同窗充分大的全部 $n$ 上，(6) 的第二项和 (3) 给
$$
  \mathbb E L_i^\circ\le C\,[A_i+W_i^2 T_H(i+1,C'n)] .              \tag{8}
$$
这里 $L_i^\circ$ 是按中央面源与独立真空的并图源分量站数。近投影与相距多层宽的横向端口分别由右端两项支付。

对任意同窗镜距，在首端费用与已剔除部分之外，还可直接给剩余两点指数一个上盖。设 $m_n$ 为实际已整片剔除的最浅深度，未剔时取 $-1$，置
$$
 \mathcal A_{n,h}=
 \sum_{m_n<i\le n/4}\ell(h+i)\frac{A_i\Psi_i(Cn)}{b_{n,i}}
 +\frac{\ell(h+\lfloor n/4\rfloor)\chi_n}{Z_n^\circ}
             \max_{n/4<i\le2n}\Psi_i(Cn).
$$
对 $i>n/4$ 仅将 $s_n^\circ$ 上盖于半空间磁势，全部 $g_n$ 和由 $\chi_n$ 支付。故 $E^{\rm rem}_{n,h}\le C\mathcal A_{n,h}$。小深度段也可用 (8) 替换，有限 $\Psi_i(Cn)$ 可改用同盒同层的 $\max s_n^\circ(w)$。由[原通量的坏窗费用 (13)](magnetic-flux.md#两个指数端点的真实坏窗)，任何真坏起点必须满足
$$
 \frac1{|I_L|}\sum_{n\in I_L}
    \left[C\mathcal A_{n,h}-\log\frac{Z_n^\circ}{h\chi_R/R^2}\right]
               \ge -\log\theta_{K,e}-o(1).                           \tag{9}
$$
(9) 保留同一窗中每个实际 $b_{n,i},Z_n^\circ$ 及真实 $n$，可对某些半径低费用而其他半径费用偏大时直接使用更强的原指数平均 $|I_L|^{-1}\sum_n Z_n^\circ\exp[-C\mathcal A_{n,h}]$。它若在足够比例的起点高于 $(\theta_{K,e}+c)h\chi_R/R^2$，便能进入[两点增长的前缀判据 (4)](susceptibility-record.md)。

## 混合表面磁化率与临界泡图

令 $B_n=\sum_{Q_n}G_c^2$，$M_n=\max_{0\le i\le2n}\Psi_i(Cn)$，常数 $C$ 取足以盖住上文所用的原面窗。取固定 $h=1$ 并保留所有层，无须剔除。由 (6) 有 $E_{n,1}^\circ\le C M_n B_{Cn}$。确实，$\ell(i+1)\le C q(i+1)$，且
$$
         \sum_{i\le n}q(i+1)A_i\le C B_{Cn},\qquad
                         q(\lfloor n/4\rfloor)\chi_n\le C B_{Cn}.
$$
第一式来自离散 Hardy 的 $\ell^2$ 界：置 $a_j=(j+1)q(j)$，则 $A_i\le C\sum_{j\le8(i+1)}a_j$，对 $a_i$ 与 $(i+1)^{-1}\sum_{j\le8(i+1)}a_j$ 作 Cauchy–Schwarz。$\sum_{j\le Cn}a_j^2\le C B_{C'n}$ 由 MMS 内接壳与固定倍率换元。第二式用 $\chi_n\le C n^{3/2}\sqrt{B_n}$ 及 $q(\lfloor n/4\rfloor)\le C n^{-3/2}\sqrt{B_n}$。这些估计不要求正则变化或二幂历史。

中央面通量不超过同面完整通量，临界锐性又给 $Z_n^\circ\ge c$，于是由[移动镜面上盖 (1)](magnetic-flux.md#独立移动真空镜面)与 Jensen 有
$$
       C M_n B_{Cn}\ge\log\frac{c}{n q(\lfloor n/2\rfloor)} .         \tag{10}
$$
在 $p>1$ 分支，右端至少是 $(p-1-o(1))\log n$。这个最粗的全泡图预算仅用于核对尺度。原模型已经有 $B_n\gtrsim\log n$，正则平方端点 $q(n)\asymp n^{-3/2}L(n)$ 时，DCP 原式 (1.19) 本身即要求 $L(n)\gtrsim1$。因而用 $M_n$ 和全部历史替换 (8)–(9)，会丢掉能区分剩余端口的信息。[原泡图的历史下界](../../critical-3d-ising-lorentzian/work/bubble-weighted-intersection.md) · [Duminil-Copin–Panis，式 (1.19)](https://arxiv.org/html/2404.05700v2#S1.SS2)

## 在随机面终点以外再剔除一个横向区域

设真实临界自由面满足统一包络 $H(z)\le (1+|z|_\infty)^{-(4-p)+o(1)}$，即每个任意小的固定幂损失都允许常数。此处 $p\in[6/5,3/2]$ 是同一个体慢幂。此前的自由面传播使更快的严格统一幂衰减不可能；本节处理达到这条必要门槛的分支。此时对所有 $i\le2n$、所有实际半径有 $\Psi_i(Cn)\le n^{o(1)}$，特别 $Z_n^\circ\le n^{o(1)}$。事实上若 $|z|_\infty=r>0$，沿横向差值最大的一轴取中垂镜面，反射正性给
$$
  G_D((i,0),(0,z))^2\le H(r,0)G_c(re_1)\le (1+r)^{-4+o(1)}.
$$
在二维盘求和得所述界，与深度 $i$ 无关。另有 $T_H(r,Cn)\le r^{-(2-p)+o(1)}$，因为 $4-p>2$。

取固定 $\lambda>0$，$b=(5-3p)/(2-p)\ge1$。对实际随机终端 $x$，记 $V_{n,x}$ 为满足下式的全部站，$i=n-w_1$ 是其深度，$x_\parallel,w_\parallel$ 为横坐标：
$$
          |w_\parallel-x_\parallel|_\infty>
                        r_i:=n^\lambda(1+i)^b.                      \tag{11}
$$
当 $r_i\ge2n$ 时这层没有要剔除的站。对余下的层，充分大的 $n$ 都有 $i<n/4$ 且 $r_i\ge C_0(i+1)$。在给定 $w$ 的端口槽只保留横距 $>r_i$ 的 $x$。单次铺盖 (1) 将该槽的磁势上盖为 $C W_i T_H(r_i/2,Cn)$。结合 (6) 的第一式，使骨架加上独立真空，并对独立镜面逐点用并集上界，得到未归一费用
$$
\begin{aligned}
 Z_n^\circ P_n^\circ(\gamma\cap B_h\cap V_{n,x}\ne\varnothing)
 &\le C Z_n^\circ\sum_{r_i<2n}q(2(h+i))
                 (A_i/b_{n,i})W_i T_H(r_i/2,Cn)\\
 &\le n^{-\lambda(2-p)+o(1)} .
\end{aligned}                                                       \tag{12}
$$
末步只用锐性 $b_{n,i},\Phi_i\ge c$、$q(2(h+i))\le C_\epsilon(1+i)^{-p+\epsilon}$。除去 $n^{-\lambda(2-p)}$ 后各层的幂为 $4-3p-b(2-p)=-1$；深度和的对数以及任意小的幂损失均计入 $n^{o(1)}$。温度如换成不高于 $\beta_c$ 的整窗共同值，可对 (12) 第一行放弃次临界的归一化，未归一的每一对 $g_n(w)G_{S_n}(w,x)$、孔的一点率均由精确临界模型上盖，因此同一绝对费用仍有效。

在原有剔除之后再去除 $V_{n,x}$，只可能增加存活通量；增加量由 (12) 上盖，半径平均后至多 $L^{-\lambda(2-p)+o(1)}$。只要 $D_R(h)$ 比它大一个固定幂，(10) 的原相对精度仍在。特别 $p=3/2$ 且 $h\asymp L^{2/5}$ 时 $D_R(h)=R^{-1/10+o(1)}$，可用任意 $\lambda>1/5$。在同一批坏窗里，除了[原来已经舍去的两端](magnetic-flux.md#两个指数端点的真实坏窗)，整个横窗中 $i\le n^{2/5-\epsilon}$ 的站可由 (4) 剔除，更深处的余部还可要求
$$
                |w_\parallel-x_\parallel|_\infty\le n^\lambda(1+i).
$$
例如 $0<\epsilon<1/10$ 时，所有 $i\le n^{7/10}$、横距至少 $n^{19/20}$ 的站均可同时舍去（取 $1/5<\lambda<1/4$）。这个几何剔除可上达大于镜距的深度，且没有对多个 $n$ 的有利事件作交集。在该表面分支，剩余的未决门槛仍是 (9) 在上述收紧区域中的原通量能否反转足够多同窗的低增长比例。
