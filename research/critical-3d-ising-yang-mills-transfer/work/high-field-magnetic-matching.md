# 较强实场中的伙伴数和一枚零场磁路的命中率低尾

在三维全高斯反设下使用原临界 $u_R=R^{3/2+o(1)}$、齐次等温线 $m_c(h)=h^{1/3+o(1)}$、正壁磁化 $b_+(r)\le r^{-3/4+o(1)}$。取固定非负光滑宽窗，正规成 $\sum f_x=1$，平台上 $f_x\ge cR^{-3}$，全图 $f_x\le C R^{-3}$。$F=\sum f_x\sigma_x$，$V=E F^2=R^{-3/2+o(1)}$。保留同一零场原模型，外场电流只用来估计它的实际路径。$\Pi_s$ 采用场 $\sqrt{2s/V}\,f$，其普通场路数为 $N_s$。记
$$
 P(s)=E_0 e^{\sqrt{2s/V}F},\qquad
 v(s)=(\log P)'(s),\qquad n(s)=E_{\Pi_s}N_s=s v(s).
$$
固定物理窗和有限外场的路径统计先作自由耗尽。[两条真实零场路与目标四点](routed-magnetic-intersection.md) · [两点和齐次场响应的原格配准 (1)–(2b)](field-scale-matching.md)

## 一枚普通零场磁路自身的命中率

