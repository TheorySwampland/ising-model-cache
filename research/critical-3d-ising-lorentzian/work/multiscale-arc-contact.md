# 布朗初段怎样约束真实共同格点到红前缀的距离

取精确临界三维全格自由态，假定正经典 Coulomb 振幅 $A>0$。在平面两侧放固定非负光滑红体源 $u,V$，按真实二点权取端点，另取两个同全部红源分离的固定蓝体源。$\gamma$ 是红有源电流到首次抵面的实际有序骨架，$K$ 是该色加独立真空后的完整正源分量，$K'$ 是独立的蓝源加真空分量。内窗 $U$ 紧含负侧，避开全部源和抵达面，取 $0\le f\in C_c^\infty(U)$ 非零。以 $c_R\sum_{z\in K\cap K'}f(z/R)$ 给联合律加权，再在共同格点按 $f$ 标记 $w$，所得概率记为 $P_*$。其中 $a_R=b_R^2R^3\asymp R^{-2}$、$h'_R=(R^3a_R)^{-1}\asymp R^{-1}$、$c_R=R^3a_R^2\asymp R^{-1}$。先固定 $R$ 取自由外盒耗尽。记 $p_R$ 为原红蓝两有源电流在同一个并支撑中四端相通的概率，且

$$
 F_R(r)=P_*\{\operatorname{dist}_\infty(w,\gamma)\le r\}.
$$

有只依形状的常数使所有 $1\le r\le c_0R$ 满足

$$
 F_R(r)^2\le C p_R
             \left[1+{r\over R}\log(2+r)\right].                  \tag{1}
$$

于是即使放宽到 $r=R/\log(2+R)$，该共同格点靠近真实红色首达前缀的概率仍至多 $C\sqrt{p_R}$。反向看，在这一宽度上若有统一正概率，原四端就已得到常数下界。下面还将实际红前缀在任意中间尺度的增厚容量与 $F_R$ 联系起来。[原初段及同一试验的宏观近遇 (9)](brownian-initial-arc.md) · [独立蓝簇在实际共同格点的取样](macroscopic-root-switch.md)

## 由真正的红占据分配格点电荷

在冻结的整份红记录中，以格边长 $r$ 的粗盒 $B$ 分割内窗。只在 $K$ 中、距 $\gamma$ 至多 $r$ 的点计入

$$
 m_B=a_R\sum_{z\in K\cap B}f(z/R)
                   \mathbf1_{\{\operatorname{dist}_\infty(z,\gamma)\le r\}},
 \qquad m=\sum_Bm_B .
$$

蓝一访在该窗介于 $c/R$ 与 $C/R$，$c_R/R\asymp a_R$，Palm 归一常数有固定上下界。先对蓝求一访，即有 $E m\asymp F_R(r)$。

每个 $m_B>0$ 的盒中选一枚所计的红增广点，再选距它至多 $r$ 的真实红前缀顶点 $v_B$。从 $v_B$ 沿前缀走向较远的端，直至到达其第 $r$ 枚整数距离层。两端相隔固定宏观距离，取 $c_0$ 足够小可保证这段存在且所有选点均留在稍大内窗内；有序前缀允许重访顶点。半径 $0,\ldots,r$ 各选一点，给予均匀概率 $\lambda_B$。写 $Q_s$ 为半径 $s$ 的格盒。对 $1\le s\le r$，再把每一点在其 $Q_s$ 内均匀摊开，得 $\lambda_{B,s}$；$s=0$ 时令 $\lambda_{B,0}=\lambda_B$。由于两层的点距至少为半径差，在 $G(z)\le C/(1+|z|_\infty)$ 下，

$$
 \mathcal E_{RG}(\lambda_{B,s})\le
        C{R\over r}\left[1+\log\!\left(1+{r\over1+s}\right)\right].
                                                                    \tag{2}
$$

