# 薄膜热压强的普通自由面对面上界

令 $B=\Gamma\times C_n$ 为自由横截面、正时间周期的临界零场膜，$C=\Gamma\times C_{2n}$ 为时间二重覆盖，$n\ge3$，$D_0=2\log Z_B-\log Z_C$。任取一道时间切片 $S$，打开该面后取内部自由条 $L=\Gamma\times\{1,\ldots,n-1\}$。以下矩阵由**零场、两端全自由**的普通两点给出，$x,y\in\Gamma$：
$$
       h_{xy}=\beta_c^2\langle\sigma_{x,1}\sigma_{y,n-1}\rangle_L .       \tag{1}
$$
设 $G$ 为底膜 $B$ 的零场自旋协方差，$g_u=\langle\sigma_{u^+}\sigma_{u^-}\rangle_C$。在任一底点集 $U$ 上赋正的确定观测精度 $t_u$，令 $T=\operatorname{diag}(t_u:u\in U)$。则有限原图有
$$
 D_0\le\sum_{u\in U}t_u g_u+2\operatorname{Tr}\!\left[h\{G_{SS}-G_{SU}(T^{-1}+G_{UU})^{-1}G_{US}\}\right].                        \tag{2}
$$
两项依次来自反足两点和利用全部真实报告线性预测切片后留下的误差。所取 $U$ 也可包含打开后条内的点。证明只在零场 $G$ 上作矩阵运算，任意符号观测场的效应由一个逐场自由条估计吸收。

## 打开普通膜和二覆盖

先在任意共同确定外场 $Y$ 中进行比较。将完整一周转移按端层自旋 $s,t\in\{\pm1\}^{\Gamma}$ 写作 $K_Y(s,t)>0$，端层原横向作用及其外场各付一半。条内的共同场可不关于时间反射对称。在两张图上用同一组 $Y$ 有
$$
 Z_B(Y)=\sum_s K_Y(s,s),\qquad Z_C(\widetilde Y)=\sum_{s,t}K_Y(s,t)K_Y(t,s).
$$
其中 $\pi_Y(s)=K_Y(s,s)/Z_B(Y)$ 正是底膜的切片分布。对 $F_Y=\log K_Y$ 及两份独立 $s,t\sim\pi_Y$，Jensen 不等式给
$$
 D(Y)=-\log E\exp\{F_Y(s,t)+F_Y(t,s)-F_Y(s,s)-F_Y(t,t)\}
 \le 2\{E F_Y(s,s)-E F_Y(s,t)\}.                                  \tag{3}
$$
两端各自的原作用在花括号中抵消。剩余部分可把 $s,t$ 延拓至 $[-1,1]^\Gamma$，是自由条在第一、末一内层分别额外施加 $\beta_c s_x,\beta_c t_y$ 后的对数配分。FKG 及任意实外场的两点比较给出
$$
              0\le \partial_{s_x}\partial_{t_y} F_Y\le h_{xy}.      \tag{4}
