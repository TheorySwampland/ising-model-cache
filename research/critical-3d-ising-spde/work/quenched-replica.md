# 共享白外场的多副本制备与重叠截断

2026-11-30，作者推导。在严格记录上取 $d=D_R\to0$，下文的幂率及常数可依赖这组记录和固定探针。对任意固定 $t>0$ 和整数 $q\ge2$，用同一份独立白高斯普通外场制备的 $q$ 份原临界自旋，可在总变差 $O(d^\kappa)$ 内由一个显式有效相互作用制备，$\kappa>0$。只须在真实自旋的 $\binom q2$ 个同位重叠上设 $c_{q,t}\log(1/d)$ 截断。制备无需知道随机外场的配分函数。对于 $t<2/q$，还可在原模型直接撤去截断。一般强度下，一维连通铁磁模型的两个宏观读数说明，普通观测的高斯化与似然比高矩之间确有间隙。

## 副本的有效作用

使用[逐点观测](observation-extrapolation.md)的归一化，$X_i=\sqrt{w_i}\sigma_i$，$\|X\|^2=W=\sum w_i$，$K=E(XX^{\mathsf T})$，$\|K\|_{\rm op}=1$、$\operatorname{tr}K^2\le B$，$C_t=K(I+tK)^{-1}$。$L_t(g)$ 与 $G_t(g)$ 分别是真实标准化观测及匹配高斯观测相对于标准白噪声 $\gamma$ 的密度，$r=L_t/G_t>0$。

实验的联合律 $\mathsf P_q$ 先抽 $g\sim\gamma$，再独立取 $q$ 份外场 $\sqrt t\,g\cdot X$ 中的原自旋。写 $S=\sum_{\alpha=1}^q X^\alpha$、$O_{\alpha\beta}=X^\alpha\cdot X^\beta$，$\mathsf P_q$ 对 $\gamma\otimes\mu^{\otimes q}$ 的密度为 $\exp(\sqrt t\,g\cdot S-qtW/2)/L_t(g)^q$。将分母换成 $G_t^q$ 得未归一化测度 $\mathsf A_q$，与真实联合律的密度比恰为 $r^q$。积掉白场后，$\mathsf A_q$ 的自旋边际为

$$
 D_{q,t}\,\mu^{\otimes q}(d\sigma)\exp\!\left[
    t\sum_{\alpha<\beta} O_{\alpha\beta}
       -\frac{qt^2}{2}S^{\mathsf T}K(I+(q+1)tK)^{-1}S\right],
 \qquad D_{q,t}=\frac{\det(I+tK)^{q/2}}{\sqrt{\det(I+qt C_t)}} .       \tag{1}
$$

这是对 $g$ 完成平方得到的，给定自旋的 $g$ 为协方差 $(I+qtC_t)^{-1}$、均值 $\sqrt t(I+qt C_t)^{-1}S$ 的高斯。在 $D_{q,t}$ 的对数中，各特征值的一次项相消，故 $D_{q,t}$ 及其倒数均有 $C_{q,t,B}$ 上界。

## 任意普通磁场中的中心重叠

给原模型任一确定实场 $h$，写 $m=E_hX$、$U=X-m$。对两份独立 $\mu_h$ 自旋存在绝对常数 $s_0>0$，使

$$
             E_h^{\otimes2}e^{s_0|U^1\cdot U^2|}\le C_B                 \tag{2}
$$

对所有 $h$ 一致。为证，给中心信号 $U$ 另做小强度的逐点布朗观测。它的每个后验仍是原自旋在普通外场中的平移，因为 $-\|X-m\|^2/2$ 除常数外只含 $m\cdot X$。初始中心均值为零，每个后验协方差由 DSS 逐项受零场 $K$ 所盖。于是[植入鞅的似然估计](strong-observation.md)可从此任意背景启动，括号迹速率至多 $B$、算子速率至多一。在足够小的 $s_0$ 取似然矩指数二，使该稿证明中的 $3s_0^2<1/32$。所得一致二阶白噪声似然矩恰为 $E_h^{\otimes2} e^{s_0 U^1\cdot U^2}$。每个 $k$ 次内积矩都是 $\|E_h U^{\otimes k}\|^2\ge0$，故负指数矩不超过正指数矩。相加证明 (2)。

