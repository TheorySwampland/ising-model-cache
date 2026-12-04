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

## 将一对匹配的四枚真实场端收进同一磁标尺度

令 $h=\sqrt{2s/V}\|f\|_\infty$，$D=(h\,m_c(h))^{-1/3}$。在 (2) 的剂量下，平台内场是 $h$ 的固定正份额；GHS 给 $m_c(ch)\ge c m_c(h)$（$0<c<1$），原正壁误差为 $o(m_c(h))$。因此 $n(s)\asymp R^3 h m_c(h)$，比较常数不依 $R$。固定 $0<\delta_1<\delta_2<1/4$，取 (5) 在该区间给出的实剂量。$D=R^{1-2\delta/9+o(1)}$，其中 $\delta=\log s/\log R$；各幂量级在区间内一致，可用单调性及有限的更细幂网格。对每个充分小的固定 $\epsilon>0$，以趋一概率仍有 $c n(s)$ 个不复用伙伴的匹配，**每个配对**的实际接点与其四端满足
$$
        D R^{-\epsilon}<\min_{\rm 五站异对}|x_i-x_j|_\infty
          \le\max_{\rm 五站异对}|x_i-x_j|_\infty<C D R^\epsilon .     \tag{6}
$$
两条完整轨迹也留在同一个半宽 $C D R^\epsilon$ 的盒里。这项结论中五站的所有距离都只涉及该配对，四端之间的下界还可对所留全部配对的外端同时成立。

这里要按真实场的磁化估计，不把每一访都按零场裸强度 $s w_x$ 收费。设 $h_x=\sqrt{2s/V}f_x$。在硬图有以下两个正场一访上盖，$K_x$ 为到 $x$ 的不同场路数，$N_{a,x}$ 计带有位于 $a$ 的指定起始场端、按该端走确实到 $x$ 的路线（每枚合格场腿各计一次）：
$$
 \Pr(K_x>0)\le C m_c(h)^2,\qquad
 E N_{a,x}\le C h_a G_0(a,x)\,m_c(h).                                \tag{7}
$$
首式由有场的同站配对规范及原有场截断两点下盖得到。次式可直接开一段真前缀：从被标的 $a$ 场腿起步，到 $x$ 首次停车，出发访表为 $b$，$b_x=0$。余下有一枚位于 $x$ 的自由外腿及全部未标场腿，故配分因子为 $m_{b,\mathbf h}(x)P_b(s)/P_0(s)$，不再规定其伙伴，磁标的阶乘按被标场腿消去。两因子各至多 $m_c(h)$、一。全部前缀的出发权和至多 $C G_0(a,x)$，因第一次停在 $x$ 时含末端的普通路权只差固定倍数。$a=x$ 时可用零步前缀，仍成立。[硬图同站比较及软化后的正场磁化 (1)–(3)](paired-field-magnetic-profile.md)

先剔除过长的路。每个工作站 $E K_x\le C m_c(h)^2+C(s w_x)^2$，因 $K_x-{\bf1}_{K_x>0}\le(K_x)_2$，第二项可用真实异路阶乘。双端都在固定 $O(R)$ 窗中，一条直径大于 $L_+=D R^\epsilon\ll R$ 的路从一端必有一段长距 $\gtrsim L_+$ 的穿程全在 $Q_{CR}$，其中至少有 $L_+^{3/2-o(1)}$ 枚不同站，除任意负幂例外。此处可先以比 $\epsilon$ 更小的固定幂损失作估计。于是每色中过长的实际路数的期望至多
$$
 \frac{C R^3 m_c(h)^2 + C s^2\sum_x w_x^2}{L_+^{3/2-o(1)}}+o(1)
                       \ =\ o(n(s)).                                \tag{8}
$$
确实 $m_c(h)/h=D^{3/2}R^{o(1)}$，而 $s^2\sum w_x^2=o(R^3 m_c(h)^2)$ 于所用小剂量幂。单位时长截断例外对期望的影响可由场路数的二矩支付。故高场没有把正份额的匹配交给直径超出这个尺度的少数异常长路。

写 $L_-=D R^{-\epsilon}$。在任一色，所有不同场腿的二阶阶乘密度是 $h_a h_y\langle\sigma_a\sigma_y\rangle_{\mathbf h}$，包括不同槽位于同站。它至多为 $h_a h_y[G_0(a,y)+m_c(h)^2]$，因 Ding–Song–Sun 将截断项上盖于零场。跨色的两枚端独立，单端强度至多 $h_a m_c(h)$。故距 $\le L_-$ 的端对数除以 $n(s)$ 的期望至多
$$
 C\left[\frac{h u_{C L_-}}{m_c(h)}+h m_c(h)L_-^3\right]
                           =R^{-3\epsilon/2+o(1)}+R^{-3\epsilon}.
$$
另数一色某端 $a$ 与本路上的一枚真实异色接点 $x$。给 $x$ 的另一色一访用 (7) 首式，事先取的 $a\to x$ 前缀用 (7) 次式。合计 $|x-a|\le L_-$ 后，这种坏认证的期望至多 $C n(s)m_c(h)^2u_{C L_-}=n(s)R^{-3\epsilon/2+o(1)}$。反色相同。这些费用仅有 $o(n(s))$，与 (8) 和 (5) 合并，得到 (6)。

还有一项实际的空间分配。将宽窗铺成边长 $\lceil L_+\rceil$ 的立方，每个配对指定一枚真端所在胞，作固定倍扩大就含该对的全部四端及两条完整路。在任何这样的扩大胞 $U$，写 $M_U$ 为真实场腿数。将胞场乘二的配分比恰是 $E2^{M_U}$，GHS 或有场截断两点的上盖给
$$
 \log E2^{M_U}\le C h\,m_c(h)L_+^3+C h^2 L_+^3 u_{C L_+}
                          \le R^{9\epsilon/2+o(1)} .
$$
因此所有这些胞同时有至多 $R^{5\epsilon+o(1)}$ 枚实际场腿，坏率趋零。由 (6) 可取至少 $c n(s) R^{-5\epsilon-o(1)}$ 个互不交的扩大胞，各自含一对完整的实场伙伴及其远端；选一色同余子铺法只损一个固定倍数。容许任取小 $\epsilon$，甚至慢对角使空间周转只费次幂。

要从 (6) 返回固定正概率的普通零场局部源，剩下的振幅已有原模型解释。取 $r_\chi=R(h)$ 使 $u_{r_\chi}\asymp m_c(h)/h$。原场的[齐次磁功不等式 (2a)](field-scale-matching.md#先指定真实外场的全部取值)给 $d_{r_\chi}\gtrsim (D/r_\chi)^3$。在正对数幂两点分支，任取固定 $C>0$，普通场图中其两端距离至多 $C D$ 的路数记为 $N_{\rm short}$，则
$$
 \frac{E_{\Pi_s}N_{\rm short}}{E_{\Pi_s}N_s}
      \le C' \frac{h u_{C' D}}{m_c(h)}
      \le C'' \sqrt{d_{r_\chi}}\quad\text{于全高斯反设}.             \tag{9}
$$
首式在真场中标出互配的两端，$\mathcal K_{\mathbf h}\le G_0$。次式用 $u_r\asymp r^{3/2}(\log r)^\alpha$ 及 $r_\chi/D\gtrsim d_{r_\chi}^{-1/3}\to\infty$。因此在这个分支，一旦在一列上述场上看到固定份额的场路两端落回固定倍的实际标间距，就有非高斯子列。真实匹配现已能把四端及接点收到 $D R^{o(1)}$，而 (9) 说明这笔次幂因子是撤去全部外场时必须继续估计的部分。
