# 用远端磁化校准内盒的块能量方差

在三维最近邻、零场、精确临界无限自由态中，取两枚非负磁源 $A,B$，分别支撑在两个分离的宏观小盒，$V=\langle A^2\rangle$，$g=\langle AB\rangle>0$。目标是支付 $K=-\kappa_4(A,A,B,B)$。下文给出一项仅用内盒偶观测的充分估计，并把它在严格增长记录上缩到两枚尺度相同、彼此远离的磁偶极。磁源在以下有限格恒等式中可任取非负有限系数。

## 具有固定费用的细分

将 $B$ 的支撑盒依次二分各个坐标。$C$ 是第 $j$ 层的小盒，$S_C$ 是 $B$ 限制到 $C$ 的磁化，$B=\sum_C S_C$。写
$$
 b_j=\sum_C\langle A S_C\rangle^2,\qquad
 U_j=\frac{V}{2b_j}\sum_C (S_C^2-\langle S_C^2\rangle),
 \qquad X=A/\sqrt V .
$$
若第 $j$ 层有至多 $m_j$ 个非空盒，则 $g^2/m_j\le b_j\le g^2$。GKS、Lebowitz 和零场矩展开给精确式
$$
 \operatorname{Cov}(X^2,U_j)=1-\delta_j,\qquad
 0\le\delta_j=\frac{\sum_C[-\kappa_4(A,A,S_C,S_C)]}{2b_j}\le1 .       \tag{1}
$$
同时 $0\le\operatorname{Var}X^2=2+\kappa_4(A)/V^2\le2$。因此当 $K/g^2$ 趋零时，每个**固定**分辨率的 $U_j$ 至少含有方差 $1/2-o(1)$。读数 $U_j$ 自身的四自旋数据全在 $B$ 内，校准系数只需二点函数。

更一般地，取有限个实 $w_j$ 满足 $\sum_jw_j=1$，$U=\sum_j w_jU_j$。定义
$$
 L=\max_k\left(\sum_{j\le k} w_j\frac{g^2}{b_j}\right)_+ .
$$
最大值遍历参与的层，包括最末层。对于一对 $B$ 中的格点，它们同盒的层在这组细分中构成一个前缀。负四点核逐点非负，故按格点对展开 (1) 得
$$
 1-\operatorname{Cov}(X^2,U)\le L\frac{K}{2g^2},\qquad
 \boxed{\quad\frac{K}{g^2}\ge
       \frac{2}{L}\left(1-\sqrt{2\operatorname{Var}U}\right)_+.\quad}    \tag{2}
$$
若 $L=0$ 则第一式要求 $\operatorname{Cov}(X^2,U)\ge1$，不会给出严格的方差下降；仅在 $L>0$ 时使用第二式。任何一组固定有界系数、固定深度均有统一费用上界。若允许深度和系数随原尺度变动，要同时支付 $L$。细分至单格时 $\sigma_x^2=1$，$U_j=0$；均匀权与可比磁腿下，此时 $L\asymp R^3$，所得缺口仍可趋零。