实际白场 $h=\sqrt t\,g$ 给 $\|m\|$ 一致高斯尾。它在 $g$ 上为 $\sqrt t$-Lipschitz，向量均值是零，平方范数的期望至多 $t B$，由均值 Jacobian 的逐项 DSS 界和 Gaussian Poincaré 得到。给定 $g$，线性读数 $m\cdot U$ 的中心次高斯参数至多 $\|m\|$，因为所有线性倾斜下协方差算子至多一。将 $X^1\cdot X^2=U^1\cdot U^2+m\cdot(U^1+U^2)+\|m\|^2$ 代入，分别对两种指数符号用 Cauchy，并对小的 $c>0$ 平均 $\exp[(c+2c^2)\|m\|^2]$。遂有

$$
             E_{\mathsf P_q}e^{c_{t,B}|O_{\alpha\beta}|}
                        \le C_{t,B} \qquad(\alpha\ne\beta).              \tag{3}
$$

这里制备共享的是白普通外场，条件于它的自旋抽样相互独立。

## 只截实际自旋的同位重叠

令 $Q=\binom q2$，$U_M=\{\max_{\alpha<\beta}|O_{\alpha\beta}|\le M\}$。对每个固定 $q,t$，存在 $b_{q,t,B},\kappa>0$ 使

$$
 M=b_{q,t,B}\log(1/d),\qquad
 \|\mathsf A_q|_{U_M}-\mathsf P_q\|_1\le C_{q,t,B}d^\kappa .           \tag{4}
$$

这里左项直接比较未归一化密度。特别地截断后的总质量趋一，将其归一后，联合律及完整 $q$ 副本自旋边际均有同一总变差误差。

取 $b_*>0$ 使 $\|r-1\|_{L^1(\gamma)}\le C d^{b_*}$，可用[显式外推的密度比估计 (5)](observation-extrapolation.md)。令 $E=\{|r-1|\le d^{b_*/2}\}$。白场 $\gamma(E^c)\le C d^{b_*/2}$，在 $E$ 上 $|r^q-1|\le C_qd^{b_*/2}$。为控制 $\mathsf A_q$ 在恶劣白场上的质量，考虑另一个外场密度

$$
 \bar L(g)=E_{\mu^{\otimes q}}
             e^{\sqrt t\,g\cdot S-t\|S\|^2/2}.
$$

它是 $q$ 份**独立**强度 $qt$ 的真实逐点观测之和除以 $\sqrt q$ 的密度。所以在白噪声下，它也是各份原观测似然乘积对这个高斯和的条件均值。若 $p=1+\delta_{qt}>1$ 为[全强度真似然的指数](strong-observation.md)，则 $\|\bar L\|_p\le C_{q,t,B}$。由 $\sqrt t\,g\cdot S-qtW/2=\sqrt t\,g\cdot S-t\|S\|^2/2+t\sum_{\alpha<\beta}O_{\alpha\beta}$，得到对任一白场事件 $A$

$$
      \mathsf A_q(U_M\cap A)
        \le e^{tQM}\int_A \bar L G_t^{-q}d\gamma
        \le C_{q,t,B}e^{tQM}\gamma(A)^{\eta},
              \qquad \eta=(p-1)/(2p).                                  \tag{5}
$$

最后一步用 $G_t$ 的任意固定负矩一致有界。取 $b_{q,t,B}=b_*\eta/(4tQ)$，在 (5) 取 $A=E^c$；由 (3) 另有 $\mathsf P_q(U_M^c)\le C Qe^{-c_{t,B}M}$。分成 $E\cap U_M$、$E^c$、$U_M^c$ 后即得 (4)，例如可取 $\kappa=\min(b_*\eta/4,c_{t,B}b_{q,t,B})$。只规定总竖键和 $\sum_{\alpha<\beta}O_{\alpha\beta}\le QM$ 也足够，因其在 (5) 给同一上界，且由 (3) 保留真律的相同比例。

式 (1)、(4) 给出无需场配分函数的具体制备。从 $q$ 份独立的原单层零场样本开始，在 $U_M$ 外重抽，在 $U_M$ 内以概率

$$
 \exp\!\left\{t\left[\sum_{\alpha<\beta}O_{\alpha\beta}-QM\right]
          -\tfrac12qt^2 S^{\mathsf T}K(I+(q+1)tK)^{-1}S\right\}         \tag{6}
$$

