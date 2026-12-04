# 平衡壁上的远磁单点中偏差

在整张原临界平面 $\Pi$ 上读平衡号 $\eta$，令 $v=(0,0,b)$、$f_b(\eta)=E[\sigma_v\mid\eta]$。取 $h_b=u_b/b^3$，选同一批有固定比例跨壁磁腿的半径，使 $q(2b)\asymp h_b$。具体地，下文的两固定比例体窗归一后要有常数跨壁相关，并有固定宽正包络的四阶 $d_b$；双侧慢变平方边际满足这些条件。在每个这样的实际半径和 $1\le t\le c/\sqrt{d_b}$，有
$$
  \nu\{f_b(\eta)\ge c_1 t\sqrt{h_b}\}
                     \ge c_2 e^{-C t^2}.                             \tag{1}
$$
这给出的是普通壁在该水平以上的概率。取 $t$ 在上端还给一壁最大值相对 $\sqrt{h_b}$ 的 $c/\sqrt{d_b}$ 下盖。全正壁及全正盒饱和与四阶的既有联系见[正边界磁化与有序板 (1)–(2)](boundary-field-saturation.md)。

## 用墙另一侧的真实正场达到高预测

在负半空间取非负光滑体磁窗 $Y$，方差为一，支撑距壁及 $v$ 都是固定倍 $b$。在正半空间取以 $v$ 附近的小盒为支撑的非负观测 $X=\sum_x a_x\sigma_x$，窗系数总和为 $1/\sqrt{h_b}$，使其方差有统一上盖且 $G(X,Y)\ge c_0>0$。两个窗及以下固定小平移由同一宽正磁源控制，因而 $-\kappa_4(X,Y,Y,Y)\le C d_b$，由原四槽的逐站非负性。写 $E_t$ 为只将原磁窗 $Y$ 按 $e^{tY}$ 倾斜的物理律。沿普通 $XY$ 源的均配磁路留访表，方差损的均值为 $-\kappa_4(X,Y,Y,Y)/(3G(X,Y))$。用同一报告的平方剂量上盖及 Jensen 得到
$$
 E_t X\ge t G(X,Y)
     \exp\!\left[-\frac{t^2[-\kappa_4(X,Y,Y,Y)]}{6G(X,Y)}\right]
      \ge c t,\qquad 1\le t\le c'/\sqrt{d_b}.                        \tag{2}
$$
[均配原磁路的实场比及四阶均值 (9)–(10)](nested-face-return.md)

给定壁时，正半空间的条件律不读负侧施加的磁场。因此 $\psi=E[X\mid\eta]$ 在 $t$ 场的均值也是 $E_t X$。DSS 及条件 Jensen 使 $\operatorname{Var}_t\psi\le\operatorname{Var}_t X\le C$。对于固定足够大的 $t$，场下 $\Pr_t(\psi\ge ct/2)\ge1/2$。由 GHS 或零场磁窗的 Wick 界，密度 $e^{tY}/E e^{tY}$ 的二阶矩至多 $e^{C t^2}$，故普通壁上 $\Pr(\psi\ge ct/2)\ge c e^{-Ct^2}$。另一方向，条件 Jensen 给 $E e^{s\psi}\le E e^{sX}\le e^{Cs^2}$。于是对这个真实体窗预测，上下尾指数都是二次量级，直至上述四阶剂量。

要把下盖送到指定的格站，先在负侧选 $\bar Y$，其非负系数逐站支配 $Y$ 按所有 $v-x$（$a_x>0$）的平移，且方差仍至多为常数。两窗的距壁留有固定比例余量，使这些平移从不跨壁。平移原正场再按 GKS 增场，得到 $E_{t\bar Y}\sigma_v\ge E_{tY}\sigma_x$ 对每个 $a_x>0$ 成立。因此 $E_{t\bar Y} f_b\ge c t\sqrt{h_b}$。单站在倾斜后的预测方差没有用作常数倍 $h_b$ 的上盖。写 $\mathcal A=\{f_b\ge c t\sqrt{h_b}/2\}$，$L=e^{t\bar Y}/E e^{t\bar Y}$，直接在普通原律用 Hölder，
$$
 c t\sqrt{h_b}/2\le E_0[L f_b\mathbf1_{\mathcal A}]
       \le (E_0 f_b^2)^{1/2}(E_0 L^4)^{1/4}\nu(\mathcal A)^{1/4}.