具体地，只取两个固定深度 $j<k$，令 $U=U_j+t(U_k-U_j)$、$|t|\le T$ 固定。这是从两个可观测分辨率开始的检验。其最小方差由 $U_j,U_k$ 的 $2\times2$ 协方差矩阵确定：若 $Y=U_k-U_j$ 方差严格正，把 $-\operatorname{Cov}(U_j,Y)/\operatorname{Var}Y$ 截到 $[-T,T]$；若方差为零就取 $t=0$。这里即使 $t$ 按原态的总体矩选择，(2) 仍精确。估计目标是子列上方差 $\le1/2-\eta$，其中 $\eta>0$ 固定。只测单尺度可取 $t=0$。在临界四维的高斯化极限中，只要远端磁配对仍有宏观幅度，同一公式强制任何费用一致有界的这种读数满足 $\liminf\operatorname{Var}U\ge1/2$。[四维高斯极限](https://annals.math.princeton.edu/2021/194-1/p03)

## 将正量送回同一个磁场

取边长为 $cR$ 的分离小盒，使盒内及两盒间距离在 $\ell^1$ 意义均小于 $R$。取盒指标作 $A,B$，也可使用在固定内盒有正下界的光滑源。选择 $\chi_{2R}\ge(1+e)\chi_R$ 的无界二幂记录，$e>0$ 固定。MMS 与外壳差给 $q(R)\gtrsim\chi_R/R^3$，故 $g\asymp V\asymp R^3\chi_R$。取一枚固定非负平滑源 $\Phi_R$ 在两盒上为一，则 $\langle\Phi_R^2\rangle\asymp R^3\chi_R$。由 $-\kappa_4$ 的逐项正性，$-\kappa_4(\Phi_R)\ge K$。故 (2) 在这样的记录上给出的正常数直接产生方差归一化场的非高斯子列。只用 $A,A,B,B$ 就足以证明此目标；需要四个互不相交的源时，两盒中近对所占的质量还可由跨盒 Wick 上盖删去，再分成固定有限个小盒并抽取子列。[记录与固定探针的转换](shell-thermal-response.md) · [混合矩及紧性](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

## 严格记录只须估计两个同宽度偶极

若 $p_*<3/2$，取 $3/2<a<3-p_*$，用上一笔记式 (8) 的严格历史记录，取 $p=3-a<3/2$、$h=\chi_R/R^3$。在所用固定窗上，MMS 和严格内侧包络给
$$
 G(z)\le C h\left(\frac{R}{1+|z|_\infty}\right)^p .
$$
以下取 $B$ 的盒指标。固定细分层，令 $r\asymp2^{-j}R$ 是子盒边长。对充分大 $R$，$b_j\asymp R^3r^3\chi_R^2$，因为每个内盒站点到 $A$ 的势均与 $\chi_R$ 可比，且子盒有 $\asymp r^3$ 站点。$U_j$ 的方差等于
$$
 \left(\frac V{2b_j}\right)^2
 \sum_{x,y\text{ 同子盒}}\sum_{z,w\text{ 同子盒}}
              \operatorname{Cov}(\sigma_x\sigma_y,\sigma_z\sigma_w).
                                                                    \tag{3}
$$
所有项非负。Lebowitz 上盖为 $G(x-z)G(y-w)+G(x-w)G(y-z)$。固定 $0<\tau<1$，把任一跨对距离 $\le\tau R$ 的项归入近区。其余三个跨对距离都至多 $\tau R+Cr$。用 $2ab\le a^2+b^2$，固定一对跨盒端点后，另两端的选法至多 $Cr^6$。因此近区在 (3) 的总贡献至多
$$
 \frac{C}{R^3h^2}\sum_{|z|_\infty\le\tau R+Cr}G(z)^2
 \le C_a(\tau+r/R+R^{-1})^{2a-3}.                               \tag{4}
$$
常数对 $j,R$ 统一（$r\ge1$）。对全区取同一估计亦有 $\operatorname{Var}U_j\le C_a$。此处的维数收益来自 $3-2p>0$，在临界四维 $p=2$ 的比较核上相应的平方积分为对数级。

在远区，若某对的自身距离 $\le\lambda r$，其配对数少一因子 $C(\lambda+1/r)^3$，而两条跨腿都至多 $C_\tau h$。这部分在 (3) 中贡献至多 $C_\tau(\lambda+1/r)^3$。这样可先选固定小 $\tau$ 使 (4) 的上界小于 $1/8$，再选固定小 $\lambda$，最后取足够大且固定的 $j$，使两个舍弃区的合计在大尺度小于 $1/4$。余下仅有两枚宽度介于 $\lambda r$ 与 $Cr$ 的偶极，彼此以及它们的端点均隔开至少 $\tau R$。

一条足够的三维输入是：在上述同一批记录上，对每个固定 $\tau,\lambda$，余下四元组的正热协方差和除以它们的跨腿 Wick 和，在先取 $R\to\infty$ 下极限、再取 $j\to\infty$ 下极限时趋零（若该区为空，其贡献直接为零）。由于整个 Wick 上盖在 (3) 的规范下也一致有界，只用这一**平均比值**在一个充分深、固定的层上小于所需常数，就有 $\operatorname{Var}U_j<1/2-\eta$，由 (2) 闭合。此处两枚偶极的尺寸可比，所需估计没有逐构形上界、幂次或对所有壳层的可和性要求。分母中的四点权在回到磁场时已由 (2) 的 $L\le 8^j$ 支付；$j$ 必须先固定。$p_*=3/2$ 时 (4) 的正幂消失，远端热响应判据仍可直接使用。[累计热响应的端点版本](shell-thermal-response.md)

(1)–(4) 已由原模型不等式推出。剩余的三维内容是这项正热协方差在分离且同宽度的构形上受到独立抑制。宏观高斯收敛会让固定层的读数保留 Wick 贡献，因此单凭高斯矩收敛或红外上界无法给出所需的方差下降。
