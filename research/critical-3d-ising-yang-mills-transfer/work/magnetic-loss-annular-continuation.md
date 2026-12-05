# 两个磁窗之间的删根磁损在哪一层支付

取三维最近邻精确临界零场无限自由态，锚点为 $0$，$C=C_0$ 是一份**普通双无源**图中的整簇。$\Delta_C G(U,V)=G_H(U,V)-G_{H-C}(U,V)$，删站零延拓。以 $\rho(C)=\max_{x\in C}|x|_\infty$ 计半径，$q(l)=G(0,\lfloor l\rfloor e_1)$，$u_l=\sum_{Q_l}G(0,x)$、$h_l=u_l/l^3$、$J_l=u_l^2/l^3$、$B_l=\sum_{Q_l}G(0,x)^2$。取小尺度 $r$、大尺度 $R$，$r=o(R)$。$A,B$ 分别是 $R,r$ 尺度的一枚原非负体窗，各自除以到锚的真实两点，使 $G(0,A)=G(0,B)=1$。先取中心立方。正对数两点包络 $q(l)\asymp l^{-3/2}[\log(2+l)]^\alpha$、$\alpha\ge0$ 时，也可将两窗各放在距锚 $\asymp R,\asymp r$ 的固定比例小立方，彼此分开。写
$$
 X=\Delta_C G(A,A),\qquad Y=\Delta_C G(B,B),\qquad Z=\Delta_C G(A,B).
$$
这些是同一份报告中的三个非负量，$E_{00}X=E_{00}Y=E_{00}Z=1$。以 $\nu_A,\nu_B$ 记按 $X,Y$ 分别重权的原根律。本文保留了整根的半径分类，删根后的方差亦在实自由图中测量。

## 混合磁损的半径由较小的窗控制

在 $t\ge4r$ 时，有一个与大窗半径 $R$ 无关的上盖，
$$
 E_{00}[Z;\rho(C)>t]+E_{00}[Y;\rho(C)>t]
          \le C\,q(\lfloor c t\rfloor)/h_r\le C' r/t .                \tag{1}