确实，层距 $j$ 大于 $4s$ 时每一对摊开点的核至多 $CR/(1+j)$。其余层即使重合，均匀格盒的最大势也至多 $CR/(1+s)$，由逐壳求和得到。对半径对取平均即得 (2)。

令 $\lambda_s=\sum_B m_B\lambda_{B,s}$，总量为 $m$，支撑在稍大内窗 $U^+$ 中的 $\gamma+Q_s$。原红增广分量在内窗的一访至多 $C/R$，两访至多 $C/[R(1+|z-z'|_\infty)]$。后式包括同格点。因而不论决定保留哪些盒，

$$
 E\sum_{|x_B-x_D|_\infty\le C_1 r}m_Bm_D
 \le C a_R^2 R^3\,R^{-1}\sum_{|v|_\infty\le C_2r}(1+|v|_\infty)^{-1}
 \le C(r/R)^2,                                                      \tag{3}
$$

其中 $x_B$ 是盒心。对这组近盒，以 $G$ 的正半定性及 (2) 上盖所有交叉能量。盒心距大于 $C_1r$ 时，取足够大的固定 $C_1$ 使摊开后每一对点的格距均超过两枚原占据点间距的一半。使用上述红两访，远项的期望不超过

$$
   C a_R^2 R^3\sum_{|v|_\infty\le C R}(1+|v|_\infty)^{-2}\le C .
$$

于是得到所有分辨率上统一的原电荷预算

$$
 E\mathcal E_{RG}(\lambda_s)\le C\left[
       1+{r\over R}\log\!\left(1+{r\over1+s}\right)\right].
                                                                    \tag{4}
$$

在 $s=0$ 时，令蓝簇以 $Z=\sum_x\lambda_0(x)\mathbf1_{\{x\in K'\}}$ 查询。条件于红方，蓝一访使 $EZ\ge c Em/R$，两访使 $EZ^2\le C E\mathcal E_{RG}(\lambda_0)/R^2$。$Z>0$ 意味着原红前缀命中蓝簇，后者概率至多 $2p_R$。Cauchy–Schwarz 与 (4) 给出 (1)。条件电荷在红单色加红真空后才选定，这不会改变蓝方的独立性；有命中时所用红顶点全部在原前缀上。[原蓝一访、两访及单色比较](brownian-support-transfer.md) · [每层在真实弧上取点](cutpoint-energy-tail.md)

## 把某一分辨率的近遇送到更细的容量

以 $G$ 定义离散容量 $\operatorname{cap}_G(T)=1/\inf_{\mu(T)=1}\mathcal E_G(\mu)$，空集取零。设 $T_s=(\gamma+Q_s)\cap RU^+$，允许将 $U^+$ 略扩大以包含 (2) 的全部摊开点。在每条记录上，$m^2\le[\operatorname{cap}_G(T_s)/R]\mathcal E_{RG}(\lambda_s)$。对此开平方再作 Cauchy–Schwarz，可得

$$
 E{\operatorname{cap}_G(T_s)\over R}\ge
 {c F_R(r)^2\over 1+(r/R)\log(1+r/(1+s))},\qquad 0\le s\le r.
                                                                    \tag{5}
$$

因此在粗半径 $r=\eta R$ 已有固定近遇份额时，仅从真实两维占据和最近邻连通，就可将归一容量送到 $s$ 约为 $r\exp(-1/\eta)$ 的尺度，保持正常数。特别若某个移动的 $\eta=\eta_R$ 能做到 $O(1/\log R)$，式 (5) 在 $s=R^\alpha$ 以及 $s=0$ 都保住常数。$\alpha<1$ 时亦可用蓝方的真实 Palm 换根支付最后 $R^\alpha$ 格。[增厚原弧的真实蓝探测式 (7)](brownian-support-transfer.md)

令 $d_f>0$ 为原初段定理式 (9) 右端，固定 $0<d<d_f$，定义 $r_d(R)$ 为使 $F_R(r)\ge d$ 的最小整数。对每个固定 $\epsilon>0$，初段定理使 $r_d(R)\le\epsilon R$ 于所有充分大的 $R$，故 $\eta_d(R)=r_d(R)/R\to0$。同时正 Coulomb 高斯假设使 $p_R\to0$，代入 (1) 得

$$
 \liminf_R \eta_d(R)p_R\log(2+R)>0 .                              \tag{6}
$$

此式给的是同一格点试验中可测的固定分位。它排除了该固定份额以任一 $o(R/[p_R\log R])$ 的宽度靠近原红前缀。特别是 $p_R\log R\to\infty$，与已证的固定磁源逆对数速率一致。若只观察前 $k$ 层换色可达集 $A_k$，其与独立蓝簇实交的概率至多 $2kp_R$；该集合连通并含原端点，故相同证明给 (1) 右边乘 $k$。[真实换色层数的费用](magnetic-color-generation.md) · [四盘迟滞读数的逆对数尺度](logarithmic-retarded-contact.md)

## 在同一个实际标记附近逐层检查局部容量

固定 $L\ge3$。令 $s=0$，或固定 $\alpha\in(0,1)$ 后取 $s=\lfloor R^\alpha\rfloor$。对 $s\le r\le c_0R$ 及 $t>0$，取

$$
 {\cal B}(r,t)=\left\{\operatorname{dist}_\infty(w,\gamma)\le r,\
       \operatorname{cap}_G((\gamma+Q_s)\cap(w+Q_{\lceil Lr\rceil}))
                                        \ge t r\right\}.
$$

则

$$
                 P_*({\cal B}(r,t))^2
                    \le C_{\alpha,L}\,p_R(1+r/(Rt)).              \tag{7}
$$

在构造 $m_B$ 时只保留满足这两项条件的 $z$，用 $z$ 取代 $w$。这仍是读取红记录之后对每枚红增广点的确定判据。此时 $Em\asymp P_*({\cal B}(r,t))$。每个保留盒内选一枚合格 $z_B$，用相应 $(\gamma+Q_s)\cap(z_B+Q_{\lceil Lr\rceil})$ 的平衡概率取代原先的径向电荷。单盒的 $RG$ 能量至多 $R/(tr)$，与相邻盒的交叉费用取两份自能的几何平均。较远盒对以及 (3) 的总质量预算照旧，故 $\mathbb E\mathcal E_{RG}(\lambda)\le C_L[1+r/(Rt)]$。对于真前缀上的电荷直接作蓝色查询；对于 $s=R^\alpha$ 的电荷，其支撑在 $(\gamma+Q_s)\cap RU^+$，由冻结红线后的蓝 Palm 换根，$E\operatorname{cap}_G(T_s)/R\le C_\alpha p_R$。与 (5) 前的变分不等式合用得 (7)。这样只须有一份正的共同点质量处在局部容量至少为 $r^2/R$ 的合格盒里，就足以给真实四端常数。所需局部容量相对于其自身半径只需付 $r/R$。[局部容量的单图变分](cutpoint-energy-tail.md) · [增厚容量上盖与实际四点](brownian-support-transfer.md)

这项失败能在同一份真实记录上出现许多次。取 $r_j=2^j r_d(R)$，从 $j=0$ 至 $r_j\le\sqrt{Rr_d(R)}$ 的全部层。由 (6)，对任何固定 $\alpha<1$，最终 $R^\alpha<r_d(R)$。共有 $J_R\to\infty$ 层。事件 $\operatorname{dist}(w,\gamma)\le r_d(R)$ 的标记概率至少为 $d$，其上所有这些球都碰到原前缀。取 $t_j=r_j/R$，(7) 给每一层的 $\mathcal B(r_j,t_j)$ 概率至多 $C_\alpha\sqrt{p_R}$。因此，有标记概率至少 $d-O(p_R^{1/4})$ 的记录同时满足

$$
 \operatorname{dist}(w,\gamma)\le r_d(R),\qquad
 {1\over J_R}\#\left\{j:
   \operatorname{cap}_G((\gamma+Q_s)\cap(w+Q_{\lceil Lr_j\rceil}))
              \ge {r_j^2\over R}\right\}\le p_R^{1/4}.             \tag{8}
$$

这是先对层数比例取期望再用 Markov，未给这些失败加独立性。若只取 $o(p_R^{-1/2})$ 个预定层，直接求并使该组层全部低于所写阈值的记录仍占至少 $d-o(1)$。这组层可连续且其个数趋于无穷。若要在这些逐层选出的 $w$ 附近重新使用原起点的布朗初段定理，必须下界的正是这种近遇条件律的局部容量；(8) 中的每个 $w$ 均为真实的红蓝共同格点。

## 在实际红起点的移动球壳内归一

用 $a$ 表示实际红起点。取非负非零光滑 $\psi$ 支撑于 $1/4<|x|<1/2$，在每条记录中以 $\psi((z-a)/\ell)$ 代替原 $f(z/R)$，其中 $C_2\le\ell\le L_0R$，$L_0$ 固定且充分小。记按此次真共同格点归一后的距离分布为 $F_{R,\ell}$。有对 $L=\ell/R$ 一致的有限格估计

$$
 F_{R,\ell}(r)^2\le C {p_R\over L}
            \left[1+{r\over\ell}\log(2+r)\right],\quad
                      1\le r\le c_1\ell.                          \tag{9}
$$

与原红端同处的起始磁场并未重抽。条件于固定的红两端 $a,b$，在 $a+Q_{C\ell}$ 内，红一访 $\asymp (1+|x-a|)^{-1}$，两访由

$$
 C G(x-y)\big[(1+|x-a|)^{-1}+(1+|y-a|)^{-1}\big]
$$

上盖，因为到 $b$ 的所有长腿之比有界。全部蓝一访仍为 $R^{-1}$ 阶。此时总共同点 Palm 分母在 $[cL^2,CL^2]$ 内，且前段构造的 $Em\asymp L^2 F_{R,\ell}(r)$。在 (3) 的近盒预算中，先对 $|x-a|\le C\ell$ 求短根势的和至多 $C\ell^2$，再对 $|y-x|\le C_2r$ 求和至多 $C r^2$。故 (3) 右边改为 $C L^2(r/R)^2$。远盒项用同一根势及 $\sum_{|v|\le C\ell}G(v)^2\le C\ell$，得 $C L^3$。代入真实蓝查询得 (9)。全部费用对所抽的 $a,b$ 一致。

这个归一使初段定理的固定比例近遇趋近于全份额。每个固定 $0<L<L_0$ 满足

$$
 \lim_{\epsilon\downarrow0}\liminf_R
        F_{R,\lfloor LR\rfloor}(\lfloor\epsilon LR\rfloor)
                        \ge 1-C L.                                 \tag{10}
$$

确实，在布朗联合极限中，给定红闭迹与起端后，闭迹以外的占据按有效面入口的续桥律混合。从任一面点 $\xi$ 出发，在 $|x-a|\le L$ 的窗中新桥一访密度 $C(\xi,x)(CV)(x)/(CV)(\xi)$ 一致有界，因 $a$ 与整面有预定间距，且 $(CV)(\xi)\asymp(1+|\xi|)^{-1}$。因而在窗中陷于红闭迹外的平均共同点质量至多 $CL^3$，其中真实蓝一访的归一密度有界。全部共同点质量却至少为 $cL^2$。固定 $L$ 时这些对移动 $a$ 的光滑测试连续，原一访及二阶矩支付一致可积性，利用距离截断后再令 $\epsilon\downarrow0$ 得 (10)。条件身份的准确表述为先给定红闭迹与 $a$，再混合所抽的 $\xi$；对 $\xi$ 的一致上界正好允许这样处理。[所有补分量共同的条件占据式 (6)](brownian-initial-arc.md)

对每个固定小 $L$，(9) 使 $r=\ell/\log(2+\ell)$ 的份额趋零，(10) 却可在同一圈内给任意接近一的宏观近遇份额。这一差异在所有趋零得足够慢的 $L_R$ 上还能并存。具体地取 $L_j\downarrow0$、$\epsilon_j\downarrow0$，可依次选足够大的 $R_j$，使在 $R_j\le R<R_{j+1}$ 使用 $L_R=L_j$ 时，$p_R/L_R\to0$ 且 $F_{R,\lfloor L_RR\rfloor}(\lfloor\epsilon_jL_RR\rfloor)\to1$。固定比例的微观试验可由此逐级推进，但这个选取没有使 $\epsilon_j\log R$ 有界；(9) 恰表明，若在同一层做到该界，就不能同时保有上述趋一份额。

## 同一布朗路径的最近邻折线

以下只检验从初段包含和粗逼近传到底层的推断。取三维 Brown 路径 $X$ 在 $[0,1]$ 上的占据，或限制时长在固定正区间、光滑端点窗分离的 Brown 桥。以 $n$ 等分时间，每枚采样点舍入到 $R^{-1}\mathbb Z^3$，在连续两点间依次沿三个坐标走格边，得到一条实最近邻折线 $P_R$。当 $n\to\infty$ 且 $n/R\to0$ 时，这条折线与整条 $X$ 的 Hausdorff 距离依概率趋零，由路径连续性即可。其固定正份额的时间占据在距折线 $C/\sqrt n$ 以内，概率有固定下界。事实上每一小段距其起始采样点的最大位移的二阶矩至多 $C/n$，按时间平均并用 Markov 即得。对固定窗口桥，可由给普通始端 Brown 运动的终端乘有界密度得到同一阶估计。

固定 $s=R^\alpha$，$\Delta=(s+1)/R$。对宏观长 $\ell\ge\sqrt{\Delta}$ 的直格段，其增厚宏观归一容量至多 $C\ell/\log(1/\Delta)$。为证，先对段上的管子按纵向格距 $d$ 分横切片，其中 $s\le d\le \ell R$，横向宽度至多 $2s$。任一单位电荷在同片的概率至少为 $c d/(\ell R)$，这来自 Cauchy–Schwarz 对至多 $C\ell R/d$ 枚片的平方和下界。同片点距至多 $C d$，把 Newton 核按二进距离层累加，得到单位电荷的宏观能量至少为 $c\log(\ell/\Delta)/\ell$。正 Coulomb 双边比较把这一下界传到格点核。更短段的整个增厚处在半径 $C\sqrt\Delta$ 的球内，归一容量至多 $C\sqrt\Delta$。至多 $3n$ 段的预期总长不超过 $C(\sqrt n+n/R)$。由容量次可加或直接把任一电荷按段分摊再用 Cauchy–Schwarz，得到

$$
 E\,{\operatorname{cap}_G(RP_R+Q_s)\over R}
    \le {C(\sqrt n+n/R)\over\log(1/\Delta)}+ C n\sqrt\Delta .     \tag{11}
$$

任取 $n\to\infty$ 且 $\sqrt n=o(\log R)$，右边趋零。这个例子的连续极限几乎必包含整条 Brown 初段。若令 $\eta=n^{-1/2}$，则即使一份真正的 Brown 占据在 $\eta$ 网格上已经靠近一条真实格路，其增厚容量仍可只有 $O(1/[\eta\log R])$。它说明 (5) 中把粗占据一次送到更细尺度的损失可能实际出现。此例不具有 Ising 的换源律；对原模型，(7)、(8) 把还需要的额外换根信息落实到同一批真实格点与多个同时观察的半径。本稿未证明那些低局部容量盒在原模型中不能形成。
