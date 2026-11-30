# 运行 Coulomb 振幅下的真实换源与骨架容量

在三维最近邻、零场、精确临界无限自由态中，以 $h_r=q(r)=G(0,re_1)$、$L_r=rh_r$ 记实际轴向二点及其振幅，取 $h_0=1$。假设 $h_r$ 关于 $r$ 正则变化，指数为 $-1$；$L_r\to0$ 允许任意慢变速度。以下固定一个非负非零光滑三维工作窗 $f$，红、蓝各有两枚固定光滑磁源，其支撑两两分离，红磁端和 $f$ 分离。为使蓝格点探测有统一常数，可先取蓝端窗亦和 $f$ 分离。两组按各自物理二点权取端点。$p_R$ 表示只用原两份有源电流时四个标记在并图中的接通率。若先各加一份独立真空，在两张增广图的真正共同格点上按 $f$ 作 Campbell 标记，记下同一格点 $w$ 到红有源电流整条有序骨架 $\Gamma$ 的距离。令

$$
 F_R(s)=P_{\rm mark}\{\operatorname{dist}_\infty(w,\Gamma)\le s\},
 \qquad Q(s)=1+\sum_{k=1}^{\lceil s\rceil}h_k .
$$

在 $1\ll t\le c_0s$、$s\le c_1R$ 有以下两个原格界，全部常数与这三个尺度无关。先固定格距及端窗作自由耗尽。

$$
 \begin{aligned}
 1-F_R(s)&\le C\left[\frac{h_s}{h_t}+\sqrt{\bar p_R(t)}\right],\tag{1}\\
 F_R(s)^2&\le C p_R\left[1+
             \frac{s}{R}\frac{L_s}{L_R}\frac{Q(s)}{L_R}\right].\tag{2}
 \end{aligned}
$$

$\bar p_R(t)$ 是两枚近根相隔 $\asymp t$、另外两端及各自长磁腿相距 $\asymp R$ 的归一接通率的体窗平均，定义见下。相应构形的逐端点上确界也可代入 (1)。在 $L_s\asymp L_R$ 的区间，(2) 的费用是 $1+(s/R)Q(s)/L_R$。在一般慢变律中，额外的 $L_s/L_R$ 来自红增广簇的两访，须保留。[正振幅的原格双移根](palm-arc-relay.md) · [正振幅的粗盒电荷](multiscale-arc-contact.md)

## 实际二点的壳和

MMS 给 $q(|x|_1)\le G(x)\le q(|x|_\infty)$。固定正比例距离上，正则变化使所有二点和 $h_r$ 常数倍可比。对 $k=1,2$、任一固定 $C_0>0$，

$$
             \sum_{|x|_\infty\le C_0r}G(x)^k\asymp r^3h_r^k .      \tag{3}
$$

下界取半径与 $r$ 可比的一层厚壳。上界在第 $j$ 个向内二幂壳用 $h_{2^{-j}r}/h_r\le C_\epsilon 2^{(1+\epsilon)j}$；这是正则变化的 Potter 界，也可在足够大半径由 $h_{r/2}/h_r\to2$ 迭代。选 $k(1+\epsilon)<3$ 即能求和，小半径的有限项由 $r^3h_r^k\to\infty$ 吸收。沿固定比例端窗，增广有源分量的一访介于 $c h_R,C h_R$；工作窗上两访不超过 $C h_RG(x-y)$，同点也成立。这分别是单访的两腿乘积除以原二点，以及两种三腿访问次序之和。即使工作窗落在一个光滑蓝**体源**的内部，预先积分该端点后 (3) 仍给其磁势在稍大窗上介于 $c h_R,C h_R$，两项预算继续成立。[单访、两访及重合标签](visible-magnetic-arc.md)

## 近根的真实盒内换色

以边长 $t$ 的立方块 $W_i$ 分割 $R\operatorname{supp}f$ 的覆盖。于两侧相隔数倍 $t$ 的平移块放近根 $a,c$，彼此及与中块均有正的 $t$ 比例距离，两远根 $b,d$ 用原红两端窗。给每个近根任选在对应块中归一的先验，可取均匀或固定光滑形状。$p_i$ 表示两份实际 $ab,cd$ 电流在该试验的四端接通概率，已先各按磁腿二点归一。记 $\omega=(t/R)^3$、$\bar p_R(t)=\sum_i\omega p_i$。所有块权之和在固定正上下界之间。

