# 在同一温度分开两根并保留外端的位移读数

取三维最近邻零场 Ising 无限自由态，先固定 $\beta<\beta_c$。写 $v=\chi(\beta)$、$P(x)=G_\beta(x)/v$、$T(i,j,a,b)=-\kappa_{4,\beta}(i,j,a,b)$。两根固定在 $0,z$，独立以 $P$ 抽两枚外端位移 $a,b-z$，再各抽一份真实有源电流。$C_z$ 是两对端点在完整并图中相接。下文给出可用有号位移读数区分的两种几何情形。还要将根距提高到磁化尺度才可使用[单温度的临界传递](massive-sharp-window.md)。

## 真正的根位移谱

设 $k e_1$ 是轴频率，$H=\widehat G_\beta(ke_1)/v$、$d_2=1-H^2>0$。定义
$$
 M(z)=\frac1{2v^2}\sum_{a,b}T(0,z,a,b)=\Pr(C_z),\qquad
 N(z)=\frac1{2v^2 d_2}\sum_{a,b}[1-\cos k(b_1-a_1)]T(0,z,a,b).
$$
端点重合使用带标签的同一换源公式。$M,N$ 都逐点非负，且是以根位移为变量的正定函数。理由是对每对固定 $a,b$，$T(i,j,a,b)$ 是根槽上的半正定矩阵：在有号外场 $th$ 中二点截断协方差于零场取最大值，在零点求二阶导即可。对 $a,b$ 以这两种非负权求和，再用共同平移不变性。绝对可和性可在固定亚临界温度由树图上盖取得，也可先对有限支撑的根测试取矩阵极限。自旋平方为一使 $T(0,0,a,b)=2G_\beta(a)G_\beta(b)$，故 $M(0)=N(0)=1$。特别地，存在概率谱 $\mu,\nu$ 使 $M=\check\mu$、$N=\check\nu$；$N$ 保留完整的外端位移权。[有号根槽的二阶导数](../../critical-3d-ising-lorentzian/work/first-order-magnetic-cluster.md) · [Ding–Song–Sun](https://arxiv.org/abs/2107.09243) · [原四点换源](https://arxiv.org/html/1912.07973v4#S3)

对任意 $z$ 精确有
$$
 A(z)=\operatorname{Cov}_z(\cos k(b_1-a_1),\mathbf1_{C_z})
   =d_2[M(z)-N(z)]+H^2(1-\cos(kz_1))M(z).                         \tag{1}
$$
这是从连接质量中扣掉 $H^2\cos(kz_1)M(z)$ 的结果。实际最近邻初值取六种 $z=e$ 的均匀平均，记 $p=1-M(e)=v'/(6v^2)$、$\psi(q)=1-\frac13\sum_i\cos q_i$。则 $\int\psi\,d\mu=p$。若 $Z_t$ 从零出发以总跳率一作最近邻简单随机游走，保留 $\beta$ 不动，用它抽取第二根，则
$$
             \mathbb E M(Z_t)=\int e^{-t\psi}\,d\mu\ge e^{-tp}.       \tag{2}
$$
更直接地，格平移的三角不等式或 $|1-e^{iq\cdot z}|$ 逐坐标望远镜给 $1-M(z)\le |z|_1^2p$。这是对所有外端已经按原磁腿积分后的无符号结论。对热半步 $v\to2v$，$\tau=v[\beta(2v)-\beta(v)]=\frac16\int_1^2 da/(a^2p_{av})$。连续性给一枚实际 $w\in[v,2v]$，$1/p_w=12\tau$。所以该半步的实测剂量提供半径 $\asymp\sqrt\tau$ 的一整批分根记录。(2) 自身并未证明外端的有号偏置在这些根上保留。

## 有号偏置的增益和未抵消的高频费用

采用[实际低频温度平均 (18)–(19)](near-critical-length-amplitude.md)。若 $p_*>1$，在一列温度上，$k\asymp(K\xi)^{-1}$，$K$ 固定充分大，六方向的平均相邻协方差满足 $\overline{A(e)}\ge c p d_2$。此外 $\lambda(k)/d_2\lesssim l^{-2}$，$\lambda=2(1-\cos k)$，$l$ 为真实二阶矩长度。$p\gtrsim1/B(\beta)$、$B(\beta)\lesssim\sqrt v$ 及 $l^2\gtrsim v$ 使 $\lambda/(p d_2)\to0$。因此由 (1) 对六方向取平均，在这列充分晚的温度上
$$
          \int\psi\,d\Delta\ \ge c_0 p,\qquad \Delta=\nu-\mu .       \tag{3}
$$
这里用的是相邻根的同温电流，不计额外真空。原三维的 $p\to0$ 可由已建的有源 IIC 相遇及 Panis 的温度端点取样得到。[相邻根避让及热导数](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md) · [同温泡图及长度](massive-sharp-window.md)

对给定 $D\ge1$，在同一温度检查 Jordan 正部
$$
                 \int_{\psi> Dp}\psi\,d\Delta_+\le c_0p/4.            \tag{4}
$$
若 (4) 在上述一列的某个无界子列成立，则存在只依赖 $D,c_0$ 的 $a,c_1,c_2,c_3>0$，使在该子列
$$
 \mathbb E\big[\mathbf1_{\{c_1/\sqrt p\le |Z_{a/p}|_\infty\le c_2/\sqrt p\}}
                             A(Z_{a/p})\big]\ \ge c_3 d_2 .          \tag{5}
$$
根按原格上独立的随机游走抽，外端与电流仍用同一个真实 Ising 温度。与 $c p d_2$ 的相邻读数相比，(5) 付出的固定常数可以依赖 $D$，但去掉了 $p$ 的损失，同时两根的格距趋于无穷。若 (4) 对每个固定 $D$ 最终都失败，则相对于未加权连接谱，外端位移亏损所**新增**的根谱梯度有至少 $c_0p/4$ 在 $\psi>Dp$，每个固定 $D$ 都如此。两个谱共有的高频质量不进入这个备选条件。

具体而言，$\Delta_-\le\mu$，故 $m_-:=\int\psi\,d\Delta_-\le p$。取 $a>0$ 使 $aD$ 充分小；在 $\psi\le Dp$，$1-e^{-a\psi/p}\ge(a\psi/p)(1-aD/2)$。对负部使用全轴上盖 $a\psi/p$。由 (3)–(4)，正部低段的一阶矩至少为 $m_-+3c_0 p/4$。因此
$$
   \int (1-e^{-a\psi/p})\,d\Delta\ge c_4>0 .
$$
因 $\Delta$ 总质量零，这正是 $\mathbb E[M(Z_{a/p})-N(Z_{a/p})]$。式 (1) 的第二项非负，故全体位移的有号协方差至少 $c_4d_2$。为剪去过近和过远的根，使用 $|A(z)|\le d_2+(1-\cos(kz_1))$，以及 $\mathbb E[1-\cos(k Z_{a/p,1})]\le a\lambda/(6p)=o(d_2)$。随机游走局部中心极限定理或热核上界与二阶矩给出 $c_1$ 足够小、$c_2$ 足够大时窗外概率小于 $c_4/2$，即得 (5)。

(4) 只用同一温度的两个正谱，可以在原模型上被检验或推翻。目前没有给出对该高频正部的统一上盖。还需注意 $p\gtrsim1/B(\beta)$ 使 $p^{-1/2}\lesssim\sqrt{B(\beta)}$。在边际支这可以远小于磁化半径。要把 (5) 交给四个固定临界探针，仍须进一步支付向宏观根距的传递和其方差规范；直接增加随机游走时间会改变 (4) 所控制的频段。

## 两个温度之间的中观磁损失排除单向删质量

这一项使用随温度变化的**实际最近邻热导数**。仍写 $v=\chi(\beta)$，$s=s(v)$ 为 $u_s=\chi_s(\beta_c)\ge v$ 的首个半径，$B_s^c=\sum_{Q_s}G_c(x)^2$。若临界轴向为 $q_c(r)=r^{-3/2}\ell(r)$ 正则变化，则
$$
          \sup_x[ G_c(x)-G_{\beta(v)}(x)]\le C\,(B_s^c)^2/v .       \tag{6}
$$
在原模型 $u_s\sim v$、$B_s^c$ 慢变且发散，$s(v)$ 正则变化。对固定亚临界温度，逐键热微分、Lebowitz 与 Cauchy–Schwarz 给 $0\le\partial_\beta G_\beta(x)\le6B(\beta)$，一致于 $x$。同温微分 $d\beta/dw\le C B(\beta(w))/w^2$，在 $u_{s(w)}\sim w$ 用 $B(\beta(w))\le C B_{s(w)}^c$。因此右端由 $C\int_v^\infty (B_{s(w)}^c)^2dw/w^2$ 支付，以 $w=va$ 换元后用 Potter 界即得 (6)。这里精确选择了温度的易感率；若只要求 $p_*=3/2$，则同法有 $\sup_x(G_c-G_{\beta(v)})\le v^{-1+o(1)}$。后者只需 $B(\beta(w))\le w^{o(1)}$，可由临界 $G_c(x)\le C_\eta(1+|x|)^{-3/2+\eta}$ 在适当 $w$ 的幂次半径切分平方和得到。[同温微分及其积分](near-critical-length-amplitude.md) · [此前的全位置温度带](ym-propagator.md)

前一批[满足整段 DCP 反射和的多质量例 (9)–(11)](massive-sharp-window.md)因此不能描述原模型的多温度磁腿，差异一直到中观距离。沿用该例的 $L(s)=\exp[(\log s)^{1/3}]$，对照场 $C_s$ 在一支中简单移除了 $m<1/s$ 的全部谱，临界 $C_\infty$ 保留它们。对 $1\ll r\le s/4$，有
$$
 C_\infty(re_1)-C_s(re_1)
     \ge c\,\frac{L(s)}{\sqrt s\,r}.                                \tag{7}
$$
仅留 $1/(2s)\le m<1/s$ 的第一支；正热核在 $t\in[r^2,2r^2]$ 的积分给 $g_m(re_1)\ge c/r$。该例 $v_s\asymp s^{3/2}L(s)$，临界历史泡图 $B_s^c\asymp L(s)^2(\log s)^{2/3}$。后一个量也可不求精确渐近，只需上盖 $s^{o(1)}$：临界格 Green 的常数倍幂上包络和有限壳积分已足够。$u_s^c\asymp v_s$，故其易感率匹配半径与 $s$ 常数倍可比。取任意固定 $0<\eta<1$，$r=\lfloor s^{1-\eta}\rfloor$，则 (7) 与 (6) 的比至少 $s^{\eta-o(1)}$。即使允许为每个温度单独校准自旋方差、改变所有固定格距上的读数，(7) 在这一增长的距离上仍违背原热界。比较时必须控制两温度的**差值**达到 (6) 的精度，分别对每个协方差只给首阶相对渐近不足以推出矛盾。

还可把同样的检查用于一类正质量混合。设对每个固定 $\epsilon>0$ 和充分小的 $x>0$，临界混合在 $[x/2,x]$ 上的质量至少为 $c_\epsilon x^{1/2+\epsilon}$，例如质量密度 $m^{-1/2}\ell(1/m)$。若在易感率 $v$ 的一列比较中只删除临界谱、保留下来的质量均满足 $m\ge1/d$，同时 $d=v^{2/3+o(1)}$，则在 $r=\lfloor v^{(2/3)(1-\eta)}\rfloor$ 上，被删除的质量带 $[1/(4d),1/(2d)]$ 使磁损失至少 $v^{-1+2\eta/3-o(1)}$。这种损失超过端点分支的真正 $v^{-1+o(1)}$ 上界。若允许在 $m\ge1/d$ 增加权重，则在同一 $r$ 上新增权重乘 $g_m(re_1)$ 的总和必须补回前述损失的 $1-o(1)$。该排除针对让质量权只作删减的跨温度模型，对单独一个温度的 Stieltjes 表示没有这个推论。

可以直接检验补偿的意义。仍用 (7) 的例子，将两支的删去操作各自改成 $m\mapsto\max(m,a)$，分别取 $a=1/s,1/[s\sqrt{L(s)}]$，而保留所有原权重。这给原 $C_s$ 再加两个正的格 Green 核，全部 DCP 反射和下界保持，$v,l,\xi,B$ 的既有量级也保持。具体地，添加至每一支截止点的质量与该支在 $[a,2a]$ 的质量同阶，而 $g_a$ 与这些质量的 Fourier 分母一致可比。对 $m\le a\le1$，
$$
 0\le g_m(x)-g_a(x)\le g_m(0)-g_a(0)\le C a .
$$
第一步用正热核，第二步用非负 Fourier 密度，最后用格动能与 $|k|^2$ 可比并积分 $a^2/[|k|^2(|k|^2+a^2)]$。故补偿后的第一支在任何 $x$ 的温度损失至多 $C s^{-3/2}L(s)$，第二支同样的费用更小。这已经小于 (6) 所准的量级。若只需固定单站方差，还可在每个 $s$ 加入不足的独立位置白噪声，不改变任何非零位置的这些结论。这个对照表明 (6) 要求有真实的谱权补偿；它仍不足以排除所有允许补偿的 Gaussian 家族。(1)–(5) 的外端亏损谱则要求在真实四点里进一步区分这种补偿。

## 允许搬运质量后仍可检出的格点差

设比较协方差在每个温度可取任意 $\widehat C_\beta(k)=F_\beta(\lambda_{\rm lat}(k))$，其中 $\lambda_{\rm lat}=2\sum_{i=1}^3(1-\cos k_i)$。该类包括上述补偿后的 Green 核、随温度改变的谱权及对角白噪声。写 $C(n,m)=C(n,m,0)$，则对所有正整数 $n,m$ 必有
$$
 n[C(n,m-1)-C(n,m+1)]=m[C(n-1,m)-C(n+1,m)].                       \tag{8}
$$
事实上 $D=\sin k_2\,\partial_{k_1}-\sin k_1\,\partial_{k_2}$ 无散且 $D\lambda_{\rm lat}=0$。故 $F_\beta$ 光滑时，$F_\beta(\lambda_{\rm lat})$ 与 $D[\sin(nk_1)\sin(mk_2)]$ 的积分为零。积化和差与坐标反射给出 (8)。一般的可积结构因子在 $\lambda_{\rm lat}$ 的推前 Lebesgue 测度下作 $L^1$ 光滑逼近即可。

取 $(n,m)=(1,2)$，利用坐标交换。真实三维最近邻 Ising 的四个非零位移满足
$$
 \mathcal W_\beta:=G_\beta(1,1)-G_\beta(3,1)-2G_\beta(2,0)+2G_\beta(2,2)
           =16(\tanh\beta)^8+O((\tanh\beta)^{10})\quad(\beta\downarrow0). \tag{9}
$$
可用单点条件期望复核。令 $t=\tanh\beta$，$c_j(A)=[t^j]\langle\sigma_A\rangle$。对 $x\in A$，写 $N(x)$ 为六个近邻。将 $\tanh[(\operatorname{arctanh}t)\sum_{y\in N(x)}\sigma_y]$ 展成邻点自旋的 Walsh 多项式，按单项式的次数 $s$ 记其系数为 $r_s(t)$。在六个独立等权符号上乘前 $s$ 个符号并平均，可直接求得模 $t^9$ 的三行：$r_1=t-5t^3+45t^5-505t^7$，$r_3=-2t^3+30t^5-420t^7$，$r_5=16t^5-336t^7$。用 $c_j(\varnothing)=\mathbf1_{j=0}$ 及空乘积约定，有限递推为
$$
 c_j(A)=\sum_{\substack{S\subset N(x)\\ |S|\in\{1,3,5\}}}
          \sum_{h=1}^j [t^h]r_{|S|}(t)\,c_{j-h}((A\setminus\{x\})\triangle S).
$$
所得二点系数如下。表中四个位移的奇数阶系数都由二分格规范对称性消去。

| $A=\{0,(n,m,0)\}$ | $c_0$ | $c_2$ | $c_4$ | $c_6$ | $c_8$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $(1,1)$ | 0 | 2 | 16 | 170 | 2144 |
| $(3,1)$ | 0 | 0 | 4 | 106 | 1976 |
| $(2,0)$ | 0 | 1 | 12 | 176 | 2348 |
| $(2,2)$ | 0 | 0 | 6 | 144 | 2272 |

固定有限点关联在整个 $0<\beta<\beta_c$ 上实解析。因此 $\mathcal W_\beta=0$ 的亚临界温度至多构成离散集。特别地，即使任由比较谱随温度增减或搬运质量，任何亚临界开温区内总有温度及表中的位移使 $|G_\beta-C_\beta|\ge |\mathcal W_\beta|/6>0$。这一结论限制**格点上精确相等**的比较。解析性容许零点逼近 $\beta_c$，更不提供 $\mathcal W_\beta$ 在宏观探针规范下的正下界。连续尺度的高斯排除仍需有号四点的传输估计。[Ott，定理 1.5 及推论 1.4](https://arxiv.org/pdf/1905.12928#page=5)