$$
镜像恒等式恰给 $E_0 f_b^2=q(2b)$，而 $E_0 L^4\le e^{Ct^2}$。代入便得 (1)，也覆盖有界 $t$。此步在原平移不变无限自由态上使用。它在同一格距上取数，无需点探针的四阶与光滑宽窗四阶逐点比较。

## 高壁号对真实热浴与硬改号的稳定性

若全高斯，单站翻差的普通和满足 $\sum_i E_\nu\Delta_i f_b\le b^{-1/2+o(1)}$，每个翻差又由硬钉比较逐构型至多为 $Cq(cb)$。结合[一枚平衡壁号的真实平均影响](single-wall-magnetic-screening.md)及[任意预定平衡热浴扫的平方损失 (1)–(3)](equilibrium-wall-influence.md)，可在整张无限平面上对任何有限预定更新次序使用
$$
 E_\nu[(f_b(\eta')-f_b(\eta))^2]/h_b\ \le\ T b^{-1/2+o(1)} .         \tag{3}
$$
这里每站至多更新 $T$ 次，更新按平衡壁的真实单站条件律，横向工作区可任意大。对 $\mathcal H_t=\{f_b(\eta)\ge 2c_3t\sqrt{h_b}\}$ 取 (1) 中足够小的 $c_3$。则
$$
 P_\nu\{f_b(\eta')<c_3t\sqrt{h_b}\mid\mathcal H_t\}
       \le C\,e^{Ct^2} T b^{-1/2+o(1)}/t^2 .                         \tag{4}
$$
所以对 $t\to\infty$、$t^2d_b\le c$、$t^2=o(\log b)$，在普通概率至少 $c e^{-Ct^2}$ 的这一份高壁号上，经过每站至多 $b^{1/2-\epsilon}$ 次的预定热浴后仍保持一半以上的预测，条件成功概率趋一。此处比较初末两个实际读数。

若改用任意有限横窗中每站率一的平衡热浴时钟，则 (4) 左端可改为在 $[0,T]$ 内**曾有一次**跌破该水平的概率。确实，可逆生成元 $\mathcal L=\sum_i(P_i-I)$ 的正向 Dynkin 鞅 $M_s=f_b(\eta_s)-f_b(\eta_0)-\int_0^s\mathcal L f_b(\eta_r)\,dr$ 及时间反向鞅 $\widehat M$ 给 $2(f_b(\eta_s)-f_b(\eta_0))=M_s-(\widehat M_T-\widehat M_{T-s})$。取跳点的单侧极限亦然。两鞅终点二矩均为 $2T\mathscr D(f_b)$，Doob 界给全过程最大变差平方均值至多 $CT\mathscr D(f_b)$。除回同一 $\nu(\mathcal H_t)$，即可将罕见高壁报告保持到所有中间更新时刻，常数对横窗大小统一。

这些高预测也允许同时要求原壁在小格距上充分变号。例如取壁上边长 $Cb$ 检验窗内、边长 $s$ 的所有格方块。由单站有限能，每块内一族互不共站的平行近邻边，其异号数的下尾由参数固定正的二项下尾支付；逐边条件露出即可。坏块的总概率至多 $C b^2 e^{-c s^2}$。令 $s^2\ge C'(\log b+t^2)$，在 (1) 的同一批高壁号中仍可保留原概率 $c e^{-Ct^2}$，每个上述方块都有至少 $c s^2$ 枚异号边。另一方面，任意硬改 $n$ 枚壁号至多改变 $C n q(cb)$ 的单点预测。双侧慢变包络下，$n\le c t/\sqrt{h_b}$ 的事后不利改号也不能使 $\mathcal H_t$ 的预测跌过一半。这里计的是原同壁构型的确定性容许范围。

式 (1) 还给一个只用平衡壁高尾的原四点检验。若在合格半径及选定 $t_b\ge1$ 上测得 $\nu\{f_b\ge c_1t_b\sqrt{h_b}\}<c_2e^{-Ct_b^2}$，则必有 $d_b\ge c/t_b^2$；若 $t_b$ 有界即给非高斯子列。随 $t_b$ 发散的下盖、或只观察到某个全正极值，都不能单独推出正常数的四阶。

## 尽扣微观线性壁号后的高端

另在[面预测的两脉冲选择](magnetic-plane-prediction.md)所用的原方差纪录上，设 $Y_R$ 是距壁有固定比例距离的有号平滑体磁窗，横向可为 Schwartz，且在同一子列
$$
 \sup_R E Y_R^2<\infty,\qquad
 E[Y_R\,\theta Y_R]\longrightarrow\rho>0,\qquad
 \|\mathcal P_\Pi Y_R\|_2\longrightarrow0.                           \tag{5}
$$
$\theta$ 是壁反射，$\mathcal P_\Pi$ 投到所有原壁单自旋的闭线性张成。在有多种传播质量时，(5) 来自两个不同深度在一个非零横动量环上的组合；有体接触时可用该环发散的零层方差。单一质量且无接触的切向一般没有 (5)。本段不把此纪录与 (1) 的特定正窗半径认作同一列。

在全高斯反设下，记 $\psi_Y=E[Y_R\mid\eta]$，$r_Y=\psi_Y-\mathcal P_\Pi Y_R$。给定任意固定有限组壁线性测量 $\mathcal L_R$，要求它们有实际付过的尖面迹逼近及统一指数矩，因而与 $Y_R,\theta Y_R$ 联合趋高斯。对其极限律任取边界零测且概率至少 $3/4$ 的集合 $\mathcal B$。有对 $t$ 和所选组数一致的 $c,C>0$ 使每个充分大的**固定** $t$ 满足
$$
 \liminf_R \nu\{r_Y\ge c t,\ \mathcal L_R\in\mathcal B\}
                        \ \ge\ c e^{-C t^2}.                         \tag{6}
$$
即便不读取额外壁探针，全壁的线性部分仍已扣尽。

证明只在 $\theta Y_R$ 所在的另一侧施真实有号场 $t\theta Y_R$，其密度记为 $L_t$。对固定 $t$，磁窗绝对值的 Wick 界保证所需指数矩一致可积。横向 Schwartz 尾可先用绝对磁窗的方差截断再取极限。高斯收敛给 $E_tY_R\to t\rho$，且 $\limsup_R\operatorname{Var}_tY_R\le C$，$\limsup_R E_0L_t^2\le e^{C t^2}$。每个已选壁线性测量同 $\theta Y_R$ 的协方差趋零，由 (5) 及反射可见，故在这个真实倾斜中 $\mathcal L_R$ 的极限律仍与普通壁相同。正侧条件预测也仍是 $\psi_Y$。条件 Jensen 与 Chebyshev 使 $\psi_Y\ge t\rho/2$ 和 $\mathcal L_R\in\mathcal B$ 在场下同时有正常数概率。对 $L_t$ 用 Cauchy–Schwarz 退回普通壁。再由 (5)，固定 $t$ 时可从该事件删去 $|\mathcal P_\Pi Y_R|>1$，所损为 $o_R(1)$；这证明 (6)。

由逐个固定 $t$ 的次序，可沿慢对角同时取 $t\to\infty$ 及增长的预定壁测量组数，保留所选高概率剖面。此处没有声称仅由 $t^2d_b\le c$ 就可把所有有号窗和尖面测量一齐提到该剂量。还可用一枚固定非负光滑快降包络支配 $Y$，把它写成两个固定非负快降体源之差。条件预测和全壁线性扣除对体源均线性，故在 (6) 的不带额外测量版本，翻全号并沿进一步子列，至少一个正体源的全线性扣除后预测有该量级的正尾。若要求取紧支撑，先对每个固定剂量将截尾的方差误差压至 $o(e^{-Ct^2})$ 后再取子列。以上高尾可以与全高斯反设相容；在同一真实纪录上若该非线性剩余的高尾显著更薄，才给独立的非高斯检验。