在独立 $ab+0,cd+0$ 中，记 $J_i$ 为两源分量在 $W_i$ 的真正共同顶点数。逐端点及混合后有

$$
 E J_i\asymp t^3 h_t^2,\qquad
 E J_i^2\le C t^3h_t^2\sum_{|x|\le Ct}G(x)^2
               \le C(t^3h_t^2)^2 .                                 \tag{4}
$$

每个近根到工作块的一访为 $\asymp h_t$，两访至多 $C h_t G(x-y)$，长腿与原分母的比都在正常数间。故共同点偏置的 $L^2$ 常数统一，偏置后的原两有源接通概率至多 $C\sqrt{p_i}$。给定共同点 $w$ 和各端点，用同组总图的 $aw$ 路在 $w+Q_s$ 内将 $(ab,0)$ 换为 $(wb,wa)$；另一组同时将 $(cd,0)$ 换为 $(wd,wc)$。若须出盒才有路，每组的条件失败概率由 $e_{w+Q_s}(a,w)/G(a,w)$ 上盖。六面首次反射给分子 $\le C q(\lfloor cs\rfloor)$，分母 $\ge c h_t$，故两组总损失 $\le C h_s/h_t$。成功时换前、换后的两支长色在盒外所有带色整数逐键相同，任何由 $b,d$ 在盒外接通的证据都保留。沿只读总整数的见证路翻可辨单位给双射，失败时也选全图路，以得到完整换后律。[有限图六面反射及单端错接 (3)](visible-magnetic-arc.md) · [两枚近根的联合位置权 (3)–(5)](palm-arc-relay.md)

换后给定 $w$ 及外部端点，两份长腿 $wb,wd$ 为独立真实电流。将两支短腿积掉，$w$ 的位置权相对于普通 $bd+0$ 的 $W_i$ 单占据 Palm 只多 $G(A_i,w)G(C_i,w)\asymp h_t^2$，可在归一后消去。各 $W_i$ 占固定 $f$ 窗未归一权至多 $C(t/R)^3$；另一独立蓝增广簇的单访也只在整窗乘上 $[c h_R,C h_R]$ 内的权。于是单图或双图标记的红总图删盒后仍能连 $b,d$ 的概率至多 $C[h_s/h_t+\sqrt{\bar p_R(t)}]$。红单色整骨架若避开该盒必给此事件，这就证明 (1)。首项准确是 $h_s/h_t=(t/s)L_s/L_t$。一般慢变时仍有 $h_s/h_t\le C_\epsilon(t/s)^{1-\epsilon}$。因此取 $t/s\to0$ 已足以消去这一项。

## 把真实近遇送到原有源颜色

按实际一访，置 $a_R=(R^3h_R)^{-1}$、$c_R=(R^3h_R^2)^{-1}$；$c_Rh_R=a_R$。在固定红记录及其真空中，令每个边长 $s$ 工作块 $V$ 的权为

$$
 m_V=a_R\sum_{x\in K\cap V} f(x/R)
                   \mathbf1_{\{\operatorname{dist}_\infty(x,\Gamma)\le s\}},
 \qquad m=\sum_V m_V .
$$

先对蓝图求单访，得到 $Em\asymp F_R(s)$。在每一非零块选一个保留顶点及距它 $\le s$ 的骨架顶点。由后者沿实际骨架走向较远的一端，在前 $s+1$ 枚整数半径层上各放相同权，组成概率 $\lambda_V$。这段存在，因为两个红端相距正比例 $R$。不同半径的点距至少为层差，故以 $G/h_R$ 为核的自能满足

$$
           {\cal E}_{G/h_R}(\lambda_V)\le \frac{C Q(s)}{s h_R} .    \tag{5}
$$

将 $\lambda=\sum_V m_V\lambda_V$ 放在真实红骨架上。红两访及 (3) 对相邻块给