$$
$h$ 还是半正定的。以对称的一步正转移 $T_0$ 和自由端向量 $b(s)=\exp[\beta_c\sum_{\{u,v\}\subset\Gamma:u\sim v}s_us_v/2]$ 表示自由条，则 (1) 的分子是横向向量 $\sigma_x b,\sigma_y b$ 中间插入 $T_0^{n-2}$ 的矩阵元，分母是相应的正配分。这里 $\sigma_x$ 表自旋的对角乘法。$T_0$ 是正对角矩阵夹持单点正时间键矩阵的张量积，故其整数幂半正定。[任意实外场的两点比较，定理 1.1](https://arxiv.org/html/2107.09243v3#S1)

为在 (3) 使用 (4)，需要处理 $s_x-t_x$ 在不同点可异号。有限铁磁测度的边际 $\pi_Y$ 保持 FKG 格条件。对任意顶点顺序，依次用独立均匀变量生成条件自旋，可选得整张映射 $s=s(V)$ 在每个输入坐标上都递增。这是因为在已定历史下其余自旋服从有外场的铁磁测度，下一位为正的概率随历史坐标递增。令两份样本从完全独立逐一改成共享 $V_1,\ldots,V_j$。每一步的期望增量，给定其余输入后，是对两枚独立均匀数 $v,v'$ 的以下矩形差取一半期望：
$$
 F_Y(a(v),b(v))+F_Y(a(v'),b(v'))-F_Y(a(v),b(v'))-F_Y(a(v'),b(v)).
$$
此处后续两串私有输入各自固定，$a,b$ 都随当前数递增。故每个矩形差都介于零和将 $F_Y$ 换成 $s^\top h t$ 得到的同一差之间，沿两端向量所定线段对 (4) 积分即可。把共享增量相加，对于 $s^\top h t$ 两端的期望差恰为 $\operatorname{Tr}(h A_S(Y))$，$A_S(Y)=\operatorname{Cov}_{\pi_Y}(s)$。于是
$$
                         D(Y)\le 2\operatorname{Tr}(h A_S(Y)).       \tag{5}
$$

## 用实际底膜报告控制切片协方差

从零场底膜抽取真实配置 $\sigma$。对 $0\le a\le1$ 在 $u\in U$ 独立报告 $Y_u(a)=a t_u\sigma_u+W_u(a t_u)$，其余点取零场。给定报告 $Y(a)$ 的条件分布恰为外场 $Y(a)$ 下的单底膜。共同外场的 Itô 恒等式给
$$
 D_0-E D(Y(1))
 =\int_0^1\sum_{u\in U}t_u E\{c_C(u,a)-(m_B(u,a)-m_C(u,a))^2\}\,da
 \le\sum_{u\in U}t_u g_u.                                           \tag{6}
$$
$c_C$ 是覆盖两个提升之间的**截断**两点，$m_C$ 取其共同的单点均值；其逐场上界 $g_u$ 仍由任意场两点比较给出。另一方面，$E A_S(Y(1))$ 是真实底膜的均方最优预测误差矩阵，以归一化报告 $T^{-1}Y(1)=\sigma_U+\text{独立噪声}$ 作线性预测即得
$$
 E A_S(Y(1))\preceq G_{SS}-G_{SU}(T^{-1}+G_{UU})^{-1}G_{US}.
$$
由 $h\succeq0$ 可在迹内比较，结合 (5)、(6) 得 (2)。若 $U=B$ 且 $t_u=t$，对各 $S$ 平均还得
$$
 D_0\le t\sum_{u\in B}g_u+\frac{2}{n}\operatorname{Tr}[(I_n\otimes h)G(I+tG)^{-1}].                              \tag{7}
$$
这里 $G$ 是普通有限周期膜的完整时空矩阵。两组报告在覆盖上逐提升完全相同，最优预测以单底膜的真实分布为准。[共同场的原 Itô 恒等式](film-spin-observation.md#用相同随机外场作连续的真实报告)

## 一个局部自由面对面必要条件

仅取 $U=S$ 且各点同精度 $t$。因 $G_{SS}(I+tG_{SS})^{-1}\preceq t^{-1}I$，优化正数 $t$ 得
$$
              D_0^2\le 8\Big(\sum_{u\in S}g_u\Big)\operatorname{Tr}h .       \tag{8}
$$
设原无限体积轴向磁腿 $q(r)=r^{-p}\ell(r)$，$1<p<3/2$，并在同一尺度取 $n=\lfloor t_*R\rfloor$、$\Gamma=Q_{\lfloor MR\rfloor}^{(2)}$，$t_*>0$ 固定。零场反足二点逐点有 $g_u\le Cq(n)$。以
$$
 h_n^\infty=\beta_c^2\langle\sigma_{0,1}\sigma_{0,n-1}\rangle_{\mathbb Z^2\times[1,n-1]}^{\mathrm{free}}
$$
记无限横截面开条的自由面对面轴向腿，$\operatorname{Tr}h\le|\Gamma|h_n^\infty$ 由 GKS 域单调性得到。于是对任何 $\Gamma$ 有
$$
                   D_0\le C|\Gamma|\sqrt{q(n)h_n^\infty}.           \tag{9}
$$
若同一无限自由磁化 Riesz 切向高斯，则已有 $\liminf_R D_0\ge c_{t_*}M^2\log M$。先固定充分大的 $M$，由 (8) 得 $\liminf_R n^4 q(n)\operatorname{Tr}h/|\Gamma|\ge c_{t_*}(\log M)^2$。之后令 $M$ 任意大，得到普通自由条上**一个固定位置**的必要条件
$$
                 n^4q(n)h_n^\infty\longrightarrow\infty             \tag{10}
$$
沿该切向成立。相反，若沿候选切向这个量有一个有界子列，就排除了该高斯切向。仍缺 (10) 左端在某个所需子列的尺度无关上界。仅由 GKS 与体二点得到的 $h_n^\infty\le\beta_c^2 q(n-2)$ 尚留 $n^4 q(n)^2$ 的因子。[反足两点的周期展开](film-pressure-bound.md) · [有限磁热迹的超面积下界](finite-magnetic-entropy.md)

## 一道接缝上的真实后验纯度

若只在 $S$ 施场，可另以 $K=e^{-nH_\Gamma}$ 取原真空归一的一周转移，所有配分比保持不变。以 $S_x$ 表切片的对角自旋，定义
$$
 \rho_Y=\frac{e^{Y\cdot S/2}K e^{Y\cdot S/2}}{\operatorname{Tr}(K e^{Y\cdot S})},\qquad D(Y)=-\log\operatorname{Tr}\rho_Y^2 .                         \tag{11}
$$
$\rho_Y(s,s)$ 是实际底膜的切片后验；两个提升的联合权正比于 $|\rho_Y(s,t)|^2$。这还给原连续报告在任意时刻后的加权积分。令 $Y_x(a)=a s_x+W_x(a)$，$v_s=K^{1/2}|s\rangle/\sqrt{K_{ss}}$，$R_a=E[|v_s\rangle\langle v_s|\mid Y_{\le a}]$。$R_a$ 和 $\rho_{Y(a)}$ 的非零谱相同，通过交换两矩阵因子的顺序得到。$R_a$ 是有限维 Hilbert–Schmidt 鞅，在创新 Brownian 运动下其第 $x$ 个系数为 $B_x=E[(s_x-m_B(x))|v_s\rangle\langle v_s|\mid Y_{\le a}]$。单底膜条件测度给出
$$
 \operatorname{Tr}(B_x^2)=\operatorname{Tr}(\rho_{Y(a)}^2)\{c_C(x,a)+(m_B(x,a)-m_C(x,a))^2\}.
$$
对 $\operatorname{Tr}R_a^2$ 取 Itô 漂移，且无限观测后 $R_\infty$ 是秩一纯态，故
$$
 1-E\operatorname{Tr}\rho_{Y(t)}^2
 =\int_t^\infty\sum_{x\in S}E\Big[\operatorname{Tr}(\rho_{Y(a)}^2)\{c_C(x,a)+(m_B(x,a)-m_C(x,a))^2\}\Big]da .                   \tag{12}
$$
这里双覆盖截断二点所乘的随机权重是后验纯度。若 $U$ 为一道完整接缝或全部底点，还可直接对 $V_a=\exp[-D(Y(a))/2]$ 用 Itô 公式。其随机对数微分的乘法形式为 $dV_a/V_a=(m_C-m_B)\cdot dW_a^{\rm innov}+\tfrac12\sum_{u\in U}c_C(u,a)da$。由 $D(Y)\ge0$、$c_C\ge0$，$V_a\exp[-\tfrac12\int_0^a\sum_u c_C(u,b)db]$ 是有界鞅，而同一真实记录全部钉住 $U$ 后 $V_\infty=1$。故有另一项无权路径恒等式
$$
       e^{-D_0/2}=E_B\exp\!\left[-\tfrac12\int_0^\infty\sum_{u\in U}c_C(u,a)\,da\right].                            \tag{13}
$$
路径期望取单底膜生成的全部报告。等式 (12)、(13) 都在同一个有限原膜上成立，(2) 将其中难以单独估计的覆盖误差改由普通自由条与单底膜协方差控制。

## 只读原切片的相邻键积

设 $\Gamma$ 连通，取其一棵有根生成树，按每次将一枚新顶点 $v$ 添到已知树的顺序读取原底膜中的 $\epsilon_e=s_us_v$。第一条边从根出发。对真实历史 $\mathcal F_{j-1}$，将相同的既有键积分别加在覆盖的两张切片。记该条件覆盖内待询键两提升的截断二点为 $c_e(\mathcal F_{j-1})$。对每种树及合法次序都有
$$
 0\le c_e(\mathcal F_{j-1}),\qquad
 D_0\le\log2+C_{\beta_c}\sum_{e\ {\rm 依次读取}}E_B c_e(\mathcal F_{j-1}).                                      \tag{14}
$$
尽管负键积也是允许的报告，第一式仍成立。以 $P$ 表对既有键积记录的切片对角投影，$\rho=PKP/\operatorname{Tr}(PK)$。两张覆盖切片的权比是 $|\rho(s,t)|^2$。令 $A$ 为新键积的对角矩阵，$m_C=\operatorname{Tr}(\rho^2 A)/\operatorname{Tr}\rho^2$，则截断二点乘 $\operatorname{Tr}\rho^2$ 恰为 $\operatorname{Tr}[(\rho^{1/2}(A-m_C)\rho^{1/2})^2]\ge0$。

记 $p_\eta,p'_\eta$ 分别为底膜与条件覆盖一张切片上新键积取 $\eta$ 的概率。因为 $v$ 未出现在此前任一报告，固定第一张切片上除 $v$ 外的全部自旋及其余原自旋后，$s_v$ 仍服从原单点有限能界。故两种历史上都有 $p_\eta,p'_\eta\in[c_{\beta_c},1-c_{\beta_c}]$。覆盖两提升同取 $\eta$ 的概率为 $(p'_\eta)^2+c_e/4$。于是给定历史，压力降的指数平方根期望是 $\sum_{\eta=\pm1}\sqrt{(p'_\eta)^2+c_e/4}\le1+C_{\beta_c}c_e$。Jensen 给预计压力降至多 $C_{\beta_c}c_e$。读完整树时 $P$ 的秩为二，故剩余 $-\log\operatorname{Tr}\rho^2\le\log 2$，相加得 (14)。若只读一片森林，末项 $\log2$ 可换成剩余连通分量数乘 $\log2$，孤点也计作分量。

初始未作任何报告时，零场 Lebowitz 四点不等式给
$$
 c_e(\varnothing)\le g_u g_v+
   G_C(u^+,v^-)G_C(v^+,u^-)\le 2g_u g_v\le Cq(n)^2 .              \tag{15}
$$
中间一步在零场正时间转移上对横向磁腿作反射 Cauchy–Schwarz。对于 $1<p<3/2$，任一固定 $M$ 上全部这些初始费用之和至多 $C|\Gamma|q(n)^2\to0$。若所考察的 Riesz 切向高斯，则 (14) 还要求对每棵预定生成树的每种上述顺序，都有
$$
 \liminf_R\frac{n^2}{|\Gamma|}\sum_e E_B c_e(\mathcal F_{j-1})
       \ge c_{t_*}\log M                                             \tag{16}
$$
对充分大的固定 $M$ 成立。真实历史中的平均截断键积关联必须比 (15) 的两磁腿上界多出至少 $c_{t_*}\log M/[n^2q(n)^2]$ 的因子。将每个负报告直接当作外磁场不能估计这里的后验放大。

可在一份固定树历史进一步指出放大出现的位置。已报告树的顶点集 $A$ 上，除共同符号外的实际格局 $\zeta$ 已知，规范为根处 $\zeta=1$。在覆盖两张切片上分别写成 $\alpha_+\zeta,\alpha_-\zeta$。给定 $\alpha_+\alpha_-=\eta$，利用整体翻转把 $\alpha_+$ 选正。令 $w_\eta$ 表条件覆盖内这两种相对取向概率，$m_\eta$ 表该取向下新键积在第一张的均值；其在第二张的均值亦为 $m_\eta$，由换张及整体翻转得到。令 $b_\eta$ 表在这组**绝对钉扎**下新顶点两提升的截断自旋二点。于是逐历史严格有
$$
 c_e=w_+ b_+-w_- b_-+w_+w_-(m_+-m_-)^2,\qquad
 0\le b_\eta\le G_{C-(A^+\cup A^-)}(v^+,v^-).                      \tag{17}
$$
确实在每个取向下，两个提升的键积各是新自旋乘已知母点符号，这两个母点符号的积为 $\eta$。混合取向的全协方差公式给 (17)，右端的无场穿孔上界来自 FKG 及 DSS。这里两种可能的共同取向、完全相同的孔、两份原二点和预测差都在同一历史上定义。对这些实际历史的 (17) 求和，若能将 (14) 压到 $O(|\Gamma|/n^2)$，即可与 (16) 比较。现有初始 (15) 尚不能控制该和。

## 逐层合并留有相对方向的团

允许新键连接任意两个原先不连通的已读团。每团各保留一个自由方向。给定报告，令 $m_C$ 为新键在一个提升的均值，定义
$$
       r_e=\frac{c_e}{1-m_C^2},\qquad 0\le r_e\le1.
$$
两个新符号都有可行配置。即使两团都很大，一笔合并的条件压力降仍满足
$$
 E_B[D_{\rm 旧}-D_{\rm 新}\mid\mathcal F]\le\min(r_e,\log2).         \tag{18}
$$
确实 $\sum_\eta\sqrt{(p'_\eta)^2+c_e/4}\le1+\tfrac18c_e\sum_\eta1/p'_\eta=1+r_e/2$。另由两提升同取 $\eta$ 的概率至多为 $p'_\eta$，平方根和至多 $\sqrt2$。对两个上界分别用 Jensen 得 (18)。如给每个团 $A_i$ 选一枚根，写团上真实相对形状为 $\zeta$，两个提升的根方向记为 $a_i,b_i$，$\xi_i=a_i b_i$。当前覆盖两组方向的权正比于 $K(\zeta a,\zeta b)^2$。对于连接 $A_i,A_j$ 的键，逐历史有 $c_e=E_C(\xi_i\xi_j)-m_C^2$。因此 $r_e$ 直接读取合并前两团方向的归一截断关联。

在方形自由横截面取二幂方格。先在小块内作水平、竖直的两轮相邻配对，把四枚子块合成下一层，再逐层扩大。边界残块也逐方向两两合并，每层各规模的合并数都至多 $C|\Gamma|/s^2$，其中 $s$ 是该层子块的典型边长且 $s\le$ 横截面边长。令 $\bar r_s$ 为该层各笔 $E_B r_e$ 的平均值，空层取零。取任意 $1\le L\le n$ 并在二幂边长首次超过 $L$ 时停止。至此余团数至多 $C|\Gamma|/L^2$；用剩余切片秩界及 (18) 得
$$
 \frac{n^2D_0}{|\Gamma|}
 \le C\left[\frac{n^2}{L^2}+
       \sum_{s\ {\rm 二幂},\,s\le L}\frac{n^2}{s^2}\bar r_s\right].   \tag{19}
$$
沿高斯 Riesz 切向，固定充分大的 $M$，左端的下极限至少为 $c_{t_*}\log M$。取 $L$ 为 $A n/\sqrt{\log M}$ 附近的二幂，先固定充分大的常数 $A$，再取充分大的 $M$。第一项至多承担该下界的一半。对余和按 $s=L2^{-j}$ 赋可和权 $(1+j)^{-2}$，故每个充分大的 $R$ 至少有一个真实匹配层 $s_R\le L$ 满足
$$
 \bar r_{s_R}\ \ge\
 \frac{c_{t_*}(s_R/n)^2\log M}{[1+\log(L/s_R)]^2}.                  \tag{20}
$$
反向若对于全部 $s\le n$ 有 $\bar r_s\le(s/n)^2 f(\lfloor\log_2(n/s)\rfloor)$，其中非负 $f$ 的和有与 $M,R$ 无关的上界，则 (19) 在 $L$ 取 $n$ 附近时即给每宏观面积压力上盖。这个条件容许大团的单次合并有常数费用。

还有一个对实际历史长度的限制。取任意至多 $k$ 笔此前的键积、任意可行的报告值，仅用它们重新计算待询键在双覆盖中的 $r_e^{(k)}$。新键仍须合并该子森林中的两个不同团。存在与位置、树和实际符号无关的 $C_\beta$，使
$$
                  r_e^{(k)}\le C_\beta^{k+1}(k+2)^4 q(n)^2.          \tag{21}
$$
这次选中的报告按给定位置和值处理。若选择位置的规则还读取其它观测值，则那些额外信息未计入 $r_e^{(k)}$。

为证，在零场覆盖一个提升的切片中，写 $I=2^{-k}\prod_i(1+\eta_i\epsilon_{e_i})$ 为报告指示，$p=E_C I$，$u=E_C(I\epsilon_e)/p$，$L=(\epsilon_e-u)I$。$L$ 中的 Walsh 单项式皆为偶数阶，次数至多 $2k+2$，系数绝对和至多二。对于分处两张切片的偶单项式，第一次跨组换源将截断关联上盖为在两端各取一源的一条跨腿乘剩余两组奇单项式的矩；第二次跨组换源取出另一条跨腿，最后的自旋矩至多一。故每对偶单项式的协方差至多 $(2k+2)^4(Cq(n))^2$，重复自旋先约去，各个跨腿由零场反射 Cauchy–Schwarz 和反足界支付。因 $E_C L=0$，这也上盖 $E_C L^+L^-$ 至固定倍数。[两组实际磁单项式的换源](parity-gap-order.md#逐个接通所有奇数端点分量)

分母 $E_C I^+I^-\ge p^2$ 来自切片反射正性。给切片至多 $2k$ 枚实际自旋指定一组相容格局，由原单点有限能有 $p\ge c_\beta^{2k}$。$c_e$ 是 $E_C[(\epsilon_e^+-z)(\epsilon_e^--z)\mid I^+=I^-=1]$ 对实 $z$ 的最小值，用 $z=u$ 即可上盖。再分别指定两张切片至多 $4k+4$ 枚自旋，连同这次合并键取正或负都可行，故两个新边际概率均至少 $c_\beta^{4k+4}$。将这些界相乘后得 (21)。

特别地，取充分小的 $c=c(p,\beta_c)>0$ 及 $k\le c\log n$。因 $n^2q(n)^2=n^{-2(p-1)+o(1)}$，固定 $M$ 时，在整张合并表上加起所有仅凭如此多原报告可得到的 $r_e^{(k)}$，总和仍趋零。含至多 $k$ 枚先前树键的局部窗也适用，无论它位于哪一团。因此 (19) 的大额层必须依赖比这些短记录包含更多的信息，或依赖从更大历史中选择报告位置时已经获得的信息。

## 两种确定薄膜的截断键积响应

先把一片森林 $F$ 内两张切片的键积强制相等，保留实际共值的全部可能性。这个约束就是两张的重叠 $\tau_x=s_x^+s_x^-$ 在每个森林团内相同。记 $D^{=}(F)$ 为两独立膜 $B\sqcup B$ 与一张覆盖 $C$ 各加相同约束后的对数配分差，$a_X(F,e)=E_{X,F}[\tau_u\tau_v]$，$e=\{u,v\}$。按顺序添键时
$$
 D_0=D^{=}(F)+\sum_{e\in F}\log
          \frac{1+a_C(F_{<e},e)}{1+a_{B\sqcup B}(F_{<e},e)},\qquad
       0\le D^{=}(F)\le m\log2,                                    \tag{22}
$$
$m$ 是森林余团数。增量由新添约束在两图的概率 $(1+a_X)/2$ 相除得到。末项将两图的配分按全体公共报告格局分组，每一组都是秩至多 $2^m$ 的同一个切片投影，具有 (11) 的纯度界。普通双膜中，重叠自旋的 FKG 格条件在各团内施加相等约束后仍保持，其全局翻号对称性也保持。覆盖在此约束下仍由普通双膜以负重叠域无奇绕圈的概率作递增重加权，因而可将二者的重叠场单调耦合。故 $a_{B\sqcup B}\ge0$，且 $|a_C-a_{B\sqcup B}|\le E_{C,F}\tau_u+E_{C,F}\tau_v$。这个表示只在重叠梯度上加正匹配约束。[两图的重叠重加权](film-pressure-bound.md#在原轴向磁腿上支付降温积分)

可以精确消去两模型的单张键均值差。对森林中的 $k$ 枚键在两张切片间加 $\lambda\sum_e \epsilon_e^+\epsilon_e^-$，另在每张切片加相同的确定邻键强度 $\sum_e b_e(\lambda)\epsilon_e$。令 $X=B\sqcup B,C$，$m_{X,e}$ 是当前一个提升的键积均值，$c_{X,e}$ 是其两提升的截断关联。取 $b_e(0)=0$，使其满足
$$
 b_e'(\lambda)=-\tfrac12(m_{C,e}+m_{B\sqcup B,e}).
$$
这是有限图的有界光滑常微分方程，解存在至所有有限 $\lambda$。对两图对数配分差 $D(\lambda)$ 求导，得到
$$
       D_0-D(\Lambda)=\int_0^\Lambda\sum_{e\in F}
                    (c_{C,e}-c_{B\sqcup B,e})\,d\lambda,\qquad
 0\le D(\Lambda)\le m\log2+k\log(1+e^{-2\Lambda}).                  \tag{23}
$$
确实单张均值平方及 $b'_e$ 所乘的均值差逐键抵消。两张联合权矩阵原分别为 $(K_{ss}K_{tt})_{s,t}$ 和 $(K_{st}^2)_{s,t}$，均半正定。相同单张场仅作正对角夹乘；$\exp(\lambda\sum_e\epsilon_e(s)\epsilon_e(t))$ 是内积指数的正核，与原矩阵逐项相乘仍半正定。因此 $c_{X,e}\ge0$。这里不需要 $\beta_c+b_e$ 恒正。

末项上界对任意相同单张场都成立。取该场倾斜后的单底膜格局分布 $\mu(a)$，$a$ 是 $k$ 个树键符号。两份底膜间一共有 $d$ 位不符，相较完全匹配付 $e^{-2\Lambda d}$。对固定错位向量 $w$，有 $\sum_a\mu(a)\mu(a\cdot w)\le\sum_a\mu(a)^2$。故普通双膜相对其全匹配部分的比例至多 $(1+e^{-2\Lambda})^k$。覆盖分母保留全匹配在各格局内再用秩 $2^m$ 的纯度下界。非负性由逐对 $K_{st}^2\le K_{ss}K_{tt}$ 得到。对于完整生成树取 $\Lambda=\log n$ 即将余项压到 $O(1+|\Gamma|/n^2)$，有限积分中保留两张确定薄膜的截断响应差。

还有一个保持原横向二体键的确定性插值。各取 $L\ge2$ 份 $X$，将内副本编号 $i\in\mathbb Z/L\mathbb Z$。在每张切片的同一森林 $F$ 上定义
$$
 A_{e,i}(s)=\tfrac12(\epsilon_e^i(s)-\epsilon_e^{i+1}(s))\in\{-1,0,1\}.
$$
只在两张切片间加同一作用 $\lambda\sum_{e,i}A_{e,i}^+A_{e,i}^-$，其中跨相邻内副本的四自旋项含负号。内副本循环平移使 $E_{X,L,\lambda} A_{e,i}=0$ 对每个 $e,i$ 恒成立，不论横截面上该键的原强度和位置。设 $D_L(\lambda)$ 为两种配分的对数差，$c_{X,L}(e,\lambda)=E_{X,L,\lambda}[A_{e,0}^+A_{e,0}^-]$。正核证明仍给 $c_{X,L}\ge0$。有
$$
 \begin{aligned}
 D_0&=\frac{D_L(\Lambda)}{L}+
       \int_0^\Lambda\sum_{e\in F}
               [c_{C,L}(e,\lambda)-c_{B\sqcup B,L}(e,\lambda)]\,d\lambda,\\
 0\le\frac{D_L(\Lambda)}{L}
  &\le (m+k/L)\log2
       +k\log(1+2e^{-\Lambda/2}+2e^{-2\Lambda}).
 \end{aligned}                                                       \tag{24}
$$
首式对 $\lambda$ 直接求导。给定全部 $A$ 的共同格局，对每枚键，若某个内副本差非零，则一枚键符号已确定，逐项复原全部内副本的该键符号；若所有差都为零，各内副本在这枚键上只剩一枚共同选择。所有 $k$ 枚键至多留下 $2^k$ 种梯度格局，每个内副本尚有其 $m$ 枚团根的独立符号，故同格局切片的秩至多 $2^{Lm+k}$。软约束时写 $\lambda a\cdot b=\lambda(\|a\|^2+\|b\|^2)/2-\lambda\|a-b\|^2/2$。把前项吸收进单底膜权；对任一 $d\in\{-2,-1,0,1,2\}^{Lk}$，两张标签分布的移位内积不超过原平方和。对 $d$ 求和后取对数并除 $L$ 即得末式。

取整树、$L=n^2,\ \Lambda=4\log n$，则 (24) 的余项至多 $C(1+|\Gamma|/n^2)$。$\lambda=0$ 时 $c_{B\sqcup B,L}(e,0)=0$，$c_{C,L}(e,0)=c_e(\varnothing)/2\le Cq(n)^2$。因而当 $1<p<3/2$，这些初始响应之和在固定 $M$ 时趋零。若原 Riesz 切向高斯，(23)、(24) 中**已扣除普通双膜响应的有限积分**在每宏观面积仍须至少为 $c_{t_*}\log M-O(1)$。这些插值都从原铁磁模型出发；尚缺所加匹配作用下两截断响应之差的可积上界。

固定每条内副本边的终端强度也可达到相同余项。令 $L=2^d\in[n^2,2n^2)$，取 $\mathbb F_2^d$ 上的 $D$ 正则 Cayley 图，$D=\lceil C_0\log n\rceil$，使非归一图 Laplacian 在常向量的正交补上至少为 $D/2$。这类图对充分大的 $n$ 存在。独立均匀抽 $D$ 个向量，对每个非平凡字符其取值为独立公平符号，均值超过 $1/2$ 的概率至多 $e^{-D/8}$。对全部字符作并集界，再排除零向量及重复生成元，其概率费用至多 $O(D^2/L)$，即可同时满足；字符基对角化给所需谱隙。

对于每条无向内边 $i\sim j$ 任选固定方向，取 $A_{e,ij}=(\epsilon_e^i-\epsilon_e^j)/2$，仍只给两张切片加 $\lambda\sum_{e,i\sim j} A_{e,ij}^+A_{e,ij}^-$。作用与内边的定向无关，顶点传递使各单项均值为零。式 (24) 的积分仍精确，只需对内边截断响应差求和再除 $L$。给定标签后的秩界不变，因为内图连通。对一个物理键，两个内副本符号格局之差的一半 $\delta_i$ 属于 $\{-1,0,1\}$，标签差为各边上的 $\delta_i-\delta_j$。若 $b$ 个顶点未取多数值，则 $L-b\ge L/3$，所以
$$
 \sum_{i\sim j}(\delta_i-\delta_j)^2
 \ge \frac{D}{2L}\sum_{i<j}(\delta_i-\delta_j)^2\ge Db/6 .
$$
每个梯度差只须选一个 $\delta$ 代表；对全部 $\delta$ 作上盖并枚举多数值及例外顶点，移位平方和的总权至多 $3(1+2e^{-\Lambda D/12})^L$。这将 (24) 的余项改善为
$$
  0\le D_L(\Lambda)/L
   \le(m+k/L)\log2+(k/L)\log3+
                         k\log(1+2e^{-\Lambda D/12}).               \tag{25}
$$
取 $\Lambda=1$，$C_0\ge24$ 且足够支付前面的字符并集，整树的右端至多 $C(1+|\Gamma|/n^2)$。在起点，每条内边的 $c_{C,L}(e,0)=c_e(\varnothing)/2$；全部内边数正是 $LD/2$，故每物理副本的初始响应和为 $D\sum_e c_e(\varnothing)/4\le C|\Gamma|\log n\,q(n)^2=o_M(1)$。式 (25) 各常数不随 $L$ 增加。此处保持固定的是每个明确内边的作用强度，每个内副本有 $O(\log n)$ 个不同邻居。