给一条普通零场宽窗双端均配路 $\Gamma$，令 $H(\Gamma)=P_0^{ff}(\Gamma'\cap\Gamma\ne\varnothing\mid\Gamma)$，$\Gamma'$ 是一条独立的同律路。上一批次的单侧撤场给 $E(1-sH)_+\le v(s)$；故所有 $0<x\le1$ 都有 $P_0(H\le x)\le2v(1/(2x))$。对每个固定 $\eta\in(0,1/3)$，在全高斯分支，
$$
 P_0(H\le x)\le \min\{1,C_\eta R^{9\eta/4+o(1)}x^{1/3+\eta/2}\},
 \qquad E_0 H^{-1/3}=R^{o(1)} .                                    \tag{1}
$$
特别对每个固定 $\delta>0$，$P_0(H\le R^{-\delta})\le R^{-\delta/3+o(1)}$。这里读的是一条普通路面对另一枚普通路的条件概率，$EH\asymp d_R$ 本身不给低尾。[逐剂量的普通二路低尾 (12)](field-path-matching.md#一侧完全撤回单枚零场磁路)

确实，齐次上盖 $m_c(y)\le C_\eta y^{1/3-\eta}$ 对全部 $y>0$ 成立，大 $y$ 只用 $m_c\le1$。在任意原窗实场，非负场的单调性给
$$
 v(s)\le\frac{m_c(\sqrt{2s/V}\|f\|_\infty)}{\sqrt{2sV}}
     \le C_\eta R^{9\eta/4+o(1)}s^{-1/3-\eta/2}.
$$
这项上盖在 $s$ 和 $R$ 的依赖已分开，因而也能积到非常小的 $H$。在 $E H^{-1/3}=1+\tfrac13\int_0^1 x^{-4/3}P(H\le x)\,dx$ 中，尾积分只多一个依 $\eta$ 的常数。先固定 $\eta$ 再取对数幂上极限，让 $\eta\downarrow0$ 即得 (1)。从而在一列尺度若有固定正幂的 $E_0 H^{-1/3}$ 增长，原磁化场就有非高斯子列。这个检验允许原路的平均命中率缓慢趋零。它没有声称某一原路的条件命中率已有正常数。

## 比半值场更高的真实剂量

对任意固定 $0<\delta<9/2$，置 $s=R^\delta$。在全高斯反设下，
$$
        v(s)=R^{-\delta/3+o(1)},\quad
        n(s)=R^{2\delta/3+o(1)},\quad
        \log P(s)=R^{2\delta/3+o(1)}.                                \tag{2}
$$
上盖通过齐次磁化及平台场的大小 $h=R^{-9/4+\delta/2+o(1)}$ 得到；对压强上盖可用 $0\le\log P(s)\le\sqrt{2s/V}\langle F\rangle_{\sqrt{2s/V}f}=2n(s)$，下盖由 $\log P(s)\ge n(s)$。在平台深处，含半宽 $cR$ 的真格盒，仅在盒内施齐次场 $c' h$ 是下盖。此盒自由有场磁化与全格同场磁化相差至多 $2b_+(c''R)$。具体对盒内边界站以最大正边界场 $k$ 上盖外部影响，在本齐次场 $g=c'h$ 下，$m(g+k)-m(g)\le m(g+k)-m(g-k)\le2m(k)$，由磁化单调及 Ding–Song–Sun 的增量式。该误差是 $R^{-3/4+o(1)}$，而 $m_c(c'h)=R^{-3/4+\delta/6+o(1)}$，故平台内一固定份额的原场站足以给 (2) 下盖。[边界场增量比较，定理 1.1](https://arxiv.org/abs/2107.09243)

取两张独立的原 $\Pi_s$，$\tau_s$ 为不重复使用每条场路的相交对的最大数。对于每个固定 $e>0$，$R$ 足够大时，
$$
 \Pr\{\tau_s<R^{2\delta/3-e}\}
        \le \exp[-R^{2\delta/3-e}],\qquad
 \tau_s\le R^{2\delta/3+e}\quad\text{以趋一概率}.                  \tag{3}
$$
对于非平凡门槛可取 $e<2\delta/3$。这给任一预定的多项式剂量，且伙伴数与整张场图路数的**幂**相同。

为证，先在有限硬自旋图写 $P(s)=\prod_j(1+sp_j)$，$\sum p_j=1$，$\theta_j(s)=sp_j/(1+sp_j)$，故 $n(s)=\sum_j\theta_j(s)$。对 $D>1$ 有
$$
 n(s)-n(Ds)/D=(1-D^{-1})\sum_j\theta_j(s)\theta_j(Ds).
$$
取 $D=R^\xi$，固定 $0<\xi<9/2-\delta$，用 (2) 知 $n(Ds)/D=o(n(s))$。Cauchy–Schwarz 给 $\sum_j\theta_j(s)^2\ge c n(s)^2/n(Ds)\ge R^{2\delta/3-2\xi/3+o(1)}$；任取小 $\xi$，反向用 $\sum\theta_j^2\le n(s)$。这一步只用真实压强及其一阶，未设相邻固定倍率间有正则变差。在无限自由耗尽时可先固定 $R,s,Ds$ 并用有限图的上述不等式和各 $P,n$ 的真实极限，不需要为无限图单定零点编号。

对 $A(a,b)=\log[P(a)P(b)/P(a+b)]$，逐零点有 $A(qs,qs)\ge c\sum_j\theta_j(s)^2$ 于 $q\in[1/2,1]$，因 $2\log(1+qx)-\log(1+2qx)\ge c[x/(1+x)]^2$。在两图中分别独立地按率 $\varepsilon=R^{-\xi'}$ 删路，$0<\xi'<\delta$ 固定，$q=1-\varepsilon$。薄化后的单图相对于真实 $\Pi_{qs}$ 的密度至多 $e^{A(qs,\varepsilon s)}\le P(\varepsilon s)$，其对数只有 $R^{2(\delta-\xi')/3+o(1)}$。选择上一段的 $\xi\ll\xi'$。一组最小顶点覆盖全被删除的概率至少 $\varepsilon^{\tau_s}$，而两薄化图无接触的概率至多 $P(\varepsilon s)^2 e^{-A(qs,qs)}$。对任意所需 $e$ 先取 $\xi$ 更小，$R^{2\delta/3-e}\log(1/\varepsilon)$ 可被所得指数吸收。上侧只需 $E N_s=n(s)$。这给 (3)。[整路着色、薄化与覆盖 (2)–(7)](field-path-matching.md#按整条磁路着色时的配分规范)

## 匹配的格距和回到小窗的代价

若 $0<\delta<1/4$，取 $\ell=\lfloor R^{1-3\delta}\rfloor,\ K=R^{1+3\delta}$。以趋一概率，(3) 中每对可取一枚实际接点；所选接点及全部四端这五倍那么多枚站彼此相隔 $>\ell$，接点位于 $Q_K$ 内。为证，只用[真实坏空间关系的阶乘表](field-contact-location.md#哪些位置可在一份场对报告上同时留下)的一阶并界，不需要高阶置信度。依次把 $s=R^\delta$、$\ell/R=R^{-3\delta}$ 代入：同路近端、不同路近端、接点靠自身端、接点靠另一端、不同配对接点接近、接点过远的费用分别至多 $R^{-\frac72\delta+o(1)}, R^{-7\delta+o(1)}, R^{-\frac52\delta+o(1)}, R^{-6\delta+o(1)}, R^{-5\delta+o(1)}, R^{-7\delta+o(1)}$。故在好图上任取不复用路径的匹配均可。第三路进接点旁半宽 $c\ell$ 的盒也很少：在同一侧的异路阶乘权上用实际环带站数 $\ell^{3/2-o(1)}$，其费用为 $R^{3\delta+o(1)} h_R\ell^{3/2+o(1)}=R^{-3\delta/2+o(1)}$。真实单路短段的任意负幂尾可吸收多项式剂量。[唯一入胞及第三路的准确费用 (1)–(2)](field-contact-descent.md)

这是同一张场图上的多项式供应。设 $D_R=R/[h\,m_c(h)R^3]^{1/3}=R^{1-2\delta/9+o(1)}$，即均匀外场的成对磁标密度决定的平均体距量级；$h$ 取上述平台微观场。同一尺度划分工作窗约有 $R^{2\delta/3+o(1)}$ 个这样的体积，与 (3) 同幂。已证的接点互距 $\ell$ 比 $D_R$ 小，且接点和四端仅有分离下盖。要在这一体距把场全部撤成一对未加场磁路，还须付接点与外端同处哪个原胞的费用，并控制这些胞中的实际标数，而不能把总匹配数直接当每胞的一对零场源。

## 真实磁化斜率足以把伙伴数升到全体场路的固定份额

前面的幂次比较还可在一批真实剂量上去掉全部次幂损失。令 $\lambda=\sqrt{2s/V}$、$M(\lambda)=\langle F\rangle_{\lambda f}$，定义只用原实场的读数
$$
 \omega(s)=\frac12\left(1-\frac{\lambda\,\operatorname{Var}_{\lambda f}F}
                                      {M(\lambda)}\right)
       =\frac{\sum_j\theta_j(s)^2}{n(s)}\in[0,\tfrac12].             \tag{4}
$$
末等式可由 $M=2n/\lambda$ 和 $d n/d\log s=n-\sum\theta_j^2$ 求得。上盖只用 $\partial_\lambda M\ge0$。在任意原有限铁磁 Ising 图、任一剂量，只要 $\omega(s)\ge \omega_0>0$，就有
$$
 \Pr_{\Pi_s^2}\{\tau_s<c_{\omega_0}n(s)\}
                      \le \exp[-c'_{\omega_0}n(s)].                  \tag{5}
$$
确实，(3) 的不交代价在保留率 $q\ge1/2$ 是 $A(qs,qs)\ge c\omega_0 n(s)$。这次可删固定小份额 $\varepsilon$ 而两组总密度费仍低于该代价的一半：因物理场的对数矩生成函数凸，$\log P(\varepsilon s)\le\sqrt{\varepsilon}\log P(s)\le2\sqrt{\varepsilon}\,n(s)$。取 $\sqrt\varepsilon\ll\omega_0$，再在 $E\varepsilon^{\tau_s}$ 的上盖中用现在固定的 $\log(1/\varepsilon)$，即证 (5)。全场路数本身是以 $\theta_j$ 为成功率的独立 Bernoulli 变量之和，因而 $n(s)\to\infty$ 时各图实际路数也在固定倍的 $n(s)$ 内，坏率指数小。

固定 $0<\delta_1<\delta_2<9/2$，对 $[R^{\delta_1},R^{\delta_2}]$ 的 $d\log s$ 归一使用 (2)。$\omega(s)=1-d\log n/d\log s$ 的平均为 $1/3+o(1)$。由 $0\le\omega\le1/2$，至少 $1/2-o(1)$ 的真实对数剂量份额有 $\omega(s)\ge1/6$，故 (5) 在此份额成立。若 $\delta_2<1/4$，上一节的四臂空间分离也可同时保留：例如取 $\ell=R^{1-3\delta_2}$，所有 $s$ 用区间上端定空间坏率。与平均体距比较时，可直接用 $(R^3/n(s))^{1/3}$。在这批剂量，两个宽窗的匹配数至少与相应体积单位的个数同一**常数量级**。将外端和接点分配到实际局部窗的差额仍须支付。