$$
 E\sum_{|x_V-x_{V'}|\le C_1s}m_Vm_{V'}
    \le C a_R^2 R^3h_R\sum_{|v|\le C_2 s}G(v)
    \le C\left(\frac{s}{R}\right)^3\frac{h_s}{h_R} .              \tag{6}
$$

其中 $x_V$ 为块心。以 $G$ 正半定性及 Cauchy–Schwarz 将 (5) 用于全部近块对。(6) 乘回 (5)，得到 $C(s/R)L_sQ(s)/L_R^2$。远块对上，选点的互距与原占据点互距在固定倍数内，故它们之间的 $G$ 由原点对的 $C q(|v|_\infty)$ 上盖。红两访和 (3) 给整批远项 $\le C a_R^2R^3\sum_{|v|\le C R} q(|v|_\infty)^2\le C$。对于 $Z=\sum_x\lambda(x)\mathbf1_{\{x\in K_{\rm blue}\}}$，独立蓝图的一访及两访现在给 $E Z\ge c h_R Em$、$E Z^2\le C h_R^2 E{\cal E}_{G/h_R}(\lambda)$。有 $Z>0$ 就是真红骨架命中蓝增广分量，概率至多 $2p_R$。Cauchy–Schwarz 即证 (2)，其中 $h_R^2$ 在这最后一次取比时完全消去。[真单色全骨架命中独立蓝簇的物理四点比较](first-backbone-meeting.md)

同一计算也给增厚容量。对整数 $0\le u\le s$，每个所选骨架点再在它自己的 $Q_u$ 上均匀摊开。置 $H(s,0)=Q(s)$，而 $u\ge1$ 时置 $H(s,u)=u h_u+\sum_{k=u+1}^{\lceil 2s\rceil}h_k$。小于 $4u$ 的层差在摊开后每对的最大二点均值至多 $C h_u$，由 (3) 及 $q$ 单调；更大层差仍以对应 $C q(k)$ 上盖。于是 (5) 右侧可换作 $C H(s,u)/(s h_R)$，别处的近、远盒估计保持。令 $T_u=(\Gamma+Q_u)\cap R U^+$，其中 $U^+$ 是稍大固定工作窗，包含全部所选点及这些摊开。按 $G$ 定义容量，由 $m^2\le h_R\operatorname{cap}_G(T_u){\cal E}_{G/h_R}(\lambda)$ 开方及取期望，得到

$$
 E[h_R\operatorname{cap}_G(T_u)]\ge
 \frac{c F_R(s)^2}{1+(s/R)L_s H(s,u)/L_R^2}.                       \tag{7}
$$

## 固定对数幂下的直接衔接

令 $R=2^j$，设 $L_r\asymp[\log(2+r)]^{-\gamma}$、$\gamma>0$ 固定，同时保有 (3) 和固定比例二点比较；这两条件在单有上述双边幂包络时也由逐壳求和给出。取 $s=\lfloor R/j^K\rfloor$、$t=\lfloor s/j\rfloor$。这三层的 $L$ 常数倍可比，若 $L_r\sim c(\log r)^{-\gamma}$ 则各比值趋一。逐轴求和给

$$
 \frac{Q(s)}{L_R}\asymp
 \begin{cases}
 j,&0<\gamma<1,\\
 j\log(2+j),&\gamma=1,\\
 j^\gamma,&\gamma>1.
 \end{cases}                                                       \tag{8}
$$

因此任取固定 $K>\max(1,\gamma)$，(2) 的方括号为 $1+o(1)$，(1) 的第一项为 $O(1/j)$。若在某个无穷尺度列有 $\bar p_{2^j}(\lfloor 2^j/j^{K+1}\rfloor)\to0$，则在同一列 $F_{2^j}(s)\to1$，而真实固定四分离磁源接通率满足 $\liminf p_{2^j}>0$。用逐位置上界时，只须覆盖近对格距 $[cR/j^{K+1},CR/j^{K+1}]$、远端及其间距在 $[cR,CR]$ 的构形。近根的方向无要求。该结论不需预先确定误差趋零的速率，也不需比较两种不同的 Palm 源规范。若所给列有自然密度一，则亦直接同固定四盘的归一四点区间总和相冲突。[运行振幅与归一缺口的区间预算 (1)](running-magnetic-amplitude.md)

一般的慢变函数只保证固定倍数半径上的比较。要在 $j-O(\log j)$ 的全部层使用 (8) 式的简化，应检查 $L_s/L_R$ 并直接计算 $Q(s)$。例如在充分大 $r$ 上取 $L(r)=\exp[-\log r/\sqrt{\log\log r}]$，它是慢变的，但 $L(R/(\log R)^K)/L(R)\to\infty$。对一般运行振幅，可衔接的精确条件是在某列选 $s,t$ 使 $h_s/h_t\to0$、$(s/R)L_sQ(s)/L_R^2=O(1)$、$\bar p_R(t)\to0$。

## 只用固定分离四磁源的下界

在固定对数幂情形，还可避免使用移动近根的逐环上界。选择一枚固定光滑体源 $C_0$ 在 $f$ 与各 $C_i$ 的位置为正，$E$ 为另一固定体源，与 $B,D,C_0$ 全部分离。将 $p_i$ 的一枚近根用真实 $bE+0$ 的占据换端。工作块的一访 $u_z\asymp h_R$，相应 $U=\sum_z A_i(z)\mathbf1_{z\in T}/u_z$ 由两访得

$$
      E U^2\le C h_R^{-1}\sum_{z,z'}A_i(z)A_i(z')G(z,z')
                 \le C h_t/h_R .
$$

由分离记录的精确一次占据，$\sum_z A_i(z)p(cd;bz)\le E[U(1-G_{H-T}(c,d)/G_H(c,d))]$；末因子均值是 $p(cd;bE)$。按 $i,c$ 的平均只用 $\sum_i\omega C_i(c)\le C(C_0)_R(c)$。将 $C_0,E$ 作为蓝探针，两种端点配对的归一分母皆与 $h_R^2$ 可比。因此若 $p_R$ 专指这组固定四分离源的原概率，(1) 可加强为

$$
                 1-F_R(s)\le C\left[\frac{h_s}{h_t}
                         +\left(\frac{h_t}{h_R}p_R\right)^{1/4}\right].\tag{9}
$$

这里 $f$ 可位于蓝体源正区，(3) 后的混合蓝一访、二访正好允许这种选择。[一次真实占据换近根 (12)–(14)](palm-arc-relay.md)

取 $x_j=\sqrt{L_R/Q(R)}$、$t=\lfloor R x_j\rfloor$、$s=\lfloor M t\rfloor$，$M$ 足够大固定。对数幂使 $L_t,L_s,L_R$ 常数倍可比，且 $s/R\to0$。若 $p_R\ge c x_j$ 已有下式；否则先选 $M$ 再选足够小的 $c$，(9) 使 $F_R(s)\ge1/2$。此时 (2) 中括号至多 $C_M/x_j$，再次得到

$$
                            p_{2^j}\ge c\sqrt{L_{2^j}/Q(2^j)} .     \tag{10}
$$

在运行幅度预算中 $v_j\asymp L_{2^j}$，因为 (3) 给 $\chi_{2^j}/4^j\asymp L_{2^j}$，且此量远大于 $2^{-j/2}$。以正的宽测试覆盖上述四磁盘，宽测试的经典归一负四点除以 $v_j^2$ 从下控制 $p_{2^j}$。故在 $[n,2n]$ 上 $\sum p_{2^j}\le C_\gamma$。对 $0<\gamma<1$，(10) 下盖 $c/\sqrt j$；$\gamma=1$ 时下盖 $c/\sqrt{j\log(2+j)}$；$1<\gamma<2$ 时下盖 $c j^{-\gamma/2}$。三种区间和都无界。因此所有 $0<\gamma<2$ 的固定对数幂已由固定分离试验排除。$\gamma\ge2$ 时 (10) 仍成立；此时上节 (1)–(8) 提供需与归一近对逐环估计匹配的条件。[逐倍增区间的物理四点与振幅](running-magnetic-amplitude.md)

## 只要求有限二幂区间内振幅可比

上面的换色和容量还有局部版本，不用正则变化。给定 $R=2^j$、$0<v\le C$、下端 $r_0$ 及足够大的固定几何倍数 $C_0$。假设

$$
 \begin{gathered}
  c v/r\le q(r)\le C v/r\qquad(r_0\le r\le C_0R),\qquad
  q(k)\le C/(1+k)\quad(k\ge1),\\
              r_0/t\le c_*\min(1,v^2),\qquad t\le c_0s\le c_1R .
                                                                    \tag{11}
 \end{gathered}
$$

允许改变 $r_0,C_0$ 一个固定几何倍数，使所有被比较的格距离留在所述带内。只在 $u=t,s,R$ 的固定倍数处，证明需要 $\sum_{|x|\le C'u}G(x)\le C u^2v$ 及 $\sum_{|x|\le C'u}G(x)^2\le C u v^2$。半径 $r_0$ 以外，这是 (11) 的直接壳和。内芯只花粗核的 $C r_0^2,C r_0$，均由所写右端吸收。对于远块点对成本中的 $q(|x|_\infty)^2$ 有完全相同的求和。选择实际近根 $a,c$、两个远磁端 $b,d$ 及目标 $w$ 的一访和两访仍在 $t,R$ 正比例距离上取长腿；两访中唯一可能短的 $G(x-y)$ 正由这些平方和及一次和支付。唯一逐格查到全部内芯尺度的另一个读数是径向层能量的 $Q(s)$，其上界 $C\log(2+s)$ 用全尺度粗核即可。因此在 (11) 下，有

$$
 1-F_R(s)\le C[t/s+\sqrt{\bar p_R(t)}],\qquad
 F_R(s)^2\le C p_R[1+(s/R)Q(s)/v].                                  \tag{12}
$$

式 (12) 只涉及两张有限距离原有源电流、各自的真空及原二点。对于 $N\to\infty$、$j\asymp N$ 和 $v\ge\exp(-N^\delta)$，可取 $W=N^a$，$a>\delta$，$s\asymp R2^{-W/4}$、$t\asymp R2^{-W/2}$，只须 (11) 的带向内至少伸到 $r_0\asymp R2^{-C_2W}$，其中 $C_2>1/2$ 足够。此时 $r_0/(t v^2)\to0$，$(s/R)Q(s)/v\le Cj 2^{-W/4}\exp(N^\delta)\to0$。这给出 $\bar p_R(t)\to0\Longrightarrow \liminf p_R>0$ 的同尺度蕴含，完全不读取窗外的高斯性、布朗极限或小半径振幅。

对运行比较量 $v_k$，若 $v_N\ge e^{-N^\delta}$，在 $N/2\le j\le 3N/4$ 内，满足 $v_{j-C_3W}/v_{j+C_3W}>2$ 的 $j$ 至多 $C W N^\delta$ 个。这由每一单步 $\log(v_k/v_{k+1})$ 在重叠窗中至多出现 $C W$ 次得到。若 $a+\delta<1$，余下指数占该区间趋一比例；每一好窗再向内略缩固定层数，易感率差及 MMS 给 (11) 中 $v\asymp v_j$ 的轴向上下界。具体可用 $\chi_{2^{k+b}}-\chi_{2^k}$、取固定足够大 $b$，使较大盒的下界 $c4^{k+b}v_j$ 压过小盒的上界 $C4^k v_j$，而差额至多 $C2^{3(k+b)}q(2^k)$。$2^{-k/2}$ 的格误差由 $v_j\ge e^{-N^\delta}$ 吸收。若归一近根四点上界在这批好窗中又覆盖固定正比例的指数，则 (12) 使 $\sum_{j=N/2}^{3N/4}p_{2^j}\ge cN$；运行区间预算对同一和至多给 $C(1+N^\delta)$。这个局部版本所需的额外输入完全落在近根四点本身。[运行比较量与轴向二点的实际盒差 (4)、(6)](running-magnetic-amplitude.md)

## 同一尺度上的两端归一壳估计

归一近对壳估计恰覆盖上述试验。在固定对数幂包络下，其式 (2) 给密度一的 $j$，对所有 $|a-c|\ge R2^{-j^{1/40}}$、$|a-c|\le c_1R$ 的准入构形都有 $p(ab;cd)\le C_\gamma j^{-1/100}$。因此每个相隔 $\asymp R/j^{K+1}$ 的近块都满足 (1) 所需的小量；取 $K>\max(1,\gamma)$，就有 $F_R(s)\to1$，而同一好集的固定四分离源满足 $p_R\to0$，与 (2) 矛盾。这排除 $q(r)\asymp r^{-1}[\log(2+r)]^{-\gamma}$ 的每个固定 $\gamma>0$，无须该比的极限存在。[归一确定近根及平衡四点的共同好集 (2)、(6)](running-near-root-shell.md)

更一般地，任取 $0<\zeta<1/35$。若有无穷多个 $N$ 满足 $v_N\ge e^{-N^\zeta}$，选 $\zeta<a<(1-\zeta)/34$、$W=N^a$。在 $3N/5\le j\le3N/4$ 的 $1-o(1)$ 比例指数上，归一壳估计式 (8)–(9) 给同一窗内 $v_k/v_j=1+o(1)$、$B_j^F=o(1)$，并对上述 $t\asymp R2^{-W/2}$ 的所有近块给 $\bar p_R(t)=o(1)$。这里 $B_j^F$ 是固定正宽形状 $F$ 的经典四阶缺口除以 $v_j^2$。形状可选在红、蓝四端窗都至少为一。取 $s\asymp R2^{-W/4}$。由于 $|a-c|\ge cR2^{-W/2}\ge R2^{-W}$，所有格上取整和近端方向都在同一壳估计内。由 (11)–(12)，$F_R(s)\to1$ 并且 $p_R\ge c$。反之，固定端的两条二点均与 $v_j/R$ 可比，四点非负及宽包络给 $p_R\le C B_j^F=o(1)$。故不存在所假定的无穷序列，得到

$$
        v_N<\exp(-N^\zeta)\quad\text{对所有充分大的 }N,
                         \qquad 0<\zeta<1/35 .                       \tag{13}
$$

由运行幅度控制的轴二点及三维 MMS，可写为 $G(x)\le C_\zeta(1+|x|)^{-1}\exp[-c_\zeta(\log(2+|x|))^\zeta]$。易感率 $\chi_R$ 亦由 $C_\zeta R^2\exp[-c_\zeta(\log(2+R))^\zeta]$ 上盖。式 (13) 仍允许正则变化指数严格小于 $-1$，也允许更快趋零的慢变振幅。得到这些上界没有用到方差归一标度子列是高斯的假设。[局部壳估计及慢区间的指数选择 (8)–(9)](running-near-root-shell.md) · [易感率和实际轴二点的运行幅度上盖](running-magnetic-amplitude.md)

直接保留逐环式中两个可选参数，可以把 (13) 的指数范围扩大到 $0<\zeta<1/19$。事实上，给 $O(W)$ 枚环取同一外逸比 $M=W^{1+\epsilon}$、近碰阈值 $\delta=W^{-1-\epsilon}$，$\epsilon>0$ 固定。所有坏记录的总费用至多 $C W(1/M+\delta)=O(W^{-\epsilon})$。第 $k$ 层的磁停止误差仍乘 $M^4\delta^{-4}=W^{8+8\epsilon}$；小球的半径层号移动 $O(\log W)$，所有层的重数保持有界。对半径 $\asymp N$ 的中心，记 $H'_j=W^{8+8\epsilon}\sum_{|k-j|\le C_*W}\sqrt{d_k}$，$d_k=(v_k-v_{k+1})/v_k$。由 $\sum_{N/2\le k<N}d_k\le C(1+N^\zeta)$，先用 Cauchy–Schwarz，再用每个 $k$ 至多出现在 $C W$ 个窗内，得

$$
 {1\over N}\sum_{3N/5\le j\le3N/4}(H'_j)^2
                  \le C W^{18+16\epsilon} N^{\zeta-1}.               \tag{14}
$$

对 $\zeta<1/19$ 可取 $\epsilon>0$ 足够小，使 $(19+16\epsilon)\zeta<1$，再取 $\zeta<a<(1-\zeta)/(18+16\epsilon)$、$W=N^a$。此时 (14) 趋零。同批中心的宽四点最大值 $b_j^*$ 仍以趋一比例趋零，其均值上盖 $C W N^{\zeta-1}$。$H'_j=o(1)$ 蕴含窗内振幅比趋一，故终球的平滑比较、近块构形和 (11)–(12) 的内芯补偿均维持。于是 (13) 及其两个实空间结论在上述较大范围成立；端点 $\zeta=1/19$ 未由这组幂次选择覆盖。[保留两自由阈值的原逐环预算 (6)–(7)](near-pair-magnetic-shell.md) · [归一壳费用及终球比较 (4)–(5)](running-near-root-shell.md)