接受。由于矩阵正半定，这是合法概率。单次接受率为 $e^{-tQM}D_{q,t}^{-1}(1+O(d^\kappa))$，即在固定 $q,t$ 时只花 $d$ 的一个幂。自旋样本可由真实单层平衡热浴产生，同位重叠是局域竖键和。接受测试还需 (1) 中由原零场二点确定的全空间二次型。若还要外场，只需按 (1) 后所给的条件高斯补抽。也可选任意缓慢趋大的 $M$，只要求 $e^{tQM}d^{b_*\eta/2}\to0$，此时 (4) 仍趋零。

还可只封顶 (1) 中的**完整**有效作用 $H(S,\sigma)$，把 $e^H$ 改成 $e^{\min(H,M')}$，取 $M'=c'\log(1/d)$、$c'>0$ 充分小。此法允许不同竖键贡献及二次项彼此补偿，而且每个自旋元组的权严格为正。证明写 $A=(I+qtC_t)^{-1}$，以独立 $\mu^{\otimes q}$ 及条件 $g\sim N(\sqrt t A S,A)$ 作为联合参考；则 (1) 的未归一化联合密度正是 $D_{q,t}e^H$。该参考的场边际对任何白场事件 $F$ 满足 $P_{\rm ref}(F)\le C\gamma(F)^{\eta'}$、$\eta'>0$。事实上把 (5) 证明中 $q$ 份独立观测的归一化和左乘 $A$，再加协方差 $A-A^2$ 的独立高斯，就得到所需边际。其相对于 $N(0,A)$ 的 $L^p$ 似然不增加，而 $N(0,A)$ 相对于白噪声的所有固定正阶密度矩一致有界：各特征值的行列式对数再一次相消至二阶。因 $H\le t\sum_{\alpha<\beta} O_{\alpha\beta}$，(3) 给真实场中 $P(H>M')\le C e^{-c_{q,t,B}M'}$。在好的白场上封顶只减少权重，改动部分至多为这项真实尾加 $O(d^{b_*/2})$；坏场的封顶质量至多 $C e^{M'}\gamma(E^c)^{\eta'}$。故软封顶也有正幂总变差精度。接受率测试只需 $\exp[\min(H,M')-M']$。若事先只设精度而不知道 $d$，先取足够大的固定封顶，使真实指数尾小于该精度，再取 $d\to0$ 即可。

尤其对于 (4) 的硬截断，未裁剪问题完全等价于一项只涉及独立原自旋的积分，

$$
 E_\gamma|r^q-1|\longrightarrow0
 \quad\Longleftrightarrow\quad
      E_{\mu^{\otimes q}}\!\left[e^{H(S,\sigma)}
               \mathbf1_{\{\max_{\alpha<\beta}|O_{\alpha\beta}|>M\}}\right]
                       \longrightarrow0.                               \tag{6a}
$$

正向用 $\mathsf P_q(U_M^c)\to0$ 及全联合律密度比，反向用 (4) 加上遗漏的正质量；上、下有界的 $D_{q,t}$ 不影响极限。式 (6a) 保留了同一元组的正竖键和与负二次项。

## 不剪裁时的可证强度

设 $\ell=\log(L_t/G_t)$，$H$ 为当前任意普通场中的 $X$ 协方差。对任意实向量 $z$，从 $0\le H_{ij}\le K_{ij}$ 得

$$
 z^{\mathsf T}Hz\le\tfrac12\big(|z|^{\mathsf T}K|z|+
                                    z^{\mathsf T}Kz\big)
                  \le z^{\mathsf T}(I+K)z/2.
$$

第一步把异号坐标对的贡献上盖于零。于是

$$
 D^2\ell=t(H-C_t)\preceq a(t)I,\qquad
 a(t)=\max\{t/2,t^2/(1+t)\}.
$$

后一步是对 $\lambda\in[0,1]$ 的凸函数 $(1+\lambda)/2-\lambda/(1+t\lambda)$ 取端点。又 $\|D^2\ell\|_{\rm HS}\le2t\sqrt B$。对 $0\le u<1/a(t)$，密度 $e^{u\ell}\gamma$ 归一后有势的 Hessian 至少为 $(1-ua(t))I$。$\ell$ 为偶函数，故其梯度在此律均值为零。先对 $\ell$，再对梯度的各坐标使用强对数凹 Poincaré 界，得

$$
 \frac{d^2}{du^2}\log E_\gamma e^{u\ell}
       \le \frac{4t^2B}{(1-ua(t))^2}.                                 \tag{7}
$$

起始导数 $E_\gamma\ell\le-E_\gamma\log G_t\le C_t B$ 由 Jensen 及高斯行列式得到。因此 $E_\gamma r^\nu$ 在任一固定 $\nu a(t)<1$ 上一致有界。[Brascamp–Lieb 方差不等式](https://doi.org/10.1016/0022-1236(76)90004-5)

若 $q a(t)<1$，取 $q<\nu<1/a(t)$。由 $\|r-1\|_1\le C d^{b_*}$ 与 $L^\nu$ 界插值，再按 $|r^q-1|\le q|r-1|(1+r)^{q-1}$ 用 Hölder，得

$$
 E_\gamma|r^q-1|\le C d^{b_* (1/q-1/\nu)/(1-1/\nu)} .                \tag{8}
$$

对 $q\ge2$，此充分范围即 $t<2/q$。在范围内 (1) 的完整有效作用可直接使用。超过它时，本稿在三维原模型证明的是 (4)，没有证明 (7) 给出真实临界阈值。

## 连通铁磁自旋的高矩反例

给出一个物理反例来检验只凭低维高斯化推断未裁剪高矩的步骤。取 $2n$ 个点的均匀最近邻一维铁磁环，固定大耦合 $J>0$、零外场。只读取奇偶两个子格的归一磁化，而非三维的完整逐点阵列。令 $a=e^{-2J}$、$v=\tanh J$，$\chi_n=a^{-1}(1-v^{2n})/(1+v^{2n})$。观测向量取两组自旋和分别除以 $\sqrt{n\chi_n}$，仍加单位方差的两份高斯噪声。在方向 $p=(1,1)/\sqrt2$ 及 $p_\perp=(1,-1)/\sqrt2$ 上，信号协方差恰为 $1,a^2$。确实，环的二点为 $(v^j+v^{2n-j})/(1+v^{2n})$，其普通行和与交错行和之比为 $a^{-2}$。

在固定 $J$ 时，该二维信号联合趋于匹配高斯，主磁化的 Binder 缺口为 $O_J(1/n)$。例如给偶、奇两类格点分别加场，把相邻两个单步传递矩阵相乘。零场处主特征值简单，另一个特征值比它严格小；因此每站点对数母函数在固定小双变量邻域解析且有界。在 $1/\sqrt n$ 处展开，二阶系数由刚给的真协方差确定，四阶原累积量至多为 $C_J n$，归一后为 $O_J(1/n)$。由此对每个固定 $t$，加独立高斯后的二维数据律趋于匹配高斯于总变差：卷积密度点态收敛，积分均为一。固定二维高斯参照的相对于白噪声的密度有正的确定下界，故 $E_\gamma|L/G-1|\to0$。

取两个副本，$t=1/(3a^2)$。完全交错且偶点全加的一份真实构型有概率 $\pi_n=(a/(1+a))^{2n}/(1+v^{2n})$；对应信号为 $\sqrt{2n/\chi_n}\,p_\perp$。仅以这个原子下界 $L(g)$，然后在 $\gamma$ 下计算 $(L/G)^2$ 的高斯积分，得到

$$
 \liminf_{n\to\infty}\frac1{2n}\log E_\gamma (L/G)^2
 \ \ge\ -2\log\frac{1+a}{a}
       +a\,\frac{t(1-ta^2)}{1+3ta^2}
 \ =\ -2\log\frac{1+a}{a}+\frac1{9a}>0                               \tag{9}
$$

对足够小而固定的 $a$ 成立。具体地，单原子的白噪声似然是 $\pi_n e^{\sqrt t\,g\cdot x-t\|x\|^2/2}$，其中 $x=\sqrt{2n/\chi_n}\,p_\perp$；高斯分母用上述两个协方差特征值完成平方即得中项。所有有限 $n$ 的矩都存在，增长由这个有明确物理概率的反向子格构型给出。对真实三维原问题，固定范数的逐点信号、发散磁化率及空间包络是额外结构。式 (9) 没有排除这些结构还能支付 (8) 范围外的未截断质量；可用于全部固定 $t,q$ 的结果是重叠截断制备 (4)。
