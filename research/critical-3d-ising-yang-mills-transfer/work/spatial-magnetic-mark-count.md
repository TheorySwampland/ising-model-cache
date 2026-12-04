# 真实场的全部磁根与独立磁根族

在有限零场铁磁图 $H$ 固定一枚非负磁窗 $f$，令 $V=G(f,f)>0$、$d=-\kappa_4(M_f)/V^2$。一份普通本色根先按 $f_a f_bG(a,b)/V$ 取两端，再抽一份 $ab$ 整数电流，只保留两端所在的完整本色分量。两个重合的标签仍附在所在分量。以下试验用普通根的整套内部整数及物理端点。

## 单份有场图的精确总变差

令 $N$ 服从均值 $\lambda=t^2V/2$ 的 Poisson 律，独立抽取 $N$ 枚普通本色根，记无序记录的律为 $\Pi_\lambda$。真实试验取一份 $tf$ 场电流，移去场端及所有场键，保留每枚带标物理分量、它的全部内部整数和所有场标的物理站，记作 $\mathcal A_t$。零标分量在两份记录中均不单独报告。把根间的重叠、任意标数和重标均纳入同一记录空间，令 $\mathcal D$ 为所有分量各有两枚标且两两无公共站的事件。则
$$
 \|\mathcal A_t-\Pi_\lambda\|_{\rm TV}
   =\Pi_\lambda(\mathcal D^{\rm c})
   \asymp \min\{1,\lambda^2 d\}.                                     \tag{1}
$$
两律可耦合，使每一份独立根全不交的记录在真正有场图中逐根相同。该相等包括完整的内部整数，因而一个依赖全部根的自适应几何试验也可使用这份误差。等号给出任何剂量的精确距离。

对 $\mathcal D$ 中的一份记录 $\{S_i\}_{i=1}^m$，有
$$
 \frac{d\mathcal A_t}{d\Pi_\lambda}
   =\frac{e^\lambda}{\mathcal Z_H(t)}
      \frac{Z_{H-\cup S_i}Z_H^{m-1}}{\prod_iZ_{H-S_i}}\ \ge\ 1,
 \qquad \mathcal Z_H(t)=E_{H,0}e^{tM_f}.                             \tag{2}
$$
冻结各分量、端点和跨界零边。真实图的余域只剩普通零源配分；独立试验为每枚根各留一份余域。每次二端的 $1/2$ 因子与两种排序相消，两标同站时由 $2!$ 给同一价格；整批的 $1/m!$ 正是 Poisson 无序根的因子。于是得到 (2)，$m=0$ 时删域比为一。GKS 给后一个比值至少一，$\mathcal Z_H(t)\le e^\lambda$ 由 GHS 或 Lee–Yang 乘积得到。独立根若实际相撞，其记录在真实试验概率为零；真实试验若有多于两标的分量，其记录在独立试验概率为零。因此两律的公共部分恰等于 $\Pi_\lambda$ 在 $\mathcal D$ 的全部限制，证明 (1) 的等号。把 $\mathcal A_t$ 在公部以外的正质量用作补充，即得所述耦合。[多枚普通根的删域权 (2)、(3a)](magnetic-root-collision-count.md)

(1) 的上盖是碰撞对数的一阶矩。下盖可将一份 Poisson 根族等概率独立分成两色。若 $\lambda\ge8$，两色根数均至少 $\lfloor\lambda/4\rfloor$ 的概率有统一正下界，使用普通两批的真实碰撞下盖。若 $\lambda\le8$，仅取恰有两根的扇区，其概率至少 $e^{-8}\lambda^2/2$，两根的真实相交率至少 $d/3$。这包括 $\lambda=0$。对 $\lambda\sqrt d\gg1$，均匀分成均值约 $1/\sqrt d$ 的多批，独立性还使未相撞率至多 $C e^{-c\lambda\sqrt d}$。[两批的下盖 (1)](magnetic-root-collision-count.md)

## 两色物理分量中标点落在哪里

另取两份独立的相同 $tf$ 场电流，按物理键的并图分量 $C$ 统计场标 $z_1,\ldots,z_{m_C}$。对于格点上的任意 $|v_x|\le1$，分量染色在每个分量内要求各色有偶数枚标。将两色源改为 $tf_x(1+v_x)$、$tf_x(1-v_x)$，得
$$
 \frac{\mathcal Z(tf(1+v))\,\mathcal Z(tf(1-v))}
      {\mathcal Z(tf)^2}
   =E_{t,t}\prod_{C:m_C>0}\left(1+\prod_{j=1}^{m_C}v_{z_j}\right).
                                                                        \tag{3}