$$
这是逐报告的 $0\le Z\le G(A,B)\le C/h_r$ 和 $0\le Y\le G(B,B)\le C/h_r$，乘普通原点根的六面上盖。磁两点行 $G(\cdot,A),G(\cdot,B)$ 一致有界，小窗的站权和至多 $C/h_r$，所以第一步无需估每个删孔的容量。最后用滑动红外 $u_t/u_r\le C(t/r)^2$ 和 $q(ct)\le C h_t$。正对数包络可直接用 $h_t/h_r$。因此即使一枚磁端已越过任意大的尺度，另一端半径 $r$ 的大固定倍已经可控制这项混合损失。[普通根的六面上盖](critical-vacuum-root-radius.md#在原格只留半径) · [滑动红外与磁量的倍径比较](adaptive-bubble-doubling.md)

固定一枚小窗时，将另一磁端真的移至无穷大，还能识别所得的有限分量律。对任意固定有限连通站集 $C$ 定义 $H_C(a)=1$ 于 $a\in C$，否则定义
$$
 H_C(a)=1-
      \frac{P^{a\infty}(\text{所有出 }C\text{ 的边上电流为零})}
           {P^0(\text{所有出 }C\text{ 的边上电流为零})},\qquad
        E_{00}H_{C_y}(a)=G(a,y).                                      \tag{2}
$$
分子是一份从 $a$ 出发的有源 IIC 电流，分母是一份普通无源电流。若 $a,d$ 在 $C$ 外，在一份 $ad$ 电流和一份无源电流中分别要求出边全零，这两个概率之比准确为 $G_{H-C}(a,d)/G(a,d)$，由切下 $C$ 的两个配分公因子消去得到。固定 $C$ 的出边柱事件可送 $d\to\infty$，所以 $H_C(a)=\lim_{|d|\to\infty}\Delta_C G(a,d)/G(a,d)\in[0,1]$。对普通有限根作有界收敛，再用单根均值及 $G(y,d)/G(a,d)\to1$，证得 (2)。固定 $B$，其站权记作 $b_a$，$\sum_a b_a G(a,y)=1$，$y=0$。当大窗退远，$Z$ 在整枚真实 $C_y$ 上所给的密度趋于 $\sum_a b_a H_C(a)$；每项在大窗磁量加权下使用同一固定端的极限和两点平移比。两密度皆非负且积分为一，故在有限根空间是总变差收敛。式 (1) 传给这份单侧极限。[两端退远的总整数局部律及固定平移比](incipient-vacuum-magnetic-loss.md#送两远端至无穷)

每个固定有限形状 $C\ni y$ 还有 $H_C(a)/G(a,y)\to0$ 于 $|a|\to\infty$。确实在两端都退远时，亏损权选到这枚有限根的概率趋零；根恰为 $C$ 由其内部与有限出边决定，而极限中锚属于无穷分量。用一个远端先取足够远来逼近 (2)，即可将其余端放开。任一普通可能的 $C$ 的原概率为正，可从该固定形状的概率除回。可见对每个固定删孔其远场首系数消失，然而普通根退火后的这同一比值均值恒为一。它排除了用固定有限形状的正远场容量逐项替代整笔磁量。

## 选择删哪些根后，固定有号窗的平均方差确实上升

取一枚预先确定的有号源 $W=A-B$，它到锚的原磁腿精确为零。对 $D_t=\{\rho(C)\le t\}$，有恒等式
$$
 E_{00}\!\left[\mathbf1_{D_t}
   \{\operatorname{Var}_{H-C}W-\operatorname{Var}_{H}W\}\right]
      =\nu_A(D_t^c)+\nu_B(D_t^c)-2 E_{00}[Z;D_t^c].                  \tag{3}
$$
它只用 $EX=EY=EZ=1$。不依根报告改变正负系数，也不在测完方差后只留上升的一侧。取 $r=\lfloor R^\theta\rfloor$，$0<\theta<1$。在正对数两点支的每个大半径、或一般全高斯的平方泡纪录列，可取 $t/r\to\infty$ 而 $t=o(R^{\theta'})$，其中 $\theta<\theta'<1$ 固定。于是有
$$
 E_{00}\!\left[\mathbf1_{D_t}
   \{\operatorname{Var}_{H-C}W-\operatorname{Var}_{H}W\}\right]
            =\nu_A(D_t^c)+o(1)\ge c_\theta .                          \tag{4}
$$
由 (1)，小窗及混合项的总误差至多 $Cr/t$。特别取 $t=Lr$、$L$ 为依 $\theta$ 的足够大固定常数时，仍保有 (4) 的正常数下盖。平移端窗时两点规范与中心窗可比。大窗在超过 $t$ 处的正常数率来自磁损根的真幂壳下盖；在正对数支可只留与锚相隔宏距的真实端窗。式 (1) 控制剩余混合项。若允许 $r$ 随 $R$ 慢选至无穷，原磁损根在任何固定半径外的质量趋一，故可使 (4) 的右侧为 $1-o(1)$。全根都删除时这个有号方差变化的均值是零；$\rho>t$ 的另一次选择恰给相反的均值。[同一原根在幂壳的占站和有限磁端 (1)–(6)](incipient-root-scale-transfer.md) · [两个磁端退远的局部原律](incipient-vacuum-magnetic-loss.md#返回临界宽窗)

## 远离整根的原站和一枚真实星的热响应

此节取正对数包络，令 $A,B$ 位于上述两个远离锚的小窗，$\theta$ 固定。取
$$
      \ell=\left\lfloor r(\log r)^{-D}\right\rfloor,\qquad
                         D>(8\alpha+5)/3 .
$$
每份报告只撤去两窗中距 $C$ 不到 $\ell$ 格的站权，得 $W_C^{\rm far}=(A-B)\mathbf1_{\{\operatorname{dist}(\cdot,C)\ge\ell\}}$。在两张自旋图均使用这同一个源。则
$$
 E_{00}\left|
 \Delta_C G(W,W)-\Delta_C G(W_C^{\rm far},W_C^{\rm far})
                  \right|=o(1).                                       \tag{5}
$$
因此 (4) 仍成立，每一枚被测磁端都离实际删根至少 $\ell$ 格；可将 $\ell$ 换成 $r^{1-\epsilon}$，任意固定 $\epsilon>0$。

下面是去近端所用的真实命中率。设 $x$ 到锚距离 $\asymp L$、$1\ll \ell=o(L)$，$L=r$ 或 $R$。有
$$
 P_{00}(C\cap Q_\ell(x)\ne\varnothing)
      \le C h_L^2\,\ell^{3/2}[\log(2+\ell)]^{3\alpha+5/2}.            \tag{6}
$$
对 $v\in Q_\ell(x)$，若 $v\in C$ 但 $Q_{2\ell}(x)$ 中 $C$ 的站数小于 $k$，则以 $v$ 为心、半宽 $\ell/2$ 的真根局部也薄。冻结整个 $C$ 的两色内部态以及全部闭出边，仅将这个小盒内的 $\beta_c$ 减到 $\gamma$。热报告中受到影响的正边数至多 $12k$，热冷权比较至多花 $\exp[C(\beta_c-\gamma)k]$，两外部真空的配分比在减键时有利。冷图中锚至 $v$ 的未标双真空同簇率是 $G_{\rm mix}(0,v)^2$；从 $v$ 的冷盒内先过多层锐出口，两端仍相距 $\asymp L$，余腿至多 $C h_L$。由已证的正对数锐长度选择，对任何固定 $N$ 可取 $k\ge c_N\ell^{3/2}[\log(2+\ell)]^{-3\alpha-5/2}$，使每个这样的薄站权至多 $C_N h_L^2\ell^{-N}$。若扩大盒至少有 $k$ 站，用其无偏期望 $\sum_{v\in Q_{2\ell}(x)}G(0,v)^2\le C\ell^3h_L^2$ 除以 $k$；否则合计所有可能的薄站，得到 (6)。[单盒减键、真根厚度和锐长选择 (1)–(5)](magnetic-root-encounter.md#裸色访问而局部体量过薄的原权)

$\Delta_C G(a,b)$ 对每对站均在 $[0,G(a,b)]$ 内，故 (5) 左侧至多
$2\sum_x(A+B)(x)G(x,A+B) P(C\cap Q_\ell(x)\ne\varnothing)$。这里 $(A+B)(x)$ 表站权，$G(x,A+B)$ 一致有界。两窗的站权和分别是 $O(1/h_R),O(1/h_r)$。代 (6) 后费用至多 $C h_r\ell^{3/2}[\log(2+\ell)]^{3\alpha+5/2}=o(1)$。即使 $C$ 在两窗之间折返，该扣费也仍按完整根支付。

还可把 (4)–(5) 放到一枚原最近邻热键上。对 $D_t$ 内的 $C$ 按确定次序逐站删除；可以从锚起、使每段前缀连通。在删除 $v$ 后记余图为 $D_v$。将孤站 $v$ 放回，至剩余邻点的键同步从零升到 $\beta_c$，中间宿主记 $H_v(\gamma)$。同一报告的 $W_C^{\rm far}$ 在整段保持固定。所有这些键的两端离磁测试支撑至少 $\ell-1$。逐站磁方差的望远镜和给
$$
 E_{00}\!\left[\mathbf1_{D_t}\sum_{v\in C}\,
  \sum_{\substack{j\in D_v\\j\sim v}}\int_0^{\beta_c}
       -\operatorname{Cov}_{H_v(\gamma)}
          (\sigma_v\sigma_j,(W_C^{\rm far})^2)\,d\gamma\right]
                          \ge c_\theta .                               \tag{7}
$$
真实净积分保留符号。亦可先在 $D_v$ 积掉 $v$，同一项是远窗平方与 $\cosh(\beta_c\sum_{j\sim v,\ j\in D_v}\sigma_j)$ 的负协方差，除以该局部偶函数的均值。这里测试不含 $v$，零场翻号使 $E W_C^{\rm far}=0$。

每个热导的绝对值至多 $C$。为证，按磁站对展开，GKS 给 $\operatorname{Cov}(\sigma_v\sigma_j,\sigma_a\sigma_b)\ge0$，故取绝对值后可把所有有号系数换为两枚原正窗之和；Lebowitz 上盖再给 $2G_{H_v(\gamma)}(v,A+B)G_{H_v(\gamma)}(j,A+B)\le C$。此处没有对有号方差响应施加逐键单调性。按 $D_t$ 内报告的可用键步数重新取权，均匀抽一步、一条现存邻键和 $\gamma\in[0,\beta_c]$。总键步数的原均值不超过 $6 E[|C|;D_t]\le6B_t$。因此这项有明确规范的真实温度试验，其负热导的均值至少 $c_\theta/B_t$，同一热导至少有该量级的概率小于 $-c'_\theta/B_t$。独立将其负部的均值上盖为 $o(1/B_t)$ 就足以排除这条全高斯分支。星上的所有其它键和剩余图仍是原模型的自由键。

## 原图上同时删除多枚小根

在原普通双无源图上，另在 $D_0=Q_{\lfloor\delta r\rfloor}$ 的每站独立以剂量 $\tau/u_r$ 播钟，删除所有被钟击中的整簇，令其并为 $U$。本节 $\delta,\tau>0$ 均为足够小的固定常数，依 $\theta$ 及窗形选择。$D_0$ 在此专指钟窗。取上面的两枚分离真磁窗，必要时先将它们定为缩放光滑平台，并照旧使锚磁腿等于一。选 $K$ 充分大及 $t=r(\log r)^K$。那么在每个充分大 $R$ 上，存在 $c_\theta>0$ 使
$$
 P_{00,{\rm clock}}\!\left(
 U\subset Q_t,\quad
 \operatorname{Var}_{H-U}(A-B)-\operatorname{Var}_{H}(A-B)
                          \ge c_\theta/h_r \right)\ge c_\theta .        \tag{8}
$$
其中 $1/h_r$ 与整枚近磁窗 $B$ 的原方差同阶。用同一报告的 $W_U^{\rm far}=(A-B)\mathbf1_{\{\operatorname{dist}(\cdot,U)\ge\ell\}}$ 代替两张图中的 $A-B$，仍有 (8)，常数可减小。允许全部已删分量彼此不同、每一分量被多钟重复命中。

称一枚 $C$ 跨壳，若它碰 $D_0$ 且出 $Q_t$。在任何事先删站的自由宿主，同域两真空中存在这样一枚跨簇的概率至多 $\eta_R=o(1)$。这由同域环带上盖 $C_M r^{-M}+C_\zeta W_r W_t (r/t)^{3/2-\zeta}$ 得到，在正对数包络中 $W_r,W_t$ 均为对数的固定幂，可增大 $K$。记 $\mathcal B$ 为有跨簇被钟选中。特别 $P(\mathcal B)\le\eta_R$。[任意自由删域中存在跨环分量的上盖 (4)](magnetic-annulus-guard.md#自由删域中的双真空)

令 $m_C=|C\cap D_0|$。在未看钟前，每份跨簇被选中的率为 $1-e^{-\tau m_C/u_r}$。把它乘以 $X_C=\Delta_CG(A,A)$ 对全体跨簇求和。用 $1-e^{-v}\ge v-v^2/2$ 和原单根估计可知
$$
 E\sum_{C\ {\rm 跨壳}} X_C(1-e^{-\tau m_C/u_r})
       \ge (c_\theta\tau-C\tau^2)\,|D_0|/u_r .                        \tag{9}
$$
确实一阶项的每个 $y\in D_0$ 付 $\nu_{y,A}(C_y\not\subset Q_t)G(y,A)^2\ge c_\theta$，因为 $t=o(R^{\theta'})$，可用任何固定 $\theta<\theta'<1$。$G(y,A)=1+O(\delta)$ 在这些锚一致有界且有正下盖。二阶项除去一枚 $D_0$ 标后为 $\sum_{y\in D_0} E[X_{C_y}m_{C_y}]$；磁损根的一访上盖给每项至多 $Cu_r$。选 $\tau$ 小留下正份额。

要让 (9) 在删除全部命中簇时只付一次，先固定当前跨簇的完整报告。其余图为去掉它的同域两真空，仍以至多 $\eta_R$ 的率另有跨壳分量。可以先在当前簇的钟窗站上平均，然后才查余图。因此 (9) 的至少 $1-\eta_R$ 份额由图中唯一跨簇承担。这枚实际根被击中时，$\Delta_U G(A,A)\ge X_C$ 由删域单调；不同的唯一根报告互斥。于是 $E[\Delta_U G(A,A);\mathcal B]\ge c_\theta\tau |D_0|/u_r$。另一方面 $\Delta_U G(A,B)\le G_H(A,B)\le C/h_r$、$\Delta_U G(B,B)\le C/h_r$，故 $\mathcal B$ 上这两项的期望是 $o(1/h_r)$。

还须在未按 $\mathcal B$ 分类的同一实际钟图上控制净漂移。令 $H_j$ 为给每站 $j/u_r$ 钟至该时刻的余图；剩余的两点均零延拓。按真实一访恒等式
$$
 E\,\Delta_U G(W,W)=\frac1{u_r}\int_0^\tau
               \sum_{y\in D_0} E G_{H_j}(y,W)^2\,dj
       \le C\tau(\delta^2+\tau)|D_0|/u_r .                            \tag{10}
$$
在初始图，$G(y,W)=O(\delta)$ 于 $D_0$，由两窗的平移格差和各自到锚固定比例的间距得到。对于每个正窗 $S=A,B$，$G(y,S)-G_{H_j}(y,S)$ 在 $[0,C]$，其均值至多 $Cj$：由真一访的漂移，积分 $\sum_{z\in D_0}G_{H_i}(y,z)G_{H_i}(z,S)/u_r\le C$。这给 (10) 的平方上盖。先固定小 $\delta$ 和 $\tau$，使 (10) 不超过 (9) 所留下盖的一半。因为 $|D_0|/u_r\asymp\delta^3/h_r$，合计便得 $E[-\Delta_U G(W,W);\mathcal B^c]\ge c'_\theta/h_r$。逐报告又有 $-\Delta_U G(W,W)\le2\Delta_U G(A,B)\le C/h_r$，给出 (8) 的未偏正概率下盖。

最后，$U$ 碰某枚小盒的指标受所有响钟站 $y\in D_0$ 的原根 $C_y$ 碰该盒的指标之和上盖。(5) 的估计对这些平移后的锚一致，因两个端窗距每锚仍为固定倍 $r,R$。故删去全部距 $U$ 不足 $\ell$ 的探针，(8) 中方差差的绝对改变量的均值至多 $(\tau/u_r)|D_0|o(1)=o(1/h_r)$。Markov 即给所述远端版本。固定剂量上得到的小窗方差单位仍小于 $A-B$ 自身以大窗为主的方差。因此 (8) 是全高斯在原删图中必须实现的有号涨落，尚未给出固定宏观比例的磁损根到达率。