$$
这里 $\mathcal Z(h)=E_{H,0}\exp(\sum_xh_x\sigma_x)$。式 (3) 保留每一枚场标的物理位置。在每个分量上，给定物理总整数与落标数，偶分配等概率；展开各标的两色因子后，只有空集与整分量的积留存。[分量染色及重标的计数 (6)](magnetic-root-collision-count.md#同一物理磁场中的合并分量)

取 $v=s\alpha$ 并比较 $s^2$ 系数，则
$$
 E\sum_{C:m_C=2}\alpha_{z_1}\alpha_{z_2}
       =t^2\operatorname{Var}_{tf} M_{f\alpha}.                       \tag{4}
$$
因此每个二标分量随机排序一次后，其有序标对的强度恰为 $t^2f_x f_y\operatorname{Cov}_{tf}(\sigma_x,\sigma_y)$。对 $x=y$ 两标单位分别计入。所有场标在 $z$ 的强度为 $2tf_z m_z(t)$，$m_z(t)=E_{tf}\sigma_z$，而 (4) 极化给二标分量在 $z$ 的全部标强度 $2t^2 f_zm'_z(t)$。多于两标者因此精确支付
$$
 E\sum_{C:m_C\ge4}\#\{j:z_j=z\}
   =2tf_z[m_z(t)-t m'_z(t)]
   \ \in\ \frac23t^4 f_zD(z,f,f,f)
     \left[\left(1+t^2V\sqrt{d/12}\right)^{-2},\,1\right].           \tag{5}
$$
$D=-\kappa_{4,0}$。在 $G(f,z)>0$ 处，混合 Lee–Yang 表示给 $m_z(t)/(tG(f,z))=\int(1+xt^2)^{-1}d\nu_z(x)$，$\int x\,d\nu_z=D(z,f,f,f)/(6G(f,z))$，且 $0\le x\le V\sqrt{d/12}$。直接求导即给区间，两点为零的站两端均零。特别是碰撞剂量 $t^2V=c_0/\sqrt d$ 时，这是在每个指定物理站支付一次真实四阶的乘性比较，常数与站到主体磁窗的距离无关。[混合实磁源的 Lee–Yang 表示](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md)

## 同一份真图能同时穿过哪些胞分割

令 $\Lambda=t^2V$，$\nu$ 为 $f_xf_yG(x,y)/V$ 的原有序端对律。考察任意对称端对事件 $B$，记 $N(B)$ 为上述真实两色并图中端对落在 $B$ 的二标分量数。对 $j\ge1$ 的降阶乘有
$$
 E(N(B))_j\le [\Lambda\nu(B)]^j,\qquad
 \Lambda-E N({\rm all})=\Lambda[1-\operatorname{Var}_{tf}(M_f)/V]
                              \le \tfrac12\Lambda^2 d .              \tag{6}
$$
对第一个有序挑选的二标分量先固定其全部记录。剩下的两色在删除该分量后的物理余图中，仍是相同场的两个独立电流；这是带根计数测度的逐记录分解。余域的 (4) 与正场 GHS、零场 GKS 使下一枚的强度逐端对上盖于 $t^2 f_x f_yG_H(x,y)$。依次积分即给第一式。第二式用标量 Lee–Yang 乘积中的实场方差损失。此处的阶乘估计只对端对事件求和，未对任意内部形状作域单调假设。[有场实方差损失 (1)](field-current-sampling.md)

在 $\Lambda\to\infty$、$\Lambda d\to0$ 时，给定 $\epsilon>0$，可预选最多 $\exp(c_\epsilon\Lambda)$ 个端对集合 $B$。以趋一概率，它们在**同一张物理图**内全部满足
$$
 \sup_B\left|N(B)/\Lambda-\nu(B)\right|\le\epsilon .                  \tag{7}
$$
由 (6) 的 $j=1,2$，$N({\rm all})/\Lambda$ 与一的均方误差至多 $1/\Lambda+\Lambda d$。(6) 对非负指数求和使 $E e^{sN(B)}\le\exp[\Lambda\nu(B)(e^s-1)]$。故任一集合超过其均值基准 $\Lambda\nu(B)$ 一个 $\epsilon\Lambda/2$ 的概率至多 $e^{-c'_\epsilon\Lambda}$。同时应用于这组集合及其补集，用总数的下尾即可取得 (7)。所有 $\epsilon$ 固定时取 $c_\epsilon$ 足够小。

在正则边际的宽立方可取 $\lfloor c_\epsilon\Lambda\rfloor$ 个等体积小胞，读**每个**把磁源分成两部分的胞分割。若两侧各占固定正比例的平台体积，原宏距两点下盖使 $\nu(\text{两端分侧})\ge c>0$。由 (7)，每个这样的分割都有 $c'\Lambda$ 枚不同的二标实分量连接两边；它们在物理格上顶点不交。在 $\Lambda=c_0/\sqrt d$，这项趋一事件可以与唯一一枚带两色的四或六标分量以固定正概率同时发生。识别到的是许多普通两标通路及一枚可携四阶的分量。将各胞内的局部四点累积到一对指定宏距根，仍须原模型控制这些通路怎样在格距处相接。[唯一多标实分量 (7)](magnetic-root-collision-count.md)
